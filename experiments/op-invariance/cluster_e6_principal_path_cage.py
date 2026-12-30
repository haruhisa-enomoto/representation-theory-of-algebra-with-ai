"""Exact OP cage around an asymmetric cluster-tilted E6 algebra.

The finite-field computation is over GF(2).  In addition to the direct-sum
Fac/Sub profiles, the script certifies the ingredients needed to transport the
result to the algebraic closure of GF(2): the 36 baseline indecomposables have
distinct dimension vectors and residue division algebra GF(2), and each
principal-path quotient list is exactly the subset of baseline modules on
which the path acts by zero.

This is a fixed realization-aware cage, not a census of the E6 mutation class.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from datetime import datetime
from itertools import permutations
import json
from pathlib import Path
from typing import Iterable

from subcat.nonsb_op_test import op_cfg, profiles
from subcat.qpa_closure import gap_program_cfg, parse_gap
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/cluster_e6_principal_path_cage.json"
RESULT_OUT = ROOT / "results/op-invariance/cluster_e6_principal_path_cage.md"

CFG = {
    "vertices": ["0", "1", "2", "3", "4", "5"],
    "arrows": [
        ("a", "0", "4"),
        ("b", "0", "5"),
        ("c", "1", "0"),
        ("d", "1", "2"),
        ("e", "2", "3"),
        ("f", "3", "5"),
        ("g", "4", "1"),
        ("h", "5", "1"),
    ],
    "mono": [
        ["g", "c"],
        ["h", "c"],
        ["e", "f", "h"],
        ["f", "h", "d"],
        ["h", "d", "e"],
        ["c", "a"],
    ],
    "bi": [
        (["a", "g"], ["b", "h"]),
        (["c", "b"], ["d", "e", "f"]),
    ],
}

INITIAL_E6_EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5))
MUTATION_SEQUENCE = (3, 2, 1)  # zero-based vertices

QUOTIENTS = [
    {"name": "kill_bh_eq_ag", "path": ["b", "h"], "class": "bh=ag"},
    {"name": "kill_cb_eq_def", "path": ["c", "b"], "class": "cb=def"},
    {"name": "kill_de", "path": ["d", "e"], "class": "de"},
    {"name": "kill_ef", "path": ["e", "f"], "class": "ef"},
    {"name": "kill_fh", "path": ["f", "h"], "class": "fh"},
    {"name": "kill_gd", "path": ["g", "d"], "class": "gd"},
    {"name": "kill_hd", "path": ["h", "d"], "class": "hd"},
    {"name": "kill_bhd_eq_agd", "path": ["b", "h", "d"], "class": "bhd=agd"},
    {"name": "kill_gde", "path": ["g", "d", "e"], "class": "gde"},
]

EXPECTED_BASE_PROFILE = [
    1, 6, 23, 69, 174, 384, 762, 1382, 2317, 3624, 5323, 7379, 9694,
    12110, 14421, 16404, 17855, 18619, 18616, 17857, 16438, 14518,
    12296, 9979, 7750, 5748, 4062, 2727, 1731, 1033, 576, 297, 139,
    58, 21, 6, 1,
]

EXPECTED_QUOTIENT_SUMMARIES = {
    "kill_bh_eq_ag": (32, 132000),
    "kill_cb_eq_def": (35, 204000),
    "kill_de": (32, 97920),
    "kill_ef": (32, 102000),
    "kill_fh": (32, 105600),
    "kill_gd": (31, 79200),
    "kill_hd": (32, 99000),
    "kill_bhd_eq_agd": (35, 198000),
    "kill_gde": (35, 179520),
}

# A terminating completion convenient for this presentation in characteristic
# two.  The derived rule gdef=0 follows from def=cb and gc=0.
ZERO_SUBWORDS = ("gc", "hc", "efh", "fhd", "hde", "ca", "gdef")
NORMAL_PATH_CLASSES = {"bh", "def", "de", "ef", "fh", "gd", "hd", "bhd", "gde"}


def matrix_from_edges(edges: Iterable[tuple[int, int]]) -> tuple[tuple[int, ...], ...]:
    matrix = [[0] * 6 for _ in range(6)]
    for source, target in edges:
        matrix[source][target] += 1
        matrix[target][source] -= 1
    return tuple(tuple(row) for row in matrix)


def mutate(matrix: tuple[tuple[int, ...], ...], vertex: int) -> tuple[tuple[int, ...], ...]:
    answer = [[0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            if i == vertex or j == vertex:
                answer[i][j] = -matrix[i][j]
            else:
                answer[i][j] = matrix[i][j] + (
                    abs(matrix[i][vertex]) * matrix[vertex][j]
                    + matrix[i][vertex] * abs(matrix[vertex][j])
                ) // 2
    return tuple(tuple(row) for row in answer)


def edges_from_matrix(matrix: tuple[tuple[int, ...], ...]) -> list[tuple[int, int]]:
    return [(i, j) for i in range(6) for j in range(6) if matrix[i][j] > 0]


def simple_paths(
    edges: list[tuple[int, int]], source: int, target: int
) -> list[tuple[int, ...]]:
    outgoing = {i: [] for i in range(6)}
    for left, right in edges:
        outgoing[left].append(right)
    answer: list[tuple[int, ...]] = []

    def visit(vertex: int, path: list[int]) -> None:
        if vertex == target:
            answer.append(tuple(path))
            return
        for successor in outgoing[vertex]:
            if successor not in path:
                visit(successor, path + [successor])

    visit(source, [source])
    return answer


def bmr_shortest_paths(
    edges: list[tuple[int, int]], arrow: tuple[int, int]
) -> list[tuple[int, ...]]:
    source, target = arrow
    edge_set = set(edges)
    answer = []
    for path in simple_paths(edges, target, source):
        cycle_edges = {
            (path[index], path[index + 1]) for index in range(len(path) - 1)
        }
        cycle_edges.add(arrow)
        vertices = set(path)
        induced = {
            edge for edge in edge_set if edge[0] in vertices and edge[1] in vertices
        }
        if induced == cycle_edges:
            answer.append(path)
    return answer


def structural_certificate() -> dict:
    matrix = matrix_from_edges(INITIAL_E6_EDGES)
    for vertex in MUTATION_SEQUENCE:
        matrix = mutate(matrix, vertex)
    edges = edges_from_matrix(matrix)
    expected_edges = [(int(s), int(t)) for _label, s, t in CFG["arrows"]]
    if set(edges) != set(expected_edges):
        raise AssertionError((edges, expected_edges))

    relation_paths = {arrow: bmr_shortest_paths(edges, arrow) for arrow in edges}
    mono = sorted(path for paths in relation_paths.values() if len(paths) == 1 for path in paths)
    bi = sorted(
        sorted(paths) for paths in relation_paths.values() if len(paths) == 2
    )
    expected_mono = sorted(
        [
            (4, 1, 0),
            (5, 1, 0),
            (2, 3, 5, 1),
            (3, 5, 1, 2),
            (5, 1, 2, 3),
            (1, 0, 4),
        ]
    )
    expected_bi = sorted(
        [sorted([(0, 4, 1), (0, 5, 1)]), sorted([(1, 0, 5), (1, 2, 3, 5)])]
    )
    if mono != expected_mono or bi != expected_bi:
        raise AssertionError((mono, bi))

    opposite = {(target, source) for source, target in edges}
    isomorphisms_to_opposite = []
    for permutation in permutations(range(6)):
        image = {(permutation[s], permutation[t]) for s, t in edges}
        if image == opposite:
            isomorphisms_to_opposite.append(permutation)
    if isomorphisms_to_opposite:
        raise AssertionError(isomorphisms_to_opposite)

    cycle_edge_sets = {
        frozenset(
            [(path[index], path[index + 1]) for index in range(len(path) - 1)]
            + [arrow]
        )
        for arrow, paths in relation_paths.items()
        for path in paths
    }
    if len(cycle_edge_sets) != 3:
        raise AssertionError(cycle_edge_sets)

    return {
        "initial_acyclic_edges": [list(edge) for edge in INITIAL_E6_EDGES],
        "mutation_sequence_zero_based": list(MUTATION_SEQUENCE),
        "mutated_edges": [list(edge) for edge in edges],
        "bmr_zero_relation_vertex_paths": [list(path) for path in mono],
        "bmr_binomial_relation_vertex_path_pairs": [
            [list(path) for path in pair] for pair in bi
        ],
        "full_pure_cycle_count": len(cycle_edge_sets),
        "ordinary_quiver_isomorphic_to_opposite": False,
        "opposite_isomorphism_test": "exhaustive over all 6! vertex permutations",
        "special_biserial": False,
        "special_biserial_failure_witness": (
            "arrow d:1->2 has the two nonzero predecessors gd and hd"
        ),
    }


ARROWS = {label: (int(source), int(target)) for label, source, target in CFG["arrows"]}


def reduce_path(word: str) -> str | None:
    for _iteration in range(20):
        if any(zero in word for zero in ZERO_SUBWORDS):
            return None
        old = word
        word = word.replace("ag", "bh").replace("cb", "def")
        if word == old:
            return word
    raise AssertionError(f"path rewriting did not terminate: {word}")


def directed_paths(length: int) -> list[str]:
    answer: list[str] = []

    def extend(word: str) -> None:
        if len(word) == length:
            answer.append(word)
            return
        if not word:
            for label in ARROWS:
                extend(label)
            return
        target = ARROWS[word[-1]][1]
        for label, (source, _new_target) in ARROWS.items():
            if source == target:
                extend(word + label)

    extend("")
    return answer


def principal_ideal_basis(representative: str) -> list[str]:
    basis = {reduce_path(representative)}
    if None in basis:
        raise AssertionError(representative)
    changed = True
    while changed:
        changed = False
        for word in list(basis):
            assert word is not None
            source = ARROWS[word[0]][0]
            target = ARROWS[word[-1]][1]
            for label, (arrow_source, arrow_target) in ARROWS.items():
                candidates = []
                if arrow_target == source:
                    candidates.append(label + word)
                if arrow_source == target:
                    candidates.append(word + label)
                for candidate in candidates:
                    reduced = reduce_path(candidate)
                    if reduced is not None and reduced not in basis:
                        basis.add(reduced)
                        changed = True
    return sorted((word for word in basis if word is not None), key=lambda word: (len(word), word))


def path_class_certificate() -> dict:
    survivors = {
        reduced
        for length in range(2, 13)
        for word in directed_paths(length)
        if (reduced := reduce_path(word)) is not None
    }
    if survivors != NORMAL_PATH_CLASSES:
        raise AssertionError((survivors, NORMAL_PATH_CLASSES))
    if any(reduce_path(word) is not None for word in directed_paths(4)):
        raise AssertionError("unexpected nonzero path of length four")

    all_normal_words = set(ARROWS) | NORMAL_PATH_CLASSES
    for word in all_normal_words:
        source = ARROWS[word[0]][0]
        target = ARROWS[word[-1]][1]
        for label, (arrow_source, arrow_target) in ARROWS.items():
            if arrow_target == source:
                reduced = reduce_path(label + word)
                if reduced is not None and reduced not in all_normal_words:
                    raise AssertionError((label, word, reduced))
            if arrow_source == target:
                reduced = reduce_path(word + label)
                if reduced is not None and reduced not in all_normal_words:
                    raise AssertionError((word, label, reduced))

    rows = {}
    seen_ideals = set()
    for quotient in QUOTIENTS:
        representative = reduce_path("".join(quotient["path"]))
        assert representative is not None
        ideal_basis = principal_ideal_basis(representative)
        ideal_key = tuple(ideal_basis)
        if ideal_key in seen_ideals:
            raise AssertionError((quotient["name"], ideal_basis))
        seen_ideals.add(ideal_key)
        rows[quotient["name"]] = {
            "normal_representative": representative,
            "ideal_basis": ideal_basis,
            "ideal_dimension": len(ideal_basis),
            "predicted_quotient_dimension": 23 - len(ideal_basis),
        }
    return {
        "rewrite_rules": ["ag -> bh", "cb -> def"],
        "zero_subwords_in_completed_system": list(ZERO_SUBWORDS),
        "nonzero_path_classes_length_at_least_two": sorted(
            NORMAL_PATH_CLASSES, key=lambda word: (len(word), word)
        ),
        "algebra_basis_count": {"vertices": 6, "arrows": 8, "higher_paths": 9, "total": 23},
        "principal_path_ideals_are_pairwise_distinct": True,
        "quotients": rows,
    }


def metadata_program(
    cfg: dict, *, want_ar: bool, hit_paths: dict[str, list[str]] | None = None
) -> str:
    program = gap_program_cfg(cfg, want_ar=want_ar, p=2, cap=60)
    program = program.replace(
        "mods := ShallowCopy(IndecProjectiveModules(A));;",
        'Print("ALG_DIM ", Dimension(A), "\\n");;\n'
        "mods := ShallowCopy(IndecProjectiveModules(A));;",
        1,
    )
    marker = "for m in [1..n] do for z in [1..n] do"
    program = program[: program.index(marker)]
    tail = [
        "for mx_ in [1..n] do",
        "  endalgx_ := EndOverAlgebra(mods[mx_]);;",
        "  radendx_ := RadicalOfAlgebra(endalgx_);;",
        '  Print("RES ",mx_," ",Dimension(endalgx_)-Dimension(radendx_),"\\n");',
    ]
    if hit_paths:
        labels = [label for label, _source, _target in cfg["arrows"]]
        tail.append("  matsx_ := MatricesOfPathAlgebraModule(mods[mx_]);;")
        for name, word in hit_paths.items():
            factors = [f"matsx_[{labels.index(label) + 1}]" for label in word]
            tail += [
                f"  pathx_ := {'*'.join(factors)};;",
                f'  Print("HIT {name} ",mx_," ",RankMat(pathx_),"\\n");',
            ]
    tail += ["od;", "QUIT;"]
    return program + "\n" + "\n".join(tail) + "\n"


def qpa_metadata(
    cfg: dict, *, want_ar: bool, hit_paths: dict[str, list[str]] | None = None
) -> dict:
    status, output = run_gap_program(
        metadata_program(cfg, want_ar=want_ar, hit_paths=hit_paths), 1200
    )
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output or "NMOD" not in output:
        raise RuntimeError((status, output[-3000:]))
    dvs, is_projective, tau, middle, radical_projective, _images = parse_gap(output)
    algebra_dimensions = [
        int(line.split()[1]) for line in output.splitlines() if line.startswith("ALG_DIM ")
    ]
    if len(algebra_dimensions) != 1:
        raise AssertionError(algebra_dimensions)
    residues = {}
    hits: dict[str, dict[int, int]] = {name: {} for name in (hit_paths or {})}
    nmod = None
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "NMOD":
            nmod = int(parts[1])
        elif parts[0] == "RES":
            residues[int(parts[1]) - 1] = int(parts[2])
        elif parts[0] == "HIT":
            hits[parts[1]][int(parts[2]) - 1] = int(parts[3])
    if nmod != len(dvs) or len(residues) != nmod:
        raise AssertionError((nmod, len(dvs), len(residues)))
    if any(len(ranks) != nmod for ranks in hits.values()):
        raise AssertionError({name: len(ranks) for name, ranks in hits.items()})
    return {
        "algebra_dimension": algebra_dimensions[0],
        "dimension_vectors_in_qpa_order": [list(dvs[index]) for index in range(nmod)],
        "projective_indices_zero_based": sorted(is_projective),
        "tau": tau,
        "middle": middle,
        "radical_projective": radical_projective,
        "residue_dimensions": [residues[index] for index in range(nmod)],
        "hit_ranks": hits,
    }


def profile_row(cfg: dict) -> dict:
    quotient, submodule, error = profiles(cfg, want_sub=True, timeout=1200)
    if error is not None or quotient is None or submodule is None:
        raise RuntimeError(error)
    opposite_quotient, _unused, error = profiles(
        op_cfg(cfg), want_sub=False, timeout=1200
    )
    if error is not None or opposite_quotient is None:
        raise RuntimeError(error)
    return {
        "indec_count": len(quotient) - 1,
        "profile_Q": quotient,
        "profile_S": submodule,
        "profile_Q_op": opposite_quotient,
        "closed_set_total_Q": sum(quotient),
        "closed_set_total_S": sum(submodule),
        "graded_OP": quotient == submodule == opposite_quotient,
        "weak_OP": sum(quotient) == sum(submodule),
        "duality_check_S_eq_Q_op": submodule == opposite_quotient,
        "profile_palindromic": quotient == list(reversed(quotient)),
    }


def sorted_vectors(vectors: Iterable[Iterable[int]]) -> list[list[int]]:
    return [list(vector) for vector in sorted(tuple(vector) for vector in vectors)]


def render(payload: dict) -> str:
    base = payload["base"]
    ar = base["ar_certificate"]
    lines = [
        "# Cluster-tilted E6 principal-path OP cage",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "The calculation is over `GF(2)` with right QPA modules. Fac closure",
        "uses the span of all Hom images from every selected indecomposable,",
        "and Sub closure uses the joint kernel of all maps into every selected",
        "indecomposable. Thus both tests are safe under arbitrary finite direct",
        "sums. The third profile is Fac for the actual opposite presentation.",
        "",
        "## Baseline",
        "",
        "Starting with the acyclic E6 quiver `0->1->2->3->4, 2->5`, mutate",
        "at the zero-based vertices `[3,2,1]`. The resulting presentation is",
        "",
        "```text",
        "a:0->4, b:0->5, c:1->0, d:1->2, e:2->3, f:3->5, g:4->1, h:5->1",
        "gc=hc=efh=fhd=hde=ca=0,  ag=bh,  cb=def.",
        "```",
        "",
        f"- Algebra dimension: `{base['algebra_dimension']}`.",
        f"- Indecomposables: `{base['indec_count']}`; all dimension vectors are distinct.",
        "- Every residue division algebra `End(M)/rad End(M)` has GF(2)-dimension `1`.",
        "- The ordinary quiver is not isomorphic to its opposite (all `6!` vertex",
        "  permutations checked), and the algebra is not special biserial: `d` has",
        "  the two nonzero predecessors `gd` and `hd`.",
        f"- Actual AR data: `{ar['almost_split_sequence_count']}` almost-split sequences,",
        f"  `{ar['projective_count']}` projectives, and `{ar['decomposable_middle_count']}`",
        "  decomposable middle terms. Their summand counts are",
        f"  `{ar['decomposable_middle_summand_distribution']}`; the maximum is",
        f"  `{ar['max_middle_summands']}`.",
        f"- Exact triple profile: `{base['profile_Q']}`; total `{base['closed_set_total_Q']}`.",
        "  It is non-palindromic but `Q(A)=S(A)=Q(A^op)`.",
        "",
        "## Complete nonzero principal-path cage on this Gabriel quiver",
        "",
        "The completed path reduction has exactly nine nonzero path classes of",
        "length at least two. The 23-dimensional basis consists of six",
        "idempotents, eight arrows, and those nine classes. The following checks",
        "every corresponding one-path quotient.",
        "",
        "| killed path class | ideal basis | quotient dim | indecs | closed sets | triple OP |",
        "|---|---|---:|---:|---:|---|",
    ]
    for row in payload["quotients"]:
        lines.append(
            f"| `{row['class']}` | `{row['principal_ideal_basis']}` | "
            f"{row['algebra_dimension']} | {row['indec_count']} | "
            f"{row['closed_set_total_Q']} | {'MATCH' if row['graded_OP'] else 'FAIL'} |"
        )
    lines += [
        "",
        "For every row, the quotient dimension vectors agree exactly with the",
        "baseline indecomposables annihilated by the displayed path. Every",
        "profile is non-palindromic and nevertheless satisfies the graded and",
        "weak OP equalities.",
        "",
        "## Algebraically closed characteristic-2 certification",
        "",
        "The cited Buan--Marsh--Reiten theorem is explicitly an algebraically",
        "closed-field theorem; it is applied only after extension to",
        "`K=algebraic closure of GF(2)`. Mutation and the shortest-path relation",
        "rule identify the base-changed presentation as cluster-tilted of type E6,",
        "hence it has 36 indecomposables. The 36 GF(2) modules above are absolutely",
        "indecomposable and have distinct dimension vectors, so their scalar",
        "extensions already exhaust that list. A path acts by zero after scalar",
        "extension exactly when its GF(2) action matrix is zero; the annihilator",
        "cross-check therefore exhausts each quotient over K. Finally Hom spaces",
        "and the relevant image-span/joint-kernel ranks commute with field",
        "extension. Consequently all ten displayed triple profiles hold exactly",
        "over the algebraically closed field K, not merely as finite-field",
        "evidence.",
        "",
        "Scope: one selected E6 mutation core and all its nonzero principal ideals",
        "generated by paths of length at least two. This does not cover other E6",
        "cores, arrow/idempotent quotients, multi-generator ideals, or non-path",
        "ideals, and it found no counterexample.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    structural = structural_certificate()
    path_classes = path_class_certificate()
    hit_paths = {quotient["name"]: quotient["path"] for quotient in QUOTIENTS}

    print("[e6-cage] baseline QPA metadata", flush=True)
    base_meta = qpa_metadata(CFG, want_ar=True, hit_paths=hit_paths)
    base_vectors = [tuple(vector) for vector in base_meta["dimension_vectors_in_qpa_order"]]
    if base_meta["algebra_dimension"] != 23:
        raise AssertionError(base_meta["algebra_dimension"])
    if len(base_vectors) != 36 or len(set(base_vectors)) != 36:
        raise AssertionError((len(base_vectors), len(set(base_vectors))))
    if set(base_meta["residue_dimensions"]) != {1}:
        raise AssertionError(base_meta["residue_dimensions"])

    middle_counts = Counter(index for index, _dimension_vector in base_meta["middle"])
    decomposable_middle_distribution = Counter(
        count for count in middle_counts.values() if count >= 2
    )
    ar_certificate = {
        "almost_split_sequence_count": len(base_meta["tau"]),
        "projective_count": len(base_meta["projective_indices_zero_based"]),
        "decomposable_middle_count": sum(decomposable_middle_distribution.values()),
        "decomposable_middle_summand_distribution": {
            str(count): multiplicity
            for count, multiplicity in sorted(decomposable_middle_distribution.items())
        },
        "max_middle_summands": max(middle_counts.values()),
    }
    expected_ar = {
        "almost_split_sequence_count": 30,
        "projective_count": 6,
        "decomposable_middle_count": 17,
        "decomposable_middle_summand_distribution": {"2": 12, "3": 5},
        "max_middle_summands": 3,
    }
    if ar_certificate != expected_ar:
        raise AssertionError((ar_certificate, expected_ar))

    print("[e6-cage] baseline direct-sum-safe profiles", flush=True)
    base_profile = profile_row(CFG)
    if base_profile["profile_Q"] != EXPECTED_BASE_PROFILE or not base_profile["graded_OP"]:
        raise AssertionError(base_profile)

    quotient_rows = []
    for quotient in QUOTIENTS:
        name = quotient["name"]
        print(f"[e6-cage] quotient {name}", flush=True)
        cfg = deepcopy(CFG)
        cfg["mono"] = cfg["mono"] + [quotient["path"]]
        metadata = qpa_metadata(cfg, want_ar=False)
        profile = profile_row(cfg)
        expected_n, expected_total = EXPECTED_QUOTIENT_SUMMARIES[name]
        if (profile["indec_count"], profile["closed_set_total_Q"]) != (
            expected_n,
            expected_total,
        ):
            raise AssertionError((name, profile))
        if not profile["graded_OP"] or profile["profile_palindromic"]:
            raise AssertionError((name, profile))

        quotient_vectors = {
            tuple(vector) for vector in metadata["dimension_vectors_in_qpa_order"]
        }
        if len(quotient_vectors) != profile["indec_count"]:
            raise AssertionError((name, len(quotient_vectors), profile["indec_count"]))
        annihilated_vectors = {
            base_vectors[index]
            for index, rank in base_meta["hit_ranks"][name].items()
            if rank == 0
        }
        if quotient_vectors != annihilated_vectors:
            raise AssertionError(
                (name, sorted(quotient_vectors), sorted(annihilated_vectors))
            )

        path_row = path_classes["quotients"][name]
        if metadata["algebra_dimension"] != path_row["predicted_quotient_dimension"]:
            raise AssertionError((name, metadata["algebra_dimension"], path_row))
        quotient_rows.append(
            {
                **quotient,
                "normal_representative": path_row["normal_representative"],
                "principal_ideal_basis": path_row["ideal_basis"],
                "principal_ideal_dimension": path_row["ideal_dimension"],
                "algebra_dimension": metadata["algebra_dimension"],
                "dimension_vectors": sorted_vectors(quotient_vectors),
                "annihilated_baseline_dimension_vectors": sorted_vectors(
                    annihilated_vectors
                ),
                "annihilator_subset_check": True,
                "absolute_indecomposability_inherited_from_baseline": True,
                **profile,
            }
        )

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "uv run python "
        "experiments/op-invariance/cluster_e6_principal_path_cage.py"
    )
    payload = {
        "date": now,
        "command": command,
        "scope": (
            "one asymmetric cluster-tilted E6 core and the complete cage of its "
            "nonzero principal path ideals generated in length at least two"
        ),
        "computation_field": "GF(2)",
        "transported_field": "algebraic closure of GF(2)",
        "module_convention": "right modules; QPA left-to-right path products",
        "closure_convention": (
            "Fac by joint Hom-image span; Sub by joint kernel of all Hom maps; "
            "both include arbitrary finite direct sums"
        ),
        "bmr_source": {
            "bibliographic_identity": (
                "A. B. Buan, R. J. Marsh, I. Reiten, "
                "Cluster-tilted algebras of finite representation type, arXiv:math/0509198v2"
            ),
            "local_tex": "references/items/arxiv/math-0509198v2/source/arxiv-source.tex",
            "field_hypothesis_lines": "239-244",
            "mutation_lines": "319-354",
            "indec_count_lines": "272-277, 294-299",
            "presentation_lines": "1246-1261",
            "caveat": (
                "the source theorem assumes an algebraically closed field; it is "
                "used for the scalar extension to the algebraic closure of GF(2), "
                "not asserted directly for the GF(2) presentation"
            ),
        },
        "presentation": CFG,
        "structural_certificate": structural,
        "path_class_certificate": path_classes,
        "base_change_certificate": {
            "baseline_indec_count_GF2": 36,
            "baseline_indec_count_over_algebraic_closure_by_BMR": 36,
            "distinct_baseline_dimension_vectors": True,
            "all_residue_division_algebra_dimensions_over_GF2": 1,
            "all_baseline_modules_absolutely_indecomposable": True,
            "quotient_lists_equal_path_annihilator_subsets": True,
            "hom_and_rank_transport": (
                "Hom commutes with scalar extension; image-span and joint-kernel "
                "ranks of GF(2) matrices are unchanged over a field extension"
            ),
            "conclusion": (
                "the GF(2) profiles for the baseline and all nine quotients are "
                "the exact profiles after extension to the algebraic closure of GF(2)"
            ),
        },
        "base": {
            "algebra_dimension": base_meta["algebra_dimension"],
            "dimension_vectors": sorted_vectors(base_vectors),
            "indec_dimension_vectors_distinct": True,
            "residue_dimensions": base_meta["residue_dimensions"],
            "all_absolutely_indecomposable": True,
            "ar_certificate": ar_certificate,
            **base_profile,
        },
        "quotients": quotient_rows,
        "summary": {
            "cases": 10,
            "graded_OP_matches": sum(
                row["graded_OP"] for row in [base_profile, *quotient_rows]
            ),
            "weak_OP_matches": sum(
                row["weak_OP"] for row in [base_profile, *quotient_rows]
            ),
            "counterexamples": 0,
            "all_profiles_nonpalindromic": all(
                not row["profile_palindromic"]
                for row in [base_profile, *quotient_rows]
            ),
        },
        "limitations": [
            "not a census of all cluster-tilted E6 quivers",
            "does not include arrow or idempotent quotients",
            "does not include multi-generator or non-path ideals",
            "no counterexample was found",
        ],
    }
    if payload["summary"] != {
        "cases": 10,
        "graded_OP_matches": 10,
        "weak_OP_matches": 10,
        "counterexamples": 0,
        "all_profiles_nonpalindromic": True,
    }:
        raise AssertionError(payload["summary"])

    DATA_OUT.parent.mkdir(parents=True, exist_ok=True)
    RESULT_OUT.parent.mkdir(parents=True, exist_ok=True)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps(payload["summary"], indent=2))


if __name__ == "__main__":
    main()
