"""Exhaustive terminal-degree discovery and direct Route-1 screening."""

from __future__ import annotations

import itertools
import re
import time
from dataclasses import asdict

from lib.cartan_rank_two.commutators import (
    rank_two_all_degree_line_child_certificate,
    rank_two_all_degree_tensor_saturation_gap_certificate,
    rank_two_backward_saturation_certificate,
    rank_two_cubic_overlap_dimension_certificate,
    rank_two_cubic_quartic_contraction_certificate,
    rank_two_nonsaturated_quartic_transition_certificate,
    rank_two_opposite_cubic_line_quartic_certificate,
    rank_two_opposite_cubic_line_saturation_certificate,
    rank_two_quadratic_cubic_transversality_certificate,
    rank_two_quadratic_hh0_profile_certificate,
    rank_two_saturated_quartic_hh0_certificate,
    rank_two_tensor_ceiling_cyclic_core_certificate,
    rank_two_three_by_two_quartic_capacity_certificate,
    rank_two_unique_arrow_hh0_propagation_certificate,
)
from lib.cartan_rank_two.frontier import rank_two_cartan_determinant
from lib.cartan_rank_two.gldim_four import (
    RankTwoTerminalLoewySupport,
    bipartite_projective_loewy_lengths,
    opposite_bipartite_layers,
    rank_two_degree_one_simple_free_certificate,
    rank_two_terminal_loewy_support,
)
from lib.cartan_rank_two.profile_exclusions import (
    rank_two_p3109_global_dimension_five_certificate,
)
from lib.cartan_rank_two.terminal_socle import (
    RankTwoTerminalSocleCapacityCertificate,
    rank_two_terminal_socle_capacity_certificate,
)
from lib.cartan_rank_two.syzygy_socle import (
    RankTwoSyzygySocleIncidenceCertificate,
    rank_two_syzygy_socle_incidence_certificate,
)
from lib.cartan_rank_two.unique_arrow import (
    RankTwoProjectiveRadicalTransitionCertificate,
    RankTwoSecondSyzygyBettiCapacityCertificate,
    RankTwoSecondSyzygyRadicalLandingCertificate,
    rank_two_filtered_rank_certificate,
    rank_two_projective_radical_transition_certificate,
    rank_two_second_syzygy_betti_capacity_certificate,
    rank_two_second_syzygy_radical_landing_certificate,
    rank_two_second_syzygy_top_floors,
    unique_arrow_second_syzygy_certificate,
)
from lib.cartan_runner.models import BoundProviderSpec, ProfileSpec
from lib.cartan_runner.route1 import expand_profile_bounds
from lib.cartan_search.finite_pd import (
    BettiLowerBound,
    BettiUpperBound,
    CoupledFinitePdFiltrationProblem,
    ExactRationalLPThenZ3FiltrationSolver,
    FinitePdFiltrationSystem,
    FixedExtTransposeContradiction,
    IntegralFeasibilityResult,
    IntegralConstraint,
    IntegralLinear,
    ModuleSide,
    Z3FiltrationSolver,
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_problem,
    prescreen_filtration_system_interval_gcd,
    solve_filtration_system_glpk,
    with_betti_lower_bounds,
    with_betti_upper_bounds,
)
from lib.cartan_search.profiles import LayerProfile, Matrix, matrix_transpose

from .census import RankTwoProfile
from .known import certified_global_dimension_floor


SYSTEM_KEYS = tuple((side, simple) for side in ("left", "right") for simple in range(2))
ROUTE1_SCHEMA = "cartan-campaign-route1-v17"


def terminal_degree_tuples(bound: int) -> tuple[tuple[int, ...], ...]:
    """Enumerate every Claim-10-compatible left/right terminal tuple."""

    if bound < 3:
        return ()
    degrees = range(3, bound + 1)
    return tuple(
        row
        for row in itertools.product(degrees, repeat=4)
        if max(row[:2]) == max(row[2:])
    )


def terminal_degree_tuple_count(bound: int) -> int:
    """Count the exhaustive tuples without materializing a quartic product."""

    width = max(0, bound - 2)
    return width * (4 * width * width - 1) // 3


def terminal_loewy_degree_tuples(
    *,
    bound: int,
    minimum_global_dimension: int,
    support: RankTwoTerminalLoewySupport,
) -> tuple[tuple[int, ...], ...]:
    """Enumerate determinant-minus-one tuples allowed by Claim 43."""

    if bound < 4:
        return ()
    rows = []
    for global_dimension in range(
        max(4, minimum_global_dimension),
        bound + 1,
    ):
        row = [0, 0, 0, 0]
        left_maximum = support.left_global_maximum_simple
        right_maximum = support.right_global_maximum_simple
        row[left_maximum] = global_dimension
        row[1 - left_maximum] = global_dimension - 1
        row[2 + right_maximum] = global_dimension
        row[2 + 1 - right_maximum] = global_dimension - 1
        rows.append(tuple(row))
    return tuple(rows)


def projective_loewy_lengths(profile: RankTwoProfile) -> tuple[int, int]:
    """Return the two source-projective Loewy lengths of a layer profile."""

    return tuple(
        1
        + max(
            (
                degree
                for degree, layer in enumerate(profile.layers, start=1)
                if layer[source] > 0
            ),
            default=0,
        )
        for source in (0, 1)
    )


def _runner_profile(
    profile: RankTwoProfile,
    bound: int,
) -> ProfileSpec:
    return ProfileSpec(
        id=profile.id,
        label=profile.id,
        field="GF(2)",
        global_dimension_bound=bound,
        cartan=profile.cartan,
        arrows=profile.matrix_arrows(),
        layers=profile.matrix_layers(),
        # The high-level route constructs only combinations surviving the
        # four individual systems, so the full quartic tuple set is not
        # materialized here.
        terminal_degrees=(),
        terminal_degree_scope="exhaustive-for-profile",
        terminal_degree_provenance="profile-universal",
        terminal_degree_field_scope="any field",
        terminal_degree_evidence=(
            "Claim 10 gives pd>=3 for every left and right simple; "
            "left and right global dimensions agree"
        ),
        bounds=(),
        bound_providers=(
            BoundProviderSpec(
                id="all-degree-overlap",
                kind="rank-two-overlap-capacity",
                role="base",
                provenance="profile-universal",
                field_scope="any field",
                evidence=(
                    "cartan-determinant-counterexample:14 and maintained "
                    "all-degree overlap-capacity implementation"
                ),
                sides=("left", "right"),
            ),
        ),
    )


def _side_data(profile: ProfileSpec, side: str):
    if side == "left":
        return profile.cartan, profile.arrows, profile.layers
    return (
        matrix_transpose(profile.cartan),
        matrix_transpose(profile.arrows),
        tuple(matrix_transpose(layer) for layer in profile.layers),
    )


def _local_bounds(bounds, side: str, simple: int):
    return tuple(
        BettiUpperBound(
            name=re.sub(r"[^A-Za-z0-9_]", "_", bound.id),
            degree=bound.degree,
            vertex=bound.vertex,
            upper=bound.upper,
        )
        for bound in bounds
        if bound.side == side and bound.simple == simple
    )


def _certificate_side_for_route_side(side: ModuleSide) -> ModuleSide:
    """Map Route-1 matrix side to the strict-kernel certificate side."""

    if side == "left":
        return "right"
    if side == "right":
        return "left"
    raise ValueError("side must be 'left' or 'right'")


def _local_top_floor_bounds(
    top_floors,
    side: ModuleSide,
    simple: int,
):
    certificate_side = _certificate_side_for_route_side(side)
    floor = next(
        row
        for row in top_floors
        if (row.module_side == certificate_side and row.simple_vertex == simple)
    )
    return tuple(
        BettiLowerBound(
            name=f"rank_two_top_floor_{side}_s{simple}_p{vertex}",
            degree=2,
            vertex=vertex,
            lower=value,
        )
        for vertex, value in enumerate(floor.top_dimension_floors)
        if value
    )


def _local_betti_capacity_bounds(
    certificate: RankTwoSecondSyzygyBettiCapacityCertificate,
    side: ModuleSide,
    simple: int,
) -> tuple[BettiUpperBound, ...]:
    """Return all simple-free degree-two bounds for one Route-1 system."""

    certificate_side = _certificate_side_for_route_side(side)
    return tuple(
        BettiUpperBound(
            name=f"rank_two_betti_capacity_{side}_s{simple}_p{summand}",
            degree=2,
            vertex=summand,
            upper=block.strict_arrow_rank_capacity,
        )
        for summand in (0, 1)
        for block in (
            certificate.block(
                certificate_side,
                simple,
                summand,
            ),
        )
        if block.nontrivial
    )


def _with_radical_landing_constraints(
    system: FinitePdFiltrationSystem,
    certificate: RankTwoSecondSyzygyRadicalLandingCertificate,
    *,
    side: ModuleSide,
    simple: int,
) -> FinitePdFiltrationSystem:
    """Apply every coupled arrow-to-radical bound at degree two."""

    certificate_side = _certificate_side_for_route_side(side)
    if len(system.betti) <= 2 or len(system.betti[2]) != 2:
        raise ValueError("degree-two rank-two Betti coordinates are required")
    constraints = list(system.constraints)
    names = {constraint.name for constraint in constraints}
    for summand in (0, 1):
        block = certificate.block(
            certificate_side,
            simple,
            summand,
        )
        if not block.nontrivial:
            continue
        name = f"rank_two_radical_landing_{side}_s{simple}_p{summand}"
        if name in names:
            raise ValueError(f"duplicate constraint name: {name}")
        other = block.other_vertex
        constraints.append(
            IntegralConstraint(
                name=name,
                expression=(
                    IntegralLinear.fixed(block.coupled_upper_constant)
                    - system.betti[2][summand]
                    - system.betti[2][other].scale(block.outgoing_arrow_count)
                ),
                sense=">=",
            )
        )
        names.add(name)
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def _with_higher_syzygy_transition_constraints(
    system: FinitePdFiltrationSystem,
    certificate: RankTwoProjectiveRadicalTransitionCertificate,
    *,
    side: ModuleSide,
) -> FinitePdFiltrationSystem:
    """Bound every later Betti row by filtered projective-radical ranks."""

    certificate_side = _certificate_side_for_route_side(side)
    capacity = certificate.capacity_matrix(certificate_side)
    if any(len(row) != 2 for row in system.betti):
        raise ValueError("rank-two Betti coordinates are required")
    constraints = list(system.constraints)
    names = {constraint.name for constraint in constraints}
    for degree in range(1, system.terminal_degree):
        for vertex in (0, 1):
            name = f"rank_two_higher_syzygy_transition_{side}_d{degree}_p{vertex}"
            if name in names:
                raise ValueError(f"duplicate constraint name: {name}")
            upper = IntegralLinear.fixed(0)
            for source in (0, 1):
                upper += system.betti[degree][source].scale(capacity[vertex][source])
            constraints.append(
                IntegralConstraint(
                    name=name,
                    expression=upper - system.betti[degree + 1][vertex],
                    sense=">=",
                )
            )
            names.add(name)
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def _sum_integral_linear(
    expressions,
) -> IntegralLinear:
    answer = IntegralLinear.fixed(0)
    for expression in expressions:
        answer += expression
    return answer


def _linear_projective_composition(
    betti: tuple[IntegralLinear, ...],
    matrix: Matrix,
) -> tuple[IntegralLinear, IntegralLinear]:
    return tuple(
        _sum_integral_linear(
            betti[source].scale(matrix[target][source])
            for source in (0, 1)
        )
        for target in (0, 1)
    )  # type: ignore[return-value]


def _radical_tail_matrices(
    cartan: Matrix,
    layers: LayerProfile,
) -> tuple[Matrix, ...]:
    zero = ((0, 0), (0, 0))
    tails = [cartan]
    for power in range(1, len(layers) + 1):
        tails.append(
            tuple(
                tuple(
                    sum(
                        layer[target][source]
                        for layer in layers[power - 1 :]
                    )
                    for source in (0, 1)
                )
                for target in (0, 1)
            )
        )
    tails.append(zero)
    return tuple(tails)


def _syzygy_radical_filtration_expressions(
    system: FinitePdFiltrationSystem,
    *,
    cartan: Matrix,
    layers: LayerProfile,
) -> tuple[
    dict[tuple[int, int], tuple[IntegralLinear, IntegralLinear]],
    int,
]:
    """Reconstruct the intrinsic radical tails already used by the system."""

    if any(len(row) != 2 for row in system.betti):
        raise ValueError("rank-two Betti coordinates are required")
    tails = _radical_tail_matrices(cartan, layers)
    last_power = len(layers) + 1
    zero = (IntegralLinear.fixed(0), IntegralLinear.fixed(0))
    omega = {
        0: tuple(
            IntegralLinear.fixed(int(vertex == system.simple))
            for vertex in (0, 1)
        )
    }
    for degree, betti in enumerate(system.betti):
        projective = _linear_projective_composition(betti, cartan)
        omega[degree + 1] = tuple(
            projective[vertex] - omega[degree][vertex]
            for vertex in (0, 1)
        )

    variables = set(system.variables)
    radical = {}
    for degree in range(1, system.terminal_degree + 1):
        radical[degree, 0] = omega[degree]
        if degree == 1 and degree < system.terminal_degree:
            for power in range(1, last_power + 1):
                tail_index = power + 1
                radical[degree, power] = tuple(
                    IntegralLinear.fixed(
                        tails[tail_index][target][system.simple]
                        if tail_index < len(tails)
                        else 0
                    )
                    for target in (0, 1)
                )
            continue
        if degree == system.terminal_degree:
            for power in range(1, last_power + 1):
                radical[degree, power] = (
                    _linear_projective_composition(
                        system.betti[degree],
                        tails[power],
                    )
                )
            continue
        radical[degree, 1] = tuple(
            omega[degree][vertex] - system.betti[degree][vertex]
            for vertex in (0, 1)
        )
        for power in range(2, last_power):
            names = tuple(
                f"x_{degree}_{power}_{vertex}"
                for vertex in (0, 1)
            )
            if any(name not in variables for name in names):
                raise ValueError(
                    "the filtration system lacks an intrinsic radical variable"
                )
            radical[degree, power] = tuple(
                IntegralLinear.variable(name) for name in names
            )
        radical[degree, last_power] = zero
    return radical, last_power


def _with_syzygy_socle_incidence_constraints(
    system: FinitePdFiltrationSystem,
    certificate: RankTwoSyzygySocleIncidenceCertificate,
    *,
    side: ModuleSide,
    cartan: Matrix,
    layers: LayerProfile,
) -> FinitePdFiltrationSystem:
    """Bound every syzygy socle by its preceding projective cover."""

    certificate_side = _certificate_side_for_route_side(side)
    capacities = certificate.capacity_matrix(certificate_side)
    arrow_counts = certificate.outgoing_arrow_counts(certificate_side)
    radical, last_power = _syzygy_radical_filtration_expressions(
        system,
        cartan=cartan,
        layers=layers,
    )
    constraints = list(system.constraints)
    names = {constraint.name for constraint in constraints}
    for degree in range(1, system.terminal_degree + 1):
        predecessor_betti = system.betti[degree - 1]
        for vertex in (0, 1):
            other = 1 - vertex
            upper = _sum_integral_linear(
                predecessor_betti[source].scale(
                    capacities[vertex][source]
                )
                for source in (0, 1)
            )
            for cutoff in range(last_power):
                name = (
                    "rank_two_syzygy_socle_incidence_"
                    f"{side}_d{degree}_p{vertex}_c{cutoff}"
                )
                if name in names:
                    raise ValueError(f"duplicate constraint name: {name}")
                lower = (
                    radical[degree, cutoff][vertex]
                    - radical[degree, cutoff + 1][other].scale(
                        arrow_counts[vertex]
                    )
                )
                expression = upper - lower
                if not expression.coefficients and expression.constant >= 0:
                    continue
                constraints.append(
                    IntegralConstraint(
                        name=name,
                        expression=expression,
                        sense=">=",
                    )
                )
                names.add(name)
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def _terminal_loewy_bound(
    support: RankTwoTerminalLoewySupport,
    *,
    side: str,
    degree: int,
) -> BettiUpperBound:
    short_projective = (
        support.left_short_projective
        if side == "left"
        else support.right_short_projective
    )
    return BettiUpperBound(
        name=f"terminal_loewy_{side}_d{degree}_long_zero",
        degree=degree,
        vertex=1 - short_projective,
        upper=0,
    )


def _with_terminal_socle_capacity_constraint(
    system: FinitePdFiltrationSystem,
    certificate: RankTwoTerminalSocleCapacityCertificate,
    *,
    side: ModuleSide,
) -> FinitePdFiltrationSystem:
    """Force the deepest predecessor layer into the terminal-domain socle."""

    if system.terminal_degree < 2:
        return system
    certificate_side = _certificate_side_for_route_side(side)
    capacity = certificate.side(certificate_side)
    if not capacity.applicable or not capacity.profile_compatible:
        return system
    name = (
        f"rank_two_terminal_socle_capacity_{side}_s{system.simple}_"
        f"d{system.terminal_degree}"
    )
    if any(constraint.name == name for constraint in system.constraints):
        raise ValueError(f"duplicate constraint name: {name}")
    expression = system.betti[system.terminal_degree][capacity.short_projective].scale(
        capacity.short_projective_socle_upper_bound
    ) - system.betti[system.terminal_degree - 1][capacity.long_projective].scale(
        capacity.deepest_top_multiplicity
    )
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=(
            *system.constraints,
            IntegralConstraint(
                name=name,
                expression=expression,
                sense=">=",
            ),
        ),
        betti=system.betti,
    )


def _top_overlap_contradictions(top_floors, bounds):
    contradictions = []
    for floor in top_floors:
        route_side = "left" if floor.module_side == "right" else "right"
        for vertex, lower in enumerate(floor.top_dimension_floors):
            for bound in bounds:
                if (
                    bound.role == "base"
                    and bound.side == route_side
                    and bound.simple == floor.simple_vertex
                    and bound.degree == 2
                    and bound.vertex == vertex
                    and lower > bound.upper
                ):
                    contradictions.append(
                        {
                            "side": route_side,
                            "certificate_module_side": (floor.module_side),
                            "simple": floor.simple_vertex,
                            "vertex": vertex,
                            "top_dimension_floor": lower,
                            "relation_capacity": bound.upper,
                            "bound_id": bound.id,
                        }
                    )
    return tuple(
        sorted(
            contradictions,
            key=lambda row: (
                row["side"],
                row["simple"],
                row["vertex"],
                row["bound_id"],
            ),
        )
    )


def _with_cross_betti_capacity_disjunctions(
    problem: CoupledFinitePdFiltrationProblem,
    certificate: RankTwoSecondSyzygyBettiCapacityCertificate,
    *,
    radical_landing_certificate: (
        RankTwoSecondSyzygyRadicalLandingCertificate | None
    ) = None,
    unconditional_bounds=(),
) -> CoupledFinitePdFiltrationProblem:
    """Build the superseded selector formulation for exact controls.

    Production applies every simple-free block directly. This helper retains
    the former same-side two-cycle formulation only for ablation tests.
    """

    variables = list(problem.system.variables)
    constraints = list(problem.system.constraints)
    names = {constraint.name for constraint in constraints}
    for certificate_side in ("left", "right"):
        route_side: ModuleSide = "left" if certificate_side == "right" else "right"
        forward = certificate.block(certificate_side, 0, 1)
        backward = certificate.block(certificate_side, 1, 0)
        forward_existing = tuple(
            bound.upper
            for bound in unconditional_bounds
            if (
                bound.side == route_side
                and bound.simple == 0
                and bound.degree == 2
                and bound.vertex == 1
            )
        )
        backward_existing = tuple(
            bound.upper
            for bound in unconditional_bounds
            if (
                bound.side == route_side
                and bound.simple == 1
                and bound.degree == 2
                and bound.vertex == 0
            )
        )
        forward_old_is_global = bool(
            forward_existing
            and min(forward_existing) <= forward.strict_arrow_rank_capacity
        )
        backward_old_is_global = bool(
            backward_existing
            and min(backward_existing) <= backward.strict_arrow_rank_capacity
        )
        if radical_landing_certificate is None:
            if (
                not forward.nontrivial
                or not backward.nontrivial
                or forward_old_is_global
                or backward_old_is_global
            ):
                continue
            forward_radical = None
            backward_radical = None
            forward_old_needed = True
            backward_old_needed = True
        else:
            forward_radical = radical_landing_certificate.block(
                certificate_side,
                0,
                1,
            )
            backward_radical = radical_landing_certificate.block(
                certificate_side,
                1,
                0,
            )
            forward_old_needed = forward.nontrivial and not forward_old_is_global
            backward_old_needed = backward.nontrivial and not backward_old_is_global
            forward_branch_nontrivial = forward_old_needed or forward_radical.nontrivial
            backward_branch_nontrivial = (
                backward_old_needed or backward_radical.nontrivial
            )
            if not (forward_branch_nontrivial and backward_branch_nontrivial):
                continue

        selector = f"rank_two_betti_capacity_{route_side}_cross_selector"
        if selector in variables:
            raise ValueError(f"duplicate selector variable: {selector}")
        variables.append(selector)
        selector_expression = IntegralLinear.variable(selector)
        rows = [
            IntegralConstraint(
                name=f"{selector}_binary_upper",
                expression=(IntegralLinear.fixed(1) - selector_expression),
                sense=">=",
            ),
        ]
        if forward_old_needed:
            rows.append(
                IntegralConstraint(
                    name=f"{selector}_forward",
                    expression=(
                        IntegralLinear.fixed(forward.strict_arrow_rank_capacity)
                        + selector_expression.scale(
                            forward.component_dimension
                            - forward.strict_arrow_rank_capacity
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=0,
                            degree=2,
                            vertex=1,
                        )
                    ),
                    sense=">=",
                )
            )
        if backward_old_needed:
            rows.append(
                IntegralConstraint(
                    name=f"{selector}_backward",
                    expression=(
                        IntegralLinear.fixed(backward.component_dimension)
                        - selector_expression.scale(
                            backward.component_dimension
                            - backward.strict_arrow_rank_capacity
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=1,
                            degree=2,
                            vertex=0,
                        )
                    ),
                    sense=">=",
                )
            )

        if forward_radical is not None and forward_radical.nontrivial:
            forward_other = forward_radical.other_vertex
            rows.append(
                IntegralConstraint(
                    name=f"{selector}_radical_landing_forward",
                    expression=(
                        IntegralLinear.fixed(forward_radical.coupled_upper_constant)
                        + selector_expression.scale(
                            forward_radical.excluded_component_dimension
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=0,
                            degree=2,
                            vertex=1,
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=0,
                            degree=2,
                            vertex=forward_other,
                        ).scale(forward_radical.outgoing_arrow_count)
                    ),
                    sense=">=",
                )
            )
        if backward_radical is not None and backward_radical.nontrivial:
            backward_other = backward_radical.other_vertex
            rows.append(
                IntegralConstraint(
                    name=f"{selector}_radical_landing_backward",
                    expression=(
                        IntegralLinear.fixed(
                            backward_radical.coupled_upper_constant
                            + backward_radical.excluded_component_dimension
                        )
                        - selector_expression.scale(
                            backward_radical.excluded_component_dimension
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=1,
                            degree=2,
                            vertex=0,
                        )
                        - problem.betti_expression(
                            side=route_side,
                            simple=1,
                            degree=2,
                            vertex=backward_other,
                        ).scale(backward_radical.outgoing_arrow_count)
                    ),
                    sense=">=",
                )
            )

        if any(row.name in names for row in rows):
            raise ValueError("duplicate cross-capacity constraint name")
        constraints.extend(rows)
        names.update(row.name for row in rows)
    return CoupledFinitePdFiltrationProblem(
        system=FinitePdFiltrationSystem(
            simple=problem.system.simple,
            terminal_degree=problem.system.terminal_degree,
            variables=tuple(variables),
            constraints=tuple(constraints),
            betti=problem.system.betti,
        ),
        rank=problem.rank,
        betti=problem.betti,
    )


def _solve_with_infeasibility_audit(
    system,
    *,
    z3_solver: (ExactRationalLPThenZ3FiltrationSolver | Z3FiltrationSolver),
    audit_prescreen: bool = False,
):
    """Solve with GLPK and exactly confirm closure-producing failures."""

    prescreen = prescreen_filtration_system_interval_gcd(system)
    if prescreen.status == "infeasible" and not audit_prescreen:
        return (
            IntegralFeasibilityResult(
                solver="exact interval/GCD prescreen",
                status="infeasible",
                seconds=0.0,
                values={},
            ),
            None,
            prescreen,
        )
    primary = solve_filtration_system_glpk(system)
    if prescreen.status == "infeasible" and primary.status != "infeasible":
        raise RuntimeError(
            "exact interval/GCD prescreen disagrees with GLPK: "
            f"prescreen={prescreen.status}, GLPK={primary.status}"
        )
    cross_check = None
    if primary.status == "infeasible":
        cross_check = z3_solver.solve(system)
        if cross_check.status != primary.status:
            raise RuntimeError(
                "Route 1 solver disagreement: "
                f"GLPK={primary.status}, "
                f"{z3_solver.label}={cross_check.status}"
            )
    return primary, cross_check, prescreen


def _infeasibility_cross_check_payload(
    result: IntegralFeasibilityResult | None,
) -> dict[str, object] | None:
    """Preserve the exact method and diagnostic behind one audit."""

    if result is None:
        return None
    return {
        "status": result.status,
        "solver": result.solver,
        "seconds": result.seconds,
        "audit": (None if result.audit is None else dict(result.audit)),
    }


def screen_profile_route1(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    allow_quadratic_zeroth_hochschild_homology_closure: bool = True,
    allow_quadratic_cubic_transversality_closure: bool = True,
    allow_generalized_quadratic_cubic_transversality_closure: bool = True,
    allow_cubic_overlap_dimension_closure: bool = True,
    allow_cubic_quartic_contraction_closure: bool = True,
    allow_opposite_cubic_line_quartic_closure: bool = True,
    allow_opposite_cubic_line_saturation_closure: bool = True,
    allow_three_by_two_quartic_capacity_closure: bool = True,
    allow_saturated_quartic_hh0_closure: bool = True,
    allow_saturated_quartic_propagation_closure: bool = True,
    allow_nonsaturated_quartic_transition_closure: bool = True,
    allow_all_degree_line_child_closure: bool = True,
    allow_transverse_line_collapse_closure: bool = True,
    allow_line_parent_two_step_closure: bool = True,
    allow_line_parent_cyclic_defect_closure: bool = True,
    allow_all_degree_tensor_saturation_gap_closure: bool = True,
    allow_tensor_saturation_relay_closure: bool = True,
    allow_backward_saturation_closure: bool = True,
    allow_unique_arrow_hh0_propagation_closure: bool = True,
    allow_degree_one_simple_free_closure: bool = True,
    allow_p3109_global_dimension_five_closure: bool = True,
    allow_radical_landing_closure: bool = True,
    allow_higher_syzygy_transition_closure: bool = True,
    allow_syzygy_socle_incidence_closure: bool = False,
    allow_terminal_socle_capacity_closure: bool = True,
    audit_prescreen: bool = False,
    z3_solver: (
        ExactRationalLPThenZ3FiltrationSolver | Z3FiltrationSolver | None
    ) = None,
) -> dict[str, object]:
    """Run the complete direct numerical funnel for one necessary profile."""

    started = time.perf_counter()
    tuple_count = terminal_degree_tuple_count(global_dimension_bound)
    global_dimension_floor = certified_global_dimension_floor(
        dimension=profile.dimension,
    )
    minimum_global_dimension = int(global_dimension_floor["minimum"])
    excluded_tuple_count = terminal_degree_tuple_count(
        min(global_dimension_bound, minimum_global_dimension - 1)
    )
    theory_screen = {
        **global_dimension_floor,
        "excluded_terminal_tuple_count": excluded_tuple_count,
        "remaining_terminal_tuple_count": tuple_count - excluded_tuple_count,
    }
    configured = _runner_profile(profile, global_dimension_bound)
    if tuple_count == 0:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 10 forces every simple on both sides to have "
                "projective dimension at least three"
            ),
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }
    if global_dimension_bound < minimum_global_dimension:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                f"{global_dimension_floor['claim']} excludes finite global "
                f"dimension at most {global_dimension_bound}"
            ),
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    p3109_gldim_five = (
        rank_two_p3109_global_dimension_five_certificate(
            profile.cartan,
            profile.arrows,
            profile.layers,
        )
        if allow_p3109_global_dimension_five_closure
        else None
    )
    profile_gldim_five = None
    profile_gldim_five_closure_kind = None
    profile_gldim_five_payload_key = None
    profile_gldim_five_detail = None
    profile_gldim_five_evidence = None
    if p3109_gldim_five is not None:
        profile_gldim_five = p3109_gldim_five
        profile_gldim_five_closure_kind = (
            "rank-two-p3109-global-dimension-five"
        )
        profile_gldim_five_payload_key = "p3109_global_dimension_five"
        profile_gldim_five_detail = (
            "Claim 55's terminal-filtration lower bound and "
            "transverse-four-plane relation cap contradict on P3109"
        )
        profile_gldim_five_evidence = (
            "cartan-determinant-counterexample:55"
        )
    if (
        profile_gldim_five is not None
        and profile_gldim_five.closes_global_dimension_at_most_five
        and global_dimension_bound
        < profile_gldim_five.minimum_finite_global_dimension
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": profile_gldim_five_detail,
            "closure_kind": profile_gldim_five_closure_kind,
            profile_gldim_five_payload_key: (
                profile_gldim_five.to_dict()
            ),
            "evidence": profile_gldim_five_evidence,
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }
    effective_minimum_global_dimension = max(
        minimum_global_dimension,
        (
            profile_gldim_five.minimum_finite_global_dimension
            if profile_gldim_five is not None
            else minimum_global_dimension
        ),
    )

    if allow_degree_one_simple_free_closure:
        left_loewy_lengths = bipartite_projective_loewy_lengths(profile.layers)
        right_loewy_lengths = bipartite_projective_loewy_lengths(
            opposite_bipartite_layers(profile.layers)
        )
        degree_one_simple_free = (
            rank_two_degree_one_simple_free_certificate(
                profile.cartan,
                profile.layers,
            )
            if (
                len(set(left_loewy_lengths)) == 2 and len(set(right_loewy_lengths)) == 2
            )
            else None
        )
    else:
        degree_one_simple_free = None
    if degree_one_simple_free is not None and degree_one_simple_free.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 43 excludes the maximal-projective-dimension "
                "simple from every first syzygy"
            ),
            "closure_kind": "rank-two-degree-one-simple-free",
            "degree_one_simple_free": degree_one_simple_free.to_dict(),
            "evidence": "cartan-determinant-counterexample:43",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    quadratic_hh0 = (
        rank_two_quadratic_hh0_profile_certificate(profile.layers)
        if allow_quadratic_zeroth_hochschild_homology_closure
        else None
    )
    if quadratic_hh0 is not None and quadratic_hh0.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 45 forces the radical-cube-zero quotient to have "
                "zeroth Hochschild homology of dimension greater than two"
            ),
            "closure_kind": "rank-two-quadratic-hh0-dimension",
            "quadratic_hh0_profile": quadratic_hh0.to_dict(),
            "evidence": "cartan-determinant-counterexample:45",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    unique_arrow_hh0 = (
        rank_two_unique_arrow_hh0_propagation_certificate(profile.layers)
        if allow_unique_arrow_hh0_propagation_closure
        else None
    )
    if (
        unique_arrow_hh0 is not None
        and rank_two_cartan_determinant(profile.cartan) == -1
        and unique_arrow_hh0.closes_determinant_minus_one_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 45 forces J^4=0 when one arrow direction is "
                "unique, contradicting the determinant-minus-one "
                "finite-global-dimension constraints"
            ),
            "closure_kind": "rank-two-unique-arrow-hh0-propagation",
            "unique_arrow_hh0_propagation": unique_arrow_hh0.to_dict(),
            "evidence": "cartan-determinant-counterexample:45",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    quadratic_cubic = (
        rank_two_quadratic_cubic_transversality_certificate(
            profile.layers,
            generalized=(allow_generalized_quadratic_cubic_transversality_closure),
        )
        if allow_quadratic_cubic_transversality_closure
        else None
    )
    if quadratic_cubic is not None and quadratic_cubic.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 46 bounds the compatible universal cubic layer "
                "below the prescribed dimension"
            ),
            "closure_kind": ("rank-two-quadratic-cubic-transversality"),
            "quadratic_cubic_transversality": (quadratic_cubic.to_dict()),
            "evidence": "cartan-determinant-counterexample:46",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    cubic_overlap_dimension = (
        rank_two_cubic_overlap_dimension_certificate(profile.layers)
        if allow_cubic_overlap_dimension_closure
        else None
    )
    if cubic_overlap_dimension is not None and cubic_overlap_dimension.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 46's dimension-sensitive contraction and "
                "outer-factor bounds place the universal cubic layer "
                "below the prescribed dimension"
            ),
            "closure_kind": "rank-two-cubic-overlap-dimension",
            "cubic_overlap_dimension": (cubic_overlap_dimension.to_dict()),
            "evidence": "cartan-determinant-counterexample:46",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    cubic_quartic_contraction = (
        rank_two_cubic_quartic_contraction_certificate(profile.layers)
        if allow_cubic_quartic_contraction_closure
        else None
    )
    if (
        cubic_quartic_contraction is not None
        and cubic_quartic_contraction.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claims 52 and 53's cubic contractions bound the quartic "
                "components and their universal coupled total"
            ),
            "closure_kind": "rank-two-cubic-quartic-contraction",
            "cubic_quartic_contraction": (cubic_quartic_contraction.to_dict()),
            "evidence": [
                "cartan-determinant-counterexample:52",
                "cartan-determinant-counterexample:53",
            ],
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    opposite_cubic_line_quartic = (
        rank_two_opposite_cubic_line_quartic_certificate(profile.layers)
        if (
            allow_cubic_quartic_contraction_closure
            and allow_opposite_cubic_line_quartic_closure
        )
        else None
    )
    if (
        opposite_cubic_line_quartic is not None
        and opposite_cubic_line_quartic.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 52's opposite cubic line bounds both universal "
                "quartic components below the prescribed dimension"
            ),
            "closure_kind": "rank-two-opposite-cubic-line-quartic",
            "opposite_cubic_line_quartic": (opposite_cubic_line_quartic.to_dict()),
            "evidence": "cartan-determinant-counterexample:52",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    opposite_cubic_line_saturation = (
        rank_two_opposite_cubic_line_saturation_certificate(profile.layers)
        if (
            allow_cubic_quartic_contraction_closure
            and allow_opposite_cubic_line_quartic_closure
            and allow_opposite_cubic_line_saturation_closure
        )
        else None
    )
    if (
        opposite_cubic_line_saturation is not None
        and opposite_cubic_line_saturation.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 52's opposite cubic line saturation theorem "
                "bounds the universal quartic components and their "
                "total, and excludes saturated mixed pairs"
            ),
            "closure_kind": ("rank-two-opposite-cubic-line-saturation"),
            "opposite_cubic_line_saturation": (
                opposite_cubic_line_saturation.to_dict()
            ),
            "evidence": "cartan-determinant-counterexample:52",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    three_by_two_quartic_capacity = (
        rank_two_three_by_two_quartic_capacity_certificate(profile.layers)
        if (
            allow_cubic_quartic_contraction_closure
            and allow_opposite_cubic_line_quartic_closure
            and allow_three_by_two_quartic_capacity_closure
        )
        else None
    )
    if (
        three_by_two_quartic_capacity is not None
        and three_by_two_quartic_capacity.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 52's three-by-two cubic hyperplane theorem "
                "bounds the universal quartic layer below the "
                "prescribed dimension"
            ),
            "closure_kind": "rank-two-three-by-two-quartic-capacity",
            "three_by_two_quartic_capacity": (three_by_two_quartic_capacity.to_dict()),
            "evidence": "cartan-determinant-counterexample:52",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    saturated_quartic_hh0 = (
        rank_two_saturated_quartic_hh0_certificate(
            profile.layers,
            include_propagation=(allow_saturated_quartic_propagation_closure),
        )
        if allow_saturated_quartic_hh0_closure
        else None
    )
    if saturated_quartic_hh0 is not None and saturated_quartic_hh0.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 51's saturated two-by-two quartic theorem "
                "forces excess cyclic trace, violates overlap capacity, "
                "or forces the radical layers to terminate"
            ),
            "closure_kind": "rank-two-saturated-quartic-hh0",
            "saturated_quartic_hh0": saturated_quartic_hh0.to_dict(),
            "evidence": "cartan-determinant-counterexample:51",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    tensor_ceiling_cyclic_core = (
        rank_two_tensor_ceiling_cyclic_core_certificate(profile.layers)
        if allow_saturated_quartic_propagation_closure
        else None
    )
    if (
        tensor_ceiling_cyclic_core is not None
        and tensor_ceiling_cyclic_core.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 51's tensor-ceiling cyclic core forces a "
                "proper-child transition below the prescribed "
                "radical layers"
            ),
            "closure_kind": "rank-two-tensor-ceiling-cyclic-core",
            "tensor_ceiling_cyclic_core": (
                tensor_ceiling_cyclic_core.to_dict()
            ),
            "evidence": "cartan-determinant-counterexample:51",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    nonsaturated_quartic = (
        rank_two_nonsaturated_quartic_transition_certificate(profile.layers)
        if allow_nonsaturated_quartic_transition_closure
        else None
    )
    if nonsaturated_quartic is not None and nonsaturated_quartic.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 51's nonsaturated two-by-two transition places "
                "the universal quartic layer below the prescribed "
                "dimension"
            ),
            "closure_kind": ("rank-two-nonsaturated-quartic-transition"),
            "nonsaturated_quartic_transition": (nonsaturated_quartic.to_dict()),
            "evidence": "cartan-determinant-counterexample:51",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    all_degree_line_child = (
        rank_two_all_degree_line_child_certificate(profile.layers)
        if allow_all_degree_line_child_closure
        else None
    )
    one_step_line_child_closes = (
        all_degree_line_child is not None
        and bool(all_degree_line_child.violating_bound_coordinates)
        and (
            allow_transverse_line_collapse_closure
            or bool(
                rank_two_all_degree_line_child_certificate(
                    profile.layers,
                    include_transverse_collapse=False,
                ).violating_bound_coordinates
            )
        )
    )
    all_degree_line_child_closes = (
        all_degree_line_child is not None
        and (
            one_step_line_child_closes
            or (
                allow_line_parent_two_step_closure
                and bool(
                    all_degree_line_child.two_step_violating_parent_coordinates
                )
            )
            or (
                allow_line_parent_cyclic_defect_closure
                and (
                    bool(
                        all_degree_line_child
                        .odd_line_cyclic_defect_violating_coordinates
                    )
                    or bool(
                        all_degree_line_child
                        .even_line_cyclic_defect_violating_coordinates
                    )
                )
            )
        )
    )
    if all_degree_line_child_closes:
        assert all_degree_line_child is not None
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 53's line-parent bounds, the all-degree transverse "
                "line collapse, cyclic-defect refinements, or two-step "
                "universal capacities are incompatible with the prescribed "
                "layers"
            ),
            "closure_kind": "rank-two-all-degree-line-child",
            "all_degree_line_child": all_degree_line_child.to_dict(),
            "evidence": [
                "cartan-determinant-counterexample:53",
                "cartan-determinant-counterexample:61",
            ],
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    all_degree_tensor_saturation_gap = (
        rank_two_all_degree_tensor_saturation_gap_certificate(
            profile.layers,
            include_relay=allow_tensor_saturation_relay_closure,
        )
        if allow_all_degree_tensor_saturation_gap_closure
        else None
    )
    if (
        all_degree_tensor_saturation_gap is not None
        and all_degree_tensor_saturation_gap.closes_profile
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 14's tensor saturation gap or two-step relay is "
                "incompatible with the prescribed radical layers"
            ),
            "closure_kind": ("rank-two-all-degree-tensor-saturation-gap"),
            "all_degree_tensor_saturation_gap": (
                all_degree_tensor_saturation_gap.to_dict()
            ),
            "evidence": "cartan-determinant-counterexample:14",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    backward_saturation = (
        rank_two_backward_saturation_certificate(profile.layers)
        if allow_backward_saturation_closure
        else None
    )
    if backward_saturation is not None and backward_saturation.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claims 14 and 46 force any following component above "
                "the saturation-gap ceiling into a universally saturated "
                "overlap that must fit backward inside its parent; "
                "quadratic transversality makes the cubic-parent bound "
                "strict"
            ),
            "closure_kind": "rank-two-backward-tensor-saturation",
            "backward_saturation": backward_saturation.to_dict(),
            "evidence": [
                "cartan-determinant-counterexample:14",
                "cartan-determinant-counterexample:46",
            ],
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    loewy_lengths = projective_loewy_lengths(profile)
    opposite_loewy_lengths = bipartite_projective_loewy_lengths(
        opposite_bipartite_layers(profile.layers)
    )
    if (
        loewy_lengths[0] == loewy_lengths[1]
        or opposite_loewy_lengths[0] == opposite_loewy_lengths[1]
    ):
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 8 forces every nonsemisimple algebra with uniform "
                "source-projective Loewy length to have infinite global "
                "dimension"
            ),
            "closure_kind": "uniform-projective-loewy-length",
            "projective_loewy_lengths": loewy_lengths,
            "opposite_projective_loewy_lengths": (opposite_loewy_lengths),
            "evidence": "cartan-determinant-counterexample:8",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    terminal_support = rank_two_terminal_loewy_support(profile.layers)
    supported_terminal_tuples = terminal_loewy_degree_tuples(
        bound=global_dimension_bound,
        minimum_global_dimension=effective_minimum_global_dimension,
        support=terminal_support,
    )
    terminal_support_screen = {
        **terminal_support.to_dict(),
        "claim10_terminal_tuple_count": tuple_count,
        "after_global_dimension_floor": (
            theory_screen["remaining_terminal_tuple_count"]
        ),
        "supported_terminal_tuple_count": len(supported_terminal_tuples),
        "additional_excluded_terminal_tuple_count": (
            theory_screen["remaining_terminal_tuple_count"]
            - len(supported_terminal_tuples)
        ),
        "profile_global_dimension_floor": (
            {
                "minimum": (
                    profile_gldim_five.minimum_finite_global_dimension
                ),
                "claim": profile_gldim_five_evidence,
                "certificate": profile_gldim_five.to_dict(),
            }
            if profile_gldim_five is not None
            else None
        ),
    }
    terminal_socle_capacity = rank_two_terminal_socle_capacity_certificate(
        profile.layers
    )
    if allow_terminal_socle_capacity_closure and terminal_socle_capacity.closes_profile:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 43's filtered projective-socle capacity is "
                "negative on a terminal module side"
            ),
            "closure_kind": "rank-two-terminal-socle-profile-capacity",
            "terminal_top_socle_capacity": (terminal_socle_capacity.to_dict()),
            "evidence": "cartan-determinant-counterexample:43",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }
    if not supported_terminal_tuples:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 43's terminal Ext diamond leaves no terminal "
                "projective-dimension tuple"
            ),
            "closure_kind": "rank-two-terminal-loewy-support",
            "terminal_loewy_support": terminal_support_screen,
            "evidence": "cartan-determinant-counterexample:43",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    try:
        filtered_rank = rank_two_filtered_rank_certificate(profile.layers)
    except ValueError as error:
        if "rank-two strict-kernel recurrence is negative" not in str(error):
            raise
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "profile violates the Claim-42 rank-two strict-kernel "
                f"recurrence: {error}"
            ),
            "closure_kind": "rank-two-strict-kernel-impossible",
            "rank_two_recurrence_error": str(error),
            "evidence": "cartan-determinant-counterexample:42",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    unique_arrow = unique_arrow_second_syzygy_certificate(profile.layers)
    if unique_arrow is not None:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 42 forces the simple at a unique-arrow source to "
                "split from its second syzygy"
            ),
            "closure_kind": "unique-arrow-second-syzygy-split",
            "unique_arrow_second_syzygy": unique_arrow.to_dict(),
            "evidence": "cartan-determinant-counterexample:42",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    if filtered_rank is not None:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 42 forces a rank-two source simple to split "
                "from its second syzygy by filtered rank capacity"
            ),
            "closure_kind": "rank-two-filtered-rank-split",
            "rank_two_filtered_rank": filtered_rank.to_dict(),
            "evidence": "cartan-determinant-counterexample:42",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    try:
        bounds = expand_profile_bounds(configured)
    except ValueError as error:
        if "overlap-infeasible profile" not in str(error):
            raise
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": f"profile violates overlap capacity: {error}",
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    top_floors = rank_two_second_syzygy_top_floors(profile.layers)
    betti_capacity = rank_two_second_syzygy_betti_capacity_certificate(profile.layers)
    radical_landing = rank_two_second_syzygy_radical_landing_certificate(profile.layers)
    higher_syzygy_transition = rank_two_projective_radical_transition_certificate(
        profile.layers
    )
    syzygy_socle_incidence = (
        rank_two_syzygy_socle_incidence_certificate(profile.layers)
        if allow_syzygy_socle_incidence_closure
        else None
    )
    top_overlap_contradictions = _top_overlap_contradictions(
        top_floors,
        bounds,
    )
    if top_overlap_contradictions:
        return {
            "schema": ROUTE1_SCHEMA,
            "profile": profile.id,
            "decision": "closed",
            "detail": (
                "Claim 42's filtered-rank lower bound on a degree-two "
                "Betti coordinate exceeds Claim 14's relation-overlap "
                "upper bound"
            ),
            "closure_kind": "rank-two-second-syzygy-top-capacity",
            "second_syzygy_top_floors": [floor.to_dict() for floor in top_floors],
            "second_syzygy_betti_capacity": betti_capacity.to_dict(),
            "top_overlap_contradictions": list(top_overlap_contradictions),
            "evidence": [
                "cartan-determinant-counterexample:14",
                "cartan-determinant-counterexample:42",
            ],
            "terminal_tuple_cover": "exhaustive",
            "terminal_tuple_count": tuple_count,
            "global_dimension_floor": theory_screen,
            "surviving_terminal_tuples": [],
            "seconds": time.perf_counter() - started,
        }

    systems = {}
    simple_rows = []
    solver_calls = 0
    solver_seconds = 0.0
    cross_check_calls = 0
    cross_check_seconds = 0.0
    cross_check_kind_counts: dict[str, int] = {}
    prescreen_calls = 0
    prescreen_infeasible = 0
    prescreen_seconds = 0.0
    exact_audit_solver = (
        z3_solver if z3_solver is not None else ExactRationalLPThenZ3FiltrationSolver()
    )
    supported_degrees = {
        key: tuple(sorted({degrees[index] for degrees in supported_terminal_tuples}))
        for index, key in enumerate(SYSTEM_KEYS)
    }
    for side, simple in SYSTEM_KEYS:
        cartan, arrows, layers = _side_data(configured, side)
        degree_rows = []
        for degree in supported_degrees[side, simple]:
            system = build_finite_pd_filtration_system(
                cartan=cartan,
                arrows=arrows,
                layers=layers,
                simple=simple,
                terminal_degree=degree,
            )
            if system is None:
                degree_rows.append({"degree": degree, "status": "fixed_contradiction"})
                continue
            enriched = with_betti_lower_bounds(
                with_betti_upper_bounds(
                    system,
                    (
                        *_local_bounds(bounds, side, simple),
                        *_local_betti_capacity_bounds(
                            betti_capacity,
                            side,
                            simple,
                        ),
                        _terminal_loewy_bound(
                            terminal_support,
                            side=side,
                            degree=degree,
                        ),
                    ),
                ),
                _local_top_floor_bounds(
                    top_floors,
                    side,
                    simple,
                ),
            )
            if allow_radical_landing_closure:
                enriched = _with_radical_landing_constraints(
                    enriched,
                    radical_landing,
                    side=side,
                    simple=simple,
                )
            if allow_higher_syzygy_transition_closure:
                enriched = _with_higher_syzygy_transition_constraints(
                    enriched,
                    higher_syzygy_transition,
                    side=side,
                )
            if allow_syzygy_socle_incidence_closure:
                assert syzygy_socle_incidence is not None
                enriched = _with_syzygy_socle_incidence_constraints(
                    enriched,
                    syzygy_socle_incidence,
                    side=side,
                    cartan=cartan,
                    layers=layers,
                )
            if allow_terminal_socle_capacity_closure:
                enriched = _with_terminal_socle_capacity_constraint(
                    enriched,
                    terminal_socle_capacity,
                    side=side,
                )
            result, cross_check, prescreen = _solve_with_infeasibility_audit(
                enriched,
                z3_solver=exact_audit_solver,
                audit_prescreen=audit_prescreen,
            )
            prescreen_calls += 1
            prescreen_seconds += prescreen.seconds
            if prescreen.status == "infeasible":
                prescreen_infeasible += 1
            if result.solver == "GLPK":
                solver_calls += 1
                solver_seconds += result.seconds
            if cross_check is not None:
                cross_check_calls += 1
                cross_check_seconds += cross_check.seconds
                audit = cross_check.audit
                kind = audit.get("kind") if isinstance(audit, dict) else None
                if isinstance(kind, str):
                    cross_check_kind_counts[kind] = (
                        cross_check_kind_counts.get(kind, 0) + 1
                    )
            degree_rows.append(
                {
                    "degree": degree,
                    "status": result.status,
                    "prescreen": asdict(prescreen),
                    "infeasibility_cross_check": (
                        _infeasibility_cross_check_payload(cross_check)
                    ),
                    "variables": len(enriched.variables),
                    "constraints": len(enriched.constraints),
                }
            )
            if result.status == "feasible":
                systems[side, simple, degree] = enriched
        simple_rows.append(
            {
                "side": side,
                "simple": simple,
                "degrees": degree_rows,
                "feasible_degrees": [
                    row["degree"] for row in degree_rows if row["status"] == "feasible"
                ],
            }
        )

    choices = {
        (row["side"], row["simple"]): tuple(row["feasible_degrees"])
        for row in simple_rows
    }
    if any(not choices[key] for key in SYSTEM_KEYS):
        candidate_tuples = ()
    else:
        candidate_tuples = tuple(
            degrees
            for degrees in supported_terminal_tuples
            if all(
                degree in choices[key]
                for key, degree in zip(
                    SYSTEM_KEYS,
                    degrees,
                    strict=True,
                )
            )
        )

    coupled_rows = []
    survivors = []
    for degrees in candidate_tuples:
        parts = {
            key: systems[key + (degree,)]
            for key, degree in zip(SYSTEM_KEYS, degrees, strict=True)
        }
        try:
            problem = couple_ext_transpose_filtration_problem(parts)
        except FixedExtTransposeContradiction as error:
            coupled_rows.append(
                {
                    "terminal_degrees": degrees,
                    "status": "fixed_ext_contradiction",
                    "detail": str(error),
                }
            )
            continue
        result, cross_check, prescreen = _solve_with_infeasibility_audit(
            problem.system,
            z3_solver=exact_audit_solver,
            audit_prescreen=audit_prescreen,
        )
        prescreen_calls += 1
        prescreen_seconds += prescreen.seconds
        if prescreen.status == "infeasible":
            prescreen_infeasible += 1
        if result.solver == "GLPK":
            solver_calls += 1
            solver_seconds += result.seconds
        if cross_check is not None:
            cross_check_calls += 1
            cross_check_seconds += cross_check.seconds
            audit = cross_check.audit
            kind = audit.get("kind") if isinstance(audit, dict) else None
            if isinstance(kind, str):
                cross_check_kind_counts[kind] = cross_check_kind_counts.get(kind, 0) + 1
        coupled_rows.append(
            {
                "terminal_degrees": degrees,
                "status": result.status,
                "prescreen": asdict(prescreen),
                "infeasibility_cross_check": (
                    _infeasibility_cross_check_payload(cross_check)
                ),
                "variables": len(problem.system.variables),
                "constraints": len(problem.system.constraints),
            }
        )
        if result.status == "feasible":
            survivors.append(degrees)

    return {
        "schema": ROUTE1_SCHEMA,
        "profile": profile.id,
        "decision": "closed" if not survivors else "survives",
        "terminal_tuple_cover": "exhaustive",
        "terminal_tuple_count": tuple_count,
        "global_dimension_floor": theory_screen,
        "individual_systems": simple_rows,
        "coupled_tuple_count": len(candidate_tuples),
        "coupled_rows": coupled_rows,
        "surviving_terminal_tuples": survivors,
        "terminal_loewy_support": terminal_support_screen,
        "bounds": [asdict(bound) for bound in bounds],
        "second_syzygy_top_floors": [floor.to_dict() for floor in top_floors],
        "second_syzygy_betti_capacity": betti_capacity.to_dict(),
        "second_syzygy_radical_landing": radical_landing.to_dict(),
        "higher_syzygy_transition": higher_syzygy_transition.to_dict(),
        **(
            {"syzygy_socle_incidence": syzygy_socle_incidence.to_dict()}
            if syzygy_socle_incidence is not None
            else {}
        ),
        "terminal_top_socle_capacity": (terminal_socle_capacity.to_dict()),
        "solver": "GLPK",
        "infeasibility_cross_check_solver": exact_audit_solver.label,
        "prescreen": "exact interval/GCD propagation",
        "prescreen_audit_mode": audit_prescreen,
        "prescreen_calls": prescreen_calls,
        "prescreen_infeasible": prescreen_infeasible,
        "prescreen_seconds": prescreen_seconds,
        "solver_calls": solver_calls,
        "solver_seconds": solver_seconds,
        "cross_check_calls": cross_check_calls,
        "cross_check_seconds": cross_check_seconds,
        "infeasibility_cross_check_counts": dict(
            sorted(cross_check_kind_counts.items())
        ),
        "seconds": time.perf_counter() - started,
    }
