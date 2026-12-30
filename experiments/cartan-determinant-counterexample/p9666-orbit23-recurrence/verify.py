#!/usr/bin/env python3
"""Reproduce the exact P9666 orbit-23 recurrence certificate.

The program starts from a literal homogeneous fingerprint, derives the
degree-seven Boolean graph chart, and exhausts the degree-eight and
degree-nine flatness conditions.  On the resulting ``2^21`` flat family it
constructs one complete symbolic quotient, derives the actual Claim-60
minimal presentation of ``Omega(M_x1)``, and computes the Claim-57
coordinate-pairing blocks.  Two concrete QPA fibers independently check the
two possible pairing ranks.
"""

from __future__ import annotations

import argparse
from collections import Counter
from importlib import metadata
import json
from pathlib import Path
import platform
import sys
import time
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit23-recurrence"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT23_HOMOGENEOUS_SIGNATURE,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatChartWorkLimits,
    gf2_first_nonlinear_flat_chart,
)
from lib.cartan_rank_two.gf2 import gf2_canonical_basis  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)
from lib.cartan_rank_two.symbolic_recurrence import (  # noqa: E402
    GF2BooleanPolynomial,
    GF2BooleanUnitReduction,
    gf2_boolean_coordinate_module_omega2_presentation,
    gf2_boolean_coordinate_rank_blocks,
    gf2_boolean_evaluate,
    gf2_boolean_filtered_flat_rank_locus,
    gf2_boolean_filtered_quotient_chart,
    gf2_boolean_substitute,
    gf2_boolean_tail_graph_chart,
    gf2_boolean_unit_reduce,
)

import fixture  # noqa: E402


MAX_DEGREE = 9
EXPECTED_QUOTIENT_DIMENSION = 36
GRAPH_PARAMETER_COUNT = 8
WORK_LIMITS = GF2FlatChartWorkLimits(
    maximum_active_dimension=17,
    maximum_active_assignments=1 << 17,
    maximum_graph_projection_trials=30_000,
)
EXPECTED_RELATION_AUDIT = {
    "relation_multiple_count": 161_200,
    "selected_basis_row_count": 37_412,
    "dependent_row_count": 123_788,
    "nontrivial_dependent_tail_residual_count": 9_776,
    "all_dependent_tail_residuals_reduce_to_zero": True,
}
EXPECTED_DEGREE7_DISTRIBUTION = (
    (10, 256),
    (11, 5_120),
    (12, 25_344),
    (13, 100_352),
)
EXPECTED_HIGHER_ACTIVE_PARAMETERS = (
    7,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
)
EXPECTED_HIGHER_DISTRIBUTION = ((18, 512), (19, 512))
EXPECTED_RESIDUAL = "z0*z10+z4*z10+z10*z11*z15+z10*z12*z16+z19"
EXPECTED_QPA_SAMPLES = (
    (0, 0, (4, 4), 3),
    (1 << 18, 1 << 37, (3, 4), 2),
)


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def _matrices(value: Any) -> list[list[list[int]]]:
    return [[[_bit(entry) for entry in row] for row in matrix] for matrix in value]


def _composition_pairing_rank(
    module: Any,
    target: Any,
) -> tuple[int, int, int]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected a Hom calculation")
    identity = _matrices(module.identity().vertex_matrices)
    zero = _matrices(module.identity().zero().vertex_matrices)
    rows = []
    for embedding in forward:
        encoded = 0
        for index, retraction in enumerate(backward):
            composition = _matrices(embedding.compose(retraction).vertex_matrices)
            if composition == zero:
                value = 0
            elif composition == identity:
                value = 1
            else:
                raise RuntimeError("a composition left End(M_x1)=GF(2)")
            encoded |= value << index
        rows.append(encoded)
    return len(forward), len(backward), len(gf2_canonical_basis(rows))


def _qpa_sample(
    *,
    tail_expressions: tuple[GF2BooleanPolynomial, ...],
    final_assignment: int,
) -> dict[str, object]:
    tail_bits = sum(
        gf2_boolean_evaluate(expression, final_assignment) << slot_index
        for slot_index, expression in enumerate(tail_expressions)
    )
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        fixture.MINIMAL_RELATION_LAYERS,
        fixture.slots(),
        tail_bits,
        fixture.ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[0]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None:
        raise RuntimeError("QPA rejected End(M_x1)")
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    hom_forward, hom_backward, pairing_rank = _composition_pairing_rank(
        module,
        omega2,
    )
    record = {
        "final_assignment": final_assignment,
        "tail_bits": tail_bits,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension_vector": [int(value) for value in module.dimension_vector],
        "endomorphism_dimension": len(endomorphisms),
        "P0_dimension_vector": [int(value) for value in cover0.source.dimension_vector],
        "omega1_dimension_vector": [int(value) for value in omega1.dimension_vector],
        "P1_dimension_vector": [int(value) for value in cover1.source.dimension_vector],
        "omega2_dimension_vector": [int(value) for value in omega2.dimension_vector],
        "hom_dimensions": [hom_forward, hom_backward],
        "composition_pairing_rank": pairing_rank,
    }
    expected = next(
        sample for sample in EXPECTED_QPA_SAMPLES if sample[0] == final_assignment
    )
    if (
        tail_bits != expected[1]
        or record["quotient_dimension"] != 36
        or record["module_dimension_vector"] != [1, 1]
        or record["endomorphism_dimension"] != 1
        or record["P0_dimension_vector"] != [8, 9]
        or record["omega1_dimension_vector"] != [7, 8]
        or record["P1_dimension_vector"] != [17, 19]
        or record["omega2_dimension_vector"] != [10, 11]
        or record["hom_dimensions"] != list(expected[2])
        or record["composition_pairing_rank"] != expected[3]
    ):
        raise RuntimeError("the orbit-23 QPA oracle changed")
    return record


def _final_parameterization(
    parameter_count: int,
) -> tuple[
    tuple[GF2BooleanPolynomial, ...],
    tuple[int, ...],
    dict[str, object],
]:
    surviving = tuple(
        parameter for parameter in range(parameter_count) if parameter != 9
    )
    position = {parameter: index for index, parameter in enumerate(surviving)}
    expressions = []
    for parameter in range(parameter_count):
        if parameter == 9:
            expressions.append(
                frozenset(
                    (
                        1 << position[7],
                        (1 << position[10]) | (1 << position[15]),
                        (1 << position[12]) | (1 << position[17]),
                    )
                )
            )
        else:
            expressions.append(frozenset((1 << position[parameter],)))
    return (
        tuple(expressions),
        surviving,
        {
            "original_parameter_count": parameter_count,
            "equation": "z9 = z7 + z10*z15 + z12*z17",
            "dependent_parameters": {
                "z9": "z7 + z10*z15 + z12*z17",
            },
            "surviving_original_parameters": [
                f"z{parameter}" for parameter in surviving
            ],
        },
    )


def _assert_higher_flat_locus(locus: Any) -> None:
    active = locus.active_parameters
    position = {parameter: index for index, parameter in enumerate(active)}
    expected_flat = tuple(
        assignment
        for assignment in range(1 << len(active))
        if (
            (assignment >> position[9] & 1)
            == (
                (assignment >> position[7] & 1)
                ^ ((assignment >> position[10] & 1) & (assignment >> position[15] & 1))
                ^ ((assignment >> position[12] & 1) & (assignment >> position[17] & 1))
            )
        )
    )
    if (
        active != EXPECTED_HIGHER_ACTIVE_PARAMETERS
        or locus.flat_active_assignments != expected_flat
        or locus.rank_distribution != EXPECTED_HIGHER_DISTRIBUTION
        or locus.stable_rank != 115
        or locus.target_residual_rank != 18
        or locus.maximum_monomial_degree != 2
        or locus.flat_full_assignment_count != 1 << fixture.FLAT_PARAMETER_COUNT
    ):
        raise RuntimeError("the orbit-23 higher flat locus changed")


def _polynomial_label(
    polynomial: GF2BooleanPolynomial,
    original_parameters: tuple[int, ...],
) -> str:
    terms = []
    for monomial in sorted(polynomial):
        if monomial == 0:
            terms.append("1")
            continue
        factors = [
            f"z{original_parameters[variable]}"
            for variable in range(len(original_parameters))
            if monomial >> variable & 1
        ]
        terms.append("*".join(factors))
    return "+".join(terms) if terms else "0"


def _reduction_record(
    reduction: GF2BooleanUnitReduction,
    original_parameters: tuple[int, ...],
) -> dict[str, object]:
    return {
        "unit_rank": reduction.unit_rank,
        "summary": reduction.summary(),
        "residual_rows": reduction.serialized_rows(),
        "residual_rows_in_original_chart_labels": [
            {
                "row": row_index,
                "entries": {
                    str(column): _polynomial_label(
                        polynomial,
                        original_parameters,
                    )
                    for column, polynomial in row
                },
            }
            for row_index, row in enumerate(reduction.residual_rows)
        ],
        "residual_columns": list(reduction.residual_columns),
    }


def _residual_rank(
    reduction: GF2BooleanUnitReduction,
    assignment: int,
) -> int:
    rows = []
    for row in reduction.residual_rows:
        value = 0
        for column, polynomial in row:
            value |= gf2_boolean_evaluate(polynomial, assignment) << column
        rows.append(value)
    return len(gf2_canonical_basis(rows))


def _pairing_distribution(
    reductions: dict[str, GF2BooleanUnitReduction],
    parameter_count: int,
) -> dict[str, object]:
    active_mask = 0
    for reduction in reductions.values():
        for row in reduction.residual_rows:
            for _column, polynomial in row:
                for monomial in polynomial:
                    active_mask |= monomial
    active = tuple(
        variable for variable in range(parameter_count) if active_mask >> variable & 1
    )
    rank_triples: Counter[tuple[int, int, int]] = Counter()
    pairing_ranks: Counter[int] = Counter()
    for compressed in range(1 << len(active)):
        assignment = sum(
            ((compressed >> position) & 1) << variable
            for position, variable in enumerate(active)
        )
        ranks = tuple(
            reductions[name].unit_rank + _residual_rank(reductions[name], assignment)
            for name in ("C", "D", "T")
        )
        rank_triples[ranks] += 1
        pairing_ranks[ranks[2] - ranks[0] - ranks[1]] += 1
    free_multiplier = 1 << (parameter_count - len(active))
    return {
        "active_final_parameters": list(active),
        "active_original_parameter_labels": [],
        "active_assignment_count": 1 << len(active),
        "full_flat_chart_rank_triple_distribution": {
            ",".join(map(str, ranks)): count * free_multiplier
            for ranks, count in sorted(rank_triples.items())
        },
        "full_flat_chart_pairing_rank_distribution": {
            str(rank): count * free_multiplier
            for rank, count in sorted(pairing_ranks.items())
        },
        "pairing_rank_lower_bound": min(pairing_ranks),
    }


def _software() -> dict[str, str]:
    try:
        qpa_version = metadata.version("qpa-rust")
    except metadata.PackageNotFoundError:
        qpa_version = "importable-unversioned"
    return {
        "python": platform.python_version(),
        "qpa_engine": "qpa Python binding; source-faithful Rust port",
        "qpa_package": qpa_version,
    }


def _assert_exact_record(record: dict[str, object]) -> None:
    flat = record["flat_chart"]
    degree7 = flat["degree7"]
    graph = flat["graph"]
    quotient = record["quotient"]
    presentation = record["presentation"]
    omega2 = record["omega2"]
    rank_blocks = omega2["coordinate_rank_blocks"]
    distribution = omega2["pairing_rank_distribution"]
    qpa = record["qpa_oracle_samples"]
    if (
        record["schema"] != "p9666-orbit23-syzygy-recurrence-v1"
        or record["source"] != fixture.source_block()
        or [stage["degree"] for stage in flat["linear_stages"]] != [4, 5, 6]
        or [stage["output_parameter_dimension"] for stage in flat["linear_stages"]]
        != [18, 10, 26]
        or flat["nonlinear_stage"]["degree"] != 7
        or degree7["active_parameter_dimension"] != 17
        or degree7["inactive_parameter_dimension"] != 10
        or degree7["residual_row_count"] != 20
        or degree7["rank_distribution"]
        != {str(rank): count for rank, count in EXPECTED_DEGREE7_DISTRIBUTION}
        or degree7["flat_active_state_count"] != 256
        or degree7["flat_prefix_count"] != 1 << 18
        or graph["input_coordinates"] != [0, 1, 2, 3, 4, 5, 10, 12]
        or graph["maximum_anf_degree"] != 2
        or graph["projection_trials"] != 36
        or flat["initial_parameter_count"] != fixture.INITIAL_PARAMETER_COUNT
        or flat["flat_parameter_count"] != fixture.FLAT_PARAMETER_COUNT
        or flat["flat_tail_count"] != 1 << fixture.FLAT_PARAMETER_COUNT
        or [
            locus["flat_full_assignment_count"]
            for locus in flat["higher_flat_rank_loci"]
        ]
        != [1 << 21, 1 << 21]
        or quotient["dimension"] != 36
        or quotient["layer_dimensions"]
        != {
            "0": 2,
            "1": 6,
            "2": 7,
            "3": 5,
            "4": 4,
            "5": 4,
            "6": 4,
            "7": 3,
            "8": 1,
            "9": 0,
        }
        or quotient["relation_echelon_audit"] != EXPECTED_RELATION_AUDIT
        or presentation["presentation_generator_prefixes"] != ["x1*y0", "x0"]
        or presentation["quadratic_quotient_dimension"] != 3
        or presentation["annihilating_arrow_multiple_dimension"] != 2
        or presentation["quadratic_complement_dimension"] != 1
        or presentation["quadratic_generator_word"] != [1, 0]
        or presentation["quadratic_generator_word_index"] != 4
        or presentation["module_dimension_vector"] != [1, 1]
        or presentation["P0_dimension_vector"] != [8, 9]
        or presentation["omega1_dimension_vector"] != [7, 8]
        or presentation["presentation_source_dimension_vector"] != [17, 19]
        or presentation["presentation_map_rank_vector"] != [7, 8]
        or presentation["kernel_dimension_vector"] != [10, 11]
        or not presentation["P0_to_module_surjective"]
        or not presentation["P0_to_module_is_projective_cover"]
        or not presentation["generator_images_annihilate_module"]
        or not presentation["kernel_inside_source_radical"]
        or not presentation["is_minimal_projective_presentation_of_omega1"]
        or omega2["dimension_vector"] != [10, 11]
        or tuple(rank_blocks[name]["unit_rank"] for name in ("C", "D", "T"))
        != (6, 7, 16)
        or rank_blocks["C"]["residual_rows_in_original_chart_labels"]
        != [
            {
                "row": 0,
                "entries": {"10": EXPECTED_RESIDUAL},
            }
        ]
        or rank_blocks["C"]["residual_columns"] != [10]
        or rank_blocks["D"]["residual_rows"] != []
        or rank_blocks["D"]["residual_columns"] != []
        or rank_blocks["T"]["residual_rows"] != []
        or rank_blocks["T"]["residual_columns"] != []
        or distribution["pairing_rank_lower_bound"] != 2
        or distribution["full_flat_chart_pairing_rank_distribution"]
        != {"2": 1 << 20, "3": 1 << 20}
        or distribution["full_flat_chart_rank_triple_distribution"]
        != {"6,7,16": 1 << 20, "7,7,16": 1 << 20}
        or [
            (
                sample["final_assignment"],
                sample["tail_bits"],
                tuple(sample["hom_dimensions"]),
                sample["composition_pairing_rank"],
            )
            for sample in qpa
        ]
        != list(EXPECTED_QPA_SAMPLES)
        or record["conclusion"]
        != {
            "flat_tail_count": 1 << 21,
            "pairing_rank_lower_bound": 2,
            "M_x1_is_a_direct_summand_of_omega2_M_x1": True,
            "all_algebras_in_the_family_have_infinite_global_dimension": True,
        }
    ):
        raise RuntimeError("the orbit-23 recurrence certificate changed")


def produce_record() -> dict[str, object]:
    """Compute and validate the orbit-23 certificate in memory."""

    started = time.perf_counter()
    if fixture.SIGNATURE != P9666_ORBIT23_HOMOGENEOUS_SIGNATURE:
        raise RuntimeError(
            "the orbit-23 literal fixture and production fingerprint differ"
        )

    print("orbit 23: deriving exact degree-7 flat graph", flush=True)
    first = gf2_first_nonlinear_flat_chart(
        arrows=fixture.ARROWS,
        quotient_layers=fixture.LAYERS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        slots=fixture.slots(),
        first_degree=4,
        last_degree=7,
        limits=WORK_LIMITS,
    )
    if first is None or first.nonlinear_degree != 7:
        raise RuntimeError("orbit 23 did not reach its degree-seven core")
    family = gf2_boolean_tail_graph_chart(
        slots=fixture.slots(),
        active_tail_basis=first.core.active_tail_basis,
        inactive_tail_basis=first.core.inactive_tail_basis,
        flat_active_states=first.core.flat_active_states,
        graph_input_dimension=GRAPH_PARAMETER_COUNT,
        free_target_degrees=(8,),
        limits=WORK_LIMITS,
    )
    if family.parameter_count != fixture.INITIAL_PARAMETER_COUNT:
        raise RuntimeError("the orbit-23 initial chart dimension changed")

    higher_loci = []
    for degree in (8, 9):
        print(
            f"orbit 23: exhausting exact degree-{degree} flat locus",
            flush=True,
        )
        locus = gf2_boolean_filtered_flat_rank_locus(
            arrow_counts=fixture.ARROWS,
            minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
            slots=fixture.slots(),
            tail_expressions=family.tail_expressions,
            parameter_count=family.parameter_count,
            degree=degree,
            expected_quotient_dimension=EXPECTED_QUOTIENT_DIMENSION,
            limits=WORK_LIMITS,
        )
        _assert_higher_flat_locus(locus)
        higher_loci.append(locus)
    if (
        higher_loci[0].active_parameters != higher_loci[1].active_parameters
        or higher_loci[0].flat_active_assignments
        != higher_loci[1].flat_active_assignments
    ):
        raise RuntimeError("orbit 23 degree-eight and degree-nine loci differ")

    substitution, surviving, parameterization = _final_parameterization(
        family.parameter_count
    )
    tail_expressions = tuple(
        gf2_boolean_substitute(expression, substitution)
        for expression in family.tail_expressions
    )
    if len(surviving) != fixture.FLAT_PARAMETER_COUNT:
        raise RuntimeError("the orbit-23 flat dimension changed")

    print("orbit 23: building complete degree-9 quotient chart", flush=True)
    chart = gf2_boolean_filtered_quotient_chart(
        arrow_counts=fixture.ARROWS,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        slots=fixture.slots(),
        tail_expressions=tail_expressions,
        max_degree=MAX_DEGREE,
    )
    layer_counts = Counter(degree for _start, degree, _word in chart.basis)

    print("orbit 23: deriving and checking Claim-60 presentation", flush=True)
    coordinate = gf2_boolean_coordinate_module_omega2_presentation(
        chart=chart,
        minimal_relations=fixture.MINIMAL_RELATION_LAYERS,
        forward_arrow_scalars=(0, 1),
        backward_arrow_scalars=(0, 0, 0, 0),
    )
    omega2_arrows = coordinate.omega2_arrow_matrices
    blocks = gf2_boolean_coordinate_rank_blocks(
        normalized_forward_arrow=omega2_arrows[
            (0, coordinate.normalized_forward_arrow_index)
        ],
        kernel_forward_arrows=tuple(
            omega2_arrows[(0, index)]
            for index in coordinate.kernel_forward_arrow_indices
        ),
        backward_arrows=tuple(
            omega2_arrows[(1, index)] for index in range(fixture.ARROWS[1])
        ),
    )
    reductions = {
        name: gf2_boolean_unit_reduce(matrix)
        for name, matrix in (
            ("C", blocks.C),
            ("D", blocks.D),
            ("T", blocks.T),
        )
    }
    pairing_distribution = _pairing_distribution(
        reductions,
        len(surviving),
    )
    pairing_distribution["active_original_parameter_labels"] = [
        f"z{surviving[index]}"
        for index in pairing_distribution["active_final_parameters"]
    ]
    if pairing_distribution["pairing_rank_lower_bound"] <= 0:
        raise RuntimeError("orbit 23 retained a zero coordinate pairing")

    print("orbit 23: running targeted QPA oracle fibers", flush=True)
    qpa_samples = [
        _qpa_sample(
            tail_expressions=tail_expressions,
            final_assignment=sample[0],
        )
        for sample in EXPECTED_QPA_SAMPLES
    ]
    presentation = {
        **coordinate.audit.to_dict(),
        "presentation_generator_prefixes": ["x1*y0", "x0"],
        "quadratic_quotient_dimension": (
            coordinate.quadratic_complement.quotient_dimension
        ),
        "annihilating_arrow_multiple_dimension": (
            coordinate.quadratic_complement.annihilating_arrow_multiple_dimension
        ),
        "quadratic_complement_dimension": (
            coordinate.quadratic_complement.complement_dimension
        ),
        "quadratic_generator_word": list(
            coordinate.quadratic_complement.complement_word
        ),
        "quadratic_generator_word_index": (
            coordinate.quadratic_complement.complement_word_index
        ),
    }
    record = {
        "schema": "p9666-orbit23-syzygy-recurrence-v1",
        "status": "verified-computationally",
        "source": fixture.source_block(),
        "work_limits": {
            "maximum_active_dimension": (WORK_LIMITS.maximum_active_dimension),
            "maximum_active_assignments": (WORK_LIMITS.maximum_active_assignments),
            "maximum_graph_projection_trials": (
                WORK_LIMITS.maximum_graph_projection_trials
            ),
            "limits_are_completion_safe": True,
            "limit_miss_is_not_a_closure": True,
        },
        "flat_chart": {
            "linear_stages": [stage.to_dict() for stage in first.linear_stages],
            "nonlinear_stage": first.nonlinear_stage.to_dict(),
            "last_linear_basis_dimension": (first.last_linear_basis_dimension),
            "degree7": first.core.to_dict(include_states=False),
            "graph": {
                "ambient_dimension": family.active_graph.ambient_dimension,
                "input_dimension": family.active_graph.input_dimension,
                "input_coordinates": list(family.active_graph.input_coordinates),
                "maximum_anf_degree": (family.active_graph.maximum_anf_degree),
                "projection_trials": (family.active_graph.projection_trials),
            },
            "inactive_degree7_parameter_count": (family.inactive_parameter_count),
            "degree7_graph_parameter_count": family.graph_parameter_count,
            "degree8_free_parameter_count": (family.free_tail_parameter_count),
            "initial_parameter_count": family.parameter_count,
            "higher_flat_rank_loci": [
                locus.to_dict(include_assignments=False) for locus in higher_loci
            ],
            "final_parameterization": parameterization,
            "raw_tail_assignment_count": 1 << len(fixture.slots()),
            "flat_parameter_count": len(surviving),
            "flat_tail_count": 1 << len(surviving),
        },
        "quotient": {
            "dimension": len(chart.basis),
            "layer_dimensions": {
                str(degree): layer_counts[degree] for degree in range(MAX_DEGREE + 1)
            },
            "relation_echelon_audit": chart.audit.to_dict(),
        },
        "presentation": presentation,
        "omega2": {
            "dimension_vector": [
                len(coordinate.kernels[0].rows),
                len(coordinate.kernels[1].rows),
            ],
            "coordinate_rank_blocks": {
                name: _reduction_record(reduction, surviving)
                for name, reduction in reductions.items()
            },
            "pairing_rank_distribution": pairing_distribution,
        },
        "qpa_oracle_samples": qpa_samples,
        "software": _software(),
        "verification_program": str(Path(__file__).resolve()),
        "exact_command": (
            "uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit23-recurrence/verify.py"
        ),
        "conclusion": {
            "flat_tail_count": 1 << len(surviving),
            "pairing_rank_lower_bound": (
                pairing_distribution["pairing_rank_lower_bound"]
            ),
            "M_x1_is_a_direct_summand_of_omega2_M_x1": True,
            "all_algebras_in_the_family_have_infinite_global_dimension": True,
        },
        "verification_seconds": time.perf_counter() - started,
    }
    _assert_exact_record(record)
    return record


def verify(output_dir: Path) -> Path:
    """Recompute the certificate and write it to ``output_dir``."""

    record = produce_record()
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "certificate.json"
    path.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    path = verify(args.output_dir)
    print(path)


if __name__ == "__main__":
    main()
