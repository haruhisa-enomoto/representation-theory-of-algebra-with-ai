"""Bounded right-global-dimension decisions through QPA resolutions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


BoundedGlobalDimensionStatus = Literal[
    "finite_within_bound",
    "exceeds_bound",
]
GszComputationMethod = Literal[
    "gsz_semisimple_homology",
    "matrix_fallback",
    "sink_simple",
]


def _module_algebra(algebra: Any) -> Any:
    """Unwrap a QPA facade to an algebra exposing right simples."""

    if callable(getattr(algebra, "simple_modules", None)):
        return algebra
    for attribute in ("quotient_algebra", "path_algebra"):
        candidate = getattr(algebra, attribute, None)
        if candidate is not None and callable(
            getattr(candidate, "simple_modules", None)
        ):
            return candidate
    raise TypeError(
        "algebra must expose QPA simple_modules or wrap a path/quotient algebra"
    )


def _dimension_vector(module: Any) -> tuple[int, ...]:
    return tuple(int(value) for value in module.dimension_vector)


@dataclass(frozen=True)
class FiniteRightSimpleResolution:
    """One right simple whose minimal resolution terminates."""

    simple_index: int
    projective_dimension: int
    simple_dimension_vector: tuple[int, ...]
    projective_term_dimension_vectors: tuple[tuple[int, ...], ...]
    terminal_zero_degree: int
    resolution: Any = field(repr=False, compare=False)

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "projective_dimension": self.projective_dimension,
            "simple_dimension_vector": list(self.simple_dimension_vector),
            "projective_term_dimension_vectors": [
                list(vector)
                for vector in self.projective_term_dimension_vectors
            ],
            "terminal_zero_degree": self.terminal_zero_degree,
        }


@dataclass(frozen=True)
class RightSimplePdWitness:
    """A nonzero minimal syzygy proving one simple has pd above the bound."""

    simple_index: int
    omega_degree: int
    omega_dimension_vector: tuple[int, ...]
    omega_is_projective: bool
    projective_dimension_lower_bound: int
    omega: Any = field(repr=False, compare=False)

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "omega_degree": self.omega_degree,
            "omega_dimension_vector": list(self.omega_dimension_vector),
            "omega_is_projective": self.omega_is_projective,
            "projective_dimension_lower_bound": (
                self.projective_dimension_lower_bound
            ),
        }


@dataclass(frozen=True)
class BoundedRightGlobalDimension:
    """Exact outcome for the question ``right gldim(A) <= bound``."""

    status: BoundedGlobalDimensionStatus
    bound: int
    simple_count: int
    checked_simple_count: int
    global_dimension: int | None
    finite_resolutions: tuple[FiniteRightSimpleResolution, ...]
    witness: RightSimplePdWitness | None
    module_side: Literal["right"] = "right"

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "bound": self.bound,
            "simple_count": self.simple_count,
            "checked_simple_count": self.checked_simple_count,
            "global_dimension": self.global_dimension,
            "finite_resolutions": [
                resolution.to_dict()
                for resolution in self.finite_resolutions
            ],
            "witness": (
                None if self.witness is None else self.witness.to_dict()
            ),
            "module_side": self.module_side,
        }


@dataclass(frozen=True)
class GszSemisimpleHomologyCertificate:
    """Exact minimal Betti data extracted from a possibly nonminimal GSZ complex."""

    quotient_admissible: bool
    certified_through_degree: int
    raw_projective_vertex_multiplicities: tuple[
        tuple[int, ...], ...
    ]
    differential_vertex_ranks: tuple[tuple[int, ...], ...]
    minimal_projective_betti_multiplicities: tuple[
        tuple[int, ...], ...
    ]
    certified: bool = True

    def to_dict(self) -> dict[str, object]:
        return {
            "criterion": (
                "homology_after_reducing_gsz_differentials_modulo_arrow_ideal"
            ),
            "quotient_admissible": self.quotient_admissible,
            "certified_through_degree": self.certified_through_degree,
            "raw_projective_vertex_multiplicities": [
                list(vector)
                for vector in self.raw_projective_vertex_multiplicities
            ],
            "differential_vertex_ranks": [
                list(vector) for vector in self.differential_vertex_ranks
            ],
            "minimal_projective_betti_multiplicities": [
                list(vector)
                for vector in self.minimal_projective_betti_multiplicities
            ],
            "certified": self.certified,
        }

@dataclass(frozen=True)
class GszFiniteRightSimpleResolution:
    """One exact finite simple resolution from GSZ or a safe fallback."""

    simple_index: int
    projective_dimension: int
    projective_term_vertex_multiplicities: tuple[
        tuple[int, ...], ...
    ]
    finite_at_projective: int | None
    method: GszComputationMethod
    exactness_certificate: GszSemisimpleHomologyCertificate | None
    fallback_reason: str | None
    gsz_resolution: Any | None = field(
        repr=False,
        compare=False,
        default=None,
    )
    matrix_resolution: Any | None = field(
        repr=False,
        compare=False,
        default=None,
    )

    @property
    def resolution(self) -> Any | None:
        """Return the live resolution used for the exact decision."""

        if self.method == "gsz_semisimple_homology":
            return self.gsz_resolution
        return self.matrix_resolution

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "status": "finite_projective_dimension",
            "projective_dimension": self.projective_dimension,
            "projective_term_vertex_multiplicities": [
                list(vector)
                for vector in self.projective_term_vertex_multiplicities
            ],
            "finite_at_projective": self.finite_at_projective,
            "method": self.method,
            "exactness_certificate": (
                None
                if self.exactness_certificate is None
                else self.exactness_certificate.to_dict()
            ),
            "fallback_reason": self.fallback_reason,
        }


@dataclass(frozen=True)
class GszRightSimplePdWitness:
    """An exact nonzero terminal projective proving pd above a bound."""

    simple_index: int
    terminal_projective_degree: int
    terminal_projective_vertex_multiplicity: tuple[int, ...]
    projective_dimension_lower_bound: int
    projective_term_vertex_multiplicities: tuple[
        tuple[int, ...], ...
    ]
    method: GszComputationMethod
    exactness_certificate: GszSemisimpleHomologyCertificate | None
    fallback_reason: str | None
    gsz_resolution: Any | None = field(
        repr=False,
        compare=False,
        default=None,
    )
    matrix_resolution: Any | None = field(
        repr=False,
        compare=False,
        default=None,
    )

    @property
    def resolution(self) -> Any | None:
        """Return the live resolution used for the exact decision."""

        if self.method == "gsz_semisimple_homology":
            return self.gsz_resolution
        return self.matrix_resolution

    def to_dict(self) -> dict[str, object]:
        return {
            "simple_index": self.simple_index,
            "status": "projective_dimension_above_bound",
            "terminal_projective_degree": self.terminal_projective_degree,
            "terminal_projective_vertex_multiplicity": list(
                self.terminal_projective_vertex_multiplicity
            ),
            "projective_dimension_lower_bound": (
                self.projective_dimension_lower_bound
            ),
            "projective_term_vertex_multiplicities": [
                list(vector)
                for vector in self.projective_term_vertex_multiplicities
            ],
            "method": self.method,
            "exactness_certificate": (
                None
                if self.exactness_certificate is None
                else self.exactness_certificate.to_dict()
            ),
            "fallback_reason": self.fallback_reason,
        }


@dataclass(frozen=True)
class GszBoundedRightGlobalDimension:
    """Exact bounded decision from minimal Betti data of GSZ prefixes."""

    status: BoundedGlobalDimensionStatus
    bound: int
    simple_count: int
    checked_simple_count: int
    global_dimension: int | None
    finite_resolutions: tuple[GszFiniteRightSimpleResolution, ...]
    witness: GszRightSimplePdWitness | None
    module_side: Literal["right"] = "right"
    algorithm: Literal[
        "gsz_semisimple_homology_with_matrix_fallback"
    ] = "gsz_semisimple_homology_with_matrix_fallback"

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "bound": self.bound,
            "simple_count": self.simple_count,
            "checked_simple_count": self.checked_simple_count,
            "global_dimension": self.global_dimension,
            "finite_resolutions": [
                resolution.to_dict()
                for resolution in self.finite_resolutions
            ],
            "witness": (
                None if self.witness is None else self.witness.to_dict()
            ),
            "module_side": self.module_side,
            "algorithm": self.algorithm,
        }


def bounded_right_global_dimension(
    algebra: Any,
    *,
    bound: int,
) -> BoundedRightGlobalDimension:
    """Decide whether all QPA right simples have pd at most ``bound``.

    QPA computes minimal resolutions. If a simple does not terminate within
    the bound, the returned nonzero ``Omega^(bound+1)`` is a finite witness
    that its projective dimension, and hence right global dimension, exceeds
    the bound. If all simples terminate, the result retains their live QPA
    resolution handles and the exact global dimension.
    """

    if bound < 0:
        raise ValueError("the global-dimension bound must be nonnegative")
    algebra = _module_algebra(algebra)
    simples = tuple(algebra.simple_modules())
    finite: list[FiniteRightSimpleResolution] = []

    for simple_index, simple in enumerate(simples):
        projective_dimension = simple.projective_dimension(bound)
        if projective_dimension is None:
            omega_degree = bound + 1
            omega = simple.nth_syzygy(omega_degree)
            if omega.is_zero:
                raise RuntimeError(
                    "QPA reported pd above the bound but returned a zero "
                    f"Omega^{omega_degree}"
                )
            witness = RightSimplePdWitness(
                simple_index=simple_index,
                omega_degree=omega_degree,
                omega_dimension_vector=_dimension_vector(omega),
                omega_is_projective=bool(omega.is_projective),
                projective_dimension_lower_bound=omega_degree,
                omega=omega,
            )
            return BoundedRightGlobalDimension(
                status="exceeds_bound",
                bound=bound,
                simple_count=len(simples),
                checked_simple_count=simple_index + 1,
                global_dimension=None,
                finite_resolutions=tuple(finite),
                witness=witness,
            )

        degree = int(projective_dimension)
        resolution = simple.projective_resolution()
        terminal_zero_degree = degree + 1
        if not resolution.object(terminal_zero_degree).is_zero:
            raise RuntimeError(
                "QPA projective dimension disagrees with the terminal "
                "resolution object"
            )
        finite.append(
            FiniteRightSimpleResolution(
                simple_index=simple_index,
                projective_dimension=degree,
                simple_dimension_vector=_dimension_vector(simple),
                projective_term_dimension_vectors=tuple(
                    _dimension_vector(resolution.object(term_degree))
                    for term_degree in range(degree + 1)
                ),
                terminal_zero_degree=terminal_zero_degree,
                resolution=resolution,
            )
        )

    return BoundedRightGlobalDimension(
        status="finite_within_bound",
        bound=bound,
        simple_count=len(simples),
        checked_simple_count=len(simples),
        global_dimension=max(
            (row.projective_dimension for row in finite),
            default=0,
        ),
        finite_resolutions=tuple(finite),
        witness=None,
    )


def _quotient_algebra(algebra: Any) -> Any:
    """Unwrap a facade to the QPA quotient needed by the GSZ API."""

    required_method = "projective_resolution_fp_path_algebra_module"
    if callable(getattr(algebra, required_method, None)):
        return algebra
    candidate = getattr(algebra, "quotient_algebra", None)
    if candidate is not None and callable(
        getattr(candidate, required_method, None)
    ):
        return candidate
    raise TypeError(
        "algebra must be a QPA quotient algebra exposing the explicit "
        "projective-resolution API"
    )


def _vertex_multiplicity_vector(
    vertex_indices: Any,
    *,
    vertex_count: int,
) -> tuple[int, ...]:
    multiplicities = [0] * vertex_count
    for raw_index in vertex_indices:
        index = int(raw_index)
        if not 1 <= index <= vertex_count:
            raise RuntimeError(
                "QPA returned an out-of-range projective vertex index"
            )
        multiplicities[index - 1] += 1
    return tuple(multiplicities)


def _matrix_projective_multiplicities(
    resolution: Any,
    *,
    count: int,
    vertex_count: int,
) -> tuple[tuple[int, ...], ...]:
    rows = []
    for degree in range(count):
        description = tuple(resolution.object(degree).projective_description())
        if any(index is None for index in description):
            raise RuntimeError(
                "QPA could not decompose a matrix-resolution projective"
            )
        rows.append(
            _vertex_multiplicity_vector(
                description,
                vertex_count=vertex_count,
            )
        )
    return tuple(rows)


def _vertex_rows(
    rows: Any,
    *,
    vertex_count: int,
    label: str,
) -> tuple[tuple[int, ...], ...]:
    result = tuple(
        tuple(int(entry) for entry in row)
        for row in rows
    )
    if any(len(row) != vertex_count for row in result):
        raise RuntimeError(
            f"QPA returned a malformed {label} vertex-multiplicity row"
        )
    if any(entry < 0 for row in result for entry in row):
        raise RuntimeError(
            f"QPA returned a negative {label} vertex multiplicity"
        )
    return result


def _gsz_semisimple_homology_certificate(
    quotient: Any,
    resolution: Any,
    *,
    vertex_count: int,
    simple_index: int,
) -> GszSemisimpleHomologyCertificate:
    homology = resolution.semisimple_homology()
    raw_projectives = _vertex_rows(
        homology.projective_vertex_multiplicities,
        vertex_count=vertex_count,
        label="raw projective",
    )
    differential_ranks = _vertex_rows(
        homology.differential_vertex_ranks,
        vertex_count=vertex_count,
        label="differential-rank",
    )
    betti = _vertex_rows(
        homology.minimal_projective_betti_multiplicities,
        vertex_count=vertex_count,
        label="minimal Betti",
    )
    if not betti:
        raise RuntimeError("QPA returned no certified semisimple homology")
    if len(differential_ranks) != len(resolution.maps) + 1:
        raise RuntimeError(
            "QPA semisimple homology has the wrong differential count"
        )
    if len(raw_projectives) != len(resolution.r_projectives):
        raise RuntimeError(
            "QPA semisimple homology has the wrong projective count"
        )
    expected_coverage = min(
        len(raw_projectives),
        len(resolution.maps),
    )
    if len(betti) != expected_coverage:
        raise RuntimeError(
            "QPA semisimple homology has the wrong certified degree coverage"
        )
    expected_beta_zero = tuple(
        int(vertex == simple_index)
        for vertex in range(vertex_count)
    )
    if betti[0] != expected_beta_zero:
        raise RuntimeError(
            "QPA degree-zero minimal Betti row does not match the resolved "
            "simple"
        )
    admissible = bool(quotient.is_admissible)
    if not admissible:
        raise RuntimeError(
            "QPA certified semisimple homology for a nonadmissible quotient"
        )
    return GszSemisimpleHomologyCertificate(
        quotient_admissible=admissible,
        certified_through_degree=len(betti) - 1,
        raw_projective_vertex_multiplicities=raw_projectives,
        differential_vertex_ranks=differential_ranks,
        minimal_projective_betti_multiplicities=betti,
    )


def _matrix_fallback_simple(
    simple: Any,
    *,
    simple_index: int,
    bound: int,
    vertex_count: int,
    fallback_reason: str,
    gsz_resolution: Any | None = None,
    exactness_certificate: GszSemisimpleHomologyCertificate | None = None,
) -> GszFiniteRightSimpleResolution | GszRightSimplePdWitness:
    projective_dimension = simple.projective_dimension(bound)
    resolution = simple.projective_resolution()
    if projective_dimension is None:
        terminal_degree = bound + 1
        multiplicities = _matrix_projective_multiplicities(
            resolution,
            count=terminal_degree + 1,
            vertex_count=vertex_count,
        )
        terminal = multiplicities[-1]
        if not any(terminal):
            raise RuntimeError(
                "QPA matrix resolution reported pd above the bound but "
                "returned a zero terminal projective"
            )
        return GszRightSimplePdWitness(
            simple_index=simple_index,
            terminal_projective_degree=terminal_degree,
            terminal_projective_vertex_multiplicity=terminal,
            projective_dimension_lower_bound=terminal_degree,
            projective_term_vertex_multiplicities=multiplicities,
            method="matrix_fallback",
            exactness_certificate=exactness_certificate,
            fallback_reason=fallback_reason,
            gsz_resolution=gsz_resolution,
            matrix_resolution=resolution,
        )

    degree = int(projective_dimension)
    if not resolution.object(degree + 1).is_zero:
        raise RuntimeError(
            "QPA projective dimension disagrees with the matrix resolution"
        )
    return GszFiniteRightSimpleResolution(
        simple_index=simple_index,
        projective_dimension=degree,
        projective_term_vertex_multiplicities=(
            _matrix_projective_multiplicities(
                resolution,
                count=degree + 1,
                vertex_count=vertex_count,
            )
        ),
        finite_at_projective=None,
        method="matrix_fallback",
        exactness_certificate=exactness_certificate,
        fallback_reason=fallback_reason,
        gsz_resolution=gsz_resolution,
        matrix_resolution=resolution,
    )


def _gsz_error_fallback_reason(error: Exception) -> str:
    """Return a stable reason for an exact matrix fallback."""

    message = str(error)
    known = (
        (
            "the initial projective times the right ideal basis is empty",
            "gsz_empty_initial_ideal_basis",
        ),
        (
            "the degree-2 resolution projective has no vertex summands",
            "gsz_empty_degree_two_projective",
        ),
        (
            "no first syzygy generators",
            "gsz_no_first_syzygy_generators",
        ),
    )
    for marker, reason in known:
        if marker in message:
            return reason
    return f"gsz_error_{type(error).__name__}"


def _finite_projective_dimension_from_betti(
    betti: tuple[tuple[int, ...], ...],
) -> int:
    """Read the terminal degree of a certified finite minimal resolution."""

    last_nonzero = -1
    zero_seen = False
    for degree, row in enumerate(betti):
        if any(row):
            if zero_seen:
                raise RuntimeError(
                    "QPA minimal Betti multiplicities restart after a zero term"
                )
            last_nonzero = degree
        else:
            zero_seen = True
    if last_nonzero < 0:
        raise RuntimeError(
            "QPA returned a zero degree-zero minimal Betti row"
        )
    return last_nonzero


def bounded_right_global_dimension_gsz(
    algebra: Any,
    *,
    bound: int,
) -> GszBoundedRightGlobalDimension:
    """Exactly decide ``right gldim(A) <= bound`` with GSZ acceleration.

    For an admissible quotient, the outgoing arrows at a vertex present its
    right simple. QPA reduces the resulting (possibly nonminimal) GSZ complex
    modulo the arrow ideal and computes its exact semisimple homology. Those
    homology dimensions are the minimal projective Betti multiplicities.
    Thus a nonzero degree-``bound + 1`` row proves projective dimension above
    the bound, while a zero row proves termination by the bound. Sink simples
    are projective directly. A nonadmissible quotient or a source-defined GSZ
    construction failure is handled by the minimal matrix-resolution
    algorithm.

    Live GSZ and fallback resolution objects are retained on the row that used
    them; :meth:`to_dict` omits those handles and is JSON-compatible.
    """

    if bound < 0:
        raise ValueError("the global-dimension bound must be nonnegative")
    quotient = _quotient_algebra(algebra)
    simples = tuple(quotient.simple_modules())
    vertices = tuple(quotient.quiver.vertices)
    if len(vertices) != len(simples):
        raise RuntimeError(
            "QPA quotient vertices and standard simples have different sizes"
        )
    vertex_count = len(vertices)
    quotient_admissible = bool(quotient.is_admissible)
    # beta_(bound+1) needs both d_(bound+1) and d_(bound+2).
    term = bound + 2
    finite: list[GszFiniteRightSimpleResolution] = []

    for simple_index, (simple, vertex_name) in enumerate(
        zip(simples, vertices, strict=True)
    ):
        outgoing_names = tuple(
            quotient.quiver.outgoing_arrows(vertex_name)
        )
        if quotient_admissible and not outgoing_names:
            multiplicity = tuple(
                int(index == simple_index)
                for index in range(vertex_count)
            )
            finite.append(
                GszFiniteRightSimpleResolution(
                    simple_index=simple_index,
                    projective_dimension=0,
                    projective_term_vertex_multiplicities=(multiplicity,),
                    finite_at_projective=None,
                    method="sink_simple",
                    exactness_certificate=None,
                    fallback_reason=None,
                )
            )
            continue

        if not quotient_admissible:
            decision = _matrix_fallback_simple(
                simple,
                simple_index=simple_index,
                bound=bound,
                vertex_count=vertex_count,
                fallback_reason="quotient_not_admissible",
            )
        else:
            presentation = [
                [quotient.generator(arrow_name)]
                for arrow_name in outgoing_names
            ]
            resolution = None
            try:
                resolution = (
                    quotient.projective_resolution_fp_path_algebra_module(
                        quotient.ideal,
                        presentation,
                        term,
                    )
                )
                certificate = _gsz_semisimple_homology_certificate(
                    quotient,
                    resolution,
                    vertex_count=vertex_count,
                    simple_index=simple_index,
                )
            except Exception as error:
                decision = _matrix_fallback_simple(
                    simple,
                    simple_index=simple_index,
                    bound=bound,
                    vertex_count=vertex_count,
                    fallback_reason=_gsz_error_fallback_reason(error),
                    gsz_resolution=resolution,
                )
            else:
                finite_at = resolution.finite_at_projective
                if finite_at is not None:
                    finite_at = int(finite_at)
                    if not 1 <= finite_at <= term:
                        raise RuntimeError(
                            "QPA GSZ finite-resolution boundary lies "
                            "outside the requested range"
                        )
                betti = (
                    certificate.minimal_projective_betti_multiplicities
                )
                if finite_at is not None:
                    if len(betti) != finite_at:
                        raise RuntimeError(
                            "QPA finite GSZ boundary disagrees with its "
                            "certified Betti coverage"
                        )
                    degree = _finite_projective_dimension_from_betti(betti)
                    if degree > bound:
                        terminal_degree = bound + 1
                        terminal = betti[terminal_degree]
                        if not any(terminal):
                            raise RuntimeError(
                                "QPA finite GSZ projective dimension "
                                "disagrees with its terminal Betti row"
                            )
                        decision = GszRightSimplePdWitness(
                            simple_index=simple_index,
                            terminal_projective_degree=terminal_degree,
                            terminal_projective_vertex_multiplicity=terminal,
                            projective_dimension_lower_bound=terminal_degree,
                            projective_term_vertex_multiplicities=(
                                betti[: terminal_degree + 1]
                            ),
                            method="gsz_semisimple_homology",
                            exactness_certificate=certificate,
                            fallback_reason=None,
                            gsz_resolution=resolution,
                        )
                    else:
                        decision = GszFiniteRightSimpleResolution(
                            simple_index=simple_index,
                            projective_dimension=degree,
                            projective_term_vertex_multiplicities=(
                                betti[: degree + 1]
                            ),
                            finite_at_projective=finite_at,
                            method="gsz_semisimple_homology",
                            exactness_certificate=certificate,
                            fallback_reason=None,
                            gsz_resolution=resolution,
                        )
                else:
                    terminal_degree = bound + 1
                    if len(betti) <= terminal_degree:
                        raise RuntimeError(
                            "QPA GSZ returned too little semisimple homology "
                            "for the bounded decision"
                        )
                    terminal = betti[terminal_degree]
                    if any(terminal):
                        decision = GszRightSimplePdWitness(
                            simple_index=simple_index,
                            terminal_projective_degree=terminal_degree,
                            terminal_projective_vertex_multiplicity=terminal,
                            projective_dimension_lower_bound=terminal_degree,
                            projective_term_vertex_multiplicities=(
                                betti[: terminal_degree + 1]
                            ),
                            method="gsz_semisimple_homology",
                            exactness_certificate=certificate,
                            fallback_reason=None,
                            gsz_resolution=resolution,
                        )
                    else:
                        finite_prefix = betti[: terminal_degree + 1]
                        degree = _finite_projective_dimension_from_betti(
                            finite_prefix
                        )
                        decision = GszFiniteRightSimpleResolution(
                            simple_index=simple_index,
                            projective_dimension=degree,
                            projective_term_vertex_multiplicities=(
                                finite_prefix[: degree + 1]
                            ),
                            finite_at_projective=None,
                            method="gsz_semisimple_homology",
                            exactness_certificate=certificate,
                            fallback_reason=None,
                            gsz_resolution=resolution,
                        )

        if isinstance(decision, GszRightSimplePdWitness):
            return GszBoundedRightGlobalDimension(
                status="exceeds_bound",
                bound=bound,
                simple_count=len(simples),
                checked_simple_count=simple_index + 1,
                global_dimension=None,
                finite_resolutions=tuple(finite),
                witness=decision,
            )
        finite.append(decision)

    return GszBoundedRightGlobalDimension(
        status="finite_within_bound",
        bound=bound,
        simple_count=len(simples),
        checked_simple_count=len(simples),
        global_dimension=max(
            (row.projective_dimension for row in finite),
            default=0,
        ),
        finite_resolutions=tuple(finite),
        witness=None,
    )
