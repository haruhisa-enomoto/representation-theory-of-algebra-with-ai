"""Exact controls for the five-simple cyclic n=14 boundary.

The accompanying proof note reduces the module-count boundary to the four
presentations below.  Two are then eliminated by explicit cycles of nonzero
maps, leaving two representation-directed non-radical cases.  Three of the
four presentations are no-band quadratic monomial string algebras; the fourth
is a one-point extension of the commutative diamond.  This script enumerates
all indecomposables over an arbitrary field, solves their thin-module morphism
equations symbolically, audits directedness, and exhausts the direct-sum-safe
quotient and submodule closure systems.  QPA over GF(2) and GF(3) is included
only as an independent check.

Run from the repository root with

    bash tools/uv-run python \
      experiments/op-invariance/representation_directed_n14_five_cyclic.py
"""
from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n14_five_cyclic.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n14_five_cyclic.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n14_five_cyclic.py"
)
CONVENTIONS = (
    "right modules; bound-quiver paths are written left-to-right; profiles "
    "use kept-set cardinality; quotient closure uses traces from arbitrary "
    "direct sums and submodule closure uses joint kernels; symbolic thin "
    "modules have identity maps on their listed active arrows"
)


CASES = {
    "five_cycle_1_plus_4": {
        "description": (
            "five-cycle with source-sink arms of lengths one and four; "
            "only the middle length-two path on the long arm survives"
        ),
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "1", "2"),
            ("c", "2", "3"),
            ("d", "3", "4"),
            ("e", "0", "4"),
        ],
        "mono": [["a", "b"], ["c", "d"]],
        "bi": [],
        "kind": "monomial_string",
        "expected_directed": False,
        "expected_factor": "[3]_q^2 [4]_q^2 [5]_q",
    },
    "five_cycle_2_plus_3": {
        "description": (
            "five-cycle with source-sink arms of lengths two and three; "
            "the short-arm composite and one end of the long arm are zero"
        ),
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "1", "2"),
            ("c", "2", "3"),
            ("d", "4", "3"),
            ("e", "0", "4"),
        ],
        "mono": [["a", "b"], ["e", "d"]],
        "bi": [],
        "kind": "monomial_string",
        "expected_directed": True,
        "expected_factor": "[3]_q^2 [4]_q^2 [5]_q",
    },
    "pendant_square_long": {
        "description": (
            "pendant square with adjacent cycle source and sink; only the "
            "pendant-to-long-arm composite survives"
        ),
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("b", "1", "2"),
            ("c", "2", "3"),
            ("d", "0", "3"),
            ("e", "4", "0"),
        ],
        "mono": [["a", "b"], ["b", "c"], ["e", "d"]],
        "bi": [],
        "kind": "monomial_string",
        "expected_directed": False,
        "expected_factor": "[3]_q^2 [4]_q^2 [5]_q",
    },
    "commutative_diamond_one_pendant": {
        "description": (
            "commutative diamond with pendant source 4->0; the composite "
            "4->0->1 is zero and 4->0->3 survives"
        ),
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ("a", "0", "1"),
            ("c", "1", "2"),
            ("b", "0", "3"),
            ("d", "3", "2"),
            ("e", "4", "0"),
        ],
        "mono": [["e", "a"]],
        "bi": [(["a", "c"], ["b", "d"])],
        "kind": "diamond_extension",
        "expected_directed": True,
        "expected_factor": None,
    },
}


MONOMIAL_PROFILE = [
    1, 5, 15, 33, 58, 85, 106, 114,
    106, 85, 58, 33, 15, 5, 1,
]
DIAMOND_PROFILE = [
    1, 5, 15, 33, 57, 82, 100, 105,
    96, 76, 52, 30, 14, 5, 1,
]


def arrow_data(cfg: dict):
    position = {vertex: index for index, vertex in enumerate(cfg["vertices"])}
    names = [name for name, _source, _target in cfg["arrows"]]
    name_to_index = {name: index for index, name in enumerate(names)}
    endpoints = [
        (position[source], position[target])
        for _name, source, target in cfg["arrows"]
    ]
    return names, name_to_index, endpoints


def reverse_word(word: tuple[tuple[int, int], ...]):
    return tuple((arrow, -direction) for arrow, direction in reversed(word))


def enumerate_quadratic_strings(cfg: dict) -> list[dict]:
    """Enumerate strings by all paths in the signed-letter automaton."""
    names, name_to_index, endpoints = arrow_data(cfg)
    zero_pairs = {
        (name_to_index[word[0]], name_to_index[word[1]])
        for word in cfg["mono"]
    }
    letters = [(arrow, direction) for arrow in range(len(names)) for direction in (1, -1)]

    def start(letter):
        arrow, direction = letter
        source, target = endpoints[arrow]
        return source if direction == 1 else target

    def finish(letter):
        arrow, direction = letter
        source, target = endpoints[arrow]
        return target if direction == 1 else source

    def allowed(left, right):
        if finish(left) != start(right):
            return False
        if left[0] == right[0] and left[1] == -right[1]:
            return False
        if left[1] == right[1] == 1 and (left[0], right[0]) in zero_pairs:
            return False
        if left[1] == right[1] == -1 and (right[0], left[0]) in zero_pairs:
            return False
        return True

    transitions = {
        letter: [right for right in letters if allowed(letter, right)]
        for letter in letters
    }

    color = {letter: 0 for letter in letters}

    def acyclic_visit(letter):
        color[letter] = 1
        for right in transitions[letter]:
            if color[right] == 1:
                return False
            if color[right] == 0 and not acyclic_visit(right):
                return False
        color[letter] = 2
        return True

    if not all(color[letter] or acyclic_visit(letter) for letter in letters):
        raise AssertionError("signed-letter automaton has a band cycle")

    words: set[tuple[tuple[int, int], ...]] = set()

    def extend(word):
        inverse = reverse_word(word)
        words.add(min(word, inverse))
        for right in transitions[word[-1]]:
            extend(word + (right,))

    for letter in letters:
        extend((letter,))

    modules = []
    for vertex in range(len(cfg["vertices"])):
        modules.append({"support": frozenset({vertex}), "active": frozenset()})
    for word in sorted(words):
        vertices = [start(word[0])] + [finish(letter) for letter in word]
        if len(set(vertices)) != len(vertices):
            raise AssertionError(("non-thin string", word, vertices))
        modules.append({
            "support": frozenset(vertices),
            "active": frozenset(arrow for arrow, _direction in word),
        })
    unique = {
        (module["support"], module["active"]): module for module in modules
    }
    if len(unique) != len(modules):
        raise AssertionError("distinct strings produced the same thin module")
    return sorted(
        modules,
        key=lambda module: (
            len(module["support"]),
            tuple(module["support"]),
            tuple(module["active"]),
        ),
    )


def diamond_extension_modules(cfg: dict) -> list[dict]:
    """The eleven commutative-diamond modules plus L, P, and N."""
    _names, name_to_index, _endpoints = arrow_data(cfg)

    def module(vertices, arrows=()):
        return {
            "support": frozenset(vertices),
            "active": frozenset(name_to_index[name] for name in arrows),
        }

    return [
        module([0]), module([1]), module([2]), module([3]),
        module([0, 1], ["a"]), module([1, 2], ["c"]),
        module([0, 3], ["b"]), module([2, 3], ["d"]),
        module([0, 1, 3], ["a", "b"]),
        module([1, 2, 3], ["c", "d"]),
        module([0, 1, 2, 3], ["a", "b", "c", "d"]),
        module([4]), module([0, 4], ["e"]),
        module([0, 3, 4], ["b", "e"]),
    ]


def detected_support(source: dict, target: dict, endpoints: list[tuple[int, int]]):
    """Union of supports of images of all maps source -> target."""
    common = source["support"] & target["support"]
    forced_zero: set[int] = set()
    equalities: list[tuple[int, int]] = []
    for arrow, (u, v) in enumerate(endpoints):
        if u not in source["support"] or v not in target["support"]:
            continue
        left = u if u in common and arrow in target["active"] else None
        right = v if v in common and arrow in source["active"] else None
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


def symbolic_profile(modules: list[dict], endpoints: list[tuple[int, int]], quotient: bool):
    n = len(modules)
    contributions = [[frozenset() for _ in range(n)] for _ in range(n)]
    for selected in range(n):
        for target in range(n):
            contributions[selected][target] = (
                detected_support(modules[selected], modules[target], endpoints)
                if quotient
                else detected_support(modules[target], modules[selected], endpoints)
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
            if covered == modules[target]["support"]:
                closed = False
                break
        if closed:
            profile[state.bit_count()] += 1
    return profile


def hom_graph_is_acyclic(modules: list[dict], endpoints: list[tuple[int, int]]):
    graph = {
        source: {
            target
            for target in range(len(modules))
            if source != target
            and detected_support(modules[source], modules[target], endpoints)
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


def qpa_record(cfg: dict, field: int):
    status, output = run_gap_program(
        gap_program_cfg(cfg, want_ar=True, p=field, cap=30), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, _isproj, _tau, _mid, _radp, img = parse_gap(output)
    dimensions = [sum(dvs[index]) for index in range(len(dvs))]
    profile_q, profile_s = horn_profiles(field, img, dimensions)
    hom_rows = [f"{key}:{img[key]}" for key in sorted(img)]
    graph = {index: set() for index in range(len(dvs))}
    for (source, target), rows in img.items():
        if source != target and any(any(entry for entry in row) for row in rows):
            graph[source].add(target)
    color = [0] * len(dvs)

    def visit(source):
        color[source] = 1
        for target in graph[source]:
            if color[target] == 1:
                return False
            if color[target] == 0 and not visit(target):
                return False
        color[source] = 2
        return True

    directed = all(color[source] or visit(source) for source in graph)
    return {
        "field": field,
        "number_of_indeccomposables": len(dvs),
        "dimension_vectors": [list(dvs[index]) for index in range(len(dvs))],
        "dimension_vectors_distinct": len(set(dvs.values())) == len(dvs),
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "nonzero_hom_graph_acyclic": directed,
        "hom_image_hash": hashlib.sha256("\n".join(hom_rows).encode()).hexdigest(),
    }


def main():
    records = {}
    for name, cfg in CASES.items():
        _names, _name_to_index, endpoints = arrow_data(cfg)
        modules = (
            enumerate_quadratic_strings(cfg)
            if cfg["kind"] == "monomial_string"
            else diamond_extension_modules(cfg)
        )
        profile_q = symbolic_profile(modules, endpoints, True)
        profile_s = symbolic_profile(modules, endpoints, False)
        expected = DIAMOND_PROFILE if cfg["kind"] == "diamond_extension" else MONOMIAL_PROFILE
        assert len(modules) == 14
        assert profile_q == expected
        assert profile_s == expected
        directed = hom_graph_is_acyclic(modules, endpoints)
        assert directed == cfg["expected_directed"]

        qpa = {str(field): qpa_record(cfg, field) for field in (2, 3)}
        for field_record in qpa.values():
            assert field_record["number_of_indeccomposables"] == 14
            assert field_record["dimension_vectors_distinct"]
            assert field_record["profile_Q"] == expected
            assert field_record["profile_S"] == expected
            assert field_record["nonzero_hom_graph_acyclic"] == directed

        records[name] = {
            "description": cfg["description"],
            "presentation": {
                "vertices": cfg["vertices"],
                "arrows": cfg["arrows"],
                "mono": cfg["mono"],
                "bi": cfg["bi"],
            },
            "kind": cfg["kind"],
            "symbolic_modules": [
                {
                    "support": sorted(module["support"]),
                    "active_arrow_indices": sorted(module["active"]),
                }
                for module in modules
            ],
            "nonzero_hom_graph_acyclic": directed,
            "symbolic_profile_Q": profile_q,
            "symbolic_profile_S": profile_s,
            "factorization": cfg["expected_factor"],
            "finite_field_checks": qpa,
        }

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "the four non-radical-square-zero five-simple cyclic "
            "presentations surviving the fourteen-object module-count sieve; "
            "two fail directedness and two are the genuine boundary cases; "
            "the symbolic computation is field-independent, with independent "
            "QPA checks over GF(2) and GF(3)"
        ),
        "records": records,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=14: five-simple cyclic controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "| presentation | indecomposables | Hom graph | Q/S profile | GF(2)/GF(3) |",
        "|---|---:|---|---|---|",
    ]
    for name, record in records.items():
        profile = record["factorization"] or str(record["symbolic_profile_Q"])
        lines.append(
            f"| `{name}` | 14 | "
            f"{'acyclic' if record['nonzero_hom_graph_acyclic'] else 'contains a cycle'} | "
            f"`{profile}` | exact match |"
        )
    lines += [
        "",
        f"The three monomial cases have coefficient profile `{MONOMIAL_PROFILE}`.",
        "",
        f"The commutative-diamond extension has coefficient profile `{DIAMOND_PROFILE}`.",
        "",
        "The symbolic proof does not choose a field. For the monomial cases the signed-letter transition graph is acyclic, so its paths enumerate all strings and certify the absence of bands. For the diamond case the eleven standard commutative-diamond modules plus the new simple, arrow module, and surviving pendant-path module give all fourteen indecomposables. Every module is thin. Naturality imposes only scalar equalities and zero constraints, so morphism-image supports, trace coverage, joint-kernel detection, and the Hom-cycle audit are field-independent. Exhausting all `2^14` kept sets includes arbitrary direct sums. The `five_cycle_1_plus_4` and `pendant_square_long` presentations each contain a two-cycle of nonzero maps and are not representation-directed. The QPA calculations over GF(2) and GF(3) independently reproduce all counts, profiles, and directedness verdicts.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
