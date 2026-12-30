#!/usr/bin/env python3
"""Verify the linked direct-(4,2) P6 closure certificate over GF(2)."""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from collections import Counter, defaultdict
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
)
from lib.syzygy_cycles_qpa import (  # noqa: E402
    find_syzygy_summand_cycle,
    root_simple_syzygy_cycle_screen,
)


DATA = ROOT / "data" / "cartan-determinant-counterexample"
DEFAULT_HOMOGENEOUS = (
    DATA / "rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.json"
)
DEFAULT_TAIL_SCREEN = (
    DATA / "rank-two-dimension19-direct-4x2-p6-tail-screen-gf2.json"
)
DEFAULT_STABILIZER = (
    DATA / "rank-two-dimension19-direct-4x2-p6-stabilizer-gf2.json"
)
DEFAULT_CERTIFICATE = (
    DATA / "rank-two-dimension19-direct-4x2-p6-cycle-certificate-gf2.json"
)

ARROWS = (4, 2)
NAMES = (("a", "b", "c", "d"), ("x", "y"))
H1 = ((1, 2, 4, 8), (1, 2))
ZERO = ((), ())
GROUP_ORDER = 120_960
RAW_TAIL_DIMENSION = 11
EXPECTED_TAIL_CATEGORIES = {
    "characteristic_free_T_split": 50_680,
    "path_length_graded": 50,
    "positive_weight": 8_163,
    "quadratic_top_socle": 2_776,
    "residual": 3_507,
}
EXPECTED_STABILIZER = {
    "input_residual_gauge_coset_count_before_stabilizer": 3_507,
    "full_orbits_intersecting_input_residual": 1_054,
    "mixed_orbit_count_excluded_by_saturation": 612,
    "input_residual_cosets_in_mixed_excluded_orbits": 1_907,
    "screened_nonresidual_cosets_in_mixed_orbits": 1_381,
    "survivor_orbit_count": 442,
    "constituent_residual_gauge_coset_count": 1_600,
    "full_raw_flag_tail_weight_sum": 718_986_240,
}
EXPECTED_WITNESSES = {
    "indecomposable_syzygy_summand_cycle|direct": 65,
    "simple_syzygy_cycle|direct": 360,
    "simple_syzygy_cycle|opposite": 17,
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def deserialize_signature(serialized):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in serialized
    )


def normalize_relation_components(value) -> list:
    return [
        [
            [int(start), int(degree), int(bits)]
            for start, degree, bits in relation
        ]
        for relation in value
    ]


def check_homogeneous(artifact: dict) -> dict[str, dict]:
    if artifact["field"] != "GF(2)" or artifact["profile_index"] != 6:
        raise RuntimeError("wrong homogeneous field or profile")
    records = artifact["records"]
    if len(records) != 632:
        raise RuntimeError("homogeneous census does not have 632 records")
    by_id = {row["homogeneous_id"]: row for row in records}
    if len(by_id) != len(records):
        raise RuntimeError("homogeneous IDs are duplicated")
    signatures = {
        deserialize_signature(row["signature"])
        for row in records
    }
    if len(signatures) != len(records):
        raise RuntimeError("homogeneous signatures are duplicated")

    raw_flags = 0
    tail_cosets = 0
    raw_weight = 0
    family_counts: Counter[str] = Counter()
    for row in records:
        orbit_size = int(row["full_group_homogeneous_orbit_size"])
        stabilizer_order = int(row["homogeneous_stabilizer_order"])
        gauge_rank = int(row["arrow_gauge_rank"])
        quotient_dimension = int(row["tail_quotient_dimension"])
        if orbit_size * stabilizer_order != GROUP_ORDER:
            raise RuntimeError("homogeneous orbit-stabilizer identity failed")
        if gauge_rank + quotient_dimension != RAW_TAIL_DIMENSION:
            raise RuntimeError("tail gauge and quotient dimensions changed")
        cosets = 1 << quotient_dimension
        weight_per_coset = orbit_size * (1 << gauge_rank)
        if row["tail_gauge_coset_count"] != cosets:
            raise RuntimeError("stored tail-coset count changed")
        if row["raw_weight_per_tail_gauge_coset"] != weight_per_coset:
            raise RuntimeError("stored tail-coset raw weight changed")
        if row["full_raw_flag_tail_weight"] != orbit_size * (1 << 11):
            raise RuntimeError("stored homogeneous raw-tail weight changed")
        raw_flags += orbit_size
        tail_cosets += cosets
        raw_weight += row["full_raw_flag_tail_weight"]
        family_counts[row["cubic_family"]] += 1

    aggregate = artifact["aggregate"]
    expected = {
        "homogeneous_orbit_count": 632,
        "raw_homogeneous_flag_count": 6_668_865,
        "tail_gauge_coset_count": 65_176,
        "full_raw_flag_tail_weight": 13_657_835_520,
    }
    actual = {
        "homogeneous_orbit_count": len(records),
        "raw_homogeneous_flag_count": raw_flags,
        "tail_gauge_coset_count": tail_cosets,
        "full_raw_flag_tail_weight": raw_weight,
    }
    if actual != expected:
        raise RuntimeError(f"homogeneous totals changed: {actual}")
    for key, value in expected.items():
        if aggregate.get(key) != value:
            raise RuntimeError(f"stored homogeneous aggregate {key} changed")
    if family_counts != Counter({"repeated_pure": 585, "nonrepeated": 47}):
        raise RuntimeError("homogeneous cubic-family counts changed")
    return by_id


def check_tail_screen(
    artifact: dict,
    homogeneous: dict[str, dict],
) -> dict[str, set[int]]:
    if artifact["field"] != "GF(2)":
        raise RuntimeError("tail screen has the wrong field")
    rows = {row["homogeneous_id"]: row for row in artifact["records"]}
    if set(rows) != set(homogeneous) or len(rows) != len(artifact["records"]):
        raise RuntimeError("tail screen does not link bijectively to census")

    counts: Counter[str] = Counter()
    weights: Counter[str] = Counter()
    residuals = {}
    for hom_id, row in rows.items():
        hom = homogeneous[hom_id]
        universe = set(range(hom["tail_gauge_coset_count"]))
        seen: set[int] = set()
        for category, values in row["categories"].items():
            value_set = {int(value) for value in values}
            if seen & value_set:
                raise RuntimeError("tail-screen categories overlap")
            seen |= value_set
            counts[category] += len(value_set)
            weights[category] += (
                len(value_set)
                * hom["raw_weight_per_tail_gauge_coset"]
            )
        if seen != universe:
            raise RuntimeError(f"tail screen does not cover {hom_id}")
        if row["tail_gauge_coset_count"] != len(universe):
            raise RuntimeError("tail-screen row count changed")
        if row["raw_weight_per_tail_gauge_coset"] != hom[
            "raw_weight_per_tail_gauge_coset"
        ]:
            raise RuntimeError("tail-screen row raw weight changed")
        residuals[hom_id] = {
            int(value)
            for value in row["categories"].get("residual", ())
        }

    if dict(counts) != EXPECTED_TAIL_CATEGORIES:
        raise RuntimeError(f"tail category totals changed: {dict(counts)}")
    aggregate = artifact["aggregate"]
    if aggregate["screen_category_gauge_cosets"] != EXPECTED_TAIL_CATEGORIES:
        raise RuntimeError("stored tail-screen aggregate changed")
    if sum(weights.values()) != 13_657_835_520:
        raise RuntimeError("tail category weights do not exhaust raw scope")
    if (
        aggregate["screen_category_full_raw_flag_tail_weights"]
        != dict(weights)
    ):
        raise RuntimeError("stored tail category weights changed")
    return residuals


def tail_context(homogeneous: dict, cache: dict[str, dict]) -> dict:
    hom_id = homogeneous["homogeneous_id"]
    if hom_id in cache:
        return cache[hom_id]
    signature = deserialize_signature(homogeneous["signature"])
    full_signature = (H1, *signature, ZERO)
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
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge,
    )
    if len(slots) != 11:
        raise RuntimeError("reconstructed P6 tail dimension changed")
    if (
        len(gauge) != homogeneous["arrow_gauge_rank"]
        or len(quotient) != homogeneous["tail_quotient_dimension"]
    ):
        raise RuntimeError("reconstructed P6 tail quotient changed")
    answer = {
        "minimal": minimal,
        "slots": slots,
        "quotient": quotient,
    }
    cache[hom_id] = answer
    return answer


def check_stabilizer(
    artifact: dict,
    homogeneous: dict[str, dict],
    residuals: dict[str, set[int]],
    context_cache: dict[str, dict],
) -> dict[str, dict]:
    aggregate = artifact["aggregate"]
    for key, expected in EXPECTED_STABILIZER.items():
        if aggregate.get(key) != expected:
            raise RuntimeError(
                f"stored stabilizer aggregate {key}={aggregate.get(key)!r}, "
                f"expected {expected!r}"
            )

    seen_by_hom: dict[str, set[int]] = defaultdict(set)
    for row in artifact["mixed_exclusions"]:
        hom_id = row["homogeneous_id"]
        hom = homogeneous[hom_id]
        full = {int(value) for value in row["constituent_gauge_coset_indices"]}
        residual = {
            int(value)
            for value in row["residual_constituent_gauge_coset_indices"]
        }
        screened = {
            int(value)
            for value in row["screened_constituent_gauge_coset_indices"]
        }
        if not residual or not screened or residual & screened:
            raise RuntimeError("invalid mixed stabilizer orbit")
        if full != residual | screened:
            raise RuntimeError("mixed stabilizer orbit is not its stated union")
        if not residual <= residuals[hom_id] or screened & residuals[hom_id]:
            raise RuntimeError("mixed stabilizer categories do not link")
        if seen_by_hom[hom_id] & residual:
            raise RuntimeError("mixed residual constituents overlap")
        seen_by_hom[hom_id] |= residual
        if (
            len(full) != row["gauge_coset_orbit_size"]
            or len(full) * row["tail_coset_stabilizer_order"]
            != hom["homogeneous_stabilizer_order"]
        ):
            raise RuntimeError("mixed tail orbit-stabilizer identity failed")
        if row["canonical_gauge_coset_index"] != min(full):
            raise RuntimeError("mixed stabilizer canonical coset changed")

    survivors = {}
    for row in artifact["records"]:
        survivor_id = row["survivor_id"]
        if survivor_id in survivors:
            raise RuntimeError("survivor ID is duplicated")
        hom_id = row["homogeneous_id"]
        hom = homogeneous[hom_id]
        constituents = {
            int(value) for value in row["constituent_gauge_coset_indices"]
        }
        if not constituents <= residuals[hom_id]:
            raise RuntimeError("survivor is absent from tail residual")
        if seen_by_hom[hom_id] & constituents:
            raise RuntimeError("stabilizer residual intersections overlap")
        seen_by_hom[hom_id] |= constituents
        if (
            len(constituents) != row["gauge_coset_orbit_size"]
            or len(constituents) * row["tail_coset_stabilizer_order"]
            != hom["homogeneous_stabilizer_order"]
        ):
            raise RuntimeError("survivor tail orbit-stabilizer identity failed")
        canonical = row["canonical_gauge_coset_index"]
        if canonical != min(constituents):
            raise RuntimeError("survivor canonical coset changed")
        context = tail_context(hom, context_cache)
        tail_bits = gf2_apply_linear_map(context["quotient"], canonical)
        if tail_bits != row["canonical_tail_bits"]:
            raise RuntimeError("survivor canonical tail linkage changed")
        expected_raw_weight = (
            len(constituents)
            * hom["raw_weight_per_tail_gauge_coset"]
        )
        if row["full_raw_flag_tail_weight"] != expected_raw_weight:
            raise RuntimeError("survivor raw weight changed")
        survivors[survivor_id] = row

    for hom_id, expected in residuals.items():
        if seen_by_hom.get(hom_id, set()) != expected:
            raise RuntimeError(
                f"stabilizer does not partition the residual on {hom_id}"
            )
    if len(artifact["mixed_exclusions"]) != 612 or len(survivors) != 442:
        raise RuntimeError("stabilizer orbit counts changed")
    return survivors


def check_cycle_linkage(
    artifact: dict,
    survivors: dict[str, dict],
) -> list[dict]:
    if artifact["field"] != "GF(2)" or artifact["module_side"] != "right":
        raise RuntimeError("cycle certificate conventions changed")
    if artifact["path_product_convention"] != "left to right":
        raise RuntimeError("cycle path convention changed")
    records = artifact["records"]
    by_id = {row["survivor_id"]: row for row in records}
    if set(by_id) != set(survivors) or len(by_id) != len(records):
        raise RuntimeError("cycle certificate does not link to survivors")
    distribution: Counter[str] = Counter()
    raw_weight = 0
    for survivor_id, row in by_id.items():
        survivor = survivors[survivor_id]
        for key in (
            "homogeneous_id",
            "canonical_gauge_coset_index",
            "canonical_tail_bits",
            "full_raw_flag_tail_weight",
        ):
            if row[key] != survivor[key]:
                raise RuntimeError(f"cycle/stabilizer linkage changed at {key}")
        witness = row["witness"]
        distribution[f"{witness['kind']}|{witness['side']}"] += 1
        raw_weight += row["full_raw_flag_tail_weight"]
    if dict(distribution) != EXPECTED_WITNESSES:
        raise RuntimeError(f"cycle witness distribution changed: {distribution}")
    if raw_weight != 718_986_240:
        raise RuntimeError("cycle certificate raw coverage changed")
    aggregate = artifact["aggregate"]
    if (
        aggregate["certified_presentation_count"] != 442
        or aggregate["selected_witness_distribution"] != EXPECTED_WITNESSES
        or aggregate["covered_full_raw_flag_tail_weight"] != raw_weight
    ):
        raise RuntimeError("stored cycle aggregate changed")
    return records


def check_structure(quotient) -> dict:
    qpa_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    actual = {
        "admissible": bool(quotient.is_admissible),
        "dimension": int(quotient.dimension()),
        "loewy_length": int(quotient.loewy_length),
        "qpa_cartan": qpa_cartan,
        "repository_cartan": [
            list(row) for row in zip(*qpa_cartan, strict=True)
        ],
    }
    expected = {
        "admissible": True,
        "dimension": 19,
        "loewy_length": 5,
        "qpa_cartan": [[4, 7], [3, 5]],
        "repository_cartan": [[4, 3], [7, 5]],
    }
    if actual != expected:
        raise RuntimeError(f"QPA structure changed: {actual}")
    return actual


def verify_qpa_record(
    row: dict,
    homogeneous: dict,
    context_cache: dict[str, dict],
    generic_bounds: dict,
) -> str:
    context = tail_context(homogeneous, context_cache)
    tail_bits = int(row["canonical_tail_bits"])
    reconstructed = normalize_relation_components(
        gf2_filtered_relation_components(
            context["minimal"],
            context["slots"],
            tail_bits,
        )
    )
    if reconstructed != row["relation_components"]:
        raise RuntimeError("stored relation components changed")
    quotient = gf2_filtered_bipartite_qpa_quotient(
        context["minimal"],
        context["slots"],
        tail_bits,
        ARROWS,
        names_by_start=NAMES,
    )
    check_structure(quotient)

    witness = row["witness"]
    algebra = quotient if witness["side"] == "direct" else quotient.opposite()
    if witness["kind"] == "simple_syzygy_cycle":
        replay = root_simple_syzygy_cycle_screen(
            algebra,
            max_depth=int(witness["depth_bound"]),
        )
        if (
            replay["status"] != "cycle_certified"
            or replay["cycle"] != witness["cycle"]
            or replay["adjacency"] != witness["adjacency"]
            or replay["witness_edges"] != witness["witness_edges"]
        ):
            raise RuntimeError("root-simple cycle replay changed")
        return f"simple_syzygy_cycle|{witness['side']}"

    if witness["kind"] != "indecomposable_syzygy_summand_cycle":
        raise RuntimeError("unknown QPA witness kind")
    certificate = find_syzygy_summand_cycle(
        algebra,
        max_nodes=int(generic_bounds["max_nodes"]),
        max_expansions=int(generic_bounds["max_expansions"]),
        include_module_data=False,
    )
    actual = certificate.to_dict()
    if (
        certificate.status != "cycle_certified"
        or certificate.access_path_from_simple is None
        or not certificate.witness_edges_reverified_as_direct_summands
        or not actual[
            "access_and_cycle_edges_reverified_as_direct_summands"
        ]
    ):
        raise RuntimeError("generic syzygy-summand cycle replay failed")
    for key in (
        "root_simple_nodes",
        "nodes",
        "edges",
        "access_path_from_simple",
        "cycle",
        "cycle_length",
        "cycle_edges_reverified_as_direct_summands",
        "access_and_cycle_edges_reverified_as_direct_summands",
        "statistics",
    ):
        if actual[key] != witness[key]:
            raise RuntimeError(f"generic cycle regression changed at {key}")
    return f"indecomposable_syzygy_summand_cycle|{witness['side']}"


def resolve(path: Path) -> Path:
    return (path if path.is_absolute() else ROOT / path).resolve()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--homogeneous", type=Path, default=DEFAULT_HOMOGENEOUS)
    parser.add_argument("--tail-screen", type=Path, default=DEFAULT_TAIL_SCREEN)
    parser.add_argument("--stabilizer", type=Path, default=DEFAULT_STABILIZER)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()

    started = time.monotonic()
    homogeneous_artifact = load_json(resolve(args.homogeneous))
    tail_artifact = load_json(resolve(args.tail_screen))
    stabilizer_artifact = load_json(resolve(args.stabilizer))
    certificate_artifact = load_json(resolve(args.certificate))

    homogeneous = check_homogeneous(homogeneous_artifact)
    residuals = check_tail_screen(tail_artifact, homogeneous)
    context_cache: dict[str, dict] = {}
    survivors = check_stabilizer(
        stabilizer_artifact,
        homogeneous,
        residuals,
        context_cache,
    )
    records = check_cycle_linkage(certificate_artifact, survivors)
    bounds = certificate_artifact["generic_search_bounds"]

    witness_counts: Counter[str] = Counter()
    for index, row in enumerate(records, start=1):
        witness_counts[
            verify_qpa_record(
                row,
                homogeneous[row["homogeneous_id"]],
                context_cache,
                bounds,
            )
        ] += 1
        if index % 50 == 0 or index == len(records):
            print(f"verified {index}/{len(records)} P6 QPA certificates")
    if dict(witness_counts) != EXPECTED_WITNESSES:
        raise RuntimeError("replayed QPA witness distribution changed")

    result = {
        "status": "verified",
        "field": "GF(2)",
        "homogeneous_orbit_count": len(homogeneous),
        "tail_gauge_coset_count": sum(
            row["tail_gauge_coset_count"]
            for row in homogeneous.values()
        ),
        "stabilizer_survivor_count": len(survivors),
        "qpa_certificate_count": len(records),
        "witness_distribution": dict(witness_counts),
        "engine": {
            "interface": "qpa Python binding",
            "package": f"qpa-rust {version('qpa-rust')}",
            "python": platform.python_version(),
        },
        "module_side": "right",
        "path_product_convention": "left to right",
        "elapsed_seconds": time.monotonic() - started,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
