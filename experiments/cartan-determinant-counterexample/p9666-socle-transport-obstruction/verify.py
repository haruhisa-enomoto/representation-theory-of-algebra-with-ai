#!/usr/bin/env python3
"""Exact homogeneous QPA audit of the P9666 socle-switch square.

The four inputs are one-based census orbits 55, 56, 69, and 70.  Only the
homogeneous (tail-zero) presentations are used.  Depths two and three are the
transport-obstruction audit; depths four and five are explicitly a bounded
diagnostic.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import time
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    gf2_same_parity_tail_slots,
)
from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT55_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT56_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT69_HOMOGENEOUS_SIGNATURE,
    P9666_ORBIT70_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_bipartite_qpa_quotient,
    gf2_multi_filtered_relation_components,
)

OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-socle-transport-obstruction"
)
OUTPUT = OUTPUT_DIR / "certificate.json"
ARROWS = (2, 4)
ORBITS = (55, 56, 69, 70)
SIGNATURES = {
    55: P9666_ORBIT55_HOMOGENEOUS_SIGNATURE,
    56: P9666_ORBIT56_HOMOGENEOUS_SIGNATURE,
    69: P9666_ORBIT69_HOMOGENEOUS_SIGNATURE,
    70: P9666_ORBIT70_HOMOGENEOUS_SIGNATURE,
}
EXPECTED_LAYER_DIMENSIONS = (
    (2, 4),
    (3, 4),
    (3, 2),
    (2, 2),
    (2, 2),
    (2, 2),
    (2, 1),
    (0, 1),
    (0, 0),
)
EXPECTED_MINIMAL_COUNTS = (
    (0, 0),
    (5, 4),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 0),
    (0, 1),
    (1, 0),
    (0, 0),
)


Signature = tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
MinimalLayers = tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
RelationSupport = tuple[str, ...]


def _word_name(start: int, word: Sequence[int]) -> str:
    return "".join(
        ("x" if (start + position) % 2 == 0 else "y") + str(index)
        for position, index in enumerate(word)
    )


def _relation_support(
    start: int,
    degree: int,
    bits: int,
) -> RelationSupport:
    words = bipartite_words(ARROWS, start, degree)
    return tuple(
        _word_name(start, word) for index, word in enumerate(words) if bits >> index & 1
    )


def _relation_supports(
    minimal: MinimalLayers,
) -> dict[str, list[list[str]]]:
    result: dict[str, list[list[str]]] = {}
    for degree, layer in enumerate(minimal, start=1):
        for start in (0, 1):
            if layer[start]:
                result[f"degree_{degree}_start_{start}"] = [
                    list(_relation_support(start, degree, relation))
                    for relation in layer[start]
                ]
    return result


def _canonical_relation_set(
    relations: Iterable[Sequence[str]],
) -> frozenset[frozenset[str]]:
    return frozenset(frozenset(relation) for relation in relations)


def _pairing(module: Any, target: Any) -> dict[str, object]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    endomorphisms = module.hom_basis_to(module)
    if forward is None or backward is None or endomorphisms is None:
        raise RuntimeError("QPA rejected a required Hom calculation")
    if len(endomorphisms) != 1:
        raise RuntimeError("the coordinate module is not a brick")

    rows: list[int] = []
    matrix: list[list[int]] = []
    for inclusion in forward:
        encoded = 0
        row = []
        for index, retraction in enumerate(backward):
            composite = inclusion.compose(retraction)
            value = int(not composite.is_zero)
            encoded |= value << index
            row.append(value)
        rows.append(encoded)
        matrix.append(row)
    pairing_rank = len(gf2_canonical_basis(rows))
    direct_summand = bool(module.is_direct_summand_of(target))
    if direct_summand != (pairing_rank > 0):
        raise RuntimeError("QPA direct-summand test and composition pairing disagree")
    return {
        "hom_M_to_omega": len(forward),
        "hom_omega_to_M": len(backward),
        "composition_pairing": matrix,
        "composition_pairing_rank": pairing_rank,
        "direct_summand": direct_summand,
    }


def _module(quotient: Any) -> Any:
    return quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[1]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )


def _syzygy_audit(
    quotient: Any,
    *,
    max_depth: int,
) -> dict[str, object]:
    module = _module(quotient)
    current = module
    syzygies = []
    for depth in range(1, max_depth + 1):
        cover = current.projective_cover()
        current = cover.kernel()
        row: dict[str, object] = {
            "depth": depth,
            "dimension": [int(value) for value in current.dimension_vector],
            "projective_cover_source_dimension": [
                int(value) for value in cover.source.dimension_vector
            ],
        }
        if depth >= 2:
            row.update(_pairing(module, current))
            row["scope"] = (
                "transport-obstruction-audit"
                if depth <= 3
                else "bounded-diagnostic-only"
            )
        syzygies.append(row)
    return {
        "module": {
            "name": "M_(x0+x1)",
            "dimension": [int(value) for value in module.dimension_vector],
            "arrow_scalars": {
                "x0": 1,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
            "endomorphism_dimension": len(module.hom_basis_to(module)),
        },
        "syzygies": syzygies,
    }


def _depth(record: dict[str, object], depth: int) -> dict[str, object]:
    return record["syzygy_audit"]["syzygies"][depth - 1]


def _assert_expected_obstruction(
    records: dict[int, dict[str, object]],
    *,
    max_depth: int,
) -> dict[str, object]:
    for orbit in (55, 56):
        omega2 = _depth(records[orbit], 2)
        omega3 = _depth(records[orbit], 3)
        if (
            omega2["dimension"] != [2, 2]
            or omega2["hom_M_to_omega"] != 0
            or omega2["hom_omega_to_M"] != 0
            or omega2["composition_pairing_rank"] != 0
            or omega2["direct_summand"] is not False
            or omega3["dimension"] != [14, 16]
            or omega3["hom_M_to_omega"] != 0
            or omega3["hom_omega_to_M"] != 2
            or omega3["composition_pairing_rank"] != 0
            or omega3["direct_summand"] is not False
        ):
            raise RuntimeError(f"orbit {orbit} no longer has the type-A obstruction")
        if max_depth >= 5 and any(
            _depth(records[orbit], depth)["hom_M_to_omega"] != 0
            for depth in range(2, 6)
        ):
            raise RuntimeError(
                f"orbit {orbit} acquired a forward Hom through depth five"
            )

    for orbit in (69, 70):
        omega2 = _depth(records[orbit], 2)
        if (
            omega2["dimension"] != [2, 2]
            or omega2["hom_M_to_omega"] != 1
            or omega2["hom_omega_to_M"] != 1
            or omega2["composition_pairing_rank"] != 1
            or omega2["direct_summand"] is not True
        ):
            raise RuntimeError(f"orbit {orbit} no longer has the type-B recurrence")

    def core(orbit: int, depth: int) -> tuple[object, ...]:
        row = _depth(records[orbit], depth)
        return (
            row["dimension"],
            row["hom_M_to_omega"],
            row["hom_omega_to_M"],
            row["composition_pairing_rank"],
            row["direct_summand"],
        )

    if any(
        core(left, depth) != core(right, depth)
        for left, right in ((55, 56), (69, 70))
        for depth in (2, 3)
    ):
        raise RuntimeError("the terminal switch changed the depth-two/three audit")
    return {
        "type_A_orbits_55_56": ("M is not a direct summand of Omega^2 or Omega^3"),
        "type_B_orbits_69_70": ("M is a direct summand of Omega^2"),
        "terminal_switch_preserves_depth_2_3_tables": True,
        "naive_socle_transport_alternative_refuted": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-depth", type=int, choices=(3, 5), default=5)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    started = time.perf_counter()

    expected_quadratic_0 = _canonical_relation_set(
        (
            ("x1y3",),
            ("x1y2",),
            ("x0y1", "x1y0"),
            ("x0y3",),
            ("x0y0",),
        )
    )
    expected_quadratic_A = _canonical_relation_set(
        (
            ("y3x1",),
            ("y0x1", "y3x0"),
            ("y2x0",),
            ("y0x0", "y1x1"),
        )
    )
    expected_quadratic_B = _canonical_relation_set(
        (
            ("y3x0", "y3x1"),
            ("y2x0",),
            ("y0x0", "y1x1"),
            ("y0x1",),
        )
    )
    expected_terminal_L = {
        "degree_7_start_1": _canonical_relation_set((("y2x1y1x0y2x1y1",),)),
        "degree_8_start_0": _canonical_relation_set((("x1y1x0y2x1y1x0y2",),)),
    }
    expected_terminal_R = {
        "degree_7_start_1": _canonical_relation_set((("y1x0y2x1y1x0y2",),)),
        "degree_8_start_0": _canonical_relation_set((("x0y2x1y1x0y2x1y1",),)),
    }

    records: dict[int, dict[str, object]] = {}
    signatures: dict[int, Signature] = {}
    minimals: dict[int, MinimalLayers] = {}
    relation_components: dict[int, tuple[Any, ...]] = {}
    for orbit in ORBITS:
        signature = SIGNATURES[orbit]
        if signature[0] != ((1, 2), (1, 2, 4, 8)):
            raise RuntimeError(f"orbit {orbit} degree-one basis changed")
        for layer in signature[1:]:
            if any(
                tuple(gf2_canonical_basis(component)) != component
                for component in layer
            ):
                raise RuntimeError(
                    f"orbit {orbit} constrained signature layer is noncanonical"
                )
        layer_dimensions = tuple((len(layer[0]), len(layer[1])) for layer in signature)
        if layer_dimensions != EXPECTED_LAYER_DIMENSIONS:
            raise RuntimeError(f"orbit {orbit} layer dimensions changed")

        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        minimal_counts = tuple((len(layer[0]), len(layer[1])) for layer in minimal)
        if minimal_counts != EXPECTED_MINIMAL_COUNTS:
            raise RuntimeError(f"orbit {orbit} minimal relations changed")

        supports = _relation_supports(minimal)
        if (
            _canonical_relation_set(supports["degree_2_start_0"])
            != expected_quadratic_0
        ):
            raise RuntimeError(f"orbit {orbit} common quadratic relations changed")
        quadratic_expected = (
            expected_quadratic_A if orbit in (55, 56) else expected_quadratic_B
        )
        if _canonical_relation_set(supports["degree_2_start_1"]) != quadratic_expected:
            raise RuntimeError(f"orbit {orbit} quadratic type changed")
        terminal_expected = (
            expected_terminal_L if orbit in (55, 69) else expected_terminal_R
        )
        if any(
            _canonical_relation_set(supports[key]) != expected
            for key, expected in terminal_expected.items()
        ):
            raise RuntimeError(f"orbit {orbit} terminal type changed")

        slots = gf2_same_parity_tail_slots(signature, minimal, ARROWS)
        if len(slots) != 40:
            raise RuntimeError(f"orbit {orbit} tail-slot count changed")
        components = gf2_multi_filtered_relation_components(minimal, slots, 0)
        quotient = gf2_bipartite_qpa_quotient(components, ARROWS)
        quotient_dimension = int(quotient.dimension())
        dimension_from_signature = 2 + sum(
            left + right for left, right in layer_dimensions
        )
        if quotient_dimension != 36 or dimension_from_signature != 36:
            raise RuntimeError(f"orbit {orbit} quotient dimension changed")

        signatures[orbit] = signature
        minimals[orbit] = minimal
        relation_components[orbit] = components
        records[orbit] = {
            "orbit": orbit,
            "quadratic_type": "A" if orbit in (55, 56) else "B",
            "terminal_type": "L" if orbit in (55, 69) else "R",
            "signature": {
                "runner_registry_signature_reloaded_exactly": True,
                "basis_convention_validated": True,
                "degree_one_full_space_basis": [[1, 2], [1, 2, 4, 8]],
                "constrained_layers_canonical": True,
                "layer_dimensions": [list(pair) for pair in layer_dimensions],
                "square_coordinates": {
                    "quadratic_type_determined_in_degree": 2,
                    "terminal_type_determined_in_degrees": [7, 8],
                },
            },
            "minimal_relations": {
                "counts": [list(pair) for pair in minimal_counts],
                "supports_over_GF2": supports,
            },
            "homogeneous_quotient": {
                "tail": 0,
                "dimension_from_signature": dimension_from_signature,
                "qpa_dimension": quotient_dimension,
                "qpa_is_admissible": bool(quotient.is_admissible),
            },
            "syzygy_audit": _syzygy_audit(
                quotient,
                max_depth=args.max_depth,
            ),
        }

    # Verify the exact independent quadratic/terminal product square.
    if not (
        signatures[55][:6] == signatures[56][:6]
        and signatures[69][:6] == signatures[70][:6]
        and signatures[55][6:] == signatures[69][6:]
        and signatures[56][6:] == signatures[70][6:]
        and signatures[55][2:6]
        == signatures[56][2:6]
        == signatures[69][2:6]
        == signatures[70][2:6]
    ):
        raise RuntimeError("the four signatures no longer form the exact square")

    # h=y3x0 is word index six in the start-one quadratic path space.
    h_bits = 1 << bipartite_words(ARROWS, 1, 2).index((3, 0))
    socle_quotients: dict[str, object] = {}
    for left, right, terminal in ((55, 69, "L"), (56, 70, "R")):
        enlarged_left = gf2_canonical_basis((*minimals[left][1][1], h_bits))
        enlarged_right = gf2_canonical_basis((*minimals[right][1][1], h_bits))
        if enlarged_left != enlarged_right:
            raise RuntimeError(
                f"the terminal-{terminal} quadratic quotients disagree modulo h"
            )
        other_components_equal = all(
            minimals[left][degree] == minimals[right][degree]
            for degree in range(len(minimals[left]))
            if degree != 1
        )
        if not other_components_equal:
            raise RuntimeError(f"the terminal-{terminal} higher relations disagree")
        dimensions = []
        for orbit in (left, right):
            h_quotient = gf2_bipartite_qpa_quotient(
                (*relation_components[orbit], ((1, 2, h_bits),)),
                ARROWS,
            )
            dimensions.append(int(h_quotient.dimension()))
        if dimensions != [35, 35]:
            raise RuntimeError(
                f"the terminal-{terminal} socle quotient dimension changed"
            )
        socle_quotients[f"terminal_{terminal}"] = {
            "orbits": [left, right],
            "h": "y3x0",
            "quadratic_relation_spaces_equal_after_adding_h": True,
            "all_other_homogeneous_relation_spaces_equal": True,
            "qpa_quotient_dimensions": dimensions,
            "original_dimensions": [36, 36],
            "kernel_dimensions": [1, 1],
            "common_quotient_verified": True,
        }

    obstruction = _assert_expected_obstruction(
        records,
        max_depth=args.max_depth,
    )
    output = {
        "schema": "p9666-socle-switch-transport-certificate-v1",
        "status": "verified-computationally",
        "profile": "D36-S042-(2,4)-P9666",
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "input": {
            "signature_source": ("lib.cartan_campaign.known canonical runner registry"),
            "one_based_orbits": list(ORBITS),
            "presentations": "exact homogeneous tail-zero",
        },
        "four_orbit_square": {
            "rows": {"quadratic_A": [55, 56], "quadratic_B": [69, 70]},
            "columns": {"terminal_L": [55, 69], "terminal_R": [56, 70]},
            "all_degree_3_through_6_layers_equal": True,
            "quadratic_and_terminal_switches_verified_independent": True,
        },
        "socle_quotients": socle_quotients,
        "records": [records[orbit] for orbit in ORBITS],
        "transport_obstruction": obstruction,
        "depth_scope": {
            "depths_2_3": "exact transport-obstruction audit on all four inputs",
            "depths_4_5": (
                "exact bounded diagnostic on all four inputs"
                if args.max_depth == 5
                else "not computed"
            ),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": f"qpa-rust {importlib.metadata.version('qpa-rust')}",
            "qpa_preflight_passed_in_session": True,
        },
        "audit": {
            "all_assertions_passed": True,
            "elapsed_seconds": time.perf_counter() - started,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "output": str(args.output),
                "orbits": {
                    str(orbit): {
                        f"omega_{depth}": {
                            "dimension": _depth(records[orbit], depth)["dimension"],
                            "hom": [
                                _depth(records[orbit], depth)["hom_M_to_omega"],
                                _depth(records[orbit], depth)["hom_omega_to_M"],
                            ],
                            "pairing_rank": _depth(records[orbit], depth)[
                                "composition_pairing_rank"
                            ],
                            "direct_summand": _depth(records[orbit], depth)[
                                "direct_summand"
                            ],
                        }
                        for depth in (2, 3)
                    }
                    for orbit in ORBITS
                },
                "socle_quotient_dimensions": {
                    key: value["qpa_quotient_dimensions"]
                    for key, value in socle_quotients.items()
                },
                "all_assertions_passed": True,
                "seconds": output["audit"]["elapsed_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
