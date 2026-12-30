"""Small QPA verifier for binary bipartite Cartan candidates."""

from __future__ import annotations

from dataclasses import dataclass
from importlib.metadata import version
from typing import Any, Literal, Sequence

import qpa as qpa_engine

from lib.bounded_global_dimension_qpa import (
    BoundedRightGlobalDimension,
    GszBoundedRightGlobalDimension,
    bounded_right_global_dimension,
    bounded_right_global_dimension_gsz,
)
from lib.qpa_provenance import (
    QpaProvenanceError,
    verify_qpa_engine,
)
from lib.syzygy_cycles_qpa import (
    SimpleSyzygyScreenOrder,
    bounded_simple_syzygy_screen,
)

from .gradings import RelationGradingCertificate, grading_certificate
from .module_cycles import (
    GF2ModuleRecurrenceTemplate,
    GF2ModuleTemplateHarvest,
    gf2_3x2_coordinate_module_cycle_screen,
    harvest_gf2_cycle_module_templates,
    replay_gf2_module_recurrence,
)
from .qpa import (
    GF2RelationComponents,
    gf2_bipartite_qpa_quotient,
)


CartanMatrix2 = tuple[tuple[int, int], tuple[int, int]]
CartanCandidateDecision = Literal[
    "candidate",
    "determinant_one",
    "exceeds_global_dimension_bound",
]
CartanGradingClosureDecision = Literal[
    "positive_grading",
    "saorin_guard",
]
CartanSyzygyClosureDecision = Literal["syzygy_recurrence"]

SYZYGY_RECURRENCE_MAX_DEPTH = 4
PREVIOUS_SYZYGY_RECURRENCE_MAX_DEPTH = 3
SYZYGY_RECURRENCE_SOURCE_DIMENSION_CAP = 64
SYZYGY_RECURRENCE_TARGET_DIMENSION_CAP = 256
SYZYGY_RECURRENCE_COMPATIBLE_BOUNDS = tuple(
    {
        "max_depth": depth,
        "source_dimension_cap": SYZYGY_RECURRENCE_SOURCE_DIMENSION_CAP,
        "target_dimension_cap": SYZYGY_RECURRENCE_TARGET_DIMENSION_CAP,
    }
    for depth in (
        PREVIOUS_SYZYGY_RECURRENCE_MAX_DEPTH,
        SYZYGY_RECURRENCE_MAX_DEPTH,
    )
)


class CartanCandidateVerificationError(RuntimeError):
    """A reconstructed presentation failed a required verification check."""


def _verified_qpa_port_commit() -> str:
    try:
        return verify_qpa_engine(qpa_engine)
    except QpaProvenanceError as error:
        raise CartanCandidateVerificationError(
            f"{error}; reinstall the pinned qpa-rust with `uv sync`"
        ) from error


def _arrow_counts(value: Sequence[int]) -> tuple[int, int]:
    try:
        counts = tuple(value)
    except TypeError as error:
        raise ValueError("arrow_counts must be a positive integer pair") from error
    if len(counts) != 2 or any(
        not isinstance(count, int) or isinstance(count, bool) or count <= 0
        for count in counts
    ):
        raise ValueError("arrow_counts must be a positive integer pair")
    return counts


def _cartan_matrix(value: Sequence[Sequence[int]]) -> CartanMatrix2:
    try:
        rows = tuple(tuple(row) for row in value)
    except TypeError as error:
        raise ValueError(
            "expected_repository_cartan must be a nonnegative 2 by 2 matrix"
        ) from error
    if (
        len(rows) != 2
        or any(len(row) != 2 for row in rows)
        or any(
            not isinstance(entry, int) or isinstance(entry, bool) or entry < 0
            for row in rows
            for entry in row
        )
    ):
        raise ValueError(
            "expected_repository_cartan must be a nonnegative 2 by 2 matrix"
        )
    return (rows[0], rows[1])


def _relations(value) -> tuple[GF2RelationComponents, ...]:
    try:
        relations = tuple(tuple(tuple(component) for component in row) for row in value)
    except TypeError as error:
        raise ValueError(
            "relations must be serialized relation-component rows"
        ) from error
    for relation in relations:
        if not relation:
            raise ValueError("a defining relation must have a component")
        for component in relation:
            if len(component) != 3 or any(
                not isinstance(entry, int) or isinstance(entry, bool)
                for entry in component
            ):
                raise ValueError(
                    "each relation component must be (start, degree, bits)"
                )
    return relations


def _determinant(cartan: CartanMatrix2) -> int:
    return cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0]


@dataclass(frozen=True)
class GF2BipartiteCartanCandidateVerification:
    """Verified structure and bounded right-global-dimension result.

    The wrapper retains no new live QPA quotient. The nested bounded result
    retains live resolutions or a live syzygy only where its existing result
    types already do; :meth:`to_dict` omits every such live object.
    """

    arrow_counts: tuple[int, int]
    relations: tuple[GF2RelationComponents, ...]
    dimension: int
    loewy_length: int
    qpa_row_projective_cartan: CartanMatrix2
    repository_cartan: CartanMatrix2
    cartan_determinant: int
    bounded_right_global_dimension: (
        BoundedRightGlobalDimension | GszBoundedRightGlobalDimension
    )
    gsz_bounded_right_global_dimension: GszBoundedRightGlobalDimension
    minimal_matrix_verification: BoundedRightGlobalDimension | None
    qpa_package_version: str
    qpa_port_commit: str

    @property
    def decision(self) -> CartanCandidateDecision:
        if self.bounded_right_global_dimension.status == "exceeds_bound":
            return "exceeds_global_dimension_bound"
        if self.cartan_determinant == 1:
            return "determinant_one"
        return "candidate"

    @property
    def passes_candidate_checks(self) -> bool:
        return self.decision == "candidate"

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-compatible verification certificate."""

        return {
            "schema": "gf2-bipartite-cartan-candidate-verification-v1",
            "status": "passed",
            "decision": self.decision,
            "passes_candidate_checks": self.passes_candidate_checks,
            "presentation": {
                "field": "GF(2)",
                "arrow_counts": list(self.arrow_counts),
                "relations": [
                    [list(component) for component in relation]
                    for relation in self.relations
                ],
                "path_multiplication": "left-to-right",
            },
            "structure": {
                "finite_dimensional": True,
                "dimension": self.dimension,
                "admissible": True,
                "loewy_length": self.loewy_length,
                "qpa_row_projective_cartan": [
                    list(row) for row in self.qpa_row_projective_cartan
                ],
                "repository_cartan": [list(row) for row in self.repository_cartan],
                "repository_cartan_convention": (
                    "rows=targets, columns=projective sources"
                ),
                "cartan_determinant": self.cartan_determinant,
            },
            "bounded_right_global_dimension": (
                self.bounded_right_global_dimension.to_dict()
            ),
            "gsz_bounded_right_global_dimension": (
                self.gsz_bounded_right_global_dimension.to_dict()
            ),
            "minimal_matrix_verification": (
                None
                if self.minimal_matrix_verification is None
                else self.minimal_matrix_verification.to_dict()
            ),
            "engine": {
                "package": "qpa-rust",
                "version": self.qpa_package_version,
                "port_commit": self.qpa_port_commit,
                "api": "Python binding import qpa",
                "module_side": "right",
            },
        }


@dataclass(frozen=True)
class GF2BipartiteGradingClosureVerification:
    """QPA-verified structure with a reduced-presentation grading closure."""

    arrow_counts: tuple[int, int]
    relations: tuple[GF2RelationComponents, ...]
    dimension: int
    loewy_length: int
    qpa_row_projective_cartan: CartanMatrix2
    repository_cartan: CartanMatrix2
    cartan_determinant: int
    completely_reduced_relations: tuple[str, ...]
    grading_certificate: RelationGradingCertificate
    qpa_package_version: str
    qpa_port_commit: str

    @property
    def decision(self) -> CartanGradingClosureDecision:
        if self.grading_certificate.positive_weight is not None:
            return "positive_grading"
        return "saorin_guard"

    @property
    def evidence(self) -> tuple[str, ...]:
        if self.decision == "positive_grading":
            return ("cartan-determinant-counterexample:5",)
        return (
            "cartan-determinant-counterexample:2",
            "cartan-determinant-proof:1",
        )

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-compatible reduced-presentation certificate."""

        return {
            "schema": "gf2-bipartite-grading-closure-verification-v1",
            "status": "passed",
            "decision": self.decision,
            "presentation": {
                "field": "GF(2)",
                "arrow_counts": list(self.arrow_counts),
                "relations": [
                    [list(component) for component in relation]
                    for relation in self.relations
                ],
                "path_multiplication": "left-to-right",
            },
            "structure": {
                "finite_dimensional": True,
                "dimension": self.dimension,
                "admissible": True,
                "loewy_length": self.loewy_length,
                "qpa_row_projective_cartan": [
                    list(row) for row in self.qpa_row_projective_cartan
                ],
                "repository_cartan": [list(row) for row in self.repository_cartan],
                "repository_cartan_convention": (
                    "rows=targets, columns=projective sources"
                ),
                "cartan_determinant": self.cartan_determinant,
            },
            "completely_reduced_groebner_basis": {
                "ordering": "QPA quotient-attached ordering",
                "relations": list(self.completely_reduced_relations),
                "no_proper_subrelation": True,
            },
            "grading_certificate": self.grading_certificate.to_dict(),
            "evidence": list(self.evidence),
            "engine": {
                "package": "qpa-rust",
                "version": self.qpa_package_version,
                "port_commit": self.qpa_port_commit,
                "api": "Python binding import qpa",
                "module_side": None,
            },
        }


@dataclass(frozen=True)
class GF2BipartiteSyzygyRecurrenceClosureVerification:
    """QPA-verified structure with a repeated-syzygy summand."""

    arrow_counts: tuple[int, int]
    relations: tuple[GF2RelationComponents, ...]
    dimension: int
    loewy_length: int
    qpa_row_projective_cartan: CartanMatrix2
    repository_cartan: CartanMatrix2
    cartan_determinant: int
    syzygy_recurrence_certificate: dict[str, object]
    qpa_package_version: str
    qpa_port_commit: str

    @property
    def decision(self) -> CartanSyzygyClosureDecision:
        return "syzygy_recurrence"

    @property
    def evidence(self) -> tuple[str, ...]:
        return ("cartan-determinant-counterexample:44",)

    def to_dict(self) -> dict[str, object]:
        """Return a JSON-compatible repeated-syzygy certificate."""

        return {
            "schema": ("gf2-bipartite-syzygy-recurrence-closure-verification-v1"),
            "status": "passed",
            "decision": self.decision,
            "presentation": {
                "field": "GF(2)",
                "arrow_counts": list(self.arrow_counts),
                "relations": [
                    [list(component) for component in relation]
                    for relation in self.relations
                ],
                "path_multiplication": "left-to-right",
            },
            "structure": {
                "finite_dimensional": True,
                "dimension": self.dimension,
                "admissible": True,
                "loewy_length": self.loewy_length,
                "qpa_row_projective_cartan": [
                    list(row) for row in self.qpa_row_projective_cartan
                ],
                "repository_cartan": [list(row) for row in self.repository_cartan],
                "repository_cartan_convention": (
                    "rows=targets, columns=projective sources"
                ),
                "cartan_determinant": self.cartan_determinant,
            },
            "syzygy_recurrence_certificate": (self.syzygy_recurrence_certificate),
            "evidence": list(self.evidence),
            "engine": {
                "package": "qpa-rust",
                "version": self.qpa_package_version,
                "port_commit": self.qpa_port_commit,
                "api": "Python binding import qpa",
                "module_side": "right",
            },
        }


GF2BipartiteTheoryClosureVerification = (
    GF2BipartiteGradingClosureVerification
    | GF2BipartiteSyzygyRecurrenceClosureVerification
)
GF2BipartiteCandidateVerification = (
    GF2BipartiteCartanCandidateVerification
    | GF2BipartiteTheoryClosureVerification
)


@dataclass(frozen=True)
class _GF2BipartiteVerifiedContext:
    arrow_counts: tuple[int, int]
    relations: tuple[GF2RelationComponents, ...]
    quotient: Any
    algebra: Any
    dimension: int
    loewy_length: int
    qpa_row_projective_cartan: CartanMatrix2
    repository_cartan: CartanMatrix2
    cartan_determinant: int
    qpa_package_version: str
    qpa_port_commit: str


def _verified_context(
    *,
    counts: tuple[int, int],
    checked_relations: tuple[GF2RelationComponents, ...],
    expected_cartan: CartanMatrix2,
) -> _GF2BipartiteVerifiedContext:
    qpa_port_commit = _verified_qpa_port_commit()
    quotient = gf2_bipartite_qpa_quotient(
        checked_relations,
        counts,
    )
    dimension_value = quotient.dimension()
    if dimension_value is None:
        raise CartanCandidateVerificationError(
            "QPA did not certify the quotient as finite-dimensional"
        )
    dimension = int(dimension_value)
    if not bool(quotient.is_admissible):
        raise CartanCandidateVerificationError(
            "the finite-dimensional quotient is not admissible"
        )

    algebra = qpa_engine.QuiverAlgebra.from_quotient_algebra(quotient)
    qpa_cartan_value = algebra.cartan_matrix()
    if qpa_cartan_value is None:
        raise CartanCandidateVerificationError("QPA returned no Cartan matrix")
    qpa_cartan = _cartan_matrix(qpa_cartan_value)
    repository_cartan = (
        (qpa_cartan[0][0], qpa_cartan[1][0]),
        (qpa_cartan[0][1], qpa_cartan[1][1]),
    )
    if repository_cartan != expected_cartan:
        raise CartanCandidateVerificationError(
            "repository Cartan mismatch: "
            f"computed {repository_cartan}, expected {expected_cartan}"
        )
    if sum(map(sum, repository_cartan)) != dimension:
        raise CartanCandidateVerificationError(
            "Cartan entries do not sum to the quotient dimension"
        )
    return _GF2BipartiteVerifiedContext(
        arrow_counts=counts,
        relations=checked_relations,
        quotient=quotient,
        algebra=algebra,
        dimension=dimension,
        loewy_length=int(quotient.loewy_length),
        qpa_row_projective_cartan=qpa_cartan,
        repository_cartan=repository_cartan,
        cartan_determinant=_determinant(repository_cartan),
        qpa_package_version=version("qpa-rust"),
        qpa_port_commit=qpa_port_commit,
    )


def _grading_closure(
    context: _GF2BipartiteVerifiedContext,
) -> GF2BipartiteGradingClosureVerification | None:
    basis = context.quotient.groebner_basis
    if basis is None:
        raise CartanCandidateVerificationError(
            "QPA quotient has no attached Gröbner basis"
        )
    reduced = basis.completely_reduced_basis()
    names = tuple(
        [
            *(f"x{index}" for index in range(context.arrow_counts[0])),
            *(f"y{index}" for index in range(context.arrow_counts[1])),
        ]
    )
    grading = grading_certificate(reduced.relations, names)
    if grading.category == "neither":
        return None
    return GF2BipartiteGradingClosureVerification(
        arrow_counts=context.arrow_counts,
        relations=context.relations,
        dimension=context.dimension,
        loewy_length=context.loewy_length,
        qpa_row_projective_cartan=context.qpa_row_projective_cartan,
        repository_cartan=context.repository_cartan,
        cartan_determinant=context.cartan_determinant,
        completely_reduced_relations=tuple(
            sorted(relation.print_obj() for relation in reduced.relations)
        ),
        grading_certificate=grading,
        qpa_package_version=context.qpa_package_version,
        qpa_port_commit=context.qpa_port_commit,
    )


def _syzygy_closure(
    context: _GF2BipartiteVerifiedContext,
    certificate: dict[str, object],
) -> GF2BipartiteSyzygyRecurrenceClosureVerification:
    return GF2BipartiteSyzygyRecurrenceClosureVerification(
        arrow_counts=context.arrow_counts,
        relations=context.relations,
        dimension=context.dimension,
        loewy_length=context.loewy_length,
        qpa_row_projective_cartan=context.qpa_row_projective_cartan,
        repository_cartan=context.repository_cartan,
        cartan_determinant=context.cartan_determinant,
        syzygy_recurrence_certificate=certificate,
        qpa_package_version=context.qpa_package_version,
        qpa_port_commit=context.qpa_port_commit,
    )


def harvest_gf2_bipartite_cartan_module_templates(
    *,
    arrow_counts: Sequence[int],
    relations,
    expected_repository_cartan: Sequence[Sequence[int]],
    max_nodes: int = 16,
    max_expansions: int = 16,
    max_module_dimension: int = 64,
    max_search_module_dimension: int = 256,
    max_replay_target_dimension: int = 256,
    max_recurrence_depth: int = 8,
    allow_reduced_grading_closure: bool = True,
) -> tuple[
    GF2BipartiteTheoryClosureVerification | None,
    GF2ModuleTemplateHarvest | None,
]:
    """Check structure/grading, then harvest one bounded template source.

    A grading closure or the first source-tested module recurrence closes
    this exact presentation.  A ``None`` closure with a bounded harvest has
    no mathematical force and is suitable only for scheduler fallback.
    """

    counts = _arrow_counts(arrow_counts)
    checked_relations = _relations(relations)
    expected_cartan = _cartan_matrix(expected_repository_cartan)
    if not isinstance(allow_reduced_grading_closure, bool):
        raise ValueError("allow_reduced_grading_closure must be boolean")
    harvest_bounds = {
        "max_nodes": max_nodes,
        "max_expansions": max_expansions,
        "max_module_dimension": max_module_dimension,
        "max_search_module_dimension": max_search_module_dimension,
        "max_replay_target_dimension": max_replay_target_dimension,
        "max_recurrence_depth": max_recurrence_depth,
    }
    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for value in harvest_bounds.values()
    ):
        raise ValueError(
            "module-template harvest bounds must be nonnegative integers"
        )
    context = _verified_context(
        counts=counts,
        checked_relations=checked_relations,
        expected_cartan=expected_cartan,
    )
    if allow_reduced_grading_closure:
        grading = _grading_closure(context)
        if grading is not None:
            return grading, None
    harvest = harvest_gf2_cycle_module_templates(
        context.quotient,
        max_nodes=max_nodes,
        max_expansions=max_expansions,
        max_module_dimension=max_module_dimension,
        max_search_module_dimension=max_search_module_dimension,
        max_replay_target_dimension=max_replay_target_dimension,
        max_recurrence_depth=max_recurrence_depth,
    )
    if not harvest.templates:
        return None, harvest
    return _syzygy_closure(
        context,
        harvest.source_replays[0],
    ), harvest


def replay_gf2_bipartite_cartan_module_templates(
    *,
    arrow_counts: Sequence[int],
    relations,
    expected_repository_cartan: Sequence[Sequence[int]],
    templates: Sequence[GF2ModuleRecurrenceTemplate],
    allow_reduced_grading_closure: bool = True,
    fresh_replay: bool = True,
    max_target_dimension: int = 256,
) -> tuple[
    GF2BipartiteTheoryClosureVerification | None,
    tuple[dict[str, object], ...],
]:
    """Check one target and try ordered recurrence templates exactly once."""

    try:
        checked_templates = tuple(templates)
    except TypeError as error:
        raise ValueError("templates must be an ordered template sequence") from error
    if not checked_templates or any(
        not isinstance(template, GF2ModuleRecurrenceTemplate)
        for template in checked_templates
    ):
        raise ValueError(
            "templates must contain GF2ModuleRecurrenceTemplate values"
        )
    if not isinstance(allow_reduced_grading_closure, bool):
        raise ValueError("allow_reduced_grading_closure must be boolean")
    if not isinstance(fresh_replay, bool):
        raise ValueError("fresh_replay must be boolean")
    if (
        not isinstance(max_target_dimension, int)
        or isinstance(max_target_dimension, bool)
        or max_target_dimension < 0
    ):
        raise ValueError(
            "max_target_dimension must be a nonnegative integer"
        )
    context = _verified_context(
        counts=_arrow_counts(arrow_counts),
        checked_relations=_relations(relations),
        expected_cartan=_cartan_matrix(expected_repository_cartan),
    )
    if allow_reduced_grading_closure:
        grading = _grading_closure(context)
        if grading is not None:
            return grading, ()
    replays = []
    for template in checked_templates:
        replay = replay_gf2_module_recurrence(
            context.quotient,
            template,
            fresh_replay=fresh_replay,
            max_target_dimension=max_target_dimension,
        )
        replays.append(replay)
        if replay["status"] == "cycle_certified":
            return _syzygy_closure(context, replay), tuple(replays)
    return None, tuple(replays)


def verify_gf2_bipartite_cartan_candidate(
    *,
    arrow_counts: Sequence[int],
    relations,
    expected_repository_cartan: Sequence[Sequence[int]],
    bound: int,
    allow_reduced_grading_closure: bool = False,
    allow_coordinate_module_cycle_closure: bool = False,
    allow_syzygy_recurrence_closure: bool = False,
    allow_residual_full_syzygy_recurrence_closure: bool = False,
    syzygy_recurrence_max_depth: int | None = None,
    syzygy_recurrence_ordering: SimpleSyzygyScreenOrder = (
        "dimension_adaptive_last_depth"
    ),
) -> (
    GF2BipartiteCartanCandidateVerification
    | GF2BipartiteGradingClosureVerification
    | GF2BipartiteSyzygyRecurrenceClosureVerification
):
    """Reconstruct and verify one binary bipartite Cartan presentation.

    A successful call proves that QPA certified the quotient as
    finite-dimensional and admissible and that its exact Cartan matrix agrees
    with ``expected_repository_cartan``. Optional exact closures use the
    completely reduced grading support, a shallow repeated-simple-syzygy
    summand, and then an exact fixed coordinate-module cycle on the residual
    before optionally completing the skipped depth-four simple branch and
    entering bounded GSZ homology. A finite result with Cartan determinant
    different from one receives the decision ``candidate``; the other
    successful decisions remain useful known-case and over-bound checks.
    """

    counts = _arrow_counts(arrow_counts)
    checked_relations = _relations(relations)
    expected_cartan = _cartan_matrix(expected_repository_cartan)
    if not isinstance(bound, int) or isinstance(bound, bool) or bound < 0:
        raise ValueError("bound must be a nonnegative integer")
    if not isinstance(allow_reduced_grading_closure, bool):
        raise ValueError("allow_reduced_grading_closure must be boolean")
    if not isinstance(allow_coordinate_module_cycle_closure, bool):
        raise ValueError(
            "allow_coordinate_module_cycle_closure must be boolean"
        )
    if not isinstance(allow_syzygy_recurrence_closure, bool):
        raise ValueError("allow_syzygy_recurrence_closure must be boolean")
    if not isinstance(
        allow_residual_full_syzygy_recurrence_closure,
        bool,
    ):
        raise ValueError(
            "allow_residual_full_syzygy_recurrence_closure must be boolean"
        )
    recurrence_max_depth = (
        SYZYGY_RECURRENCE_MAX_DEPTH
        if syzygy_recurrence_max_depth is None
        else syzygy_recurrence_max_depth
    )
    if recurrence_max_depth not in {
        PREVIOUS_SYZYGY_RECURRENCE_MAX_DEPTH,
        SYZYGY_RECURRENCE_MAX_DEPTH,
    }:
        raise ValueError("syzygy_recurrence_max_depth must be a maintained depth")
    if syzygy_recurrence_ordering not in {
        "dimension_adaptive_last_depth",
        "dimension_interleaved",
        "simple_sequential",
    }:
        raise ValueError("unknown syzygy recurrence ordering")
    context = _verified_context(
        counts=counts,
        checked_relations=checked_relations,
        expected_cartan=expected_cartan,
    )
    quotient = context.quotient
    algebra = context.algebra
    dimension = context.dimension
    qpa_cartan = context.qpa_row_projective_cartan
    repository_cartan = context.repository_cartan
    qpa_port_commit = context.qpa_port_commit

    if allow_reduced_grading_closure:
        grading = _grading_closure(context)
        if grading is not None:
            return grading

    if allow_syzygy_recurrence_closure:
        recurrence = bounded_simple_syzygy_screen(
            algebra,
            max_depth=recurrence_max_depth,
            source_dimension_cap=(SYZYGY_RECURRENCE_SOURCE_DIMENSION_CAP),
            target_dimension_cap=(SYZYGY_RECURRENCE_TARGET_DIMENSION_CAP),
            ordering=syzygy_recurrence_ordering,
        )
        if recurrence["status"] == "recurrence_certified":
            return _syzygy_closure(context, recurrence)

    if allow_coordinate_module_cycle_closure and counts == (3, 2):
        module_cycle = gf2_3x2_coordinate_module_cycle_screen(quotient)
        if module_cycle["status"] == "cycle_certified":
            return _syzygy_closure(context, module_cycle)

    if (
        allow_residual_full_syzygy_recurrence_closure
        and allow_syzygy_recurrence_closure
        and recurrence_max_depth == SYZYGY_RECURRENCE_MAX_DEPTH
        and syzygy_recurrence_ordering
        == "dimension_adaptive_last_depth"
    ):
        skipped_indices = [
            int(trace["simple_index"])
            for trace in recurrence["traces"]
            if trace.get("status") == "adaptive_branch_skipped"
        ]
        if len(skipped_indices) == 1:
            completed_recurrence = bounded_simple_syzygy_screen(
                algebra,
                max_depth=recurrence_max_depth,
                source_dimension_cap=(
                    SYZYGY_RECURRENCE_SOURCE_DIMENSION_CAP
                ),
                target_dimension_cap=(
                    SYZYGY_RECURRENCE_TARGET_DIMENSION_CAP
                ),
                ordering="simple_sequential",
                root_simple_indices=skipped_indices,
            )
            if completed_recurrence["status"] == "recurrence_certified":
                return _syzygy_closure(context, completed_recurrence)

    gsz_bounded = bounded_right_global_dimension_gsz(
        quotient,
        bound=bound,
    )
    if gsz_bounded.simple_count != 2:
        raise CartanCandidateVerificationError(
            "the verified quotient does not have exactly two right simples"
        )
    matrix_verification = None
    if gsz_bounded.status == "finite_within_bound":
        # A reported candidate receives QPA's independent minimal
        # matrix-module computation. The expensive path is avoided for the
        # overwhelmingly common GSZ semisimple-homology over-bound witnesses,
        # including those extracted from nonminimal GSZ complexes.
        matrix_verification = bounded_right_global_dimension(
            quotient,
            bound=bound,
        )
        if (
            matrix_verification.status != "finite_within_bound"
            or matrix_verification.global_dimension != gsz_bounded.global_dimension
            or tuple(
                row.projective_dimension
                for row in matrix_verification.finite_resolutions
            )
            != tuple(row.projective_dimension for row in gsz_bounded.finite_resolutions)
        ):
            raise CartanCandidateVerificationError(
                "GSZ and minimal matrix bounded resolutions disagree"
            )
        bounded = matrix_verification
    else:
        bounded = gsz_bounded

    return GF2BipartiteCartanCandidateVerification(
        arrow_counts=counts,
        relations=checked_relations,
        dimension=dimension,
        loewy_length=int(quotient.loewy_length),
        qpa_row_projective_cartan=qpa_cartan,
        repository_cartan=repository_cartan,
        cartan_determinant=_determinant(repository_cartan),
        bounded_right_global_dimension=bounded,
        gsz_bounded_right_global_dimension=gsz_bounded,
        minimal_matrix_verification=matrix_verification,
        qpa_package_version=version("qpa-rust"),
        qpa_port_commit=qpa_port_commit,
    )
