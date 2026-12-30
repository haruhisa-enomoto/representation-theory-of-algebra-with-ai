"""Boundary-colon/Tor obstruction in three hereditary Auslander controls.

For Gamma=End_A(G)^op, let e (respectively f) sum the vertices belonging to
projective (respectively injective) A-modules.  For a coordinate quotient
B_C=Gamma/Gamma e_C Gamma this fixed probe computes

  d_Q(C) = dim {b in B_C : (Gamma e Gamma)b = 0},
  d_S(C) = dim {b in B_C : b(Gamma f Gamma) = 0}.

Their zero loci are L_Q(A) and L_S(A).  The script constructs the Auslander
mesh algebra directly from QPA's AR data over GF(2), then performs exact path-
space linear algebra.  It is deliberately limited to A2, the A3 fork, and the
D4 source star; this is a mechanism test, not a census.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program

OUT_JSON = ROOT / "data/op-invariance/auslander_boundary_colon_probe.json"
OUT_MD = ROOT / "results/op-invariance/auslander_boundary_colon_probe.md"

A2 = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2")],
    "mono": [],
    "bi": [],
}

CASES = {
    "A2": A2,
    "A3_fork": FL1_CASES["A3_zigzag"],
    "D4_center_source": FL1_CASES["D4_hereditary"],
}

EXPECTED = {
    "A2": {
        "algebra_dimension": 5,
        "Q": {0: 6, 1: 2},
        "S": {0: 6, 1: 2},
    },
    "A3_fork": {
        "algebra_dimension": 15,
        "Q": {0: 24, 1: 18, 2: 16, 3: 4, 5: 2},
        "S": {0: 24, 1: 16, 2: 12, 3: 8, 5: 4},
    },
    "D4_center_source": {
        "algebra_dimension": 56,
        "Q": {
            0: 192, 1: 360, 2: 424, 3: 656, 4: 248, 5: 600,
            6: 248, 7: 288, 8: 272, 9: 120, 10: 104, 11: 144,
            12: 96, 13: 64, 14: 48, 15: 72, 17: 72, 18: 24,
            19: 8, 20: 24, 23: 24, 28: 8,
        },
        "S": {
            0: 192, 1: 392, 2: 572, 3: 726, 4: 398, 5: 432,
            6: 208, 7: 168, 8: 254, 9: 174, 10: 62, 11: 162,
            12: 138, 13: 8, 14: 42, 15: 108, 17: 24, 18: 6,
            19: 16, 20: 6, 23: 6, 28: 2,
        },
    },
}

EXPECTED_COMPLEMENT_AUDIT = {
    "A2": (True, 4),
    "A3_fork": (False, 30),
    "D4_center_source": (False, 334),
}


def basis_add(basis: dict[int, int], vector: int) -> bool:
    while vector:
        pivot = vector.bit_length() - 1
        if pivot in basis:
            vector ^= basis[pivot]
        else:
            basis[pivot] = vector
            return True
    return False


def reduce_by(basis: dict[int, int], vector: int) -> int:
    for pivot in sorted(basis, reverse=True):
        if vector & (1 << pivot):
            vector ^= basis[pivot]
    return vector


def rank(vectors) -> int:
    basis: dict[int, int] = {}
    for vector in vectors:
        basis_add(basis, vector)
    return len(basis)


def mesh_arrows(parsed: dict) -> list[tuple[int, int]]:
    """Complete the printed middle->end arrows by the tau(end)->middle arrows."""
    arrows = list(parsed["ar_arrows"])
    for end, tau_end in parsed["tau"].items():
        for middle, target in parsed["ar_arrows"]:
            if target == end and (tau_end, middle) not in arrows:
                arrows.append((tau_end, middle))
    return arrows


def run_case(name: str, config: dict) -> dict:
    status, output = run_gap_program(oracle_program(config), 300)
    if status != "ok":
        raise RuntimeError(output[-2000:])
    parsed = parse_oracle(output)
    n = len(parsed["dimensions"])
    arrow_pairs = mesh_arrows(parsed)
    arrows = list(enumerate(arrow_pairs))
    outgoing: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for arrow_id, (source, target) in arrows:
        outgoing[source].append((arrow_id, target))

    # A path key is (initial vertex, tuple of arrow ids); identities therefore
    # remain distinct.  The three hereditary AR quivers are acyclic.
    paths: list[tuple[int, tuple[int, ...]]] = []
    path_vertices: list[tuple[int, ...]] = []
    frontier: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    for vertex in range(n):
        paths.append((vertex, ()))
        path_vertices.append((vertex,))
        frontier.append(((), (vertex,)))
    while frontier:
        arrow_word, vertices = frontier.pop()
        for arrow_id, target in outgoing[vertices[-1]]:
            new_word = arrow_word + (arrow_id,)
            new_vertices = vertices + (target,)
            paths.append((new_vertices[0], new_word))
            path_vertices.append(new_vertices)
            frontier.append((new_word, new_vertices))
    if len(paths) != len(set(paths)):
        raise AssertionError(f"{name}: duplicate path encoding")
    path_index = {path: index for index, path in enumerate(paths)}
    path_count = len(paths)

    # The mesh relation at X is the sum of tau(X)->Y->X over middle summands Y.
    mesh_relations: list[list[tuple[int, int]]] = []
    for end, tau_end in parsed["tau"].items():
        terms: list[tuple[int, int]] = []
        for second, (middle, target) in arrows:
            if target != end:
                continue
            first = [
                arrow_id
                for arrow_id, (source, target2) in arrows
                if source == tau_end and target2 == middle
            ]
            if len(first) != 1:
                raise AssertionError((name, end, tau_end, middle, first))
            terms.append((first[0], second))
        if not terms:
            raise AssertionError((name, "empty mesh", end))
        mesh_relations.append(terms)

    # Close each mesh relation under every composable prefix and suffix.
    relation_vectors: list[int] = []
    for terms in mesh_relations:
        first_arrow = next(pair for aid, pair in arrows if aid == terms[0][0])
        start = first_arrow[0]
        second_arrow = next(pair for aid, pair in arrows if aid == terms[0][1])
        end = second_arrow[1]
        prefixes = [
            (path, vertices)
            for path, vertices in zip(paths, path_vertices)
            if vertices[-1] == start
        ]
        suffixes = [
            path
            for path, vertices in zip(paths, path_vertices)
            if vertices[0] == end
        ]
        for prefix, prefix_vertices in prefixes:
            for suffix in suffixes:
                relation = 0
                for term in terms:
                    combined = (
                        prefix_vertices[0],
                        prefix[1] + term + suffix[1],
                    )
                    relation ^= 1 << path_index[combined]
                relation_vectors.append(relation)
    relation_basis: dict[int, int] = {}
    for relation in relation_vectors:
        basis_add(relation_basis, relation)
    hom_dimension = sum(
        len(rows) // parsed["dimensions"][source]
        for (source, _target), rows in parsed["images"].items()
    )
    mesh_dimension = path_count - len(relation_basis)
    if mesh_dimension != hom_dimension:
        raise AssertionError((name, "mesh/Hom dimension mismatch", mesh_dimension, hom_dimension))

    projectives = set(parsed["projectives"])
    injectives = set(parsed["injectives"])
    projective_start_paths = [
        i for i, vertices in enumerate(path_vertices) if vertices[0] in projectives
    ]
    injective_end_paths = [
        i for i, vertices in enumerate(path_vertices) if vertices[-1] in injectives
    ]
    vertex_masks = [
        sum(1 << vertex for vertex in vertices) for vertices in path_vertices
    ]

    product_index = [[-1] * path_count for _ in range(path_count)]
    for i, left_vertices in enumerate(path_vertices):
        for j, right_vertices in enumerate(path_vertices):
            if left_vertices[-1] != right_vertices[0]:
                continue
            product_index[i][j] = path_index[
                (left_vertices[0], paths[i][1] + paths[j][1])
            ]

    def quotient_annihilator_dimension(
        surviving: list[int],
        quotient_relations: dict[int, int],
        fixed_paths: list[int],
        side: str,
    ) -> int:
        fixed = [path for path in fixed_paths if path in surviving]
        columns: list[int] = []
        for path in surviving:
            column = 0
            for block, fixed_path in enumerate(fixed):
                if side == "right":
                    product = product_index[path][fixed_path]
                else:
                    product = product_index[fixed_path][path]
                residue = (
                    0
                    if product < 0
                    else reduce_by(quotient_relations, 1 << product)
                )
                column |= residue << (block * path_count)
            columns.append(column)
        quotient_dimension = len(surviving) - len(quotient_relations)
        return quotient_dimension - rank(columns)

    q_distribution: Counter[int] = Counter()
    s_distribution: Counter[int] = Counter()
    defects: list[tuple[int, int]] = []
    for coordinate_mask in range(1 << n):
        surviving = [
            path
            for path in range(path_count)
            if not (vertex_masks[path] & coordinate_mask)
        ]
        surviving_mask = sum(1 << path for path in surviving)
        quotient_relations: dict[int, int] = {}
        for relation in relation_vectors:
            basis_add(quotient_relations, relation & surviving_mask)

        # Left annihilator by the projective boundary is the Q defect.
        q_defect = quotient_annihilator_dimension(
            surviving,
            quotient_relations,
            projective_start_paths,
            "left",
        )
        # Right annihilator by the injective boundary is the S defect.
        s_defect = quotient_annihilator_dimension(
            surviving,
            quotient_relations,
            injective_end_paths,
            "right",
        )
        q_distribution[q_defect] += 1
        s_distribution[s_defect] += 1
        defects.append((q_defect, s_defect))

    full_mask = (1 << n) - 1
    q_size_nullity = Counter(
        (mask.bit_count(), defects[mask][0]) for mask in range(1 << n)
    )
    s_complement_size_nullity = Counter(
        (n - mask.bit_count(), defects[mask][1]) for mask in range(1 << n)
    )
    complement_safe_mismatches = sum(
        (defects[mask][0] == 0) != (defects[full_mask ^ mask][1] == 0)
        for mask in range(1 << n)
    )
    matroid_dual_shift_values = sorted(
        {
            defects[mask][0]
            - defects[full_mask ^ mask][1]
            - mask.bit_count()
            for mask in range(1 << n)
        }
    )
    complement_audit = (
        q_size_nullity == s_complement_size_nullity,
        complement_safe_mismatches,
    )
    if complement_audit != EXPECTED_COMPLEMENT_AUDIT[name]:
        raise AssertionError(
            (name, "complement audit", complement_audit, EXPECTED_COMPLEMENT_AUDIT[name])
        )
    if len(matroid_dual_shift_values) <= 1:
        raise AssertionError((name, "unexpected matroid-dual constant"))

    actual = {
        "algebra_dimension": mesh_dimension,
        "Q": dict(sorted(q_distribution.items())),
        "S": dict(sorted(s_distribution.items())),
    }
    if actual != EXPECTED[name]:
        raise AssertionError((name, actual, EXPECTED[name]))
    return {
        "case": name,
        "module_count": n,
        "ar_arrow_count": len(arrows),
        "path_count_before_mesh_relations": path_count,
        "mesh_relation_ideal_dimension": len(relation_basis),
        "hom_dimension_independent_check": hom_dimension,
        "complement_size_nullity_distributions_equal": (
            q_size_nullity == s_complement_size_nullity
        ),
        "complement_safe_pointwise_mismatches": complement_safe_mismatches,
        "standard_matroid_dual_shift_values": matroid_dual_shift_values,
        **actual,
    }


def render(payload: dict) -> str:
    lines = [
        "# Auslander boundary-colon/Tor probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Script: `experiments/op-invariance/auslander_boundary_colon_probe.py`",
        "",
        "Command: `bash tools/uv-run python experiments/op-invariance/auslander_boundary_colon_probe.py`",
        "",
        "Conventions: right A-modules over `GF(2)`;",
        "`Gamma=End_A(G)^op`; `Q` is the left annihilator by the",
        "projective-A boundary ideal, and `S` is the right annihilator by the",
        "injective-A boundary ideal. The zero loci are checked only on the",
        "three displayed hereditary controls; their equality is not assumed",
        "or extrapolated beyond them.",
        "",
        "| case | dim Gamma | Q zero count | S zero count | full distributions equal? | complement-safe mismatches |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        q_dist = {int(k): v for k, v in row["Q"].items()}
        s_dist = {int(k): v for k, v in row["S"].items()}
        lines.append(
            f"| {row['case']} | {row['algebra_dimension']} | "
            f"{q_dist[0]} | {s_dist[0]} | {'yes' if q_dist == s_dist else 'no'} | "
            f"{row['complement_safe_pointwise_mismatches']} |"
        )
    lines += [
        "",
        "Exact nullity distributions (`dimension: number of coordinate subsets`):",
        "",
    ]
    for row in payload["cases"]:
        lines += [
            f"- `{row['case']}` Q: `{row['Q']}`",
            f"- `{row['case']}` S: `{row['S']}`",
        ]
    lines += [
        "",
        "A2 is a false positive: its full nullity distributions agree. They",
        "already differ on the A3 fork and differ strongly on D4, although the",
        "zero counts happen to agree in these known OP controls. Thus grade-two",
        "simple duality does not extend to a nullity-distribution or ordinary",
        "statewise transpose-nullity theorem. The matching zero counts are precisely the",
        "weak-OP datum in these cases, not a consequence established by this run.",
        "The JSON also tests the standard ground-set complement/matroid-dual",
        "shadows. Pointwise complement-safety has mismatches in every case;",
        "the standard nullity-shift expression is not constant even on A2.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/auslander_boundary_colon_probe.py"
        ),
        "conventions": (
            "right A-modules; Gamma=End_A(G)^op; Q=left projective boundary "
            "annihilator, S=right injective boundary annihilator"
        ),
        "cases": [run_case(name, config) for name, config in CASES.items()],
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(render(payload) + "\n", encoding="utf-8")
    for row in payload["cases"]:
        print(
            row["case"],
            "dim", row["algebra_dimension"],
            "Q0", row["Q"].get(0, row["Q"].get("0")),
            "S0", row["S"].get(0, row["S"].get("0")),
            "distribution_equal", row["Q"] == row["S"],
        )


if __name__ == "__main__":
    main()
