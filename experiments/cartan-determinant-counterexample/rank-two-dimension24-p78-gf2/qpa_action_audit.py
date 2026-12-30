#!/usr/bin/env python3
"""Sample every P78 filtered-action generator against QPA ideal equality."""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROW_NAMES,
    ARROWS,
    all_same_parity_tail_slots,
    build_qpa_quotient,
    canonical_groebner_signature,
    deserialize_signature,
    qpa_structure,
)


def load_action_module():
    path = HERE / "filtered_orbits.py"
    spec = importlib.util.spec_from_file_location("p78_filtered_action", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load filtered-action implementation")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def radical_sixth_power_relations():
    return tuple(
        ((start, 6, 1 << word_index),)
        for start in (0, 1)
        for word_index, _word in enumerate(
            bipartite_words(ARROWS, start, 6)
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--actions", required=True, type=Path, nargs="+")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    action_code = load_action_module()
    census = json.loads(args.census.read_text())
    census_by_orbit = {
        int(row["homogeneous_orbit"]): row for row in census["orbits"]
    }
    rows = []
    for action_path in args.actions:
        action = json.loads(action_path.read_text())
        orbit = int(action["homogeneous_orbit"])
        source = census_by_orbit[orbit]
        signature = (
            *deserialize_signature(source["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = all_same_parity_tail_slots(signature, minimal)
        equality_classes = action["equality_classes"]
        sample_indices = tuple(
            sorted(
                {
                    0,
                    len(equality_classes) // 2,
                    len(equality_classes) - 1,
                }
            )
        )
        for generator in action["generator_actions"]:
            images = tuple(
                tuple(
                    tuple(tuple(word) for word in arrow_image)
                    for arrow_image in side
                )
                for side in generator["arrow_images"]
            )
            permutation = list(map(int, generator["ideal_class_action"]))
            for source_index in sample_indices:
                source_tail = int(
                    equality_classes[source_index]["representative_tail"]
                )
                target_index = permutation[source_index]
                target_tail = int(
                    equality_classes[target_index]["representative_tail"]
                )
                source_relations = (
                    action_code.filtered_relation_components(
                        minimal,
                        slots,
                        source_tail,
                    )
                )
                transformed_relations = action_code.transform_relations(
                    source_relations,
                    images,
                )
                transformed = gf2_bipartite_qpa_quotient(
                    (
                        *transformed_relations,
                        *radical_sixth_power_relations(),
                    ),
                    ARROWS,
                    names_by_start=ARROW_NAMES,
                )
                target = build_qpa_quotient(minimal, slots, target_tail)
                if (
                    canonical_groebner_signature(transformed)
                    != canonical_groebner_signature(target)
                ):
                    raise RuntimeError(
                        f"QPA ideal mismatch in orbit {orbit}, "
                        f"generator {generator['name']}, "
                        f"class {source_index}"
                    )
                target_structure = qpa_structure(target)
                if (
                    target_structure["dimension"] != 24
                    or not target_structure["is_admissible"]
                    or target_structure["loewy_length"] != 6
                    or target_structure["repository_cartan"]
                    != [[5, 6], [6, 7]]
                ):
                    raise RuntimeError("sampled QPA target structure changed")
                rows.append(
                    {
                        "homogeneous_orbit": orbit,
                        "generator": generator["name"],
                        "source_ideal_class": source_index,
                        "target_ideal_class": target_index,
                        "source_tail": source_tail,
                        "target_tail": target_tail,
                    }
                )

    output = {
        "schema": "rank-two-dimension24-p78-gf2-qpa-action-audit-v1",
        "status": "verified-computationally",
        "scope": (
            "three source classes for every exact filtered-action generator "
            "in every P78 residual-bearing homogeneous orbit"
        ),
        "sources": {
            "census": str(args.census),
            "actions": [str(path) for path in args.actions],
        },
        "counts": {
            "homogeneous_orbits": len(args.actions),
            "action_generators": sum(
                len(json.loads(path.read_text())["generator_actions"])
                for path in args.actions
            ),
            "qpa_ideal_equalities": len(rows),
        },
        "rows": rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds={output['seconds']:.3f}")


if __name__ == "__main__":
    main()
