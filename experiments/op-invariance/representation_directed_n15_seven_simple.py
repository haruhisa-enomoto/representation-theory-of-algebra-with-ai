"""Exact controls for the seven-simple n=15 representation-directed boundary.

The proof note reduces the only non-Dynkin case to the three-arm tree with arm
lengths (2,2,2), wedge count one, and zero or one surviving length-two path.
This script classifies those presentations up to graph automorphism/opposite,
uses an exact positive-definite Tits bound for the cross-center case and the
proved branch-separated formula for the internal-arm case, computes both
fifteen-object symbolic thin-module profiles over an arbitrary field, and
checks them independently with QPA over GF(2) and GF(3).

Run from the repository root with

    bash tools/uv-run python \
      experiments/op-invariance/representation_directed_n15_seven_simple.py
"""
from __future__ import annotations

from datetime import datetime
from fractions import Fraction
import itertools
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_seven_simple.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_seven_simple.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_seven_simple.py"
)
CONVENTIONS = (
    "right modules; bound-quiver paths are written left-to-right; profiles "
    "use kept-set cardinality; quotient closure uses arbitrary direct-sum "
    "traces and submodule closure uses joint kernels; each positive root in "
    "the boundary cases is a zero-one vector and its thin module has identity "
    "maps on every induced arrow"
)


N = 7
EDGES = [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6)]
ARROWS = [(0, 1), (1, 2), (0, 3), (3, 4), (5, 0), (6, 5)]

CANDIDATES = {
    "cross_center": {
        "survivor": (5, 0, 1),
        "description": "the sole live path crosses the trivalent center",
    },
    "incoming_arm_internal": {
        "survivor": (6, 5, 0),
        "description": "the sole live path lies inside the incoming arm",
    },
}

EXPECTED_PROFILE = [
    1, 7, 27, 73, 152, 256, 358, 422,
    422, 358, 256, 152, 73, 27, 7, 1,
]
EXPECTED_FACTOR = "[2]_q [3]_q^4 [4]_q^2"


def automorphisms():
    edge_set = {frozenset(edge) for edge in EDGES}
    return [
        permutation
        for permutation in itertools.permutations(range(N))
        if {
            frozenset((permutation[u], permutation[v])) for u, v in EDGES
        }
        == edge_set
    ]


def wedge_count(arrows):
    indegree = [0] * N
    outdegree = [0] * N
    for u, v in arrows:
        outdegree[u] += 1
        indegree[v] += 1
    return sum(
        a * (a - 1) // 2 + b * (b - 1) // 2
        for a, b in zip(indegree, outdegree)
    )


def length_two_paths(arrows):
    return sorted(
        (u, v, w)
        for u, v in arrows
        for x, w in arrows
        if v == x
    )


def canonical(arrows, survivor, autos):
    keys = []
    for reverse in (False, True):
        moved_arrows = (
            [(v, u) for u, v in arrows] if reverse else list(arrows)
        )
        moved_survivor = (
            (survivor[2], survivor[1], survivor[0])
            if reverse and survivor else survivor
        )
        for permutation in autos:
            keys.append((
                tuple(sorted(
                    (permutation[u], permutation[v]) for u, v in moved_arrows
                )),
                tuple(permutation[x] for x in moved_survivor)
                if moved_survivor else (),
            ))
    return min(keys)


def killed_paths(arrows, survivor):
    paths = set(length_two_paths(arrows))
    if survivor is not None:
        paths.remove(survivor)
    return paths


def tits_matrix(arrows, survivor):
    matrix = [[Fraction(int(i == j)) for j in range(N)] for i in range(N)]
    for u, v in EDGES:
        matrix[u][v] -= Fraction(1, 2)
        matrix[v][u] -= Fraction(1, 2)
    for u, _v, w in killed_paths(arrows, survivor):
        matrix[u][w] += Fraction(1, 2)
        matrix[w][u] += Fraction(1, 2)
    return matrix


def inverse_matrix(matrix):
    n = len(matrix)
    augmented = [
        list(row) + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(row for row in range(column, n) if augmented[row][column])
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [entry / scale for entry in augmented[column]]
        for row in range(n):
            if row == column:
                continue
            scale = augmented[row][column]
            if scale:
                augmented[row] = [
                    left - scale * right
                    for left, right in zip(augmented[row], augmented[column])
                ]
    return [row[n:] for row in augmented]


def leading_principal_minors(matrix):
    minors = []
    for size in range(1, len(matrix) + 1):
        work = [row[:size] for row in matrix[:size]]
        determinant = Fraction(1)
        for column in range(size):
            pivot = next((row for row in range(column, size) if work[row][column]), None)
            if pivot is None:
                determinant = Fraction(0)
                break
            if pivot != column:
                work[column], work[pivot] = work[pivot], work[column]
                determinant *= -1
            pivot_value = work[column][column]
            determinant *= pivot_value
            for row in range(column + 1, size):
                scale = work[row][column] / pivot_value
                for j in range(column, size):
                    work[row][j] -= scale * work[column][j]
        minors.append(determinant)
    return minors


def tits_value(vector, arrows, survivor):
    value = sum(entry * entry for entry in vector)
    value -= sum(vector[u] * vector[v] for u, v in EDGES)
    value += sum(
        vector[u] * vector[w] for u, _v, w in killed_paths(arrows, survivor)
    )
    return value


def positive_roots(arrows, survivor):
    matrix = tits_matrix(arrows, survivor)
    minors = leading_principal_minors(matrix)
    if not all(minor > 0 for minor in minors):
        raise AssertionError(("Tits form not positive definite", minors))
    inverse = inverse_matrix(matrix)
    # By Cauchy--Schwarz for the M inner product,
    # x_i^2 <= (M^{-1})_ii q(x).  Hence these are exhaustive q(x)=1 bounds.
    bounds = []
    for i in range(N):
        diagonal = inverse[i][i]
        bound = 0
        while Fraction((bound + 1) ** 2) <= diagonal:
            bound += 1
        bounds.append(bound)
    roots = [
        vector
        for vector in itertools.product(*(range(bound + 1) for bound in bounds))
        if any(vector) and tits_value(vector, arrows, survivor) == 1
    ]
    return roots, bounds, minors


def zero_one_roots(arrows, survivor):
    return [
        vector
        for vector in itertools.product((0, 1), repeat=N)
        if any(vector) and tits_value(vector, arrows, survivor) == 1
    ]


def thin_modules(roots, arrows, survivor):
    killed = killed_paths(arrows, survivor)
    modules = []
    for root in roots:
        if max(root) != 1:
            raise AssertionError(("non-thin root", root))
        support = frozenset(i for i, entry in enumerate(root) if entry)
        induced_edges = [frozenset(edge) for edge in EDGES if set(edge) <= support]
        if len(induced_edges) != len(support) - 1:
            raise AssertionError(("disconnected support", root))
        if any({u, v, w} <= support for u, v, w in killed):
            raise AssertionError(("root violates a zero relation", root))
        modules.append(support)
    return modules


def detected_support(source, target, arrows):
    common = source & target
    forced_zero = set()
    equalities = []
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
    adjacency = {vertex: set() for vertex in common}
    for u, v in equalities:
        adjacency[u].add(v)
        adjacency[v].add(u)
    detected = set()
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


def closed_profile(modules, arrows, quotient):
    n = len(modules)
    contributions = [[frozenset() for _ in range(n)] for _ in range(n)]
    for selected in range(n):
        for target in range(n):
            contributions[selected][target] = (
                detected_support(modules[selected], modules[target], arrows)
                if quotient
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


def hom_graph_is_acyclic(modules, arrows):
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

    def visit(source):
        color[source] = 1
        for target in graph[source]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[source] = 2
        return True

    return all(color[source] or visit(source) for source in graph)


def qpa_config(survivor):
    names = [chr(ord("a") + index) for index in range(len(ARROWS))]
    edge_to_name = {edge: names[index] for index, edge in enumerate(ARROWS)}
    return {
        "vertices": [str(vertex) for vertex in range(N)],
        "arrows": [
            (names[index], str(u), str(v)) for index, (u, v) in enumerate(ARROWS)
        ],
        "mono": [
            [edge_to_name[(u, v)], edge_to_name[(v, w)]]
            for u, v, w in sorted(killed_paths(ARROWS, survivor))
        ],
        "bi": [],
    }


def qpa_record(survivor, field):
    status, output = run_gap_program(
        gap_program_cfg(qpa_config(survivor), p=field, cap=25), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, _isproj, _tau, _mid, _radp, img = parse_gap(output)
    dimensions = [sum(dvs[index]) for index in range(len(dvs))]
    profile_q, profile_s = horn_profiles(field, img, dimensions)
    return {
        "field": field,
        "number_of_indeccomposables": len(dvs),
        "dimension_vectors": [list(dvs[index]) for index in range(len(dvs))],
        "dimension_vectors_distinct": len(set(dvs.values())) == len(dvs),
        "profile_Q": profile_q,
        "profile_S": profile_s,
    }


def classification():
    autos = automorphisms()
    records = {}
    for bits in itertools.product((0, 1), repeat=len(EDGES)):
        arrows = tuple(
            edge if bit == 0 else (edge[1], edge[0])
            for edge, bit in zip(EDGES, bits)
        )
        if wedge_count(arrows) != 1:
            continue
        for survivor in [None] + length_two_paths(arrows):
            key = canonical(arrows, survivor, autos)
            if key in records:
                continue
            matrix = tits_matrix(arrows, survivor)
            minors = leading_principal_minors(matrix)
            record = {
                "arrows": [list(edge) for edge in arrows],
                "surviving_length_two_path": list(survivor) if survivor else None,
                "leading_principal_minors": [str(value) for value in minors],
            }
            zero_one = zero_one_roots(arrows, survivor)
            record["zero_one_root_count"] = len(zero_one)
            record["zero_one_roots"] = [list(root) for root in zero_one]
            if all(minor > 0 for minor in minors):
                roots, bounds, _minors = positive_roots(arrows, survivor)
                record.update({
                    "tits_form": "positive_definite",
                    "exhaustive_positive_root_count": len(roots),
                    "exhaustive_positive_roots": [list(root) for root in roots],
                    "coordinate_bounds": bounds,
                })
            else:
                record.update({
                    "tits_form": "not_positive_definite",
                    "exhaustive_positive_root_count": None,
                    "exhaustive_positive_roots": None,
                    "coordinate_bounds": None,
                })
            records[key] = record
    return [records[key] for key in sorted(records)]


def main():
    screen = classification()
    assert len(screen) == 4
    assert sorted(record["zero_one_root_count"] for record in screen) == [14, 15, 15, 16]
    assert sum(record["tits_form"] == "positive_definite" for record in screen) == 1

    records = {}
    for name, cfg in CANDIDATES.items():
        survivor = cfg["survivor"]
        matrix = tits_matrix(ARROWS, survivor)
        minors = leading_principal_minors(matrix)
        if name == "cross_center":
            roots, bounds, _minors = positive_roots(ARROWS, survivor)
            completeness = "exact positive-definite inverse-Tits coordinate bound"
        else:
            roots = zero_one_roots(ARROWS, survivor)
            bounds = None
            completeness = "branch-separated theorem; zero-one list is the symbolic realization"
        modules = thin_modules(roots, ARROWS, survivor)
        profile_q = closed_profile(modules, ARROWS, True)
        profile_s = closed_profile(modules, ARROWS, False)
        assert len(modules) == 15
        assert profile_q == EXPECTED_PROFILE
        assert profile_s == EXPECTED_PROFILE
        assert hom_graph_is_acyclic(modules, ARROWS)
        finite_fields = {
            str(field): qpa_record(survivor, field) for field in (2, 3)
        }
        for field_record in finite_fields.values():
            assert field_record["number_of_indeccomposables"] == 15
            assert field_record["dimension_vectors_distinct"]
            assert field_record["profile_Q"] == EXPECTED_PROFILE
            assert field_record["profile_S"] == EXPECTED_PROFILE
        records[name] = {
            "description": cfg["description"],
            "arrows": [list(edge) for edge in ARROWS],
            "surviving_length_two_path": list(survivor),
            "zero_length_two_paths": [
                list(path) for path in sorted(killed_paths(ARROWS, survivor))
            ],
            "positive_roots": [list(root) for root in roots],
            "coordinate_bounds": bounds,
            "leading_principal_minors": [str(value) for value in minors],
            "completeness_method": completeness,
            "nonzero_hom_graph_acyclic": True,
            "symbolic_profile_Q": profile_q,
            "symbolic_profile_S": profile_s,
            "factorization": EXPECTED_FACTOR,
            "finite_field_checks": finite_fields,
        }

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all wedge-count-one zero/one-survivor presentations on the "
            "seven-vertex (2,2,2) three-arm tree up to graph automorphism "
            "and opposite; field-independent symbolic profiles, an exact "
            "positive-root bound for the cross-center case, the proved "
            "branch-separated formula for the internal-arm case, and "
            "independent QPA checks over GF(2) and GF(3)"
        ),
        "classification": screen,
        "fifteen_object_candidates": records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: seven-simple controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "The four presentations up to graph automorphism/opposite contain respectively `14,15,15,16` explicit zero-one roots. The sixteen-root case is eliminated. Of the two fifteen-object cases, the cross-center Tits form is positive definite and an exact inverse-Tits coordinate bound proves its root list exhaustive; the internal-arm case is covered by the branch-separated theorem. The radical-square-zero presentation belongs to the fourteen-object layer rather than the present boundary.",
        "",
        "| fifteen-object presentation | Hom graph | common Q/S profile | GF(2)/GF(3) |",
        "|---|---|---|---|",
    ]
    for name in records:
        lines.append(
            f"| `{name}` | acyclic | `{EXPECTED_FACTOR}` | exact match |"
        )
    lines += [
        "",
        f"Their coefficient profile is `{EXPECTED_PROFILE}`.",
        "",
        "Every positive root is a zero-one vector supporting a connected thin module which avoids every zero relation. Naturality therefore gives only scalar equality/zero constraints, so the Hom-cycle and direct-sum-safe trace/joint-kernel calculations are field-independent. QPA over GF(2) and GF(3) independently reproduces the fifteen distinct dimension vectors and both profiles.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
