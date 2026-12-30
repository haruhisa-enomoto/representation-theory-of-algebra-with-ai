"""Rank-generic necessary systems for bounded projective dimension.

The systems in this module use only Cartan matrices, radical-layer profiles,
and exact composition-multiplicity constraints.  They are necessary screens:
feasibility does not construct an algebra or a module.
"""

from __future__ import annotations

import math
import os
import re
import subprocess
import tempfile
import time
from collections import deque
from dataclasses import asdict, dataclass
from decimal import Decimal
from functools import lru_cache
from importlib.metadata import version
from typing import Any, Iterable, Literal, Mapping

from .profiles import (
    LayerProfile,
    Matrix,
    matrix_transpose,
    relation_capacity_matrix,
)


ConstraintSense = Literal[">=", "<=", "="]
FeasibilityStatus = Literal["feasible", "infeasible"]
PrescreenStatus = Literal["infeasible", "undetermined"]
ModuleSide = Literal["left", "right"]


class FixedExtTransposeContradiction(ValueError):
    """The fixed parts of coupled Betti tables violate Ext transpose."""


@dataclass(frozen=True)
class IntegralLinear:
    """An integral affine-linear expression."""

    constant: int
    coefficients: Mapping[str, int]

    @staticmethod
    def fixed(value: int) -> IntegralLinear:
        return IntegralLinear(value, {})

    @staticmethod
    def variable(name: str) -> IntegralLinear:
        return IntegralLinear(0, {name: 1})

    def __add__(self, other: IntegralLinear) -> IntegralLinear:
        coefficients = dict(self.coefficients)
        for name, value in other.coefficients.items():
            coefficients[name] = coefficients.get(name, 0) + value
            if coefficients[name] == 0:
                del coefficients[name]
        return IntegralLinear(self.constant + other.constant, coefficients)

    def __neg__(self) -> IntegralLinear:
        return IntegralLinear(
            -self.constant,
            {name: -value for name, value in self.coefficients.items()},
        )

    def __sub__(self, other: IntegralLinear) -> IntegralLinear:
        return self + (-other)

    def scale(self, scalar: int) -> IntegralLinear:
        return IntegralLinear(
            scalar * self.constant,
            {
                name: scalar * value
                for name, value in self.coefficients.items()
                if scalar * value
            },
        )

    def evaluate(self, values: Mapping[str, int]) -> int:
        return self.constant + sum(
            coefficient * values.get(name, 0)
            for name, coefficient in self.coefficients.items()
        )


@dataclass(frozen=True)
class IntegralConstraint:
    """A named comparison of an affine-linear expression with zero."""

    name: str
    expression: IntegralLinear
    sense: ConstraintSense

    def satisfied(self, values: Mapping[str, int]) -> bool:
        result = self.expression.evaluate(values)
        if self.sense == ">=":
            return result >= 0
        if self.sense == "<=":
            return result <= 0
        return result == 0


@dataclass(frozen=True)
class FinitePdFiltrationSystem:
    """Necessary integer system for one simple and one terminal degree."""

    simple: int
    terminal_degree: int
    variables: tuple[str, ...]
    constraints: tuple[IntegralConstraint, ...]
    betti: tuple[tuple[IntegralLinear, ...], ...]

    def lp_text(self) -> str:
        """Serialize the system in LP format for an integer solver."""

        all_variables = ("z_dummy", *self.variables)
        objective = " + ".join(all_variables)
        rows = [
            "Minimize",
            f" objective: {objective}",
            "Subject To",
            " dummy_zero: z_dummy = 0",
        ]
        rows.extend(
            f" {constraint.name}: "
            f"{_expression_text(IntegralLinear(0, constraint.expression.coefficients))} "
            f"{constraint.sense} {-constraint.expression.constant}"
            for constraint in self.constraints
        )
        rows.extend(
            [
                "Bounds",
                " 0 <= z_dummy <= 0",
                *(f" 0 <= {name}" for name in self.variables),
                "Generals",
                *(f" {name}" for name in all_variables),
                "End",
                "",
            ]
        )
        return "\n".join(rows)

    def betti_witness(self, values: Mapping[str, int]) -> tuple[tuple[int, ...], ...]:
        """Evaluate every Betti row at a feasible integral solution."""

        return tuple(
            tuple(entry.evaluate(values) for entry in row) for row in self.betti
        )


@dataclass(frozen=True)
class BettiUpperBound:
    """One named upper bound on a Betti multiplicity."""

    name: str
    degree: int
    vertex: int
    upper: int


@dataclass(frozen=True)
class BettiLowerBound:
    """One named lower bound on a Betti multiplicity."""

    name: str
    degree: int
    vertex: int
    lower: int


@dataclass(frozen=True)
class CoupledBettiUpperBound:
    """One upper bound on a Betti coordinate in a coupled problem."""

    name: str
    side: ModuleSide
    simple: int
    degree: int
    vertex: int
    upper: int


@dataclass(frozen=True)
class CoupledFinitePdFiltrationProblem:
    """An Ext-coupled system together with renamed Betti coordinates."""

    system: FinitePdFiltrationSystem
    rank: int
    betti: Mapping[tuple[ModuleSide, int, int, int], IntegralLinear]

    def betti_expression(
        self,
        *,
        side: ModuleSide,
        simple: int,
        degree: int,
        vertex: int,
    ) -> IntegralLinear:
        """Return one zero-padded Betti coordinate."""

        if side not in ("left", "right"):
            raise ValueError(f"invalid module side: {side}")
        if not 0 <= simple < self.rank:
            raise ValueError(f"Betti simple is out of range: {simple}")
        if degree < 0:
            raise ValueError(f"Betti degree is out of range: {degree}")
        if not 0 <= vertex < self.rank:
            raise ValueError(f"Betti vertex is out of range: {vertex}")
        if degree > self.system.terminal_degree:
            return IntegralLinear.fixed(0)
        try:
            return self.betti[side, simple, degree, vertex]
        except KeyError as error:
            raise ValueError(
                "Betti coordinate is outside the coupled problem: "
                f"{side}, simple={simple}, degree={degree}, vertex={vertex}"
            ) from error


@dataclass(frozen=True)
class IntegralFeasibilityResult:
    """Status and optional witness returned by an integer solver."""

    solver: str
    status: FeasibilityStatus
    seconds: float
    values: Mapping[str, int]
    audit: Mapping[str, object] | None = None


@dataclass(frozen=True)
class IntegralProjectionEnumerationResult:
    """Exact distinct values of a finite affine projection."""

    solver: str
    complete: bool
    seconds: float
    points: tuple[tuple[int, ...], ...]
    incomplete_reason: str | None = None


@dataclass(frozen=True)
class IntegralInfeasibilityCertificate:
    """One exact terminal contradiction from interval/GCD propagation."""

    kind: Literal[
        "interval-inequality",
        "bound-clash",
        "fixed-equality",
        "gcd-equality",
    ]
    constraint: str
    variable: str | None = None
    lower: int | None = None
    upper: int | None = None
    minimum: int | None = None
    bound: int | None = None
    residual: int | None = None
    divisor: int | None = None


@dataclass(frozen=True)
class IntegralPrescreenResult:
    """Outcome of a sound but incomplete integer-feasibility prescreen."""

    status: PrescreenStatus
    seconds: float
    steps: int
    tightened_bounds: int
    certificate: IntegralInfeasibilityCertificate | None
    incomplete_reason: str | None = None


@dataclass(frozen=True)
class RationalLPInfeasibilityResult:
    """Outcome of an exact but incomplete rational-feasibility prescreen."""

    solver: str
    status: PrescreenStatus
    seconds: float
    coefficient_encoding: str
    coefficient_roundtrip_checked: bool
    floating_status: str
    floating_return_code: int | None
    exact_status: str | None
    exact_return_code: int | None
    incomplete_reason: str | None = None

    def to_dict(self) -> dict[str, object]:
        """Return the exact audit metadata as a JSON-compatible mapping."""

        return asdict(self)


def _validate_integral_system(
    system: FinitePdFiltrationSystem,
    projection: tuple[IntegralLinear, ...],
) -> None:
    declared = set(system.variables)
    if len(declared) != len(system.variables):
        raise ValueError("filtration-system variables must be distinct")
    expressions = (
        *(constraint.expression for constraint in system.constraints),
        *projection,
    )
    undeclared = sorted(
        {
            name
            for expression in expressions
            for name in expression.coefficients
            if name not in declared
        }
    )
    if undeclared:
        raise ValueError(
            "affine expressions reference undeclared variables: "
            + ", ".join(undeclared)
        )
    invalid_senses = sorted(
        {
            constraint.sense
            for constraint in system.constraints
            if constraint.sense not in (">=", "<=", "=")
        }
    )
    if invalid_senses:
        raise ValueError(
            "invalid integral constraint senses: "
            + ", ".join(map(str, invalid_senses))
        )
    if any(
        not isinstance(value, int) or isinstance(value, bool)
        for expression in expressions
        for value in (
            expression.constant,
            *expression.coefficients.values(),
        )
    ):
        raise ValueError(
            "integral affine expressions require actual integer "
            "constants and coefficients"
        )


def _floor_div(numerator: int, positive_denominator: int) -> int:
    return numerator // positive_denominator


def _ceil_div(numerator: int, positive_denominator: int) -> int:
    return -((-numerator) // positive_denominator)


def prescreen_filtration_system_interval_gcd(
    system: FinitePdFiltrationSystem,
    *,
    maximum_steps: int = 10_000,
) -> IntegralPrescreenResult:
    """Certify some nonnegative integer systems infeasible without a solver.

    Interval propagation keeps bounds that contain every feasible integral
    point. Equality rows also receive the exact gcd divisibility test after
    singleton variables are substituted. ``undetermined`` is never evidence
    of feasibility. The step limit makes the incomplete propagation terminate
    even on unbounded contradictory cycles.
    """

    if maximum_steps <= 0:
        raise ValueError("maximum_steps must be positive")
    _validate_integral_system(system, ())
    started = time.perf_counter()
    variable_index = {
        name: index for index, name in enumerate(system.variables)
    }
    lower = [0] * len(system.variables)
    upper: list[int | None] = [None] * len(system.variables)
    inequalities: list[
        tuple[tuple[tuple[int, int], ...], int, str]
    ] = []
    equalities: list[
        tuple[tuple[tuple[int, int], ...], int, str]
    ] = []
    for constraint in system.constraints:
        coefficients = tuple(
            (variable_index[name], coefficient)
            for name, coefficient in constraint.expression.coefficients.items()
        )
        constant = constraint.expression.constant
        if constraint.sense == "<=":
            inequalities.append((coefficients, -constant, constraint.name))
        elif constraint.sense == ">=":
            inequalities.append(
                (
                    tuple(
                        (variable, -coefficient)
                        for variable, coefficient in coefficients
                    ),
                    constant,
                    constraint.name,
                )
            )
        else:
            equalities.append((coefficients, constant, constraint.name))
            inequalities.append((coefficients, -constant, constraint.name))
            inequalities.append(
                (
                    tuple(
                        (variable, -coefficient)
                        for variable, coefficient in coefficients
                    ),
                    constant,
                    constraint.name,
                )
            )

    inequality_count = len(inequalities)
    item_count = inequality_count + len(equalities)
    adjacency: list[list[int]] = [[] for _name in system.variables]
    for item, (coefficients, _bound, _name) in enumerate(inequalities):
        for variable, _coefficient in coefficients:
            adjacency[variable].append(item)
    for equality, (coefficients, _constant, _name) in enumerate(equalities):
        item = inequality_count + equality
        for variable, _coefficient in coefficients:
            adjacency[variable].append(item)

    queue = deque(range(item_count))
    queued = [True] * item_count
    tightened = 0
    steps = 0

    def result(
        status: PrescreenStatus,
        *,
        certificate: IntegralInfeasibilityCertificate | None = None,
        incomplete_reason: str | None = None,
    ) -> IntegralPrescreenResult:
        return IntegralPrescreenResult(
            status=status,
            seconds=time.perf_counter() - started,
            steps=steps,
            tightened_bounds=tightened,
            certificate=certificate,
            incomplete_reason=incomplete_reason,
        )

    def enqueue_dependencies(variable: int) -> None:
        for item in adjacency[variable]:
            if not queued[item]:
                queued[item] = True
                queue.append(item)

    while queue:
        if steps >= maximum_steps:
            return result(
                "undetermined",
                incomplete_reason=f"step limit {maximum_steps} reached",
            )
        item = queue.popleft()
        queued[item] = False
        steps += 1
        if item >= inequality_count:
            coefficients, constant, name = equalities[
                item - inequality_count
            ]
            residual = constant
            unfixed = []
            for variable, coefficient in coefficients:
                high = upper[variable]
                if high is not None and high == lower[variable]:
                    residual += coefficient * high
                else:
                    unfixed.append(coefficient)
            if not unfixed:
                if residual:
                    return result(
                        "infeasible",
                        certificate=IntegralInfeasibilityCertificate(
                            kind="fixed-equality",
                            constraint=name,
                            residual=residual,
                        ),
                    )
            else:
                divisor = math.gcd(*(abs(value) for value in unfixed))
                if (-residual) % divisor:
                    return result(
                        "infeasible",
                        certificate=IntegralInfeasibilityCertificate(
                            kind="gcd-equality",
                            constraint=name,
                            residual=residual,
                            divisor=divisor,
                        ),
                    )
            continue

        coefficients, bound, name = inequalities[item]
        finite_minimum = 0
        unbounded_negative = 0
        for variable, coefficient in coefficients:
            if coefficient >= 0:
                finite_minimum += coefficient * lower[variable]
            else:
                high = upper[variable]
                if high is None:
                    unbounded_negative += 1
                else:
                    finite_minimum += coefficient * high

        if not unbounded_negative and finite_minimum > bound:
            return result(
                "infeasible",
                certificate=IntegralInfeasibilityCertificate(
                    kind="interval-inequality",
                    constraint=name,
                    minimum=finite_minimum,
                    bound=bound,
                ),
            )

        for variable, coefficient in coefficients:
            if coefficient > 0:
                if unbounded_negative:
                    continue
                other_minimum = (
                    finite_minimum - coefficient * lower[variable]
                )
                candidate = _floor_div(
                    bound - other_minimum,
                    coefficient,
                )
                old = upper[variable]
                if old is None or candidate < old:
                    if candidate < lower[variable]:
                        return result(
                            "infeasible",
                            certificate=IntegralInfeasibilityCertificate(
                                kind="bound-clash",
                                constraint=name,
                                variable=system.variables[variable],
                                lower=lower[variable],
                                upper=candidate,
                            ),
                        )
                    upper[variable] = candidate
                    tightened += 1
                    enqueue_dependencies(variable)
            elif coefficient < 0:
                high = upper[variable]
                if high is None:
                    if unbounded_negative != 1:
                        continue
                    other_minimum = finite_minimum
                else:
                    if unbounded_negative:
                        continue
                    other_minimum = finite_minimum - coefficient * high
                candidate = _ceil_div(
                    other_minimum - bound,
                    -coefficient,
                )
                if candidate > lower[variable]:
                    if high is not None and candidate > high:
                        return result(
                            "infeasible",
                            certificate=IntegralInfeasibilityCertificate(
                                kind="bound-clash",
                                constraint=name,
                                variable=system.variables[variable],
                                lower=candidate,
                                upper=high,
                            ),
                        )
                    lower[variable] = candidate
                    tightened += 1
                    enqueue_dependencies(variable)
    return result("undetermined", incomplete_reason="no contradiction found")


def _glpk_status_name(glp, status: int) -> str:
    """Return a stable name for one GLPK basic-solution status."""

    names = {
        glp.GLP_UNDEF: "undefined",
        glp.GLP_FEAS: "feasible",
        glp.GLP_INFEAS: "infeasible",
        glp.GLP_NOFEAS: "no-feasible-solution",
        glp.GLP_OPT: "optimal",
        glp.GLP_UNBND: "unbounded",
    }
    return names.get(status, f"unknown-{status}")


@lru_cache(maxsize=1)
def _swiglpk_exact_solver_label() -> str:
    """Return the installed binding and runtime solver identity."""

    import swiglpk as glp

    return (
        f"swiglpk {version('swiglpk')} / GLPK {glp.glp_version()} "
        "exact rational LP"
    )


def prescreen_filtration_system_exact_rational_glpk(
    system: FinitePdFiltrationSystem,
) -> RationalLPInfeasibilityResult:
    """Certify rational, hence integral, infeasibility with exact GLPK.

    A floating simplex pass supplies a candidate infeasible basis. GLPK's
    GMP-backed exact simplex then verifies that basis and status over the
    rationals. Rational feasibility is deliberately returned as
    ``undetermined`` because an integer system can still be infeasible.
    """

    _validate_integral_system(system, ())
    import swiglpk as glp

    started = time.monotonic()
    solver = _swiglpk_exact_solver_label()

    def result(
        status: PrescreenStatus,
        *,
        coefficient_encoding: str,
        coefficient_roundtrip_checked: bool,
        floating_status: str,
        floating_return_code: int | None = None,
        exact_status: str | None = None,
        exact_return_code: int | None = None,
        incomplete_reason: str | None = None,
    ) -> RationalLPInfeasibilityResult:
        return RationalLPInfeasibilityResult(
            solver=solver,
            status=status,
            seconds=time.monotonic() - started,
            coefficient_encoding=coefficient_encoding,
            coefficient_roundtrip_checked=(
                coefficient_roundtrip_checked
            ),
            floating_status=floating_status,
            floating_return_code=floating_return_code,
            exact_status=exact_status,
            exact_return_code=exact_return_code,
            incomplete_reason=incomplete_reason,
        )

    if not system.variables:
        failed = [
            constraint.name
            for constraint in system.constraints
            if not constraint.satisfied({})
        ]
        if failed:
            return result(
                "infeasible",
                coefficient_encoding="not-applicable",
                coefficient_roundtrip_checked=True,
                floating_status="not-run",
                exact_status="constant-contradiction",
            )
        return result(
            "undetermined",
            coefficient_encoding="not-applicable",
            coefficient_roundtrip_checked=True,
            floating_status="not-run",
            incomplete_reason="constant system is rationally feasible",
        )

    coefficients = (
        value
        for constraint in system.constraints
        for value in (
            constraint.expression.constant,
            *constraint.expression.coefficients.values(),
        )
    )

    def binary64_roundtrip_is_exact(value: int) -> bool:
        try:
            encoded = float(value)
        except OverflowError:
            return False
        return math.isfinite(encoded) and int(encoded) == value

    if any(
        not binary64_roundtrip_is_exact(value)
        for value in coefficients
    ):
        return result(
            "undetermined",
            coefficient_encoding="rejected-nonexact-binary64",
            coefficient_roundtrip_checked=False,
            floating_status="not-run",
            incomplete_reason=(
                "an integer coefficient is not guaranteed exactly "
                "representable in GLPK's binary64 matrix interface"
            ),
        )

    problem = glp.glp_create_prob()
    try:
        glp.glp_set_obj_dir(problem, glp.GLP_MIN)
        glp.glp_add_cols(problem, len(system.variables))
        column = {
            name: index
            for index, name in enumerate(system.variables, start=1)
        }
        for index in column.values():
            glp.glp_set_col_bnds(
                problem,
                index,
                glp.GLP_LO,
                0.0,
                0.0,
            )

        if system.constraints:
            glp.glp_add_rows(problem, len(system.constraints))
        entries = []
        for row, constraint in enumerate(system.constraints, start=1):
            bound = -constraint.expression.constant
            if constraint.sense == ">=":
                kind = glp.GLP_LO
                lower, upper = float(bound), 0.0
            elif constraint.sense == "<=":
                kind = glp.GLP_UP
                lower, upper = 0.0, float(bound)
            else:
                kind = glp.GLP_FX
                lower = upper = float(bound)
            glp.glp_set_row_bnds(problem, row, kind, lower, upper)
            entries.extend(
                (row, column[name], coefficient)
                for name, coefficient in (
                    constraint.expression.coefficients.items()
                )
                if coefficient
            )

        if entries:
            rows = glp.intArray(len(entries) + 1)
            columns = glp.intArray(len(entries) + 1)
            values = glp.doubleArray(len(entries) + 1)
            for index, (row, column_index, coefficient) in enumerate(
                entries,
                start=1,
            ):
                rows[index] = row
                columns[index] = column_index
                values[index] = coefficient
            glp.glp_load_matrix(
                problem,
                len(entries),
                rows,
                columns,
                values,
            )

        parameters = glp.glp_smcp()
        glp.glp_init_smcp(parameters)
        parameters.msg_lev = glp.GLP_MSG_OFF
        parameters.presolve = glp.GLP_OFF
        floating_code = glp.glp_simplex(problem, parameters)
        floating_status = _glpk_status_name(
            glp,
            glp.glp_get_prim_stat(problem),
        )
        if floating_code != 0:
            return result(
                "undetermined",
                coefficient_encoding="exact-integer-binary64-roundtrip",
                coefficient_roundtrip_checked=True,
                floating_status=floating_status,
                floating_return_code=floating_code,
                incomplete_reason=(
                    f"floating simplex returned code {floating_code}"
                ),
            )
        if glp.glp_get_prim_stat(problem) != glp.GLP_NOFEAS:
            return result(
                "undetermined",
                coefficient_encoding="exact-integer-binary64-roundtrip",
                coefficient_roundtrip_checked=True,
                floating_status=floating_status,
                floating_return_code=floating_code,
                incomplete_reason=(
                    "floating simplex did not propose rational "
                    "infeasibility"
                ),
            )

        exact_code = glp.glp_exact(problem, parameters)
        exact_status = _glpk_status_name(
            glp,
            glp.glp_get_prim_stat(problem),
        )
        if (
            exact_code == 0
            and glp.glp_get_prim_stat(problem) == glp.GLP_NOFEAS
        ):
            return result(
                "infeasible",
                coefficient_encoding="exact-integer-binary64-roundtrip",
                coefficient_roundtrip_checked=True,
                floating_status=floating_status,
                floating_return_code=floating_code,
                exact_status=exact_status,
                exact_return_code=exact_code,
            )
        return result(
            "undetermined",
            coefficient_encoding="exact-integer-binary64-roundtrip",
            coefficient_roundtrip_checked=True,
            floating_status=floating_status,
            floating_return_code=floating_code,
            exact_status=exact_status,
            exact_return_code=exact_code,
            incomplete_reason=f"exact simplex returned code {exact_code}",
        )
    finally:
        glp.glp_delete_prob(problem)


def _z3_integral_linear(
    expression: IntegralLinear,
    variables: Mapping[str, Any],
) -> Any:
    import z3

    result = z3.IntVal(expression.constant)
    for name, coefficient in expression.coefficients.items():
        result += coefficient * variables[name]
    return result


def enumerate_filtration_system_projection_z3(
    system: FinitePdFiltrationSystem,
    projection: Iterable[IntegralLinear],
    *,
    maximum_points: int | None = None,
) -> IntegralProjectionEnumerationResult:
    """Enumerate the distinct values of a finite integer projection.

    Only projection tuples are blocked, so unbounded auxiliary variables do
    not create duplicate output. An uncapped call assumes that the projected
    image is finite. ``complete`` is true only after Z3 proves that no further
    projected tuple exists.
    """

    if maximum_points is not None and maximum_points <= 0:
        raise ValueError("maximum_points must be positive")
    import z3

    projected = tuple(projection)
    _validate_integral_system(system, projected)

    started = time.perf_counter()
    variables = {name: z3.Int(name) for name in system.variables}
    solver = z3.Solver()
    for variable in variables.values():
        solver.add(variable >= 0)
    for constraint in system.constraints:
        expression = _z3_integral_linear(constraint.expression, variables)
        if constraint.sense == ">=":
            solver.add(expression >= 0)
        elif constraint.sense == "<=":
            solver.add(expression <= 0)
        elif constraint.sense == "=":
            solver.add(expression == 0)
        else:  # guarded by _validate_integral_system
            raise AssertionError(constraint.sense)

    z3_projection = tuple(
        _z3_integral_linear(expression, variables)
        for expression in projected
    )
    points: list[tuple[int, ...]] = []
    complete = False
    incomplete_reason = None
    while True:
        status = solver.check()
        if status == z3.unsat:
            complete = True
            break
        if status == z3.unknown:
            incomplete_reason = f"solver unknown: {solver.reason_unknown()}"
            break
        if maximum_points is not None and len(points) >= maximum_points:
            incomplete_reason = f"point limit {maximum_points} reached"
            break
        model = solver.model()
        point = tuple(
            model.eval(expression, model_completion=True).as_long()
            for expression in z3_projection
        )
        points.append(point)
        if not z3_projection:
            solver.add(z3.BoolVal(False))
        else:
            solver.add(
                z3.Or(
                    *(
                        expression != value
                        for expression, value in zip(
                            z3_projection,
                            point,
                            strict=True,
                        )
                    )
                )
            )

    return IntegralProjectionEnumerationResult(
        solver=f"z3 {z3.get_version_string()}",
        complete=complete,
        seconds=time.perf_counter() - started,
        points=tuple(sorted(points)),
        incomplete_reason=incomplete_reason,
    )


def with_betti_upper_bounds(
    system: FinitePdFiltrationSystem,
    bounds: Iterable[BettiUpperBound],
) -> FinitePdFiltrationSystem:
    """Append reusable upper-bound constraints to a filtration system."""

    constraints = list(system.constraints)
    names = {constraint.name for constraint in constraints}
    for bound in bounds:
        if bound.name in names:
            raise ValueError(f"duplicate constraint name: {bound.name}")
        if not 0 <= bound.degree < len(system.betti):
            raise ValueError(f"Betti degree is out of range: {bound.degree}")
        if not 0 <= bound.vertex < len(system.betti[bound.degree]):
            raise ValueError(f"Betti vertex is out of range: {bound.vertex}")
        constraints.append(
            IntegralConstraint(
                name=bound.name,
                expression=(
                    IntegralLinear.fixed(bound.upper)
                    - system.betti[bound.degree][bound.vertex]
                ),
                sense=">=",
            )
        )
        names.add(bound.name)
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def with_betti_lower_bounds(
    system: FinitePdFiltrationSystem,
    bounds: Iterable[BettiLowerBound],
) -> FinitePdFiltrationSystem:
    """Append reusable lower-bound constraints to a filtration system."""

    constraints = list(system.constraints)
    names = {constraint.name for constraint in constraints}
    for bound in bounds:
        if bound.name in names:
            raise ValueError(f"duplicate constraint name: {bound.name}")
        if bound.lower < 0:
            raise ValueError("Betti lower bounds must be nonnegative")
        if not 0 <= bound.degree < len(system.betti):
            raise ValueError(f"Betti degree is out of range: {bound.degree}")
        if not 0 <= bound.vertex < len(system.betti[bound.degree]):
            raise ValueError(f"Betti vertex is out of range: {bound.vertex}")
        constraints.append(
            IntegralConstraint(
                name=bound.name,
                expression=(
                    system.betti[bound.degree][bound.vertex]
                    - IntegralLinear.fixed(bound.lower)
                ),
                sense=">=",
            )
        )
        names.add(bound.name)
    return FinitePdFiltrationSystem(
        simple=system.simple,
        terminal_degree=system.terminal_degree,
        variables=system.variables,
        constraints=tuple(constraints),
        betti=system.betti,
    )


def _rename_linear(
    expression: IntegralLinear,
    prefix: str,
) -> IntegralLinear:
    return IntegralLinear(
        constant=expression.constant,
        coefficients={
            f"{prefix}{name}": coefficient
            for name, coefficient in expression.coefficients.items()
        },
    )


def couple_ext_transpose_filtration_problem(
    systems: Mapping[
        tuple[ModuleSide, int],
        FinitePdFiltrationSystem,
    ],
) -> CoupledFinitePdFiltrationProblem:
    """Couple left and right simple-resolution systems by Ext duality.

    For a split basic algebra, the Betti multiplicities in minimal simple
    resolutions satisfy

    ``beta_left[n, i, j] = beta_right[n, j, i]``.

    The input must contain one left and one right system for every simple.
    A Betti entry beyond a system's terminal degree is zero. The result keeps
    both the necessary integer system and every renamed Betti coordinate.
    """

    if not systems:
        raise ValueError("at least one filtration system is required")
    if any(side not in ("left", "right") for side, _simple in systems):
        raise ValueError("module side must be 'left' or 'right'")

    simple_indices = {
        simple for side, simple in systems if side == "left"
    }
    right_indices = {
        simple for side, simple in systems if side == "right"
    }
    if simple_indices != right_indices:
        raise ValueError("left and right simple indices must agree")
    if simple_indices != set(range(len(simple_indices))):
        raise ValueError("simple indices must be consecutive from zero")
    size = len(simple_indices)
    if not size:
        raise ValueError("both left and right systems are required")

    variables: list[str] = []
    constraints: list[IntegralConstraint] = []
    prefixes: dict[tuple[ModuleSide, int], str] = {}
    maximum_degree = max(
        system.terminal_degree for system in systems.values()
    )

    for side in ("left", "right"):
        for simple in range(size):
            key = (side, simple)
            try:
                system = systems[key]
            except KeyError as error:
                raise ValueError(
                    f"missing filtration system for {side} simple {simple}"
                ) from error
            if system.simple != simple:
                raise ValueError(
                    f"{side} system key {simple} disagrees with "
                    f"system.simple={system.simple}"
                )
            if not system.betti or any(
                len(row) != size for row in system.betti
            ):
                raise ValueError("all Betti rows must have the same rank")
            if len(system.betti) != system.terminal_degree + 1:
                raise ValueError(
                    "Betti rows must run through the terminal degree"
                )

            prefix = f"{side}_s{simple}_d{system.terminal_degree}__"
            prefixes[key] = prefix
            variables.extend(f"{prefix}{name}" for name in system.variables)
            constraints.extend(
                IntegralConstraint(
                    name=f"{prefix}{row.name}",
                    expression=_rename_linear(row.expression, prefix),
                    sense=row.sense,
                )
                for row in system.constraints
            )

    zero = IntegralLinear.fixed(0)
    for degree in range(maximum_degree + 1):
        for left_simple in range(size):
            left_system = systems["left", left_simple]
            for right_simple in range(size):
                right_system = systems["right", right_simple]
                left_entry = (
                    _rename_linear(
                        left_system.betti[degree][right_simple],
                        prefixes["left", left_simple],
                    )
                    if degree <= left_system.terminal_degree
                    else zero
                )
                right_entry = (
                    _rename_linear(
                        right_system.betti[degree][left_simple],
                        prefixes["right", right_simple],
                    )
                    if degree <= right_system.terminal_degree
                    else zero
                )
                equality = left_entry - right_entry
                if not equality.coefficients:
                    if equality.constant:
                        raise FixedExtTransposeContradiction(
                            "fixed Betti tables violate Ext transpose"
                        )
                    continue
                constraints.append(
                    IntegralConstraint(
                        name=(
                            f"ext_{degree}_transpose_"
                            f"{left_simple}_{right_simple}"
                        ),
                        expression=equality,
                        sense="=",
                    )
                )

    if len(variables) != len(set(variables)):
        raise ValueError("renamed filtration variables are not distinct")
    coupled_system = FinitePdFiltrationSystem(
        simple=-1,
        terminal_degree=maximum_degree,
        variables=tuple(variables),
        constraints=tuple(constraints),
        betti=(),
    )
    coupled_betti = {}
    for side in ("left", "right"):
        for simple in range(size):
            local = systems[side, simple]
            prefix = prefixes[side, simple]
            for degree in range(maximum_degree + 1):
                for vertex in range(size):
                    coupled_betti[side, simple, degree, vertex] = (
                        _rename_linear(local.betti[degree][vertex], prefix)
                        if degree <= local.terminal_degree
                        else zero
                    )
    return CoupledFinitePdFiltrationProblem(
        system=coupled_system,
        rank=size,
        betti=coupled_betti,
    )


def couple_ext_transpose_filtration_systems(
    systems: Mapping[
        tuple[ModuleSide, int],
        FinitePdFiltrationSystem,
    ],
) -> FinitePdFiltrationSystem:
    """Return only the integer system from an Ext-coupled problem."""

    return couple_ext_transpose_filtration_problem(systems).system


def with_coupled_betti_upper_bounds(
    problem: CoupledFinitePdFiltrationProblem,
    bounds: Iterable[CoupledBettiUpperBound],
) -> CoupledFinitePdFiltrationProblem:
    """Append scoped Betti upper bounds to an Ext-coupled problem."""

    constraints = list(problem.system.constraints)
    names = {constraint.name for constraint in constraints}
    for bound in bounds:
        if bound.name in names:
            raise ValueError(f"duplicate constraint name: {bound.name}")
        if bound.upper < 0:
            raise ValueError("Betti upper bounds must be nonnegative")
        expression = problem.betti_expression(
            side=bound.side,
            simple=bound.simple,
            degree=bound.degree,
            vertex=bound.vertex,
        )
        constraints.append(
            IntegralConstraint(
                name=bound.name,
                expression=IntegralLinear.fixed(bound.upper) - expression,
                sense=">=",
            )
        )
        names.add(bound.name)
    return CoupledFinitePdFiltrationProblem(
        system=FinitePdFiltrationSystem(
            simple=problem.system.simple,
            terminal_degree=problem.system.terminal_degree,
            variables=problem.system.variables,
            constraints=tuple(constraints),
            betti=problem.system.betti,
        ),
        rank=problem.rank,
        betti=problem.betti,
    )


def _sum_linear(expressions: Iterable[IntegralLinear]) -> IntegralLinear:
    answer = IntegralLinear.fixed(0)
    for expression in expressions:
        answer = answer + expression
    return answer


def _matvec_projectives(
    betti: tuple[IntegralLinear, ...],
    target_by_source: Matrix,
) -> tuple[IntegralLinear, ...]:
    size = len(target_by_source)
    return tuple(
        _sum_linear(
            betti[source].scale(target_by_source[target][source])
            for source in range(size)
        )
        for target in range(size)
    )


def _fixed_betti(
    degree: int,
    simple: int,
    arrows: Matrix,
) -> tuple[IntegralLinear, ...]:
    size = len(arrows)
    if degree == 0:
        return tuple(
            IntegralLinear.fixed(int(vertex == simple)) for vertex in range(size)
        )
    if degree == 1:
        return tuple(IntegralLinear.fixed(value) for value in arrows[simple])
    return tuple(
        IntegralLinear.variable(f"b_{degree}_{vertex}") for vertex in range(size)
    )


def _add_constraint(
    constraints: list[IntegralConstraint],
    name: str,
    expression: IntegralLinear,
    sense: ConstraintSense,
) -> bool:
    if expression.coefficients:
        constraints.append(IntegralConstraint(name, expression, sense))
        return True
    result = expression.constant
    if sense == ">=":
        return result >= 0
    if sense == "<=":
        return result <= 0
    return result == 0


def _radical_tails(cartan: Matrix, layers: LayerProfile) -> tuple[Matrix, ...]:
    size = len(cartan)
    zero = tuple((0,) * size for _ in range(size))
    tails = [cartan]
    for power in range(1, len(layers) + 1):
        tails.append(
            tuple(
                tuple(
                    sum(
                        layer[target][source]
                        for layer in layers[power - 1 :]
                    )
                    for source in range(size)
                )
                for target in range(size)
            )
        )
    tails.append(zero)
    expected_radical = tuple(
        tuple(
            cartan[target][source] - int(target == source)
            for source in range(size)
        )
        for target in range(size)
    )
    if tails[1] != expected_radical:
        raise ValueError("the radical layers do not exhaust the Cartan matrix")
    return tuple(tails)


def quadratic_relation_lower_bounds(
    arrows: Matrix,
    layers: LayerProfile,
) -> tuple[int, ...]:
    """Return forced diagonal degree-two relation dimensions."""

    size = len(arrows)
    answer = []
    for source in range(size):
        length_two_paths = sum(
            arrows[source][middle] * arrows[middle][source]
            for middle in range(size)
        )
        quotient_dimension = (
            layers[1][source][source] if len(layers) >= 2 else 0
        )
        lower = length_two_paths - quotient_dimension
        if lower < 0:
            raise ValueError("degree-two quotient exceeds path capacity")
        answer.append(lower)
    return tuple(answer)


def build_finite_pd_filtration_system(
    *,
    cartan: Matrix,
    arrows: Matrix,
    layers: LayerProfile,
    simple: int,
    terminal_degree: int,
) -> FinitePdFiltrationSystem | None:
    """Build a necessary system for ``pd(S_simple)=terminal_degree``.

    Returning ``None`` means that the fixed part of the system is already
    contradictory.  Otherwise the returned nonnegative integer system
    includes the exact Grothendieck-group recurrence, projective-cover and
    relation-capacity bounds, the terminal projective injection at every
    radical power, and all-stage radical-filtration packing.
    """

    size = len(cartan)
    if terminal_degree < 0:
        raise ValueError("terminal degree must be nonnegative")
    if simple not in range(size):
        raise ValueError("simple index is out of range")
    if layers[0] != matrix_transpose(arrows):
        raise ValueError("degree-one layer must be the arrow transpose")

    betti = {
        degree: _fixed_betti(degree, simple, arrows)
        for degree in range(terminal_degree + 1)
    }
    variables = [
        f"b_{degree}_{vertex}"
        for degree in range(2, terminal_degree + 1)
        for vertex in range(size)
    ]
    constraints: list[IntegralConstraint] = []
    feasible = True

    omega: dict[int, tuple[IntegralLinear, ...]] = {
        0: tuple(
            IntegralLinear.fixed(int(vertex == simple))
            for vertex in range(size)
        )
    }
    for degree in range(terminal_degree + 1):
        projective_composition = _matvec_projectives(betti[degree], cartan)
        omega[degree + 1] = tuple(
            projective_composition[target] - omega[degree][target]
            for target in range(size)
        )
        for target in range(size):
            if degree < terminal_degree:
                feasible &= _add_constraint(
                    constraints,
                    f"omega_{degree + 1}_{target}_nonnegative",
                    omega[degree + 1][target],
                    ">=",
                )
            else:
                feasible &= _add_constraint(
                    constraints,
                    f"omega_{degree + 1}_{target}_terminal",
                    omega[degree + 1][target],
                    "=",
                )

    for degree in range(2, terminal_degree + 1):
        for vertex in range(size):
            feasible &= _add_constraint(
                constraints,
                f"top_{degree}_{vertex}_within_omega",
                omega[degree][vertex] - betti[degree][vertex],
                ">=",
            )

    if terminal_degree == 0:
        _radical_tails(cartan, layers)
        if not feasible:
            return None
        return FinitePdFiltrationSystem(
            simple=simple,
            terminal_degree=0,
            variables=(),
            constraints=tuple(constraints),
            betti=(betti[0],),
        )

    if terminal_degree >= 2:
        relation_upper = relation_capacity_matrix(arrows, layers)
        quadratic_lower = quadratic_relation_lower_bounds(arrows, layers)
        for vertex in range(size):
            feasible &= _add_constraint(
                constraints,
                f"b2_{vertex}_relation_capacity",
                IntegralLinear.fixed(relation_upper[simple][vertex])
                - betti[2][vertex],
                ">=",
            )
        feasible &= _add_constraint(
            constraints,
            "b2_quadratic_lower",
            betti[2][simple] - IntegralLinear.fixed(quadratic_lower[simple]),
            ">=",
        )

    feasible &= _add_constraint(
        constraints,
        "terminal_betti_nonzero",
        _sum_linear(betti[terminal_degree]) - IntegralLinear.fixed(1),
        ">=",
    )

    tails = _radical_tails(cartan, layers)
    target_betti = betti[terminal_degree - 1]
    for power in range(len(tails) - 1):
        domain_tail = _matvec_projectives(betti[terminal_degree], tails[power])
        target_tail = _matvec_projectives(target_betti, tails[power + 1])
        for target in range(size):
            feasible &= _add_constraint(
                constraints,
                f"terminal_tail_p{power}_s{target}",
                target_tail[target] - domain_tail[target],
                ">=",
            )

    feasible &= _add_radical_filtration_constraints(
        constraints=constraints,
        variables=variables,
        cartan=cartan,
        layers=layers,
        simple=simple,
        terminal_degree=terminal_degree,
        betti=betti,
        omega=omega,
        tails=tails,
    )
    if not feasible:
        return None
    return FinitePdFiltrationSystem(
        simple=simple,
        terminal_degree=terminal_degree,
        variables=tuple(variables),
        constraints=tuple(constraints),
        betti=tuple(betti[degree] for degree in range(terminal_degree + 1)),
    )


def _add_radical_filtration_constraints(
    *,
    constraints: list[IntegralConstraint],
    variables: list[str],
    cartan: Matrix,
    layers: LayerProfile,
    simple: int,
    terminal_degree: int,
    betti: dict[int, tuple[IntegralLinear, ...]],
    omega: dict[int, tuple[IntegralLinear, ...]],
    tails: tuple[Matrix, ...],
) -> bool:
    """Add the radical-layer and kernel/intersection packing constraints."""

    size = len(cartan)
    last_power = len(layers) + 1
    zero_vector = tuple(IntegralLinear.fixed(0) for _ in range(size))
    x: dict[tuple[int, int], tuple[IntegralLinear, ...]] = {}

    for degree in range(terminal_degree + 1):
        x[degree, 0] = omega[degree]
        if degree == 0:
            for power in range(1, last_power + 1):
                x[degree, power] = zero_vector
            continue
        if degree == 1 and degree < terminal_degree:
            for power in range(1, last_power + 1):
                tail_index = power + 1
                x[degree, power] = tuple(
                    IntegralLinear.fixed(
                        tails[tail_index][target][simple]
                        if tail_index < len(tails)
                        else 0
                    )
                    for target in range(size)
                )
            continue
        if degree == terminal_degree:
            for power in range(1, last_power + 1):
                x[degree, power] = _matvec_projectives(
                    betti[degree],
                    tails[power],
                )
            if degree == 1:
                for power in range(1, last_power + 1):
                    tail_index = power + 1
                    known = tuple(
                        IntegralLinear.fixed(
                            tails[tail_index][target][simple]
                            if tail_index < len(tails)
                            else 0
                        )
                        for target in range(size)
                    )
                    for target in range(size):
                        if not _add_constraint(
                            constraints,
                            f"pd1_known_radical_p{power}_s{target}",
                            x[degree, power][target] - known[target],
                            "=",
                        ):
                            return False
            continue

        x[degree, 1] = tuple(
            omega[degree][target] - betti[degree][target]
            for target in range(size)
        )
        for power in range(2, last_power):
            entries = []
            for target in range(size):
                name = f"x_{degree}_{power}_{target}"
                variables.append(name)
                entries.append(IntegralLinear.variable(name))
            x[degree, power] = tuple(entries)
        x[degree, last_power] = zero_vector

    for degree in range(terminal_degree + 1):
        for power in range(1, last_power):
            projective_layer = _matvec_projectives(
                betti[degree],
                layers[power - 1],
            )
            for target in range(size):
                module_layer = (
                    x[degree, power][target]
                    - x[degree, power + 1][target]
                )
                if not _add_constraint(
                    constraints,
                    f"radical_layer_nonnegative_t{degree}_p{power}_s{target}",
                    module_layer,
                    ">=",
                ):
                    return False
                if not _add_constraint(
                    constraints,
                    f"radical_layer_capacity_t{degree}_p{power}_s{target}",
                    projective_layer[target] - module_layer,
                    ">=",
                ):
                    return False

    for degree in range(terminal_degree):
        kernel_total = omega[degree + 1]
        for power in range(1, last_power + 1):
            projective_tail = _matvec_projectives(
                betti[degree],
                tails[power],
            )
            for target in range(size):
                if not _add_constraint(
                    constraints,
                    f"kernel_upper_pack_t{degree}_p{power}_s{target}",
                    (
                        projective_tail[target]
                        - x[degree, power][target]
                        - kernel_total[target]
                    ),
                    "<=",
                ):
                    return False
                if not _add_constraint(
                    constraints,
                    f"kernel_radical_pack_t{degree}_p{power}_s{target}",
                    (
                        projective_tail[target]
                        - x[degree, power][target]
                        - x[degree + 1, power - 1][target]
                    ),
                    ">=",
                ):
                    return False
    return True


def _expression_text(expression: IntegralLinear) -> str:
    pieces: list[str] = []
    for name in sorted(expression.coefficients):
        coefficient = expression.coefficients[name]
        magnitude = abs(coefficient)
        term = name if magnitude == 1 else f"{magnitude} {name}"
        if not pieces:
            pieces.append(term if coefficient > 0 else f"- {term}")
        else:
            pieces.append(f"+ {term}" if coefficient > 0 else f"- {term}")
    if expression.constant or not pieces:
        constant = expression.constant
        if not pieces:
            pieces.append(str(constant))
        elif constant > 0:
            pieces.append(f"+ {constant}")
        elif constant < 0:
            pieces.append(f"- {abs(constant)}")
    return " ".join(pieces)


def _smt2_linear_text(
    expression: IntegralLinear,
    symbols: Mapping[str, str],
) -> str:
    def integer(value: int) -> str:
        return str(value) if value >= 0 else f"(- {-value})"

    terms = []
    if expression.constant:
        terms.append(integer(expression.constant))
    for name, coefficient in expression.coefficients.items():
        symbol = symbols[name]
        if coefficient == 1:
            terms.append(symbol)
        elif coefficient == -1:
            terms.append(f"(- {symbol})")
        else:
            terms.append(f"(* {integer(coefficient)} {symbol})")
    if not terms:
        return "0"
    if len(terms) == 1:
        return terms[0]
    return f"(+ {' '.join(terms)})"


class Z3FiltrationSolver:
    """Persistent exact QF_LIA solver for one worker or thread.

    A single instance must not be shared by concurrent callers.
    """

    def __init__(self) -> None:
        import z3

        self._z3 = z3
        self._solver = z3.SolverFor("QF_LIA")

    @property
    def label(self) -> str:
        return f"Z3 {self._z3.get_version_string()} QF_LIA"

    def solve(
        self,
        system: FinitePdFiltrationSystem,
    ) -> IntegralFeasibilityResult:
        """Solve exactly and verify every returned integral witness."""

        _validate_integral_system(system, ())
        started = time.monotonic()
        symbol_by_name = {
            name: f"v{index}"
            for index, name in enumerate(system.variables)
        }
        rows = [
            *(
                f"(declare-const {symbol_by_name[name]} Int)"
                for name in system.variables
            ),
            *(
                f"(assert (>= {symbol_by_name[name]} 0))"
                for name in system.variables
            ),
        ]
        rows.extend(
            f"(assert ({constraint.sense} "
            f"{_smt2_linear_text(constraint.expression, symbol_by_name)} 0))"
            for constraint in system.constraints
        )
        self._solver.reset()
        self._solver.from_string("\n".join(rows))
        status = self._solver.check()
        values: dict[str, int] = {}
        if status == self._z3.sat:
            model = self._solver.model()
            values = {
                name: model.eval(
                    self._z3.Int(symbol),
                    model_completion=True,
                ).as_long()
                for name, symbol in symbol_by_name.items()
            }
            if any(value < 0 for value in values.values()):
                raise RuntimeError("Z3 returned a negative declared variable")
            failed = [
                constraint.name
                for constraint in system.constraints
                if not constraint.satisfied(values)
            ]
            if failed:
                raise RuntimeError(
                    f"Z3 witness fails exact constraints: {failed}"
                )
            result_status: FeasibilityStatus = "feasible"
        elif status == self._z3.unsat:
            result_status = "infeasible"
        else:
            raise RuntimeError(
                f"Z3 returned unknown: {self._solver.reason_unknown()}"
            )
        return IntegralFeasibilityResult(
            solver=self.label,
            status=result_status,
            seconds=time.monotonic() - started,
            values=values,
            audit={
                "kind": "z3-qf-lia",
                "solver": self.label,
            },
        )


class ExactRationalLPThenZ3FiltrationSolver:
    """Exact rational infeasibility with exact integer fallback.

    A single instance, like ``Z3FiltrationSolver``, must not be shared by
    concurrent callers.
    """

    def __init__(
        self,
        *,
        audit_rational_infeasibility_with_z3: bool = False,
    ) -> None:
        self._z3 = Z3FiltrationSolver()
        self._rational_solver_label = _swiglpk_exact_solver_label()
        self._audit_rational_infeasibility_with_z3 = (
            audit_rational_infeasibility_with_z3
        )
        self.rational_lp_calls = 0
        self.rational_lp_infeasible = 0
        self.rational_lp_seconds = 0.0
        self.rational_lp_z3_audit_calls = 0
        self.rational_lp_z3_audit_seconds = 0.0
        self.z3_fallback_calls = 0
        self.z3_fallback_seconds = 0.0

    @property
    def label(self) -> str:
        return (
            f"{self._rational_solver_label}, then "
            f"{self._z3.label}"
        )

    def solve(
        self,
        system: FinitePdFiltrationSystem,
    ) -> IntegralFeasibilityResult:
        """Solve exactly, bypassing integer search when the LP is empty."""

        if not system.variables:
            integer = self._z3.solve(system)
            self.z3_fallback_calls += 1
            self.z3_fallback_seconds += integer.seconds
            return IntegralFeasibilityResult(
                solver=integer.solver,
                status=integer.status,
                seconds=integer.seconds,
                values=integer.values,
                audit={
                    "kind": "z3-qf-lia-fallback",
                    "rational_lp": None,
                    "rational_lp_error": (
                        "exact rational LP not run for a zero-variable "
                        "system"
                    ),
                    "z3": {
                        "solver": integer.solver,
                        "status": integer.status,
                        "seconds": integer.seconds,
                    },
                },
            )

        rational_error = None
        rational_started = time.monotonic()
        try:
            rational = (
                prescreen_filtration_system_exact_rational_glpk(system)
            )
        except Exception as error:
            rational = None
            rational_error = f"{type(error).__name__}: {error}"
        rational_elapsed = time.monotonic() - rational_started
        self.rational_lp_calls += 1
        self.rational_lp_seconds += (
            rational.seconds if rational is not None else rational_elapsed
        )
        if rational is not None and rational.status == "infeasible":
            self.rational_lp_infeasible += 1
            z3_audit = None
            if self._audit_rational_infeasibility_with_z3:
                z3_audit = self._z3.solve(system)
                self.rational_lp_z3_audit_calls += 1
                self.rational_lp_z3_audit_seconds += z3_audit.seconds
                if z3_audit.status != "infeasible":
                    raise RuntimeError(
                        "exact rational GLPK disagrees with exact Z3: "
                        f"GLPK={rational.status}, Z3={z3_audit.status}"
                    )
            return IntegralFeasibilityResult(
                solver=rational.solver,
                status="infeasible",
                seconds=(
                    rational.seconds
                    + (0.0 if z3_audit is None else z3_audit.seconds)
                ),
                values={},
                audit={
                    "kind": "glpk-exact-rational-lp",
                    "rational_lp": rational.to_dict(),
                    "z3_migration_audit": (
                        None
                        if z3_audit is None
                        else {
                            "solver": z3_audit.solver,
                            "status": z3_audit.status,
                            "seconds": z3_audit.seconds,
                        }
                    ),
                },
            )

        integer = self._z3.solve(system)
        self.z3_fallback_calls += 1
        self.z3_fallback_seconds += integer.seconds
        rational_seconds = (
            rational.seconds if rational is not None else rational_elapsed
        )
        return IntegralFeasibilityResult(
            solver=integer.solver,
            status=integer.status,
            seconds=rational_seconds + integer.seconds,
            values=integer.values,
            audit={
                "kind": "z3-qf-lia-fallback",
                "rational_lp": (
                    None if rational is None else rational.to_dict()
                ),
                "rational_lp_error": rational_error,
                "z3": {
                    "solver": integer.solver,
                    "status": integer.status,
                    "seconds": integer.seconds,
                },
            },
        )

    def statistics(self) -> dict[str, int | float]:
        """Return cumulative method counts and measured solver time."""

        return {
            "rational_lp_calls": self.rational_lp_calls,
            "rational_lp_infeasible": self.rational_lp_infeasible,
            "rational_lp_seconds": self.rational_lp_seconds,
            "rational_lp_z3_audit_calls": (
                self.rational_lp_z3_audit_calls
            ),
            "rational_lp_z3_audit_seconds": (
                self.rational_lp_z3_audit_seconds
            ),
            "z3_fallback_calls": self.z3_fallback_calls,
            "z3_fallback_seconds": self.z3_fallback_seconds,
        }


def solve_filtration_system_z3(
    system: FinitePdFiltrationSystem,
) -> IntegralFeasibilityResult:
    """Solve once with an exact in-process Z3 QF_LIA session."""

    return Z3FiltrationSolver().solve(system)


def _parse_glpk_integer_values(
    output: str,
    variable_names: Iterable[str],
) -> dict[str, int]:
    """Parse integer activities, including GLPK's wrapped long-name rows."""

    requested = set(variable_names)
    number = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?"
    inline = re.compile(
        rf"^\s*\d+\s+([a-z][A-Za-z0-9_]*)\s+"
        rf"(?:\*\s+)?({number})(?:\s|$)"
    )
    wrapped_name = re.compile(
        r"^\s*\d+\s+([a-z][A-Za-z0-9_]*)\s*$"
    )
    wrapped_value = re.compile(
        rf"^\s*(?:\*\s+)?({number})(?:\s|$)"
    )
    lines = output.splitlines()
    parsed: dict[str, int] = {}

    def record(name: str, text: str) -> None:
        if name not in requested:
            return
        decimal = Decimal(text)
        if decimal != decimal.to_integral_value():
            raise RuntimeError(
                f"GLPK returned nonintegral activity {text} for {name}"
            )
        value = int(decimal)
        if name in parsed and parsed[name] != value:
            raise RuntimeError(f"GLPK reported conflicting values for {name}")
        parsed[name] = value

    for index, line in enumerate(lines):
        match = inline.match(line)
        if match:
            record(match.group(1), match.group(2))
            continue
        match = wrapped_name.match(line)
        if not match or index + 1 >= len(lines):
            continue
        activity = wrapped_value.match(lines[index + 1])
        if activity:
            record(match.group(1), activity.group(1))
    return parsed


def solve_filtration_system_glpk(
    system: FinitePdFiltrationSystem,
) -> IntegralFeasibilityResult:
    """Solve one system with ``glpsol`` and verify any parsed witness."""

    started = time.monotonic()
    completed = subprocess.run(
        ["glpsol", "--lp", "/dev/stdin", "-o", "/dev/stdout"],
        input=system.lp_text(),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    elapsed = time.monotonic() - started
    output = completed.stdout
    if any(
        marker in output
        for marker in (
            "PROBLEM HAS NO INTEGER FEASIBLE SOLUTION",
            "PROBLEM HAS NO FEASIBLE SOLUTION",
            "PROBLEM HAS NO PRIMAL FEASIBLE SOLUTION",
            "LP HAS NO PRIMAL FEASIBLE SOLUTION",
        )
    ):
        status: FeasibilityStatus = "infeasible"
    elif "INTEGER OPTIMAL" in output or "INTEGER FEASIBLE" in output:
        status = "feasible"
    else:
        raise RuntimeError(f"GLPK returned an unknown status:\n{output}")

    values: dict[str, int] = {}
    if status == "feasible":
        values = _parse_glpk_integer_values(output, system.variables)
        missing = [name for name in system.variables if name not in values]
        if missing:
            raise RuntimeError(f"GLPK solution omitted variables: {missing}")
        failed = [
            constraint.name
            for constraint in system.constraints
            if not constraint.satisfied(values)
        ]
        if failed:
            raise RuntimeError(f"parsed GLPK witness fails constraints: {failed}")
    return IntegralFeasibilityResult(
        solver="GLPK",
        status=status,
        seconds=elapsed,
        values=values,
    )


def solve_filtration_system_cbc(
    system: FinitePdFiltrationSystem,
) -> IntegralFeasibilityResult:
    """Solve one system independently with ``cbc`` for a status audit."""

    with tempfile.NamedTemporaryFile("w", suffix=".lp", delete=False) as stream:
        stream.write(system.lp_text())
        filename = stream.name
    started = time.monotonic()
    try:
        completed = subprocess.run(
            ["cbc", filename, "solve", "quit"],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
    finally:
        os.unlink(filename)
    elapsed = time.monotonic() - started
    output = completed.stdout
    status = _cbc_feasibility_status(output)
    return IntegralFeasibilityResult(
        solver="CBC",
        status=status,
        seconds=elapsed,
        values={},
    )


def _cbc_feasibility_status(output: str) -> FeasibilityStatus:
    """Parse CBC status for the bounded-below feasibility objective."""

    if "Optimal solution found" in output:
        return "feasible"
    if any(
        marker in output
        for marker in (
            "Problem is infeasible",
            "Problem proven infeasible",
            "Pre-processing says infeasible or unbounded",
        )
    ):
        # ``FinitePdFiltrationSystem.lp_text`` minimizes a sum of
        # nonnegative integral variables, so this model cannot be unbounded
        # below. CBC's combined presolve status therefore means infeasible.
        return "infeasible"
    raise RuntimeError(f"CBC returned an unknown status:\n{output}")
