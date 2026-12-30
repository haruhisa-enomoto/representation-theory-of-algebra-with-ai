#!/usr/bin/env python3
"""Build the exact post-action orbit-589 presentation fixture."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from lib.cartan_rank_two.filtered import (
    gf2_component_quadratic_top_socle_certificate,
    gf2_component_relation_socle_recurrence_from_exact_ideal,
)
from lib.cartan_rank_two.filtered_tail_action import (
    filtered_action_components,
    filtered_annihilator_permutation,
    filtered_ideal_class_space,
    gf2_filtered_arrow_action_generators,
)
from lib.cartan_rank_two.filtered_tail_rank import gf2_same_parity_tail_slots
from lib.cartan_rank_two.flag_orbits import (
    GF2BipartiteFlagOrbit,
    gf2_bipartite_identity_element,
    gf2_generated_bipartite_group_elements,
    gf2_gl_generators,
    gf2_transform_bipartite_signature,
)
from lib.cartan_rank_two.flags import gf2_minimal_bipartite_relation_layers
from lib.cartan_rank_two.gf2 import gf2_span
from lib.cartan_rank_two.gradings import gf2_component_grading_certificate
from lib.cartan_rank_two.qpa import gf2_multi_filtered_relation_components


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/cartan-determinant-counterexample"
ARROWS = (3, 2)


def _deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def _all_group_elements():
    identity = gf2_bipartite_identity_element(ARROWS)
    generators = [
        (generator, identity[1]) for generator in gf2_gl_generators(ARROWS[0])
    ]
    generators.extend(
        (identity[0], generator) for generator in gf2_gl_generators(ARROWS[1])
    )
    return gf2_generated_bipartite_group_elements(generators, ARROWS)


def _minimal_generators(stabilizer):
    identity = gf2_bipartite_identity_element(ARROWS)
    generators = []
    generated = {identity}
    for element in sorted(stabilizer):
        if element in generated:
            continue
        generators.append(element)
        generated = set(gf2_generated_bipartite_group_elements(generators, ARROWS))
    if generated != set(stabilizer):
        raise RuntimeError("failed to generate the homogeneous stabilizer")
    return tuple(generators)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    homogeneous = json.loads(
        (DATA / "rank-two-dimension20-p20-gf2-homogeneous.json").read_text()
    )
    pbw = json.loads((DATA / "rank-two-dimension20-p20-gf2-pbw.json").read_text())
    structural = json.loads(
        (DATA / "rank-two-dimension20-p20-gf2-structural.json").read_text()
    )
    representative = homogeneous["terminal_representatives"][588]
    signature = _deserialize_signature(representative["signature"])
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
    pbw_row = pbw["rows"][588]
    structural_row = structural["rows"][588]
    if (
        pbw_row.get("homogeneous_orbit") != 589
        or structural_row.get("homogeneous_orbit") != 589
    ):
        raise RuntimeError("the durable orbit-589 sources changed")
    translations = tuple(sorted(gf2_span(pbw_row["gauge_basis"])))
    flat_tails = tuple(
        sorted(
            canonical ^ translation
            for canonical in pbw_row["flat_gauge_representatives"]
            for translation in translations
        )
    )
    space = filtered_ideal_class_space(
        ARROWS,
        minimal,
        slots,
        flat_tails,
        max_degree=5,
        expected_quotient_dimension=20,
    )
    full_group = _all_group_elements()
    stabilizer = tuple(
        element
        for element in full_group
        if gf2_transform_bipartite_signature(signature, element) == signature
    )
    orbit = GF2BipartiteFlagOrbit(
        signature=signature,
        raw_weight=int(representative["orbit_size"]),
        stabilizer_order=int(representative["stabilizer_order"]),
        stabilizer_generators=_minimal_generators(stabilizer),
    )
    generators = gf2_filtered_arrow_action_generators(
        orbit,
        ARROWS,
        max_degree=5,
    )
    permutations = tuple(
        filtered_annihilator_permutation(space, generator.arrow_images)
        for generator in generators
    )
    components = filtered_action_components(space.class_count, permutations)
    tail_to_class = {
        tail: class_index
        for class_index, tails in enumerate(space.equality_classes)
        for tail in tails
    }
    class_to_component = {
        class_index: component_index
        for component_index, component in enumerate(components)
        for class_index in component
    }
    covers_by_component = defaultdict(list)
    categories_by_component = defaultdict(Counter)
    for row in structural_row["cover_rows"]:
        component = class_to_component[tail_to_class[row["canonical_tail"]]]
        covers_by_component[component].append(row["cover_index"])
        categories_by_component[component][row["category"]] += 1

    rows = []
    for component_index, component in enumerate(components):
        covered_tails = tuple(
            tail
            for class_index in component
            for tail in space.equality_classes[class_index]
        )
        representative_tail = min(covered_tails)
        representative_class = tail_to_class[representative_tail]
        relations = gf2_multi_filtered_relation_components(
            minimal,
            slots,
            representative_tail,
        )
        grading = gf2_component_grading_certificate(relations, ARROWS)
        closure = None
        if grading.positive_weight is not None:
            closure = "positive-grading"
        else:
            quadratic = gf2_component_quadratic_top_socle_certificate(
                relations,
                ARROWS,
            )
            if quadratic.has_recurrence:
                closure = "quadratic-top-socle"
            else:
                relation_socle = (
                    gf2_component_relation_socle_recurrence_from_exact_ideal(
                        relations,
                        ARROWS,
                        loewy_length=6,
                        truncated_ideal_basis=space.ideal_signatures[
                            representative_class
                        ],
                        truncated_ideal_annihilator=(
                            space.annihilator_signatures[representative_class]
                        ),
                    )
                )
                if relation_socle.closes_prescribed_profile:
                    closure = "minimal-relation-socle"
        rows.append(
            {
                "filtered_action_component": component_index,
                "ideal_class_count": len(component),
                "covered_flat_tail_assignments": len(covered_tails),
                "representative_tail": representative_tail,
                "canonical_cover_indices": sorted(covers_by_component[component_index]),
                "historical_cover_categories": dict(
                    sorted(categories_by_component[component_index].items())
                ),
                "pre_qpa_closure": closure,
                "relations": relations,
            }
        )
    result = {
        "schema": "cartan-hunt-d20-p20-o589-post-action-fixture-v1",
        "source": {
            "homogeneous": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension20-p20-gf2-homogeneous.json"
            ),
            "pbw": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension20-p20-gf2-pbw.json"
            ),
            "structural": (
                "data/cartan-determinant-counterexample/"
                "rank-two-dimension20-p20-gf2-structural.json"
            ),
        },
        "scope": {
            "field": "GF(2)",
            "dimension": 20,
            "cartan": [[4, 5], [5, 6]],
            "arrows": [3, 2],
            "loewy_length": 6,
            "homogeneous_orbit": 589,
        },
        "counts": {
            "flat_tail_assignments": len(flat_tails),
            "exact_ideal_classes": space.class_count,
            "filtered_action_components": len(components),
            "pre_qpa_closures": sum(row["pre_qpa_closure"] is not None for row in rows),
            "qpa_representatives": sum(row["pre_qpa_closure"] is None for row in rows),
        },
        "filtered_action_generator_count": len(generators),
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))


if __name__ == "__main__":
    main()
