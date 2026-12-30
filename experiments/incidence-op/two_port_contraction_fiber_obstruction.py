#!/usr/bin/env python3
"""Exact two-port contraction-fiber obstruction on a five-point incidence algebra.

The poset has Hasse arrows

    0->1, 0->2, 0->4, 1->3, 2->3,

and the two paths 0->3 are identified.  The point x=1 is doubly
irreducible, with lower port 0 and upper port 3.  Contracting x to its lower
or upper port gives two exact fully faithful embeddings of the hereditary-A4
base obtained by deleting x.  This script computes all FAC and SUB closure
states over GF(2),
then compares FAC fibers over the lower embedding with SUB fibers over the
upper embedding, grouped by base-state rank.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/two_port_contraction_fiber_obstruction.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.nonsb_op_test import (  # noqa: E402
    gap_program,
    minimal_fac_source_masks,
    minimal_sub_source_masks,
    pack_row,
    packed_basis,
    vector_space_full_mask,
)
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


DEFAULT_JSON = ROOT / "data/incidence-op/two_port_contraction_fiber_obstruction.json"
DEFAULT_MD = ROOT / "results/incidence-op/two_port_contraction_fiber_obstruction.md"

CONFIG = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ["a", "0", "1"],
        ["b", "0", "2"],
        ["c", "1", "3"],
        ["d", "2", "3"],
        ["e", "0", "4"],
    ],
    "mono": [],
    "bi": [[ ["a", "c"], ["b", "d"] ]],
}

BASE_CONFIG = {
    "vertices": ["0", "2", "3", "4"],
    "arrows": [
        ["p", "0", "2"],
        ["q", "2", "3"],
        ["r", "0", "4"],
    ],
    "mono": [],
    "bi": [],
}

# Base B=I(P\{1}) has vertices 0<2<3 and 0<4.  These are its ten
# positive-root dimension vectors after the lower contraction (coordinate 1
# copies coordinate 0) and upper contraction (coordinate 1 copies coordinate
# 3), in the common interval order displayed below.
BASE_INTERVALS = [
    "[0]", "[2]", "[3]", "[4]", "[2,3]",
    "[0,2]", "[0,4]", "[0,2,3]", "[0,2,4]", "[0,2,3,4]",
]
BASE_VECTORS = [
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (0, 1, 1, 0),
    (1, 1, 0, 0),
    (1, 0, 0, 1),
    (1, 1, 1, 0),
    (1, 1, 0, 1),
    (1, 1, 1, 1),
]
LOWER_VECTORS = [
    (1, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (0, 0, 1, 1, 0),
    (1, 1, 1, 0, 0),
    (1, 1, 0, 0, 1),
    (1, 1, 1, 1, 0),
    (1, 1, 1, 0, 1),
    (1, 1, 1, 1, 1),
]
UPPER_VECTORS = [
    (1, 0, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 1, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (0, 1, 1, 1, 0),
    (1, 0, 1, 0, 0),
    (1, 0, 0, 0, 1),
    (1, 1, 1, 1, 0),
    (1, 0, 1, 0, 1),
    (1, 1, 1, 1, 1),
]

EXPECTED_BASE_PROFILE = [1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1]
EXPECTED_FULL_PROFILE = [
    1, 5, 15, 34, 62, 97, 134, 166, 187, 192,
    180, 154, 120, 85, 54, 30, 14, 5, 1,
]


def qpa_data(config: dict) -> tuple[list[int], list[tuple[int, ...]], dict]:
    program = gap_program(config)
    marker = 'Print("DIMS "'
    if marker not in program:
        raise RuntimeError("the shared QPA program marker changed")
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    program = program.replace(marker, extra + marker, 1)
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError(f"QPA failed with status {status}: {output[-1500:]}")
    dims: list[int] = []
    vectors: dict[int, tuple[int, ...]] = {}
    images: dict[tuple[int, int], list[list[int]]] = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DIMS":
            dims = [int(value) for value in parts[1:]]
        elif parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(map(int, parts[2:]))
        elif parts[0] == "IMG":
            source, target = int(parts[1]) - 1, int(parts[2]) - 1
            images[(source, target)].append([int(value) for value in parts[3:]])
    ordered = [vectors[i] for i in range(len(vectors))]
    return dims, ordered, images


def subspace_mask(rows: list[int]) -> int:
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    return sum(1 << vector for vector in vectors)


def sub_kernel_mask(
    target: int,
    source: int,
    data: list[int],
    dims: list[int],
) -> int:
    target_dim = dims[target]
    rows = [0] * target_dim
    offset = 0
    hom_count = len(data) // target_dim if target_dim else 0
    for hom in range(hom_count):
        block = data[hom * target_dim : (hom + 1) * target_dim]
        for row in range(target_dim):
            rows[row] |= block[row] << offset
        offset += dims[source]
    kernel = 0
    for vector in range(1 << target_dim):
        image = 0
        for row in range(target_dim):
            if vector & (1 << row):
                image ^= rows[row]
        if image == 0:
            kernel |= 1 << vector
    return kernel


def horn_rules(
    dims: list[int],
    images: dict,
    mode: str,
) -> list[tuple[int, int]]:
    nmodules = len(dims)
    packed = {key: [pack_row(row) for row in rows] for key, rows in images.items()}
    sources_by_target: list[list[tuple[int, int]]] = [[] for _ in dims]
    if mode == "FAC":
        for (source, target), rows in packed.items():
            basis = packed_basis(rows)
            if basis:
                contribution = subspace_mask(basis)
                if contribution != 1:
                    sources_by_target[target].append((source, contribution))
        reducer = minimal_fac_source_masks
    elif mode == "SUB":
        for (target, source), data in packed.items():
            if data:
                kernel = sub_kernel_mask(target, source, data, dims)
                if kernel != vector_space_full_mask(dims[target]):
                    sources_by_target[target].append((source, kernel))
        reducer = minimal_sub_source_masks
    else:
        raise ValueError(mode)
    rules = []
    for target, sources in enumerate(sources_by_target):
        for premise in reducer(sources, dims[target]):
            rules.append((premise, target))
    return rules


def closure(seed: int, rules: list[tuple[int, int]]) -> int:
    answer = seed
    changed = True
    while changed:
        changed = False
        for premise, target in rules:
            bit = 1 << target
            if not answer & bit and premise & ~answer == 0:
                answer |= bit
                changed = True
    return answer


def closed_family(nmodules: int, rules: list[tuple[int, int]]) -> set[int]:
    bottom = closure(0, rules)
    answer = {bottom}
    queue = deque([bottom])
    while queue:
        current = queue.popleft()
        for module in range(nmodules):
            bit = 1 << module
            if current & bit:
                continue
            enlarged = closure(current | bit, rules)
            if enlarged not in answer:
                answer.add(enlarged)
                queue.append(enlarged)
    return answer


def rank_profile(family: set[int], maximum: int) -> list[int]:
    counts = Counter(mask.bit_count() for mask in family)
    return [counts[rank] for rank in range(maximum + 1)]


def relabel_state(state: int, modules_in_new_order: list[int]) -> int:
    return sum(
        1 << position
        for position, module in enumerate(modules_in_new_order)
        if state & (1 << module)
    )


def fiber_profile(family: set[int], base: int, image_mask: int, outside: int) -> tuple[int, ...]:
    counts = Counter(
        (state & ~image_mask).bit_count()
        for state in family
        if state & image_mask == base
    )
    return tuple(counts[rank] for rank in range(outside + 1))


def grouped_fibers(
    family: set[int], image_mask: int, outside: int
) -> dict[int, Counter[tuple[int, ...]]]:
    grouped: dict[int, Counter[tuple[int, ...]]] = defaultdict(Counter)
    for base in {state & image_mask for state in family}:
        grouped[base.bit_count()][fiber_profile(family, base, image_mask, outside)] += 1
    return grouped


def serialize_counter(counter: Counter[tuple[int, ...]]) -> list[dict]:
    return [
        {"fiber_profile": list(profile), "multiplicity": multiplicity}
        for profile, multiplicity in sorted(counter.items())
    ]


def aggregate_profiles(counter: Counter[tuple[int, ...]]) -> list[int]:
    if not counter:
        return []
    length = len(next(iter(counter)))
    return [
        sum(multiplicity * profile[degree] for profile, multiplicity in counter.items())
        for degree in range(length)
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    dims, vectors, images = qpa_data(CONFIG)
    if len(vectors) != 18 or len(set(vectors)) != 18:
        raise AssertionError("the fixed finite-type dimension-vector list changed")
    vector_index = {vector: i for i, vector in enumerate(vectors)}
    lower = [vector_index[vector] for vector in LOWER_VECTORS]
    upper = [vector_index[vector] for vector in UPPER_VECTORS]
    lower_mask = sum(1 << module for module in lower)
    upper_mask = sum(1 << module for module in upper)

    q_rules = horn_rules(dims, images, "FAC")
    s_rules = horn_rules(dims, images, "SUB")
    q_family = closed_family(len(vectors), q_rules)
    s_family = closed_family(len(vectors), s_rules)
    q_profile = rank_profile(q_family, len(vectors))
    s_profile = rank_profile(s_family, len(vectors))
    if q_profile != s_profile or q_profile != EXPECTED_FULL_PROFILE:
        raise AssertionError("the fixed full OP profile changed")

    base_dims, base_vectors, base_images = qpa_data(BASE_CONFIG)
    if len(base_vectors) != 10 or len(set(base_vectors)) != 10:
        raise AssertionError("the fixed hereditary-A4 module list changed")
    base_vector_index = {vector: i for i, vector in enumerate(base_vectors)}
    base_order = [base_vector_index[vector] for vector in BASE_VECTORS]
    base_q_family = closed_family(10, horn_rules(base_dims, base_images, "FAC"))
    base_s_family = closed_family(10, horn_rules(base_dims, base_images, "SUB"))
    base_q_interval_masks = {relabel_state(state, base_order) for state in base_q_family}
    base_s_interval_masks = {relabel_state(state, base_order) for state in base_s_family}
    lower_intersection_masks = {relabel_state(state, lower) for state in q_family}
    upper_intersection_masks = {relabel_state(state, upper) for state in s_family}
    if lower_intersection_masks != base_q_interval_masks:
        raise AssertionError("lower intersections do not equal the exact base FAC family")
    if upper_intersection_masks != base_s_interval_masks:
        raise AssertionError("upper intersections do not equal the exact base SUB family")
    if rank_profile(base_q_family, 10) != EXPECTED_BASE_PROFILE:
        raise AssertionError("the independently computed A4 FAC profile changed")
    if rank_profile(base_s_family, 10) != EXPECTED_BASE_PROFILE:
        raise AssertionError("the independently computed A4 SUB profile changed")

    outside = len(vectors) - len(lower)
    q_grouped = grouped_fibers(q_family, lower_mask, outside)
    s_grouped = grouped_fibers(s_family, upper_mask, outside)
    q_base_profile = [sum(q_grouped[rank].values()) for rank in range(11)]
    s_base_profile = [sum(s_grouped[rank].values()) for rank in range(11)]
    if q_base_profile != EXPECTED_BASE_PROFILE or s_base_profile != EXPECTED_BASE_PROFILE:
        raise AssertionError("the contraction images do not recover the A4 base profile")

    differences = []
    for rank in range(11):
        q_only = q_grouped[rank] - s_grouped[rank]
        s_only = s_grouped[rank] - q_grouped[rank]
        if q_only or s_only:
            differences.append(
                {
                    "base_rank": rank,
                    "Q_lower_only": serialize_counter(q_only),
                    "S_upper_only": serialize_counter(s_only),
                }
            )
    if [item["base_rank"] for item in differences] != list(range(11)):
        raise AssertionError("expected a fiber-multiset failure in every base rank")

    q_rank_aggregates = [aggregate_profiles(q_grouped[rank]) for rank in range(11)]
    s_rank_aggregates = [aggregate_profiles(s_grouped[rank]) for rank in range(11)]
    aggregate_difference_ranks = [
        rank
        for rank in range(11)
        if q_rank_aggregates[rank] != s_rank_aggregates[rank]
    ]
    if aggregate_difference_ranks != list(range(11)):
        raise AssertionError("expected a same-rank aggregate failure in every base rank")

    q_outside = Counter((state & ~lower_mask).bit_count() for state in q_family)
    s_outside = Counter((state & ~upper_mask).bit_count() for state in s_family)
    payload = {
        "schema": "two_port_contraction_fiber_obstruction_v1",
        "date": "2026-07-12",
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/two_port_contraction_fiber_obstruction.py"
        ),
        "scope": (
            "fixed five-point diamond-plus-leaf incidence algebra over GF(2); "
            "doubly irreducible point x=1, lower port 0, upper port 3"
        ),
        "conventions": {
            "modules": "right modules / covariant poset diagrams",
            "FAC": "complete traces from arbitrary finite direct sums",
            "SUB": "complete joint kernels into arbitrary finite direct sums",
            "base_state": "exact intersection C cap im(F) with the appropriate contraction image",
            "base_state_rank": "number of selected indecomposables in C cap im(F)",
            "fiber_rank": "number of selected indecomposables outside the contraction image",
        },
        "presentation": CONFIG,
        "module_count": len(vectors),
        "dimension_vectors_qpa_order": [list(vector) for vector in vectors],
        "dimension_vector_sha256": hashlib.sha256(
            ("\n".join(" ".join(map(str, vector)) for vector in vectors) + "\n").encode()
        ).hexdigest(),
        "FAC_rule_count": len(q_rules),
        "SUB_rule_count": len(s_rules),
        "full_Q_profile": q_profile,
        "full_S_profile": s_profile,
        "full_graded_OP": q_profile == s_profile,
        "base_poset": "0<2<3 and 0<4 (hereditary A4)",
        "base_presentation": BASE_CONFIG,
        "base_intervals_in_order": BASE_INTERVALS,
        "lower_contraction": {
            "rule": "coordinate x=1 copies lower-port coordinate 0",
            "dimension_vectors": [list(vector) for vector in LOWER_VECTORS],
            "QPA_module_indices_zero_based": lower,
        },
        "upper_contraction": {
            "rule": "coordinate x=1 copies upper-port coordinate 3",
            "dimension_vectors": [list(vector) for vector in UPPER_VECTORS],
            "QPA_module_indices_zero_based": upper,
        },
        "base_Q_rank_profile_from_lower_intersections": q_base_profile,
        "base_S_rank_profile_from_upper_intersections": s_base_profile,
        "base_Q_intersections_equal_independently_computed_FAC_family": (
            lower_intersection_masks == base_q_interval_masks
        ),
        "base_S_intersections_equal_independently_computed_SUB_family": (
            upper_intersection_masks == base_s_interval_masks
        ),
        "outside_module_count": outside,
        "Q_lower_outside_rank_aggregate": [q_outside[rank] for rank in range(outside + 1)],
        "S_upper_outside_rank_aggregate": [s_outside[rank] for rank in range(outside + 1)],
        "same_rank_fiber_polynomial_multisets_equal": not differences,
        "different_base_ranks": [item["base_rank"] for item in differences],
        "Q_lower_fiber_aggregate_by_base_rank": q_rank_aggregates,
        "S_upper_fiber_aggregate_by_base_rank": s_rank_aggregates,
        "same_rank_fiber_aggregates_equal": not aggregate_difference_ranks,
        "different_same_rank_aggregate_ranks": aggregate_difference_ranks,
        "first_difference": differences[0],
        "all_fiber_multiset_differences": differences,
        "checks": {
            "both_contraction_images_have_10_indecs": len(lower) == len(upper) == 10,
            "both_intersection_base_families_have_120_states": sum(q_base_profile) == sum(s_base_profile) == 120,
            "fiber_multisets_differ_in_every_base_rank": len(differences) == 11,
            "same_rank_aggregates_differ_in_every_base_rank": (
                aggregate_difference_ranks == list(range(11))
            ),
            "full_profiles_still_agree": q_profile == s_profile,
        },
    }

    first_q = differences[0]["Q_lower_only"][0]["fiber_profile"]
    first_s = differences[0]["S_upper_only"][0]["fiber_profile"]
    lines = [
        "# Two-port contraction-fiber obstruction",
        "",
        "Date: 2026-07-12",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)`; FAC uses complete traces and",
        "SUB uses complete joint kernels, both for arbitrary finite direct sums.",
        "",
        "The fixed five-point incidence algebra has 18 indecomposables and 1,536",
        "Q-closed/S-closed states. Removing the doubly irreducible point `x=1`",
        "leaves the hereditary-A4 poset `0<2<3`, `0<4`, with 10 indecomposables",
        "and 120 closed states.",
        "",
        "The lower contraction copies coordinate `0` into coordinate `1`; the",
        "upper contraction copies coordinate `3`. Intersections with their images",
        "recover the independently computed A4 closure families exactly. Both the",
        "same-rank FAC/SUB fiber aggregates and the multisets of individual fiber",
        "polynomials differ in every base rank `0,...,10`.",
        "Here the exact base-state statistic is `C cap im(F)`, and the coefficient",
        "of fiber degree `j` counts full states with exactly `j` selected",
        "indecomposables outside `im(F)`.",
        "",
        "Already over the unique rank-zero base state:",
        "",
        "```text",
        f"Q/lower fiber = {first_q}",
        f"S/upper fiber = {first_s}",
        "```",
        "",
        "Thus no rank-preserving pairing of base Q/S states can make the two-port",
        "fibers agree. The full profiles nevertheless agree; their equality occurs",
        "only after mixing different fiber responses and is not an induction from",
        "the graded base profile. Any viable contraction recurrence must retain",
        "richer attaching data, such as the relevant trace/joint-kernel response.",
        "",
        "This is a fixed mechanism obstruction, not an OP counterexample.",
    ]

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text("\n".join(lines) + "\n")
    print(
        json.dumps(
            {
                "status": "PASS",
                "full_states": len(q_family),
                "base_states": sum(q_base_profile),
                "different_base_ranks": payload["different_base_ranks"],
                "different_same_rank_aggregate_ranks": aggregate_difference_ranks,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
