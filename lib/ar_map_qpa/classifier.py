"""Auslander--Reiten-map classification using the Python QPA boundary.

This module contains only campaign-specific control flow and finite graph
reasoning. QPA performs every algebra and module computation: projective
covers, syzygies, decompositions, duality, isomorphism tests, resolutions,
tops, and homological dimensions.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import ClassVar, Literal

import qpa


class ProjectiveResolutionBehavior:
    """Base class for a certified bounded resolution outcome."""


@dataclass(frozen=True)
class FiniteResolution(ProjectiveResolutionBehavior):
    """A projective syzygy occurs in ``degree``."""

    degree: int


@dataclass(frozen=True)
class EventuallyPeriodicResolution(ProjectiveResolutionBehavior):
    """The nonprojective syzygies enter an eventually periodic tail."""

    preperiod: int
    period: int


@dataclass(frozen=True)
class UnresolvedResolution(ProjectiveResolutionBehavior):
    """No projective syzygy or cycle was found through the cutoff."""

    checked_through: int


class SummandResolutionBehavior:
    """Base class for a syzygy-summand graph outcome."""


@dataclass(frozen=True)
class FiniteSummandResolution(SummandResolutionBehavior):
    """Every reachable indecomposable summand reaches a projective."""

    degree: int


@dataclass(frozen=True)
class InfiniteSummandCycle(SummandResolutionBehavior):
    """The closed syzygy-summand graph contains a directed cycle."""

    explored_classes: int


@dataclass(frozen=True)
class UnresolvedSummandResolution(SummandResolutionBehavior):
    """The graph exceeded its allowed number of isomorphism classes."""

    explored_classes: int


class Classification:
    """Base class for an exhaustive bounded AR-map classification."""

    status: ClassVar[str]

    @property
    def name(self) -> str:
        """Stable machine-readable status name."""

        return self.status

    @property
    def detail(self) -> str:
        """Stable human- and machine-readable witness detail."""

        raise NotImplementedError


@dataclass(frozen=True)
class NotOneGorenstein(Classification):
    """The degree-zero Auslander bound fails."""

    status: ClassVar[str] = "NOT_ONE_GORENSTEIN"

    @property
    def detail(self) -> str:
        return ""


@dataclass(frozen=True)
class ResolutionBound(Classification):
    """A projective or injective dimension was unresolved at the cutoff."""

    kind: Literal["projective", "injective"]
    module: int
    status: ClassVar[str] = "RESOLUTION_BOUND"

    @property
    def detail(self) -> str:
        return f"kind={self.kind} module={self.module}"


@dataclass(frozen=True)
class InfiniteProjectiveDimension(Classification):
    """An injective has infinite projective dimension by periodicity."""

    injective: int
    preperiod: int
    period: int
    status: ClassVar[str] = "INFINITE_PROJECTIVE_DIMENSION"

    @property
    def detail(self) -> str:
        return (
            f"injective={self.injective} projective_dimension=infinity "
            f"syzygy_preperiod={self.preperiod} syzygy_period={self.period}"
        )


@dataclass(frozen=True)
class InfiniteProjectiveDimensionBySummandCycle(Classification):
    """An injective has infinite projective dimension by a summand cycle."""

    injective: int
    explored_classes: int
    status: ClassVar[str] = "INFINITE_PROJECTIVE_DIMENSION"

    @property
    def detail(self) -> str:
        return (
            f"injective={self.injective} projective_dimension=infinity "
            "syzygy_summand_cycle=true "
            f"explored_classes={self.explored_classes}"
        )


@dataclass(frozen=True)
class NotWellDefined(Classification):
    """A terminal projective-resolution term is not indecomposable."""

    injective: int
    degree: int
    multiplicities: tuple[int, ...]
    status: ClassVar[str] = "NOT_WELL_DEFINED"

    @property
    def detail(self) -> str:
        return (
            f"injective={self.injective} degree={self.degree} "
            f"multiplicities={list(self.multiplicities)!r}"
        )


@dataclass(frozen=True)
class Nonbijective(Classification):
    """The terminal assignment is well-defined but not a permutation."""

    terminal: tuple[int, ...]
    status: ClassVar[str] = "NONBIJECTIVE"

    @property
    def detail(self) -> str:
        return f"terminal={list(self.terminal)!r}"


@dataclass(frozen=True)
class AuslanderGorenstein(Classification):
    """The terminal map is bijective and every Auslander bound passes."""

    terminal: tuple[int, ...]
    status: ClassVar[str] = "AUSLANDER_GORENSTEIN"

    @property
    def detail(self) -> str:
        return f"terminal={list(self.terminal)!r}"


@dataclass(frozen=True)
class Counterexample(Classification):
    """The terminal map is bijective but a finite Auslander bound fails."""

    terminal: tuple[int, ...]
    injective: int
    degree: int
    projective: int
    projective_injective_dimension: int
    multiplicities: tuple[int, ...]
    status: ClassVar[str] = "COUNTEREXAMPLE"

    @property
    def detail(self) -> str:
        return (
            f"terminal={list(self.terminal)!r} injective={self.injective} "
            f"degree={self.degree} projective={self.projective} "
            f"projective_idim={self.projective_injective_dimension} "
            f"multiplicities={list(self.multiplicities)!r}"
        )


@dataclass(frozen=True)
class CounterexampleInfiniteInjectiveDimension(Classification):
    """A relevant projective has infinite injective dimension by periodicity."""

    terminal: tuple[int, ...]
    injective: int
    degree: int
    projective: int
    preperiod: int
    period: int
    status: ClassVar[str] = "COUNTEREXAMPLE"

    @property
    def detail(self) -> str:
        return (
            f"terminal={list(self.terminal)!r} injective={self.injective} "
            f"degree={self.degree} projective={self.projective} "
            "projective_idim=infinity "
            f"cosyzygy_preperiod={self.preperiod} cosyzygy_period={self.period}"
        )


@dataclass(frozen=True)
class CounterexampleInfiniteInjectiveDimensionBySummandCycle(Classification):
    """A relevant projective has infinite injective dimension by a summand cycle."""

    terminal: tuple[int, ...]
    injective: int
    degree: int
    projective: int
    explored_classes: int
    status: ClassVar[str] = "COUNTEREXAMPLE"

    @property
    def detail(self) -> str:
        return (
            f"terminal={list(self.terminal)!r} injective={self.injective} "
            f"degree={self.degree} projective={self.projective} "
            "projective_idim=infinity cosyzygy_summand_cycle=true "
            f"explored_classes={self.explored_classes}"
        )


def _require_nonnegative(name: str, value: int) -> None:
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")


def _concrete_algebra(
    algebra: qpa.QuiverAlgebra,
) -> qpa.PathAlgebra | qpa.QuotientAlgebra:
    concrete = algebra.quotient_algebra if algebra.is_quotient else algebra.path_algebra
    if concrete is None:
        raise ValueError("QPA quiver algebra has no concrete path-algebra value")
    return concrete


def projective_resolution_behavior(
    module: qpa.MatrixModule, max_degree: int
) -> ProjectiveResolutionBehavior:
    """Certify finite or eventually periodic projective-resolution behavior."""

    _require_nonnegative("max_degree", max_degree)
    if module.is_projective:
        return FiniteResolution(degree=0)
    if max_degree == 0:
        return UnresolvedResolution(checked_through=0)

    power = 1
    period = 1
    tortoise = module
    hare = module.first_syzygy()
    degree = 1
    if hare.is_projective:
        return FiniteResolution(degree=degree)

    while not tortoise.isomorphic_to(hare):
        if degree >= max_degree:
            return UnresolvedResolution(checked_through=degree)
        if power == period:
            tortoise = hare
            power *= 2
            period = 0
        hare = hare.first_syzygy()
        degree += 1
        if hare.is_projective:
            return FiniteResolution(degree=degree)
        period += 1

    leading = module
    trailing = module
    for _ in range(period):
        trailing = trailing.first_syzygy()
    preperiod = 0
    while not leading.isomorphic_to(trailing):
        leading = leading.first_syzygy()
        trailing = trailing.first_syzygy()
        preperiod += 1

    return EventuallyPeriodicResolution(preperiod=preperiod, period=period)


def injective_resolution_behavior(
    module: qpa.MatrixModule, max_degree: int
) -> ProjectiveResolutionBehavior:
    """Apply the projective classifier to QPA's dual module."""

    return projective_resolution_behavior(module.dual(), max_degree)


def _existing_class(
    classes: list[qpa.MatrixModule], candidate: qpa.MatrixModule
) -> int | None:
    for index, representative in enumerate(classes):
        if (
            representative.dimension_vector == candidate.dimension_vector
            and representative.isomorphic_to(candidate)
        ):
            return index
    return None


def projective_resolution_via_summands(
    module: qpa.MatrixModule, max_classes: int
) -> SummandResolutionBehavior:
    """Certify projective dimension from the syzygy-summand graph."""

    _require_nonnegative("max_classes", max_classes)
    if module.is_projective:
        return FiniteSummandResolution(degree=0)

    decomposition = module.decompose_with_multiplicities()
    if decomposition is None:
        raise RuntimeError("QPA returned no decomposition for a nonprojective module")

    classes: list[qpa.MatrixModule] = []
    roots: list[int] = []
    for summand in decomposition.basic_summands:
        if not summand.is_projective:
            roots.append(len(classes))
            classes.append(summand)

    if not classes:
        return FiniteSummandResolution(degree=0)
    if len(classes) > max_classes:
        return UnresolvedSummandResolution(explored_classes=len(classes))

    edges: list[list[int]] = [[] for _ in classes]
    cursor = 0
    while cursor < len(classes):
        syzygy = classes[cursor].first_syzygy()
        decomposition = syzygy.decompose_with_multiplicities()
        if decomposition is not None:
            for summand in decomposition.basic_summands:
                if summand.is_projective:
                    continue
                target = _existing_class(classes, summand)
                if target is None:
                    if len(classes) >= max_classes:
                        return UnresolvedSummandResolution(
                            explored_classes=len(classes)
                        )
                    target = len(classes)
                    classes.append(summand)
                    edges.append([])
                edges[cursor].append(target)
        cursor += 1

    indegrees = [0] * len(classes)
    for targets in edges:
        for target in targets:
            indegrees[target] += 1
    queue = deque(index for index, degree in enumerate(indegrees) if degree == 0)
    order: list[int] = []
    while queue:
        source = queue.popleft()
        order.append(source)
        for target in edges[source]:
            indegrees[target] -= 1
            if indegrees[target] == 0:
                queue.append(target)
    if len(order) != len(classes):
        return InfiniteSummandCycle(explored_classes=len(classes))

    dimensions = [0] * len(classes)
    for source in reversed(order):
        dimensions[source] = 1 + max(
            (dimensions[target] for target in edges[source]), default=0
        )
    return FiniteSummandResolution(
        degree=max((dimensions[root] for root in roots), default=0)
    )


def injective_resolution_via_summands(
    module: qpa.MatrixModule, max_classes: int
) -> SummandResolutionBehavior:
    """Apply the summand-graph classifier to QPA's dual module."""

    return projective_resolution_via_summands(module.dual(), max_classes)


def classify(algebra: qpa.QuiverAlgebra, resolution_bound: int) -> Classification:
    """Classify a finite-dimensional basic quiver algebra using right modules."""

    return _classify(algebra, resolution_bound, None, None)


def classify_with_periodicity(
    algebra: qpa.QuiverAlgebra,
    resolution_bound: int,
    periodicity_bound: int,
) -> Classification:
    """Also use whole-syzygy periodicity to resolve infinite dimensions."""

    _require_nonnegative("periodicity_bound", periodicity_bound)
    return _classify(
        algebra,
        resolution_bound,
        max(periodicity_bound, resolution_bound),
        None,
    )


def classify_with_summand_cycles(
    algebra: qpa.QuiverAlgebra,
    resolution_bound: int,
    periodicity_bound: int,
    summand_class_bound: int,
) -> Classification:
    """Use periodicity and closed syzygy-summand graphs."""

    _require_nonnegative("periodicity_bound", periodicity_bound)
    _require_nonnegative("summand_class_bound", summand_class_bound)
    return _classify(
        algebra,
        resolution_bound,
        max(periodicity_bound, resolution_bound),
        summand_class_bound,
    )


def _classify(
    algebra: qpa.QuiverAlgebra,
    resolution_bound: int,
    periodicity_bound: int | None,
    summand_class_bound: int | None,
) -> Classification:
    _require_nonnegative("resolution_bound", resolution_bound)
    concrete = _concrete_algebra(algebra)
    injectives = concrete.indecomposable_injectives()

    for injective in injectives:
        if not injective.projective_cover().source.is_injective:
            return NotOneGorenstein()

    projective_dimensions: list[int] = []
    terminal: list[int] = []
    for injective_index, injective in enumerate(injectives, start=1):
        degree = injective.projective_dimension(resolution_bound)
        if degree is None:
            if periodicity_bound is None:
                return ResolutionBound("projective", injective_index)
            behavior = projective_resolution_behavior(injective, periodicity_bound)
            if isinstance(behavior, FiniteResolution):
                degree = behavior.degree
            elif isinstance(behavior, EventuallyPeriodicResolution):
                return InfiniteProjectiveDimension(
                    injective_index, behavior.preperiod, behavior.period
                )
            elif summand_class_bound is None:
                return ResolutionBound("projective", injective_index)
            else:
                summand_behavior = projective_resolution_via_summands(
                    injective, summand_class_bound
                )
                if isinstance(summand_behavior, FiniteSummandResolution):
                    degree = summand_behavior.degree
                elif isinstance(summand_behavior, InfiniteSummandCycle):
                    return InfiniteProjectiveDimensionBySummandCycle(
                        injective_index, summand_behavior.explored_classes
                    )
                else:
                    return ResolutionBound("projective", injective_index)

        term = injective.projective_resolution().object(degree)
        multiplicities = tuple(term.top().dimension_vector)
        if sum(multiplicities) != 1:
            return NotWellDefined(injective_index, degree, multiplicities)
        projective_dimensions.append(degree)
        terminal.append(multiplicities.index(1) + 1)

    if sorted(terminal) != list(range(1, algebra.quiver.number_of_vertices + 1)):
        return Nonbijective(tuple(terminal))

    projectives = concrete.indecomposable_projectives()
    injective_dimensions: list[int] = []
    for projective_index, projective in enumerate(projectives, start=1):
        degree = projective.injective_dimension(resolution_bound)
        if degree is None:
            if periodicity_bound is None:
                return ResolutionBound("injective", projective_index)
            behavior = injective_resolution_behavior(projective, periodicity_bound)
            if isinstance(behavior, FiniteResolution):
                degree = behavior.degree
            elif isinstance(behavior, EventuallyPeriodicResolution):
                injective_position = terminal.index(projective_index)
                return CounterexampleInfiniteInjectiveDimension(
                    tuple(terminal),
                    injective_position + 1,
                    projective_dimensions[injective_position],
                    projective_index,
                    behavior.preperiod,
                    behavior.period,
                )
            elif summand_class_bound is None:
                return ResolutionBound("injective", projective_index)
            else:
                summand_behavior = injective_resolution_via_summands(
                    projective, summand_class_bound
                )
                if isinstance(summand_behavior, FiniteSummandResolution):
                    degree = summand_behavior.degree
                elif isinstance(summand_behavior, InfiniteSummandCycle):
                    injective_position = terminal.index(projective_index)
                    return CounterexampleInfiniteInjectiveDimensionBySummandCycle(
                        tuple(terminal),
                        injective_position + 1,
                        projective_dimensions[injective_position],
                        projective_index,
                        summand_behavior.explored_classes,
                    )
                else:
                    return ResolutionBound("injective", projective_index)
        injective_dimensions.append(degree)

    for injective_index, (injective, projective_dimension) in enumerate(
        zip(injectives, projective_dimensions), start=1
    ):
        resolution = injective.projective_resolution()
        for degree in range(projective_dimension + 1):
            multiplicities = tuple(resolution.object(degree).top().dimension_vector)
            for projective_index, (multiplicity, injective_dimension) in enumerate(
                zip(multiplicities, injective_dimensions), start=1
            ):
                if multiplicity > 0 and injective_dimension > degree:
                    return Counterexample(
                        tuple(terminal),
                        injective_index,
                        degree,
                        projective_index,
                        injective_dimension,
                        multiplicities,
                    )

    return AuslanderGorenstein(tuple(terminal))
