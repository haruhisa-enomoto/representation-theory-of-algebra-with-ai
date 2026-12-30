#!/usr/bin/env python3
"""Extract four compact, linked P6 certificates from exact discovery outputs."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_tail_slots,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (4, 2)
GROUP_ORDER = 120_960
Q_REPEATED = 1
Q_REPEATED_ORBIT_SIZE = 45
RAW_TAIL_DIMENSION = 11
RAW_TAIL_ASSIGNMENTS = 1 << RAW_TAIL_DIMENSION
ZERO = ((), ())
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)

EXPECTED_HOMOGENEOUS_ORBITS = 632
EXPECTED_RAW_HOMOGENEOUS_FLAGS = 6_668_865
EXPECTED_TAIL_GAUGE_COSETS = 65_176
EXPECTED_FINAL_SURVIVORS = 442
EXPECTED_SURVIVING_RESIDUAL_COSETS = 1_600
EXPECTED_SURVIVING_RAW_WEIGHT = 718_986_240

SCREEN_CATEGORIES = (
    "characteristic_free_T_split",
    "path_length_graded",
    "positive_weight",
    "quadratic_top_socle",
    "residual",
)


DEFAULTS = {
    "nonrepeated_homogeneous": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-nonrepeated-homogeneous-gf2.json"
    ),
    "five_homogeneous": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-repeated-five-anchor-quotient-gf2.json"
    ),
    "uu_homogeneous": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-repeated-uu-anchor-quotient-gf2.json"
    ),
    "nonrepeated_tail": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-075458-direct42-p6-tail-design/"
        "p6-nonrepeated-tail-screen-gf2.json"
    ),
    "five_split": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-080009-direct42-p6-theory/"
        "five-anchor-split-saturation-gf2.json"
    ),
    "uu_split": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-repeated-uu-T-split-gf2.json"
    ),
    "repeated_tail": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-082443-direct42-p6-theory-filter/"
        "p6-theory-residual-tail-screen-gf2.json"
    ),
    "nonrepeated_stabilizer": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-075458-direct42-p6-tail-design/"
        "p6-nonrepeated-residual-stabilizer-gf2.json"
    ),
    "repeated_stabilizer": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-repeated-residual-stabilizer-gf2.json"
    ),
    "nonrepeated_qpa": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-075458-direct42-p6-tail-design/"
        "p6-nonrepeated-residual-qpa-gf2.json"
    ),
    "repeated_qpa": (
        ".research-scratch/cartan-determinant-counterexample/"
        "2026-07-24-073609-direct42-next-pilot/"
        "p6-repeated-residual-qpa-exact-gf2.json"
    ),
}


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT))


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, value: dict) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def signature_key(serialized):
    return deserialize_signature(serialized)


def flatten_anchor(anchor):
    return [
        p_row
        for pair_row in anchor["quadratic_pair_orbits"]
        for p_row in pair_row["p_orbits"]
    ]


def tail_dimensions(row: dict) -> tuple[int, int, int]:
    tail = row["tail"]
    raw = int(tail["raw_tail_dimension"])
    gauge = int(tail["gauge_rank"])
    quotient = int(
        tail.get(
            "tail_quotient_dimension_before_stabilizer",
            tail.get(
                "tail_quotient_dimension_before_homogeneous_stabilizer"
            ),
        )
    )
    if raw != RAW_TAIL_DIMENSION or gauge + quotient != raw:
        raise RuntimeError("P6 tail dimensions changed")
    return raw, gauge, quotient


def register_homogeneous(
    records: list[dict],
    by_signature: dict,
    record: dict,
) -> None:
    key = signature_key(record["signature"])
    if key in by_signature:
        raise RuntimeError("homogeneous signature is duplicated")
    if record["full_group_homogeneous_orbit_size"] * record[
        "homogeneous_stabilizer_order"
    ] != GROUP_ORDER:
        raise RuntimeError("homogeneous orbit-stabilizer identity failed")
    if record["arrow_gauge_rank"] + record[
        "tail_quotient_dimension"
    ] != RAW_TAIL_DIMENSION:
        raise RuntimeError("homogeneous tail dimensions changed")
    record["tail_gauge_coset_count"] = 1 << record[
        "tail_quotient_dimension"
    ]
    record["raw_weight_per_tail_gauge_coset"] = (
        record["full_group_homogeneous_orbit_size"]
        * (1 << record["arrow_gauge_rank"])
    )
    record["full_raw_flag_tail_weight"] = (
        record["full_group_homogeneous_orbit_size"]
        * RAW_TAIL_ASSIGNMENTS
    )
    records.append(record)
    by_signature[key] = record


def build_homogeneous(
    nonrepeated: dict,
    five: dict,
    uu: dict,
    sources: dict[str, Path],
) -> tuple[dict, dict, dict]:
    records = []
    by_signature = {}

    non_rows = nonrepeated["exact_nonrepeated"][
        "orbit_representatives"
    ]
    for global_index, row in enumerate(non_rows, start=1):
        _raw, gauge, quotient = tail_dimensions(row)
        register_homogeneous(
            records,
            by_signature,
            {
                "homogeneous_id": f"N{global_index:03d}",
                "cubic_family": "nonrepeated",
                "q_representative": int(row["q_representative"]),
                "q_orbit_size": int(row["q_orbit_size"]),
                "factor_type": row["factor_type"],
                "homogeneous_orbit_index": global_index,
                "fixed_q_orbit_index": int(
                    row["fixed_q_orbit_index"]
                ),
                "anchor_name": None,
                "signature": row["signature"],
                "full_group_homogeneous_orbit_size": int(
                    row["full_group_orbit_size"]
                ),
                "homogeneous_stabilizer_order": int(
                    row["homogeneous_stabilizer_order"]
                ),
                "arrow_gauge_rank": gauge,
                "tail_quotient_dimension": quotient,
            },
        )

    repeated_sources = {
        anchor["anchor_name"]: anchor
        for source in (five, uu)
        for anchor in source["anchors"]
    }
    repeated_order = ("uu", "uN", "Nu", "NNsame", "span2", "span3")
    for anchor_name in repeated_order:
        anchor = repeated_sources[anchor_name]
        anchor_orbit_size = int(anchor["anchor_orbit_size"])
        for local_index, row in enumerate(flatten_anchor(anchor), start=1):
            _raw, gauge, quotient = tail_dimensions(row)
            full_group_size = row.get("full_group_orbit_size")
            reconstructed = (
                Q_REPEATED_ORBIT_SIZE
                * anchor_orbit_size
                * int(row["normalized_flag_orbit_size"])
            )
            if full_group_size is None:
                full_group_size = reconstructed
            if int(full_group_size) != reconstructed:
                raise RuntimeError("repeated homogeneous weight changed")
            register_homogeneous(
                records,
                by_signature,
                {
                    "homogeneous_id": (
                        f"R-{anchor_name}-{local_index:03d}"
                    ),
                    "cubic_family": "repeated_pure",
                    "q_representative": Q_REPEATED,
                    "q_orbit_size": Q_REPEATED_ORBIT_SIZE,
                    "factor_type": "repeated_pure",
                    "homogeneous_orbit_index": local_index,
                    "fixed_q_orbit_index": None,
                    "anchor_name": anchor_name,
                    "anchor_description": anchor["description"],
                    "anchor_orbit_size": anchor_orbit_size,
                    "signature": row["tail"]["signature"],
                    "full_group_homogeneous_orbit_size": int(
                        full_group_size
                    ),
                    "homogeneous_stabilizer_order": int(
                        row["homogeneous_stabilizer_order"]
                    ),
                    "arrow_gauge_rank": gauge,
                    "tail_quotient_dimension": quotient,
                },
            )

    by_id = {row["homogeneous_id"]: row for row in records}
    if len(records) != EXPECTED_HOMOGENEOUS_ORBITS:
        raise RuntimeError("combined homogeneous orbit count changed")
    raw_flags = sum(
        row["full_group_homogeneous_orbit_size"] for row in records
    )
    if raw_flags != EXPECTED_RAW_HOMOGENEOUS_FLAGS:
        raise RuntimeError("combined raw homogeneous weight changed")
    family_orbits = Counter(row["cubic_family"] for row in records)
    family_weights = Counter()
    anchor_orbits = Counter()
    anchor_weights = Counter()
    q_orbits = Counter()
    q_weights = Counter()
    gauge_distribution = Counter()
    for row in records:
        family_weights[row["cubic_family"]] += row[
            "full_group_homogeneous_orbit_size"
        ]
        if row["anchor_name"] is not None:
            anchor_orbits[row["anchor_name"]] += 1
            anchor_weights[row["anchor_name"]] += row[
                "full_group_homogeneous_orbit_size"
            ]
        q = str(row["q_representative"])
        q_orbits[q] += 1
        q_weights[q] += row["full_group_homogeneous_orbit_size"]
        gauge_distribution[
            (
                row["arrow_gauge_rank"],
                row["tail_quotient_dimension"],
            )
        ] += 1
    total_tail_cosets = sum(
        row["tail_gauge_coset_count"] for row in records
    )
    if total_tail_cosets != EXPECTED_TAIL_GAUGE_COSETS:
        raise RuntimeError("combined tail-gauge workload changed")
    total_raw_weight = sum(
        row["full_raw_flag_tail_weight"] for row in records
    )
    if total_raw_weight != raw_flags * RAW_TAIL_ASSIGNMENTS:
        raise RuntimeError("homogeneous raw flag-tail identity failed")

    artifact = {
        "artifact": "dimension19-direct4x2-P6-homogeneous-census-gf2",
        "status": "exact",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": 6,
        "radical_layer_profile": [
            [4, 2],
            [2, 3],
            [3, 1],
            [1, 1],
            [0, 0],
        ],
        "generation_programs": [
            "experiments/cartan-determinant-counterexample/"
            "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.py",
            "experiments/cartan-determinant-counterexample/"
            "rank-two-dimension19-direct-4x2-p6-repeated-homogeneous-gf2.py",
            "experiments/cartan-determinant-counterexample/"
            "rank-two-dimension19-direct-4x2-p6-compact-artifacts-gf2.py",
        ],
        "aggregate": {
            "homogeneous_orbit_count": len(records),
            "raw_homogeneous_flag_count": raw_flags,
            "tail_gauge_coset_count": total_tail_cosets,
            "raw_tail_assignment_count_over_representatives": (
                len(records) * RAW_TAIL_ASSIGNMENTS
            ),
            "full_raw_flag_tail_weight": total_raw_weight,
            "orbit_count_by_cubic_family": dict(
                sorted(family_orbits.items())
            ),
            "raw_homogeneous_weight_by_cubic_family": dict(
                sorted(family_weights.items())
            ),
            "orbit_count_by_repeated_anchor": dict(
                sorted(anchor_orbits.items())
            ),
            "raw_homogeneous_weight_by_repeated_anchor": dict(
                sorted(anchor_weights.items())
            ),
            "orbit_count_by_q_representative": dict(
                sorted(q_orbits.items(), key=lambda item: int(item[0]))
            ),
            "raw_homogeneous_weight_by_q_representative": dict(
                sorted(q_weights.items(), key=lambda item: int(item[0]))
            ),
            "gauge_rank_tail_quotient_dimension_distribution": {
                f"{gauge},{quotient}": count
                for (gauge, quotient), count in sorted(
                    gauge_distribution.items()
                )
            },
        },
        "records": records,
    }
    return artifact, by_signature, by_id


def hom_id_for_signature(serialized, by_signature) -> str:
    record = by_signature.get(signature_key(serialized))
    if record is None:
        raise RuntimeError("source signature is absent from homogeneous census")
    return record["homogeneous_id"]


def index_theory_residuals(
    five_split: dict,
    uu_split: dict,
    by_signature: dict,
) -> dict[str, set[int]]:
    result = {}
    for anchor in five_split["anchors"]:
        for row in anchor["rows"]:
            hom_id = hom_id_for_signature(
                row["signature"],
                by_signature,
            )
            residual = {
                int(item["gauge_coset_index"])
                for item in row["residual_gauge_cosets"]
            }
            if len(residual) != row["theory_residual_coset_count"]:
                raise RuntimeError("five-anchor theory residual count changed")
            result[hom_id] = residual
    for row in uu_split["rows"]:
        hom_id = hom_id_for_signature(
            row["signature"],
            by_signature,
        )
        residual = {
            int(item["gauge_coset_index"])
            for item in row["residual_gauge_cosets"]
        }
        if len(residual) != row[
            "gauge_saturated_T_residual_coset_count"
        ]:
            raise RuntimeError("all-equal theory residual count changed")
        result[hom_id] = residual
    repeated_count = sum(
        record["cubic_family"] == "repeated_pure"
        for record in by_signature.values()
    )
    if len(result) != repeated_count:
        raise RuntimeError("theory split does not cover repeated census")
    return result


def build_tail_screen(
    nonrepeated_tail: dict,
    five_split: dict,
    uu_split: dict,
    repeated_tail: dict,
    homogeneous: dict,
    by_signature: dict,
    by_id: dict,
    sources: dict[str, Path],
) -> tuple[dict, dict[str, dict[str, set[int]]]]:
    categories_by_hom: dict[str, dict[str, set[int]]] = {}

    for row in nonrepeated_tail["rows"]:
        hom_id = hom_id_for_signature(row["signature"], by_signature)
        categories = defaultdict(set)
        for coset in row["tail_gauge_cosets"]:
            categories[coset["category"]].add(
                int(coset["gauge_coset_index"])
            )
        categories_by_hom[hom_id] = dict(categories)

    theory_residuals = index_theory_residuals(
        five_split,
        uu_split,
        by_signature,
    )
    downstream = {}
    for row in repeated_tail["rows"]:
        hom_id = hom_id_for_signature(row["signature"], by_signature)
        categories = defaultdict(set)
        for coset in row["cosets"]:
            categories[coset["category"]].add(
                int(coset["theory_source_gauge_coset_index"])
            )
            expected_weight = by_id[hom_id][
                "raw_weight_per_tail_gauge_coset"
            ]
            if int(coset["raw_weight"]) != expected_weight:
                raise RuntimeError("repeated downstream raw weight changed")
        downstream[hom_id] = dict(categories)

    for hom_id, residual in theory_residuals.items():
        hom = by_id[hom_id]
        universe = set(range(hom["tail_gauge_coset_count"]))
        if not residual <= universe:
            raise RuntimeError("theory residual lies outside tail quotient")
        categories = {
            "characteristic_free_T_split": universe - residual
        }
        downstream_categories = downstream.get(hom_id, {})
        downstream_union = set().union(
            *downstream_categories.values()
        ) if downstream_categories else set()
        if downstream_union != residual:
            raise RuntimeError("downstream screen does not cover theory residual")
        categories.update(downstream_categories)
        categories_by_hom[hom_id] = categories

    if set(categories_by_hom) != set(by_id):
        raise RuntimeError("tail screen does not cover homogeneous census")

    records = []
    category_counts = Counter()
    category_weights = Counter()
    family_counts = defaultdict(Counter)
    anchor_counts = defaultdict(Counter)
    for hom in homogeneous["records"]:
        hom_id = hom["homogeneous_id"]
        categories = categories_by_hom[hom_id]
        universe = set(range(hom["tail_gauge_coset_count"]))
        seen = set()
        serialized_categories = {}
        for category in SCREEN_CATEGORIES:
            values = set(categories.get(category, ()))
            if seen & values:
                raise RuntimeError("tail categories overlap")
            seen.update(values)
            if values:
                serialized_categories[category] = sorted(values)
                category_counts[category] += len(values)
                category_weights[category] += (
                    len(values)
                    * hom["raw_weight_per_tail_gauge_coset"]
                )
                family_counts[hom["cubic_family"]][category] += len(
                    values
                )
                anchor = hom["anchor_name"]
                if anchor is not None:
                    anchor_counts[anchor][category] += len(values)
        if seen != universe:
            raise RuntimeError("tail categories do not exhaust quotient")
        records.append(
            {
                "homogeneous_id": hom_id,
                "tail_gauge_coset_count": len(universe),
                "raw_weight_per_tail_gauge_coset": hom[
                    "raw_weight_per_tail_gauge_coset"
                ],
                "categories": serialized_categories,
            }
        )

    expected_counts = {
        "characteristic_free_T_split": 50_680,
        "path_length_graded": 50,
        "positive_weight": 8_163,
        "quadratic_top_socle": 2_776,
        "residual": 3_507,
    }
    if dict(category_counts) != expected_counts:
        raise RuntimeError(
            f"combined tail category counts changed: {category_counts}"
        )
    if sum(category_counts.values()) != EXPECTED_TAIL_GAUGE_COSETS:
        raise RuntimeError("tail screen total changed")
    total_weight = sum(category_weights.values())
    expected_weight = homogeneous["aggregate"][
        "full_raw_flag_tail_weight"
    ]
    if total_weight != expected_weight:
        raise RuntimeError("tail category raw weights do not exhaust census")

    artifact = {
        "artifact": "dimension19-direct4x2-P6-tail-screen-gf2",
        "status": "exact-before-homogeneous-stabilizer",
        "field": "GF(2)",
        "screen_priority": list(SCREEN_CATEGORIES),
        "scope": (
            "every tail-gauge coset over all 632 homogeneous representatives"
        ),
        "sources": {
            "homogeneous_census": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.json"
            ),
            "generation_programs": [
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-repeated-five-anchor-"
                "split-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-repeated-uu-split-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-nonrepeated-tail-"
                "screen-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-repeated-tail-screen-"
                "gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-compact-artifacts-gf2.py",
            ],
        },
        "aggregate": {
            "homogeneous_orbit_count": len(records),
            "tail_gauge_coset_count": sum(category_counts.values()),
            "screen_category_gauge_cosets": dict(
                sorted(category_counts.items())
            ),
            "screen_category_full_raw_flag_tail_weights": dict(
                sorted(category_weights.items())
            ),
            "full_raw_flag_tail_weight": total_weight,
            "category_counts_by_cubic_family": {
                family: dict(sorted(values.items()))
                for family, values in sorted(family_counts.items())
            },
            "category_counts_by_repeated_anchor": {
                anchor: dict(sorted(values.items()))
                for anchor, values in sorted(anchor_counts.items())
            },
        },
        "records": records,
    }
    return artifact, categories_by_hom


def build_survivors(
    nonrepeated: dict,
    repeated: dict,
    by_signature: dict,
    by_id: dict,
    tail_categories: dict[str, dict[str, set[int]]],
    sources: dict[str, Path],
) -> tuple[dict, dict]:
    pending = []
    excluded = []
    source_artifacts = (
        ("nonrepeated", nonrepeated),
        ("repeated_pure", repeated),
    )
    for source_kind, source in source_artifacts:
        for row in source["rows"]:
            serialized = row["homogeneous_signature"]
            hom_id = hom_id_for_signature(serialized, by_signature)
            hom = by_id[hom_id]
            if int(row["full_group_homogeneous_orbit_size"]) != hom[
                "full_group_homogeneous_orbit_size"
            ]:
                raise RuntimeError("stabilizer homogeneous weight changed")
            for orbit in row["residual_orbit_intersections"]:
                constituents = tuple(
                    int(value)
                    for value in orbit[
                        "constituent_full_orbit_gauge_coset_indices"
                    ]
                )
                residual_constituents = tuple(
                    int(value)
                    for value in orbit[
                        "constituent_input_residual_gauge_coset_indices"
                    ]
                )
                screened_constituents = tuple(
                    int(value)
                    for value in orbit[
                        "constituent_screened_nonresidual_gauge_coset_indices"
                    ]
                )
                if set(residual_constituents) & set(screened_constituents):
                    raise RuntimeError("mixed stabilizer constituents overlap")
                if set(constituents) != (
                    set(residual_constituents)
                    | set(screened_constituents)
                ):
                    raise RuntimeError("stabilizer orbit is not its stated union")
                if not set(residual_constituents) <= tail_categories[
                    hom_id
                ]["residual"]:
                    raise RuntimeError(
                        "stabilizer residual is absent from the tail residual"
                    )
                if set(screened_constituents) & tail_categories[hom_id][
                    "residual"
                ]:
                    raise RuntimeError(
                        "screened stabilizer constituent is still residual"
                    )
                orbit_size = len(constituents)
                if orbit_size != int(orbit["gauge_coset_orbit_size"]):
                    raise RuntimeError("stabilizer orbit size changed")
                tail_stabilizer_order = int(
                    orbit["tail_coset_stabilizer_order"]
                )
                if orbit_size * tail_stabilizer_order != hom[
                    "homogeneous_stabilizer_order"
                ]:
                    raise RuntimeError("tail orbit-stabilizer identity failed")

                status = orbit["saturation_status"]
                if status == (
                    "mixed_orbit_excluded_by_screened_representative"
                ):
                    if not residual_constituents or not screened_constituents:
                        raise RuntimeError("mixed orbit lacks one constituent type")
                    excluded.append(
                        {
                            "source_kind": source_kind,
                            "homogeneous_id": hom_id,
                            "anchor_name": hom["anchor_name"],
                            "canonical_gauge_coset_index": int(
                                orbit[
                                    "canonical_full_orbit_gauge_coset_index"
                                ]
                            ),
                            "constituent_gauge_coset_indices": list(
                                constituents
                            ),
                            "residual_constituent_gauge_coset_indices": list(
                                residual_constituents
                            ),
                            "screened_constituent_gauge_coset_indices": list(
                                screened_constituents
                            ),
                            "gauge_coset_orbit_size": orbit_size,
                            "tail_coset_stabilizer_order": (
                                tail_stabilizer_order
                            ),
                        }
                    )
                    continue
                if status != "wholly_residual_stabilizer_orbit":
                    raise RuntimeError("unknown stabilizer saturation status")
                if set(constituents) != set(
                    residual_constituents
                ):
                    raise RuntimeError("wholly residual orbit is not whole")
                if screened_constituents:
                    raise RuntimeError("wholly residual orbit has screened point")
                gauge_size = 1 << hom["arrow_gauge_rank"]
                filtered_weight = (
                    orbit_size
                    * hom["full_group_homogeneous_orbit_size"]
                )
                semidirect_size = orbit_size * gauge_size
                raw_weight = filtered_weight * gauge_size
                if filtered_weight != int(
                    orbit["full_filtered_gauge_coset_pair_orbit_size"]
                ):
                    raise RuntimeError("survivor filtered weight changed")
                if semidirect_size != int(
                    orbit["full_semidirect_raw_tail_orbit_size"]
                ):
                    raise RuntimeError("survivor semidirect size changed")
                if raw_weight != int(
                    orbit["full_raw_flag_tail_weight"]
                ):
                    raise RuntimeError("survivor raw weight changed")
                pending.append(
                    {
                        "source_kind": source_kind,
                        "homogeneous_id": hom_id,
                        "anchor_name": hom["anchor_name"],
                        "canonical_gauge_coset_index": int(
                            orbit[
                                "canonical_full_orbit_gauge_coset_index"
                            ]
                        ),
                        "canonical_tail_bits": int(
                            orbit[
                                "canonical_full_orbit_tail_bits"
                            ]
                        ),
                        "constituent_gauge_coset_indices": list(
                            constituents
                        ),
                        "gauge_coset_orbit_size": orbit_size,
                        "tail_coset_stabilizer_order": tail_stabilizer_order,
                        "full_semidirect_raw_tail_orbit_size": (
                            semidirect_size
                        ),
                        "full_filtered_gauge_coset_pair_orbit_size": (
                            filtered_weight
                        ),
                        "full_raw_flag_tail_weight": raw_weight,
                    }
                )

    excluded.sort(
        key=lambda row: (
            row["source_kind"],
            row["homogeneous_id"],
            row["canonical_gauge_coset_index"],
        )
    )
    excluded_records = [
        {"mixed_orbit_id": f"M{index:04d}", **row}
        for index, row in enumerate(excluded, start=1)
    ]
    pending.sort(
        key=lambda row: (
            row["source_kind"],
            row["homogeneous_id"],
            row["canonical_gauge_coset_index"],
        )
    )
    records = []
    by_key = {}
    for index, row in enumerate(pending, start=1):
        record = {
            "survivor_id": f"S{index:04d}",
            **row,
        }
        key = (
            record["homogeneous_id"],
            record["canonical_gauge_coset_index"],
        )
        if key in by_key:
            raise RuntimeError("survivor key is duplicated")
        records.append(record)
        by_key[key] = record

    if len(records) != EXPECTED_FINAL_SURVIVORS:
        raise RuntimeError("combined survivor count changed")
    constituent_count = sum(
        row["gauge_coset_orbit_size"] for row in records
    )
    if constituent_count != EXPECTED_SURVIVING_RESIDUAL_COSETS:
        raise RuntimeError("combined surviving residual cosets changed")
    excluded_residual_count = sum(
        len(row["residual_constituent_gauge_coset_indices"])
        for row in excluded_records
    )
    screened_partner_count = sum(
        len(row["screened_constituent_gauge_coset_indices"])
        for row in excluded_records
    )
    if (
        len(excluded_records),
        excluded_residual_count,
        screened_partner_count,
        excluded_residual_count + constituent_count,
    ) != (612, 1_907, 1_381, 3_507):
        raise RuntimeError("combined mixed-orbit saturation totals changed")
    raw_weight = sum(
        row["full_raw_flag_tail_weight"] for row in records
    )
    if raw_weight != EXPECTED_SURVIVING_RAW_WEIGHT:
        raise RuntimeError("combined survivor raw weight changed")
    filtered_weight = sum(
        row["full_filtered_gauge_coset_pair_orbit_size"]
        for row in records
    )
    semidirect_size = sum(
        row["full_semidirect_raw_tail_orbit_size"] for row in records
    )

    by_source = {}
    for source_kind in ("nonrepeated", "repeated_pure"):
        selected = [
            row for row in records
            if row["source_kind"] == source_kind
        ]
        by_source[source_kind] = {
            "survivor_orbit_count": len(selected),
            "constituent_residual_gauge_coset_count": sum(
                row["gauge_coset_orbit_size"] for row in selected
            ),
            "full_filtered_gauge_coset_pair_orbit_size_sum": sum(
                row["full_filtered_gauge_coset_pair_orbit_size"]
                for row in selected
            ),
            "full_semidirect_raw_tail_orbit_size_sum": sum(
                row["full_semidirect_raw_tail_orbit_size"]
                for row in selected
            ),
            "full_raw_flag_tail_weight_sum": sum(
                row["full_raw_flag_tail_weight"] for row in selected
            ),
        }
    by_anchor = {}
    for anchor in ("uN", "Nu", "span3", "uu"):
        selected = [row for row in records if row["anchor_name"] == anchor]
        by_anchor[anchor] = {
            "survivor_orbit_count": len(selected),
            "constituent_residual_gauge_coset_count": sum(
                row["gauge_coset_orbit_size"] for row in selected
            ),
            "full_raw_flag_tail_weight_sum": sum(
                row["full_raw_flag_tail_weight"] for row in selected
            ),
        }

    artifact = {
        "artifact": "dimension19-direct4x2-P6-stabilizer-survivors-gf2",
        "status": "exact",
        "field": "GF(2)",
        "scope": (
            "all homogeneous-stabilizer orbits intersecting the combined "
            "tail-screen residual"
        ),
        "sources": {
            "homogeneous_census": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.json"
            ),
            "tail_screen": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-tail-screen-gf2.json"
            ),
            "generation_programs": [
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-nonrepeated-"
                "stabilizer-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-repeated-stabilizer-"
                "gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-compact-artifacts-gf2.py",
            ],
        },
        "aggregate": {
            "input_residual_gauge_coset_count_before_stabilizer": (
                excluded_residual_count + constituent_count
            ),
            "full_orbits_intersecting_input_residual": (
                len(excluded_records) + len(records)
            ),
            "mixed_orbit_count_excluded_by_saturation": len(
                excluded_records
            ),
            "input_residual_cosets_in_mixed_excluded_orbits": (
                excluded_residual_count
            ),
            "screened_nonresidual_cosets_in_mixed_orbits": (
                screened_partner_count
            ),
            "survivor_orbit_count": len(records),
            "constituent_residual_gauge_coset_count": constituent_count,
            "full_filtered_gauge_coset_pair_orbit_size_sum": (
                filtered_weight
            ),
            "full_semidirect_raw_tail_orbit_size_sum": semidirect_size,
            "full_raw_flag_tail_weight_sum": raw_weight,
            "by_source_kind": by_source,
            "by_repeated_anchor": by_anchor,
        },
        "mixed_exclusions": excluded_records,
        "records": records,
    }
    return artifact, by_key


def simple_witness(side: str, record: dict) -> dict:
    if record["status"] != "simple_cycle_certified":
        raise RuntimeError("selected simple witness is not certified")
    if not record["cycle"]:
        raise RuntimeError("simple witness lacks a cycle")
    if not record["witness_edges"] or any(
        not edge["direct_summand_edge_reverified"]
        for edge in record["witness_edges"]
    ):
        raise RuntimeError("simple witness edge was not reverified")
    return {
        "kind": "simple_syzygy_cycle",
        "side": side,
        "cycle": record["cycle"],
        "depth_bound": int(record["depth_bound"]),
        "adjacency": record["adjacency"],
        "witness_edges": record["witness_edges"],
    }


def generic_witness(side: str, record: dict) -> dict:
    if record["status"] != "cycle_certified":
        raise RuntimeError("selected generic witness is not certified")
    if not record["cycle"]:
        raise RuntimeError("generic witness lacks a cycle")
    if not record[
        "cycle_edges_reverified_as_direct_summands"
    ] or not record[
        "access_and_cycle_edges_reverified_as_direct_summands"
    ]:
        raise RuntimeError("generic witness edge was not reverified")
    return {
        "kind": "indecomposable_syzygy_summand_cycle",
        "side": side,
        "root_simple_nodes": record["root_simple_nodes"],
        "nodes": record["nodes"],
        "edges": record["edges"],
        "access_path_from_simple": record["access_path_from_simple"],
        "cycle": record["cycle"],
        "cycle_length": int(record["cycle_length"]),
        "cycle_edges_reverified_as_direct_summands": True,
        "access_and_cycle_edges_reverified_as_direct_summands": True,
        "statistics": record["statistics"],
    }


def select_witness(record: dict) -> dict:
    direct_simple = record.get("direct_simple")
    opposite_simple = record.get("opposite_simple")
    direct_generic = record.get("direct_generic")
    opposite_generic = record.get("opposite_generic")
    if direct_simple and direct_simple["status"] == "simple_cycle_certified":
        return simple_witness("direct", direct_simple)
    if (
        opposite_simple
        and opposite_simple["status"] == "simple_cycle_certified"
    ):
        return simple_witness("opposite", opposite_simple)
    if direct_generic and direct_generic["status"] == "cycle_certified":
        return generic_witness("direct", direct_generic)
    if opposite_generic and opposite_generic["status"] == "cycle_certified":
        return generic_witness("opposite", opposite_generic)
    raise RuntimeError("QPA record lacks a certified cycle")


def normalized_relation_components(value) -> list:
    return [
        [
            [int(start), int(degree), int(bits)]
            for start, degree, bits in relation
        ]
        for relation in value
    ]


def reconstruct_relation_components(
    homogeneous: dict,
    tail_bits: int,
) -> list:
    signature = deserialize_signature(homogeneous["signature"])
    full_signature = (CONTEXT.h1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    return normalized_relation_components(
        gf2_filtered_relation_components(
            minimal,
            slots,
            tail_bits,
        )
    )


def build_cycle_certificate(
    nonrepeated: dict,
    repeated: dict,
    by_signature: dict,
    by_id: dict,
    survivor_by_key: dict,
    sources: dict[str, Path],
) -> dict:
    records = []
    used_survivors = set()
    witness_distribution = Counter()
    simple_availability = Counter()
    generic_invocations = 0
    source_records = (
        ("nonrepeated", nonrepeated["records"]),
        ("repeated_pure", repeated["records"]),
    )
    expected_structure = {
        "admissible": True,
        "dimension": 19,
        "loewy_length": 5,
        "qpa_cartan": [[4, 7], [3, 5]],
        "radical_layer_profile": [
            [4, 2],
            [2, 3],
            [3, 1],
            [1, 1],
            [0, 0],
        ],
        "repository_cartan": [[4, 3], [7, 5]],
    }
    for source_kind, qpa_records in source_records:
        for qpa_record in qpa_records:
            if qpa_record["status"] != (
                "infinite_global_dimension_certified"
            ):
                raise RuntimeError("QPA record is not certified")
            hom_id = hom_id_for_signature(
                qpa_record["homogeneous_signature"],
                by_signature,
            )
            orbit = qpa_record["stabilizer_orbit"]
            key = (
                hom_id,
                int(
                    orbit[
                        "canonical_full_orbit_gauge_coset_index"
                    ]
                ),
            )
            survivor = survivor_by_key.get(key)
            if survivor is None:
                raise RuntimeError("QPA record is absent from survivors")
            if survivor["survivor_id"] in used_survivors:
                raise RuntimeError("QPA survivor is duplicated")
            used_survivors.add(survivor["survivor_id"])
            if source_kind != survivor["source_kind"]:
                raise RuntimeError("QPA source family changed")
            if int(qpa_record["gauge_coset_index"]) != survivor[
                "canonical_gauge_coset_index"
            ]:
                raise RuntimeError("QPA gauge-coset linkage changed")
            if int(qpa_record["canonical_tail_bits"]) != survivor[
                "canonical_tail_bits"
            ]:
                raise RuntimeError("QPA canonical tail linkage changed")
            if qpa_record["structure"] != expected_structure:
                raise RuntimeError("QPA structure changed")
            source_components = normalized_relation_components(
                qpa_record["relation_components"]
            )
            reconstructed_components = reconstruct_relation_components(
                by_id[hom_id],
                survivor["canonical_tail_bits"],
            )
            if source_components != reconstructed_components:
                raise RuntimeError("QPA relation linkage failed")
            witness = select_witness(qpa_record)
            witness_distribution[
                f"{witness['kind']}|{witness['side']}"
            ] += 1
            direct_simple = qpa_record.get("direct_simple") or {}
            opposite_simple = qpa_record.get("opposite_simple") or {}
            direct_hit = direct_simple.get("status") == (
                "simple_cycle_certified"
            )
            opposite_hit = opposite_simple.get("status") == (
                "simple_cycle_certified"
            )
            simple_availability["direct"] += int(direct_hit)
            simple_availability["opposite"] += int(opposite_hit)
            simple_availability["both"] += int(direct_hit and opposite_hit)
            generic_invocations += int(qpa_record.get("direct_generic") is not None)
            generic_invocations += int(
                qpa_record.get("opposite_generic") is not None
            )
            records.append(
                {
                    "survivor_id": survivor["survivor_id"],
                    "homogeneous_id": hom_id,
                    "source_kind": source_kind,
                    "canonical_gauge_coset_index": survivor[
                        "canonical_gauge_coset_index"
                    ],
                    "canonical_tail_bits": survivor[
                        "canonical_tail_bits"
                    ],
                    "full_raw_flag_tail_weight": survivor[
                        "full_raw_flag_tail_weight"
                    ],
                    "relation_components": source_components,
                    "witness": witness,
                    "status": "infinite_global_dimension_certified",
                }
            )

    records.sort(key=lambda row: row["survivor_id"])
    if len(records) != EXPECTED_FINAL_SURVIVORS:
        raise RuntimeError("combined QPA certificate count changed")
    if used_survivors != {
        row["survivor_id"] for row in survivor_by_key.values()
    }:
        raise RuntimeError("QPA certificate does not cover every survivor")
    expected_witness_distribution = {
        "indecomposable_syzygy_summand_cycle|direct": 65,
        "simple_syzygy_cycle|direct": 360,
        "simple_syzygy_cycle|opposite": 17,
    }
    if dict(witness_distribution) != expected_witness_distribution:
        raise RuntimeError("combined QPA witness distribution changed")
    if dict(simple_availability) != {
        "direct": 360,
        "opposite": 322,
        "both": 305,
    }:
        raise RuntimeError("combined simple-cycle availability changed")
    if generic_invocations != 65:
        raise RuntimeError("combined generic-search count changed")
    raw_weight = sum(
        row["full_raw_flag_tail_weight"] for row in records
    )
    if raw_weight != EXPECTED_SURVIVING_RAW_WEIGHT:
        raise RuntimeError("QPA certificate raw weight changed")

    common_engine = {
        "interface": repeated["engine"]["interface"],
        "package": repeated["engine"]["package"],
        "python": repeated["engine"]["python"],
    }
    for source in (nonrepeated, repeated):
        for key, value in common_engine.items():
            if source["engine"][key] != value:
                raise RuntimeError("QPA engine metadata changed")
        if source["module_side"] != "right":
            raise RuntimeError("QPA module side changed")
        if source["path_product_convention"] != "left to right":
            raise RuntimeError("QPA path convention changed")

    return {
        "artifact": "dimension19-direct4x2-P6-qpa-cycle-certificate-gf2",
        "status": "exact_qpa_closure_of_all_stabilizer_survivors",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "engine": common_engine,
        "module_side": "right",
        "path_product_convention": "left to right",
        "relation_encoding": (
            "[start vertex, path degree, GF(2) path-support bitset], "
            "with lexicographically ordered alternating paths"
        ),
        "expected_structure": expected_structure,
        "generic_search_bounds": {
            "max_nodes": 64,
            "max_expansions": 64,
        },
        "sources": {
            "homogeneous_census": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.json"
            ),
            "stabilizer_classification": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-stabilizer-gf2.json"
            ),
            "generation_programs": [
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-nonrepeated-qpa-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-repeated-qpa-gf2.py",
                "experiments/cartan-determinant-counterexample/"
                "rank-two-dimension19-direct-4x2-p6-compact-artifacts-gf2.py",
            ],
        },
        "aggregate": {
            "certified_presentation_count": len(records),
            "status_counts": {
                "infinite_global_dimension_certified": len(records)
            },
            "selected_witness_distribution": dict(
                sorted(witness_distribution.items())
            ),
            "simple_cycle_availability": dict(
                sorted(simple_availability.items())
            ),
            "generic_searches_invoked": generic_invocations,
            "covered_full_raw_flag_tail_weight": raw_weight,
        },
        "records": records,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    for name, default in DEFAULTS.items():
        parser.add_argument(
            f"--{name.replace('_', '-')}",
            type=Path,
            default=Path(default),
        )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("data/cartan-determinant-counterexample"),
    )
    return parser.parse_args()


def main():
    args = parse_args()
    sources = {
        name: resolve(getattr(args, name))
        for name in DEFAULTS
    }
    output_dir = resolve(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    loaded = {name: load(path) for name, path in sources.items()}

    homogeneous, by_signature, by_id = build_homogeneous(
        loaded["nonrepeated_homogeneous"],
        loaded["five_homogeneous"],
        loaded["uu_homogeneous"],
        sources,
    )
    tail_screen, tail_categories = build_tail_screen(
        loaded["nonrepeated_tail"],
        loaded["five_split"],
        loaded["uu_split"],
        loaded["repeated_tail"],
        homogeneous,
        by_signature,
        by_id,
        sources,
    )
    survivors, survivor_by_key = build_survivors(
        loaded["nonrepeated_stabilizer"],
        loaded["repeated_stabilizer"],
        by_signature,
        by_id,
        tail_categories,
        sources,
    )
    cycles = build_cycle_certificate(
        loaded["nonrepeated_qpa"],
        loaded["repeated_qpa"],
        by_signature,
        by_id,
        survivor_by_key,
        sources,
    )

    outputs = {
        "homogeneous": (
            output_dir
            / "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.json",
            homogeneous,
        ),
        "tail_screen": (
            output_dir
            / "rank-two-dimension19-direct-4x2-p6-tail-screen-gf2.json",
            tail_screen,
        ),
        "stabilizer_survivors": (
            output_dir
            / "rank-two-dimension19-direct-4x2-p6-stabilizer-gf2.json",
            survivors,
        ),
        "qpa_cycles": (
            output_dir
            / "rank-two-dimension19-direct-4x2-p6-cycle-certificate-gf2.json",
            cycles,
        ),
    }
    for _name, (path, value) in outputs.items():
        dump(path, value)

    # Reload the compact files and check their cross-layer primary keys.
    reloaded = {
        name: load(path)
        for name, (path, _value) in outputs.items()
    }
    hom_ids = {
        row["homogeneous_id"]
        for row in reloaded["homogeneous"]["records"]
    }
    if {
        row["homogeneous_id"]
        for row in reloaded["tail_screen"]["records"]
    } != hom_ids:
        raise RuntimeError("compact tail screen lost a homogeneous record")
    survivor_ids = {
        row["survivor_id"]
        for row in reloaded["stabilizer_survivors"]["records"]
    }
    if {
        row["survivor_id"]
        for row in reloaded["qpa_cycles"]["records"]
    } != survivor_ids:
        raise RuntimeError("compact QPA certificate lost a survivor")
    if any(
        row["homogeneous_id"] not in hom_ids
        for row in reloaded["stabilizer_survivors"]["records"]
    ):
        raise RuntimeError("compact survivor has a missing homogeneous key")

    summary = {
        "homogeneous_orbit_count": homogeneous["aggregate"][
            "homogeneous_orbit_count"
        ],
        "raw_homogeneous_flag_count": homogeneous["aggregate"][
            "raw_homogeneous_flag_count"
        ],
        "tail_gauge_coset_count": tail_screen["aggregate"][
            "tail_gauge_coset_count"
        ],
        "tail_screen_categories": tail_screen["aggregate"][
            "screen_category_gauge_cosets"
        ],
        "stabilizer_survivor_count": survivors["aggregate"][
            "survivor_orbit_count"
        ],
        "surviving_residual_gauge_coset_count": survivors["aggregate"][
            "constituent_residual_gauge_coset_count"
        ],
        "surviving_full_raw_flag_tail_weight": survivors["aggregate"][
            "full_raw_flag_tail_weight_sum"
        ],
        "qpa_certificate_count": cycles["aggregate"][
            "certified_presentation_count"
        ],
        "qpa_witness_distribution": cycles["aggregate"][
            "selected_witness_distribution"
        ],
        "outputs": {
            name: {
                "path": relative(path),
                "bytes": path.stat().st_size,
            }
            for name, (path, _value) in outputs.items()
        },
    }
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
