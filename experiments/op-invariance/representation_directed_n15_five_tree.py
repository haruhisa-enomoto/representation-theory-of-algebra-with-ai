"""Exact five-simple tree controls for the n=15 directed OP boundary.

Only the four-arm star is non-Dynkin.  Balanced orientations are self-opposite;
the asymmetric orientation is classified by the number of surviving
length-two composites.  Weak-positive additive root closure leaves exactly
the one-composite presentation at fifteen objects.  It belongs to the proved
in-degree-one, length-one-three-arm monomial class (claim 5a).
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.qpa_closure import gap_program_cfg, horn_profiles, parse_gap  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/representation_directed_n15_five_tree.json"
OUT_MD = ROOT / "results/op-invariance/representation_directed_n15_five_tree.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/representation_directed_n15_five_tree.py"
)
CONVENTIONS = (
    "right modules; paths are written left-to-right; the asymmetric star is "
    "0->1->2,3,4; profiles use kept-set cardinality and QPA Horn profiles use "
    "arbitrary direct-sum traces and joint kernels"
)


ARROWS = [(0, 1), (1, 2), (1, 3), (1, 4)]
EXPECTED_PROFILE = [
    1, 5, 14, 30, 52, 76, 97, 109,
    109, 97, 76, 52, 30, 14, 5, 1,
]
EXPECTED_FACTOR = "[2]_q [4]_q^3 [6]_q"


def tits_value(vector, killed_targets):
    value = sum(entry * entry for entry in vector)
    value -= sum(vector[source] * vector[target] for source, target in ARROWS)
    value += sum(vector[0] * vector[target] for target in killed_targets)
    return value


def additive_root_closure(killed_targets, limit=30):
    roots = {tuple(int(i == j) for i in range(5)) for j in range(5)}
    queue = list(roots)
    while queue and len(roots) < limit:
        root = queue.pop()
        for index in range(5):
            extended = list(root)
            extended[index] += 1
            extended = tuple(extended)
            if extended in roots:
                continue
            if tits_value(extended, killed_targets) == 1:
                roots.add(extended)
                queue.append(extended)
    return roots, not queue


def qpa_config(live_count):
    live_targets = set(range(2, 2 + live_count))
    killed_targets = [target for target in (2, 3, 4) if target not in live_targets]
    return {
        "vertices": [str(vertex) for vertex in range(5)],
        "arrows": [
            (f"a{index}", str(source), str(target))
            for index, (source, target) in enumerate(ARROWS)
        ],
        "mono": [["a0", f"a{target - 1}"] for target in killed_targets],
        "bi": [],
    }


def hom_graph_acyclic(n, images):
    graph = {index: set() for index in range(n)}
    for (source, target), rows in images.items():
        if source != target and any(any(entry for entry in row) for row in rows):
            graph[source].add(target)
    color = [0] * n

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


def qpa_record(live_count, field):
    status, output = run_gap_program(
        gap_program_cfg(qpa_config(live_count), p=field, cap=30), 120
    )
    if status != "ok":
        raise RuntimeError((status, output[-2000:]))
    dvs, _isproj, _tau, _mid, _radp, images = parse_gap(output)
    capped = "CAPPED" in output
    record = {
        "field": field,
        "number_of_indeccomposables": len(dvs),
        "capped_at_thirty": capped,
        "dimension_vectors": [list(dvs[index]) for index in range(len(dvs))],
        "dimension_vectors_distinct": len(set(dvs.values())) == len(dvs),
        "nonzero_hom_graph_acyclic": hom_graph_acyclic(len(dvs), images),
    }
    if not capped:
        dimensions = [sum(dvs[index]) for index in range(len(dvs))]
        profile_q, profile_s = horn_profiles(field, images, dimensions)
        record["profile_Q"] = profile_q
        record["profile_S"] = profile_s
    return record


def main():
    records = {}
    expected_roots = [14, 15, 19, 24]
    for live_count in range(4):
        killed_targets = [
            target for target in (2, 3, 4)
            if target not in set(range(2, 2 + live_count))
        ]
        roots, finished = additive_root_closure(killed_targets)
        assert finished and len(roots) == expected_roots[live_count]
        finite_fields = {
            str(field): qpa_record(live_count, field) for field in (2, 3)
        }
        if live_count == 0:
            assert all(record["number_of_indeccomposables"] == 14 for record in finite_fields.values())
        elif live_count == 1:
            assert all(record["number_of_indeccomposables"] == 15 for record in finite_fields.values())
            assert all(record["dimension_vectors_distinct"] for record in finite_fields.values())
            assert all(record["nonzero_hom_graph_acyclic"] for record in finite_fields.values())
            assert all(record["profile_Q"] == EXPECTED_PROFILE for record in finite_fields.values())
            assert all(record["profile_S"] == EXPECTED_PROFILE for record in finite_fields.values())
        elif live_count == 2:
            assert all(record["number_of_indeccomposables"] == 19 for record in finite_fields.values())
        else:
            assert all(record["capped_at_thirty"] for record in finite_fields.values())
        records[str(live_count)] = {
            "live_composite_count": live_count,
            "killed_targets": killed_targets,
            "additive_root_closure_count": len(roots),
            "additive_roots": [list(root) for root in sorted(roots)],
            "finite_field_checks": finite_fields,
        }

    one_roots = {tuple(root) for root in records["1"]["additive_roots"]}
    d4_roots = {root for root in one_roots if root[0] == 0}
    new_roots = sorted(one_roots - d4_roots)
    assert len(d4_roots) == 12
    assert new_roots == [
        (1, 0, 0, 0, 0),
        (1, 1, 0, 0, 0),
        (1, 1, 1, 0, 0),
    ]

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "all relation ideals on the one-in/three-out five-vertex star, "
            "modulo leaf permutation and opposite; weak-positive additive root "
            "closure, the exact D4-plus-three root decomposition, and "
            "independent QPA controls over GF(2),GF(3)"
        ),
        "balanced_orientation": (
            "self-opposite because every 2x2 zero-one relation matrix is "
            "row-column equivalent to its transpose"
        ),
        "asymmetric_orientation_records": records,
        "one_composite_decomposition": {
            "hereditary_D4_root_count": 12,
            "new_dimension_vectors": [list(root) for root in new_roots],
            "structural_OP_input": "op-invariance claim 5a",
            "finite_field_profile": EXPECTED_PROFILE,
            "factorization": EXPECTED_FACTOR,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Representation-directed n=15: five-simple tree controls",
        "",
        f"Date: {now}",
        "",
        f"Command: `{COMMAND}`",
        "",
        f"Conventions: {CONVENTIONS}.",
        "",
        "The Dynkin trees `A5,D5` are already covered. Every balanced four-arm star is self-opposite. In the asymmetric star, the additive root counts for zero, one, two, and three surviving composites are respectively `14,15,19,24`; hence only the one-composite presentation reaches the fifteen-object directed boundary.",
        "",
        "Its roots are the twelve hereditary `D4` roots on vertices `1,2,3,4` plus `S_0`, the arrow module on `0->1`, and the live path module on `0->1->2`. It lies in the proved in-degree-one monomial class with a length-one three-arm branch (claim 5a), so graded OP is field-independent.",
        "",
        f"QPA over GF(2) and GF(3) independently gives common profile `{EXPECTED_FACTOR}` with coefficients `{EXPECTED_PROFILE}`.",
        "",
        "Correction: the zero-composite radical-square-zero asymmetric star has fourteen indecomposables, not twelve. The earlier thirteen-object proof remains valid because fourteen still excludes that layer.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
