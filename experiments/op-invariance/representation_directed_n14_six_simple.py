"""Exact six-simple controls for the representation-directed n=14 boundary.

The accompanying proof note reduces the non-Dynkin six-simple tree case to
two underlying trees, wedge count two, and at most one surviving directed
length-two path.  This script exhausts those presentations up to graph
automorphism and opposite, enumerates their string modules, and computes the
quotient/submodule profiles of the six fourteen-object survivors by solving
the thin-module morphism equations over an arbitrary field.

Run from the repository root with

    bash tools/uv-run python \
      experiments/op-invariance/representation_directed_n14_six_simple.py
"""
from __future__ import annotations

from datetime import datetime
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/op-invariance/representation_directed_n14_six_simple.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n14_six_simple.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n14_six_simple.py"
)
CONVENTIONS = (
    "right modules; bound-quiver paths are written left-to-right; every "
    "listed presentation is a monomial gentle algebra on an undirected "
    "tree; profiles use kept-set cardinality; quotient closure uses traces "
    "from arbitrary direct sums and submodule closure uses joint kernels"
)


GRAPHS = {
    "degree4_tail": {
        "description": "degree-four center with one subdivided arm",
        "n": 6,
        "edges": [(0, 1), (1, 2), (0, 3), (0, 4), (0, 5)],
    },
    "double_trivalent": {
        "description": "two adjacent trivalent vertices",
        "n": 6,
        "edges": [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)],
    },
}


CANDIDATES = {
    "degree4_cross_long": {
        "graph": "degree4_tail",
        "arrows": [(0, 1), (1, 2), (0, 3), (4, 0), (5, 0)],
        "survivor": (4, 0, 1),
        "expected_factor": "[2]_q [3]_q^2 [4]_q^3",
    },
    "degree4_cross_short": {
        "graph": "degree4_tail",
        "arrows": [(0, 1), (1, 2), (0, 3), (4, 0), (5, 0)],
        "survivor": (4, 0, 3),
        "expected_factor": "[2]_q [3]_q^2 [4]_q^3",
    },
    "double_central": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (0, 2), (3, 0), (1, 4), (1, 5)],
        "survivor": (3, 0, 1),
        "expected_factor": "[2]_q [3]_q^2 [4]_q^3",
    },
    "double_left_branch": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (0, 2), (3, 0), (1, 4), (1, 5)],
        "survivor": (3, 0, 2),
        "expected_factor": "[2]_q [3]_q^2 [4]_q^3",
    },
    "double_mixed_rad2": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (0, 2), (3, 0), (1, 4), (5, 1)],
        "survivor": None,
        "expected_factor": "[2]_q [3]_q^3 [4]_q [5]_q",
    },
    "double_balanced_branch": {
        "graph": "double_trivalent",
        "arrows": [(0, 1), (2, 0), (3, 0), (1, 4), (1, 5)],
        "survivor": (0, 1, 4),
        "expected_factor": "[2]_q [3]_q^2 [4]_q^3",
    },
}


NONRAD_PROFILE = [
    1, 6, 20, 48, 90, 138, 177, 192,
    177, 138, 90, 48, 20, 6, 1,
]
RAD2_PROFILE = [
    1, 6, 20, 47, 86, 129, 163, 176,
    163, 129, 86, 47, 20, 6, 1,
]


def automorphisms(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, ...]]:
    edge_set = {tuple(sorted(edge)) for edge in edges}
    return [
        permutation
        for permutation in itertools.permutations(range(n))
        if {
            tuple(sorted((permutation[u], permutation[v])))
            for u, v in edges
        }
        == edge_set
    ]


def orientations(edges: list[tuple[int, int]]):
    for bits in itertools.product((0, 1), repeat=len(edges)):
        yield tuple(
            (u, v) if bit == 0 else (v, u)
            for (u, v), bit in zip(edges, bits)
        )


def length_two_paths(arrows: tuple[tuple[int, int], ...] | list[tuple[int, int]]):
    return sorted(
        (u, v, w)
        for u, v in arrows
        for x, w in arrows
        if v == x
    )


def wedge_count(n: int, arrows: tuple[tuple[int, int], ...]) -> int:
    indegree = [0] * n
    outdegree = [0] * n
    for u, v in arrows:
        outdegree[u] += 1
        indegree[v] += 1
    return sum(
        a * (a - 1) // 2 + b * (b - 1) // 2
        for a, b in zip(indegree, outdegree)
    )


def canonical_presentation(
    arrows: tuple[tuple[int, int], ...] | list[tuple[int, int]],
    survivor: tuple[int, int, int] | None,
    autos: list[tuple[int, ...]],
) -> tuple:
    candidates = []
    for reverse in (False, True):
        moved_arrows = (
            [(v, u) for u, v in arrows] if reverse else list(arrows)
        )
        moved_survivor = (
            (survivor[2], survivor[1], survivor[0])
            if reverse and survivor
            else survivor
        )
        for permutation in autos:
            arrow_key = tuple(sorted(
                (permutation[u], permutation[v]) for u, v in moved_arrows
            ))
            survivor_key = (
                tuple(permutation[x] for x in moved_survivor)
                if moved_survivor else ()
            )
            candidates.append((arrow_key, survivor_key))
    return min(candidates)


def killed_paths(
    arrows: tuple[tuple[int, int], ...] | list[tuple[int, int]],
    survivor: tuple[int, int, int] | None,
) -> set[tuple[int, int, int]]:
    paths = set(length_two_paths(arrows))
    if survivor is not None:
        paths.remove(tuple(survivor))
    return paths


def string_supports(
    n: int,
    arrows: tuple[tuple[int, int], ...] | list[tuple[int, int]],
    survivor: tuple[int, int, int] | None,
) -> list[frozenset[int]]:
    """Enumerate strings by support for a monomial gentle tree algebra.

    A string cannot repeat a vertex, hence is uniquely determined up to
    inversion by a nonempty simple path which contains no zero relation.
    """
    edges = {frozenset(edge) for edge in arrows}
    killed = killed_paths(arrows, survivor)
    supports = []
    for state in range(1, 1 << n):
        support = frozenset(v for v in range(n) if state >> v & 1)
        induced_edges = [edge for edge in edges if edge <= support]
        if len(induced_edges) != len(support) - 1:
            continue
        degrees = {
            v: sum(v in edge for edge in induced_edges) for v in support
        }
        if max(degrees.values()) > 2:
            continue
        if any({u, v, w} <= support for u, v, w in killed):
            continue
        supports.append(support)
    return sorted(supports, key=lambda support: (len(support), tuple(support)))


def detected_support(
    source: frozenset[int],
    target: frozenset[int],
    arrows: tuple[tuple[int, int], ...] | list[tuple[int, int]],
) -> frozenset[int]:
    """Union of the supports of images of all maps source -> target.

    Put a scalar variable f_v at every common vertex.  Naturality across an
    arrow either equates two variables or forces one to zero.  The surviving
    equality components are precisely the supports detected by morphisms.
    This calculation uses only equations f_u=f_v and f_u=0, so it is valid
    over every field.
    """
    common = source & target
    forced_zero: set[int] = set()
    equalities: list[tuple[int, int]] = []
    for u, v in arrows:
        if u not in source or v not in target:
            continue
        left = u if u in target else None
        right = v if v in source else None
        if left is not None and right is not None:
            equalities.append((left, right))
        elif left is not None:
            forced_zero.add(left)
        elif right is not None:
            forced_zero.add(right)

    adjacency = {v: set() for v in common}
    for u, v in equalities:
        adjacency[u].add(v)
        adjacency[v].add(u)

    detected: set[int] = set()
    unseen = set(common)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        stack = [seed]
        while stack:
            u = stack.pop()
            for v in adjacency[u] - component:
                component.add(v)
                unseen.discard(v)
                stack.append(v)
        if component.isdisjoint(forced_zero):
            detected.update(component)
    return frozenset(detected)


def nonzero_hom_graph_is_acyclic(
    modules: list[frozenset[int]], arrows: list[tuple[int, int]]
) -> bool:
    graph = {
        source: {
            target
            for target in range(len(modules))
            if source != target
            and detected_support(modules[source], modules[target], arrows)
        }
        for source in range(len(modules))
    }
    color = [0] * len(modules)

    def visit(source: int) -> bool:
        color[source] = 1
        for target in graph[source]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[source] = 2
        return True

    return all(color[source] != 0 or visit(source) for source in graph)


def closed_profile(
    modules: list[frozenset[int]],
    arrows: list[tuple[int, int]],
    quotient_side: bool,
) -> list[int]:
    """Compute the direct-sum-safe quotient or submodule profile."""
    n = len(modules)
    contributions = [[frozenset() for _ in range(n)] for _ in range(n)]
    for selected in range(n):
        for target in range(n):
            contributions[selected][target] = (
                detected_support(modules[selected], modules[target], arrows)
                if quotient_side
                else detected_support(modules[target], modules[selected], arrows)
            )

    profile = [0] * (n + 1)
    for state in range(1 << n):
        closed = True
        for target in range(n):
            if state >> target & 1:
                continue
            covered = frozenset().union(*(
                contributions[selected][target]
                for selected in range(n)
                if state >> selected & 1
            ))
            if covered == modules[target]:
                closed = False
                break
        if closed:
            profile[state.bit_count()] += 1
    return profile


def classify_graph(graph_name: str, graph: dict) -> list[dict]:
    n = graph["n"]
    edges = graph["edges"]
    autos = automorphisms(n, edges)
    records = {}
    for arrows in orientations(edges):
        if wedge_count(n, arrows) != 2:
            continue
        paths = length_two_paths(arrows)
        for survivor in [None] + paths:
            key = canonical_presentation(arrows, survivor, autos)
            if key in records:
                continue
            modules = string_supports(n, arrows, survivor)
            records[key] = {
                "graph": graph_name,
                "arrows": [list(arrow) for arrow in arrows],
                "surviving_length_two_path": (
                    list(survivor) if survivor else None
                ),
                "directed_length_two_paths": [list(path) for path in paths],
                "number_of_strings": len(modules),
                "string_supports": [sorted(support) for support in modules],
            }
    return [records[key] for key in sorted(records)]


def q_integer(n: int) -> list[int]:
    return [1] * n


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def factor_profile(factors: list[int]) -> list[int]:
    result = [1]
    for factor in factors:
        result = multiply(result, q_integer(factor))
    return result


def main() -> None:
    classification = {
        name: classify_graph(name, graph) for name, graph in GRAPHS.items()
    }
    assert [len(classification[name]) for name in GRAPHS] == [4, 9]
    assert sorted(
        record["number_of_strings"]
        for records in classification.values()
        for record in records
    ) == [13, 13, 13, 14, 14, 14, 14, 14, 14, 15, 15, 15, 16]

    candidate_records = {}
    candidate_keys = set()
    for name, cfg in CANDIDATES.items():
        graph = GRAPHS[cfg["graph"]]
        autos = automorphisms(graph["n"], graph["edges"])
        key = canonical_presentation(cfg["arrows"], cfg["survivor"], autos)
        candidate_keys.add((cfg["graph"], key))
        modules = string_supports(graph["n"], cfg["arrows"], cfg["survivor"])
        profile_q = closed_profile(modules, cfg["arrows"], True)
        profile_s = closed_profile(modules, cfg["arrows"], False)
        expected = RAD2_PROFILE if name == "double_mixed_rad2" else NONRAD_PROFILE
        assert len(modules) == 14
        assert profile_q == expected
        assert profile_s == expected
        assert nonzero_hom_graph_is_acyclic(modules, cfg["arrows"])
        candidate_records[name] = {
            "graph": cfg["graph"],
            "arrows": [list(arrow) for arrow in cfg["arrows"]],
            "surviving_length_two_path": (
                list(cfg["survivor"]) if cfg["survivor"] else None
            ),
            "zero_length_two_paths": [
                list(path)
                for path in sorted(killed_paths(cfg["arrows"], cfg["survivor"]))
            ],
            "string_supports": [sorted(support) for support in modules],
            "number_of_strings": len(modules),
            "nonzero_hom_graph_acyclic": True,
            "profile_Q": profile_q,
            "profile_S": profile_s,
            "factorization": cfg["expected_factor"],
        }

    all_fourteen_keys = set()
    for graph_name, records in classification.items():
        graph = GRAPHS[graph_name]
        autos = automorphisms(graph["n"], graph["edges"])
        for record in records:
            if record["number_of_strings"] == 14:
                key = canonical_presentation(
                    [tuple(arrow) for arrow in record["arrows"]],
                    (
                        tuple(record["surviving_length_two_path"])
                        if record["surviving_length_two_path"] else None
                    ),
                    autos,
                )
                all_fourteen_keys.add((graph_name, key))
    assert candidate_keys == all_fourteen_keys
    assert factor_profile([2, 3, 3, 4, 4, 4]) == NONRAD_PROFILE
    assert factor_profile([2, 3, 3, 3, 4, 5]) == RAD2_PROFILE

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all wedge-count-two presentations with zero or one surviving "
            "length-two path on the two non-Dynkin six-vertex trees; "
            "presentations are identified up to graph automorphism and "
            "opposite; profiles are computed symbolically over an arbitrary "
            "field for the six fourteen-string survivors"
        ),
        "classification": classification,
        "fourteen_object_candidates": candidate_records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=14: six-simple tree controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "## Exhaustive presentation screen",
        "",
        "| underlying tree | types up to automorphism/opposite | string counts | fourteen-object types |",
        "|---|---:|---|---:|",
    ]
    for graph_name, graph in GRAPHS.items():
        records = classification[graph_name]
        counts = sorted(record["number_of_strings"] for record in records)
        lines.append(
            f"| {graph['description']} | {len(records)} | `{counts}` | "
            f"{sum(count == 14 for count in counts)} |"
        )

    lines += [
        "",
        "## Fourteen-object profiles",
        "",
        "| presentation | rad²=0 | Hom graph | common Q/S profile |",
        "|---|---|---|---|",
    ]
    for name, record in candidate_records.items():
        lines.append(
            f"| `{name}` | {'yes' if record['surviving_length_two_path'] is None else 'no'} | "
            f"acyclic | `{record['factorization']}` |"
        )
    lines += [
        "",
        f"The five non-radical-square-zero cases have coefficient profile `{NONRAD_PROFILE}`.",
        "",
        f"The radical-square-zero case has coefficient profile `{RAD2_PROFILE}`.",
        "",
        "The calculation is field-independent. A string is a permitted simple path in the underlying tree. For thin strings `X,Y`, the morphism equations place one scalar at each common vertex and impose only `f_u=f_v` or `f_u=0`. The script therefore computes the union of all morphism-image supports without choosing a field. A target lies in `Fac(C)` exactly when those image supports cover it; dually it embeds into a sum of objects of `C` exactly when the corresponding maps jointly detect every vertex. Exhausting all `2^14` kept sets gives the displayed profiles and includes arbitrary direct sums.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
