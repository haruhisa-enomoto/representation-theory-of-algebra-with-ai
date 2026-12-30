"""Rank-generic Route-1 screens for configured radical-layer profiles."""

from __future__ import annotations

import re
import time
from dataclasses import asdict
from pathlib import Path

from lib.cartan_search import (
    CoupledBettiUpperBound,
    CoupledFinitePdFiltrationProblem,
    FixedExtTransposeContradiction,
    build_finite_pd_filtration_system,
    couple_ext_transpose_filtration_problem,
    enumerate_filtration_system_projection_z3,
    matrix_transpose,
    solve_filtration_system_cbc,
    solve_filtration_system_glpk,
    with_coupled_betti_upper_bounds,
)

from .models import (
    BettiBoundSpec,
    BoundProviderSpec,
    ProfileSpec,
    StageSpec,
    field_scope_applies,
)
from .state import atomic_write_json


def _source_layers(profile: ProfileSpec) -> tuple[tuple[int, int], ...]:
    if profile.rank != 2:
        raise ValueError("bipartite source layers require rank two")
    answer = []
    for degree, layer in enumerate(profile.layers, start=1):
        row = []
        for source in range(2):
            expected_target = (source + degree) % 2
            row.append(layer[expected_target][source])
            if any(
                layer[target][source]
                for target in range(2)
                if target != expected_target
            ):
                raise ValueError("rank-two provider requires bipartite radical layers")
        answer.append(tuple(row))
    return tuple(answer)


def _provided_bound(
    provider: BoundProviderSpec,
    *,
    side: str,
    simple: int,
    vertex: int,
    upper: int,
    suffix: str,
) -> BettiBoundSpec:
    return BettiBoundSpec(
        id=(f"{provider.id}__{suffix}__{side}_s{simple}_b2_p{vertex}"),
        role=provider.role,
        side=side,
        simple=simple,
        degree=2,
        vertex=vertex,
        upper=upper,
        provenance=provider.provenance,
        field_scope=provider.field_scope,
        evidence=provider.evidence,
    )


def _overlap_bounds(
    profile: ProfileSpec,
    provider: BoundProviderSpec,
) -> tuple[BettiBoundSpec, ...]:
    from lib.cartan_rank_two import (
        all_relation_overlap_product_capacity_terms,
        odd_relation_overlap_product_capacity_terms,
        opposite_bipartite_layers,
    )

    source_layers = _source_layers(profile)
    answer = []
    for side in provider.sides:
        side_layers = (
            source_layers
            if side == "left"
            else opposite_bipartite_layers(source_layers)
        )
        all_terms = all_relation_overlap_product_capacity_terms(side_layers)
        odd_terms = odd_relation_overlap_product_capacity_terms(side_layers)
        if not all(term.profile_feasible for term in (*all_terms, *odd_terms)):
            raise ValueError(
                f"bound provider {provider.id} received an overlap-infeasible profile"
            )
        all_capacity = [[0, 0], [0, 0]]
        for term in all_terms:
            for simple in range(2):
                target = (simple + term.relation_degree) % 2
                upper = term.upper_bounds[simple]
                if upper < 0:
                    raise ValueError("overlap capacity became negative")
                all_capacity[simple][target] += upper
        odd_capacity = [
            sum(term.upper_bounds[simple] for term in odd_terms) for simple in range(2)
        ]
        for simple in range(2):
            for vertex in range(2):
                answer.append(
                    _provided_bound(
                        provider,
                        side=side,
                        simple=simple,
                        vertex=vertex,
                        upper=all_capacity[simple][vertex],
                        suffix="all",
                    )
                )
            answer.append(
                _provided_bound(
                    provider,
                    side=side,
                    simple=simple,
                    vertex=1 - simple,
                    upper=odd_capacity[simple],
                    suffix="odd",
                )
            )
    return tuple(answer)


def _relation_layer_bounds(
    profile: ProfileSpec,
    provider: BoundProviderSpec,
) -> tuple[BettiBoundSpec, ...]:
    # This validates the parity convention used below against the actual
    # radical-layer support, rather than inferring it from rank alone.
    _source_layers(profile)
    matrix = [[0, 0], [0, 0]]
    for degree, layer in enumerate(provider.relation_layers, start=1):
        for simple, value in enumerate(layer):
            matrix[simple][(simple + degree) % 2] += value
    answer = []
    for side in provider.sides:
        side_matrix = (
            matrix
            if side == "left"
            else [list(row) for row in zip(*matrix, strict=True)]
        )
        for simple in range(2):
            for vertex in range(2):
                answer.append(
                    _provided_bound(
                        provider,
                        side=side,
                        simple=simple,
                        vertex=vertex,
                        upper=side_matrix[simple][vertex],
                        suffix="relations",
                    )
                )
    return tuple(answer)


def expand_profile_bounds(
    profile: ProfileSpec,
) -> tuple[BettiBoundSpec, ...]:
    """Expand checked providers and validate unique bound identifiers."""

    answer = list(profile.bounds)
    for provider in profile.bound_providers:
        if provider.kind == "rank-two-overlap-capacity":
            answer.extend(_overlap_bounds(profile, provider))
        elif provider.kind == "bipartite-relation-layers":
            answer.extend(_relation_layer_bounds(profile, provider))
        else:  # configuration validation guards this branch
            raise AssertionError(provider.kind)
    ids = [bound.id for bound in answer]
    if len(ids) != len(set(ids)):
        raise ValueError("expanded Betti-bound identifiers must be distinct")
    solver_ids = [re.sub(r"[^A-Za-z0-9_]", "_", name) for name in ids]
    if len(solver_ids) != len(set(solver_ids)):
        raise ValueError(
            "expanded Betti-bound identifiers collide after solver escaping"
        )
    mismatched = [
        bound.id
        for bound in answer
        if not field_scope_applies(bound.field_scope, profile.field)
    ]
    if mismatched:
        raise ValueError(
            f"bounds do not apply to profile field {profile.field}: "
            + ", ".join(mismatched)
        )
    return tuple(answer)


def _coupled_bound(bound: BettiBoundSpec) -> CoupledBettiUpperBound:
    return CoupledBettiUpperBound(
        name=re.sub(r"[^A-Za-z0-9_]", "_", bound.id),
        side=bound.side,
        simple=bound.simple,
        degree=bound.degree,
        vertex=bound.vertex,
        upper=bound.upper,
    )


def _build_problem(
    profile: ProfileSpec,
    terminal_degrees: tuple[int, ...],
    base_bounds: tuple[BettiBoundSpec, ...],
) -> tuple[CoupledFinitePdFiltrationProblem | None, str | None]:
    rank = profile.rank
    systems = {}
    for side_index, side in enumerate(("left", "right")):
        cartan = profile.cartan if side == "left" else matrix_transpose(profile.cartan)
        arrows = profile.arrows if side == "left" else matrix_transpose(profile.arrows)
        layers = (
            profile.layers
            if side == "left"
            else tuple(matrix_transpose(layer) for layer in profile.layers)
        )
        for simple in range(rank):
            degree = terminal_degrees[side_index * rank + simple]
            system = build_finite_pd_filtration_system(
                cartan=cartan,
                arrows=arrows,
                layers=layers,
                simple=simple,
                terminal_degree=degree,
            )
            if system is None:
                return (
                    None,
                    f"{side} simple {simple} has a fixed contradiction "
                    f"at terminal degree {degree}",
                )
            systems[side, simple] = system
    try:
        problem = couple_ext_transpose_filtration_problem(systems)
    except FixedExtTransposeContradiction as error:
        return None, f"Ext-transpose fixed contradiction: {error}"
    return (
        with_coupled_betti_upper_bounds(
            problem,
            tuple(_coupled_bound(bound) for bound in base_bounds),
        ),
        None,
    )


def _solve(problem: CoupledFinitePdFiltrationProblem, solver: str):
    if solver == "glpk":
        return solve_filtration_system_glpk(problem.system)
    if solver == "cbc":
        return solve_filtration_system_cbc(problem.system)
    raise AssertionError(solver)


def _solve_checked(
    problem: CoupledFinitePdFiltrationProblem,
    *,
    solver: str,
    cross_check_solver: str | None,
):
    primary = _solve(problem, solver)
    cross = None
    if cross_check_solver is not None:
        cross = _solve(problem, cross_check_solver)
        if cross.status != primary.status:
            raise RuntimeError(
                f"solver disagreement: {solver}={primary.status}, "
                f"{cross_check_solver}={cross.status}"
            )
    return primary, cross


def _bound_value(
    problem: CoupledFinitePdFiltrationProblem,
    bound: BettiBoundSpec,
    values,
) -> int:
    return problem.betti_expression(
        side=bound.side,
        simple=bound.simple,
        degree=bound.degree,
        vertex=bound.vertex,
    ).evaluate(values)


def _projection_coordinates(
    problem: CoupledFinitePdFiltrationProblem,
    degrees: tuple[int, ...],
):
    return tuple(
        (
            degree,
            simple,
            vertex,
            problem.betti_expression(
                side="left",
                simple=simple,
                degree=degree,
                vertex=vertex,
            ),
        )
        for degree in degrees
        for simple in range(problem.rank)
        for vertex in range(problem.rank)
    )


def _projected_cut_value(
    point: tuple[int, ...],
    coordinate_index: dict[tuple[int, int, int], int],
    bound: BettiBoundSpec,
) -> int:
    simple = bound.simple
    vertex = bound.vertex
    if bound.side == "right":
        simple, vertex = vertex, simple
    try:
        index = coordinate_index[bound.degree, simple, vertex]
    except KeyError as error:
        raise ValueError(
            f"projection omits cut coordinate for bound {bound.id}"
        ) from error
    return point[index]


def run_route1(
    profile: ProfileSpec,
    stage: StageSpec,
    artifact_directory: Path | None = None,
) -> dict[str, object]:
    """Run one configured Route-1 variant on every terminal tuple."""

    if stage.kind != "route1" or stage.variant is None:
        raise ValueError("run_route1 requires a Route-1 stage")
    if profile.field != "GF(2)":
        raise ValueError("runner-v1 Route 1 profiles must use field='GF(2)'")
    if not field_scope_applies(
        profile.terminal_degree_field_scope,
        profile.field,
    ):
        raise ValueError("terminal-degree evidence does not apply to the profile field")
    started = time.perf_counter()
    bounds = expand_profile_bounds(profile)
    base_bounds = tuple(bound for bound in bounds if bound.role == "base")
    cuts = tuple(
        sorted(
            (bound for bound in bounds if bound.role == "cut"),
            key=lambda bound: bound.id,
        )
    )
    rows = []
    solver_seconds = 0.0
    solver_calls = 0
    projection_points = 0
    cuts_added = 0
    all_closed = True
    incomplete = False

    for terminal_degrees in profile.terminal_degrees:
        build_started = time.perf_counter()
        problem, contradiction = _build_problem(
            profile,
            terminal_degrees,
            base_bounds,
        )
        build_seconds = time.perf_counter() - build_started
        if problem is None:
            rows.append(
                {
                    "terminal_degrees": list(terminal_degrees),
                    "status": "closed_fixed_contradiction",
                    "detail": contradiction,
                    "build_seconds": build_seconds,
                    "used_bound_ids": [],
                }
            )
            continue

        if stage.variant == "direct":
            bounded = with_coupled_betti_upper_bounds(
                problem,
                tuple(_coupled_bound(bound) for bound in cuts),
            )
            primary, cross = _solve_checked(
                bounded,
                solver=stage.solver,
                cross_check_solver=stage.cross_check_solver,
            )
            solver_seconds += primary.seconds
            solver_calls += 1
            if cross is not None:
                solver_seconds += cross.seconds
                solver_calls += 1
            closed = primary.status == "infeasible"
            all_closed &= closed
            rows.append(
                {
                    "terminal_degrees": list(terminal_degrees),
                    "status": ("closed_infeasible" if closed else "survives"),
                    "build_seconds": build_seconds,
                    "variable_count": len(bounded.system.variables),
                    "constraint_count": len(bounded.system.constraints),
                    "used_bound_ids": [bound.id for bound in (*base_bounds, *cuts)],
                    "primary_solver": asdict(primary),
                    "cross_check_solver": (None if cross is None else asdict(cross)),
                }
            )
            continue

        if stage.variant == "lazy":
            current = problem
            remaining = list(cuts)
            selected = []
            iterations = []
            while True:
                primary, cross = _solve_checked(
                    current,
                    solver=stage.solver,
                    cross_check_solver=stage.cross_check_solver,
                )
                solver_seconds += primary.seconds
                solver_calls += 1
                if cross is not None:
                    solver_seconds += cross.seconds
                    solver_calls += 1
                iteration = {
                    "status": primary.status,
                    "solver_seconds": primary.seconds,
                    "selected_cut_count": len(selected),
                }
                iterations.append(iteration)
                if primary.status == "infeasible":
                    rows.append(
                        {
                            "terminal_degrees": list(terminal_degrees),
                            "status": "closed_infeasible",
                            "build_seconds": build_seconds,
                            "selected_cuts": selected,
                            "iterations": iterations,
                            "variable_count": len(current.system.variables),
                            "constraint_count": len(current.system.constraints),
                            "used_bound_ids": [
                                *(bound.id for bound in base_bounds),
                                *(cut["id"] for cut in selected),
                            ],
                        }
                    )
                    break
                violated = next(
                    (
                        bound
                        for bound in remaining
                        if _bound_value(current, bound, primary.values) > bound.upper
                    ),
                    None,
                )
                if violated is None:
                    all_closed = False
                    rows.append(
                        {
                            "terminal_degrees": list(terminal_degrees),
                            "status": "survives",
                            "detail": (
                                "a base-system witness satisfies every "
                                "configured certified cut"
                            ),
                            "build_seconds": build_seconds,
                            "selected_cuts": selected,
                            "iterations": iterations,
                            "used_bound_ids": [
                                *(bound.id for bound in base_bounds),
                                *(cut["id"] for cut in selected),
                            ],
                        }
                    )
                    break
                selected.append(
                    {
                        "id": violated.id,
                        "witness_value": _bound_value(
                            current,
                            violated,
                            primary.values,
                        ),
                        "upper": violated.upper,
                    }
                )
                cuts_added += 1
                remaining.remove(violated)
                current = with_coupled_betti_upper_bounds(
                    current,
                    (_coupled_bound(violated),),
                )
            continue

        degrees = stage.projection_degrees or tuple(
            range(2, profile.global_dimension_bound + 1)
        )
        if any(bound.degree not in degrees for bound in cuts):
            omitted = [bound.id for bound in cuts if bound.degree not in degrees]
            raise ValueError(
                "projection degrees omit configured cuts: " + ", ".join(omitted)
            )
        coordinates = _projection_coordinates(problem, degrees)
        enumeration = enumerate_filtration_system_projection_z3(
            problem.system,
            (row[3] for row in coordinates),
            maximum_points=stage.projection_point_limit,
        )
        projection_points += len(enumeration.points)
        coordinate_index = {
            (degree, simple, vertex): index
            for index, (degree, simple, vertex, _expression) in enumerate(coordinates)
        }
        survivor_indices = tuple(
            index
            for index, point in enumerate(enumeration.points)
            if all(
                _projected_cut_value(
                    point,
                    coordinate_index,
                    bound,
                )
                <= bound.upper
                for bound in cuts
            )
        )
        survivors = tuple(enumeration.points[index] for index in survivor_indices)
        closed = enumeration.complete and not survivors
        all_closed &= closed
        incomplete |= not enumeration.complete
        artifact_name = None
        if artifact_directory is not None:
            artifact_name = f"projection-{len(rows) + 1:04d}.json"
            atomic_write_json(
                artifact_directory / artifact_name,
                {
                    "schema": "cartan-runner-route1-projection-v1",
                    "profile": profile.id,
                    "stage": stage.id,
                    "terminal_degrees": list(terminal_degrees),
                    "projection_degrees": list(degrees),
                    "coordinates": [
                        {
                            "degree": degree,
                            "simple": simple,
                            "vertex": vertex,
                        }
                        for degree, simple, vertex, _expression in coordinates
                    ],
                    "complete": enumeration.complete,
                    "incomplete_reason": enumeration.incomplete_reason,
                    "points": [list(point) for point in enumeration.points],
                    "survivor_indices": list(survivor_indices),
                },
            )
        rows.append(
            {
                "terminal_degrees": list(terminal_degrees),
                "status": (
                    "closed_projection"
                    if closed
                    else (
                        "projection_incomplete"
                        if not enumeration.complete
                        else "survives"
                    )
                ),
                "build_seconds": build_seconds,
                "projection_degrees": list(degrees),
                "projection_coordinate_count": len(coordinates),
                "projection_count": len(enumeration.points),
                "projection_complete": enumeration.complete,
                "projection_incomplete_reason": enumeration.incomplete_reason,
                "projection_solver": enumeration.solver,
                "projection_solver_seconds": enumeration.seconds,
                "survivor_count": len(survivors),
                "survivor_sample": [list(point) for point in survivors[:10]],
                "projection_artifact": artifact_name,
                "used_bound_ids": [bound.id for bound in (*base_bounds, *cuts)],
                "variable_count": len(problem.system.variables),
                "constraint_count": len(problem.system.constraints),
            }
        )
        solver_seconds += enumeration.seconds
        solver_calls += 1

    if (
        stage.expected_projection_count is not None
        and projection_points != stage.expected_projection_count
    ):
        raise RuntimeError(
            "projection-count replay mismatch: expected "
            f"{stage.expected_projection_count}, got {projection_points}"
        )
    decision = "closed" if all_closed else "continue"
    if incomplete:
        decision = "inconclusive"
    return {
        "schema": "cartan-runner-route1-stage-v1",
        "decision": decision,
        "profile": profile.id,
        "label": profile.label,
        "field": profile.field,
        "global_dimension_bound": profile.global_dimension_bound,
        "variant": stage.variant,
        "terminal_tuple_count": len(profile.terminal_degrees),
        "scope": {
            "field": profile.field,
            "profile": profile.id,
            "global_dimension_bound": profile.global_dimension_bound,
            "terminal_degrees": [list(row) for row in profile.terminal_degrees],
            "terminal_degree_scope": profile.terminal_degree_scope,
            "terminal_degree_provenance": profile.terminal_degree_provenance,
            "terminal_degree_field_scope": (profile.terminal_degree_field_scope),
            "terminal_degree_evidence": profile.terminal_degree_evidence,
            "meaning": (
                "the decision covers exactly the listed terminal tuples"
                if profile.terminal_degree_scope == "listed-only"
                else (
                    "the cited terminal-degree evidence certifies that the "
                    "listed tuples exhaust this configured profile"
                )
            ),
        },
        "base_bounds": [asdict(bound) for bound in base_bounds],
        "cuts": [asdict(bound) for bound in cuts],
        "metrics": {
            "seconds": time.perf_counter() - started,
            "solver_seconds": solver_seconds,
            "solver_calls": solver_calls,
            "projection_points": projection_points,
            "cuts_added": cuts_added,
        },
        "terminal_rows": rows,
    }
