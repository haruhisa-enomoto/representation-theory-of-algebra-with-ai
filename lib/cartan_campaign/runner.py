"""Resumable high-level coordinator for the binary rank-two Cartan hunt."""

from __future__ import annotations

import ast
import fcntl
import json
import math
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import Executor, ProcessPoolExecutor
from dataclasses import asdict, dataclass
from multiprocessing import get_context
from pathlib import Path
from typing import Callable

from lib.cartan_runner.state import (
    RunLock,
    atomic_write_json,
    atomic_write_text,
)
from lib.cartan_rank_two.gradings import (
    RelationGradingCertificate,
    equation_rref,
    gf2_component_positive_grading_certificate,
    gf2_component_relation_support_pattern,
    positive_integral_weight,
    saorin_guard_sequence,
)
from lib.cartan_rank_two.candidate_verifier import (
    SYZYGY_RECURRENCE_COMPATIBLE_BOUNDS,
)
from lib.cartan_rank_two.module_cycles import (
    GF2_3X2_COORDINATE_MODULE_ACTIONS,
    GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR,
    GF2_MODULE_RECURRENCE_REPLAY_SCHEMA,
    GF2_MODULE_RECURRENCE_TEMPLATE_SCHEMA,
)
from lib.syzygy_cycles_qpa import (
    ADAPTIVE_SIMPLE_SYZYGY_SCREEN_ORDERING,
    PREVIOUS_SIMPLE_SYZYGY_SCREEN_ORDERING,
    SIMPLE_SYZYGY_SCREEN_ORDERING,
)
from lib.cartan_rank_two.filtered import (
    gf2_component_quadratic_top_socle_certificate,
    gf2_component_relation_socle_recurrence_certificate,
)
from lib.cartan_rank_two.commutators import (
    RankTwoQuadraticCubicTransversalityCertificate,
    gf2_bipartite_affine_ideal_hh0_screen,
    gf2_bipartite_affine_ideal_hh0_universal_certificate,
    gf2_bipartite_quadratic_hh0_certificate,
    gf2_bipartite_quartic_hh0_prefix_certificate,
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
from lib.cartan_rank_two.filtered_tail_rank import (
    filtered_ideal_row_templates,
    gf2_same_parity_tail_slots,
    gf2_single_jump_gauge_transitivity_certificate,
    stagewise_flat_tail_census,
)
from lib.cartan_rank_two.frontier import rank_two_cartan_determinant
from lib.cartan_rank_two.flag_orbits import (
    gf2_bipartite_arrow_change_order,
    gf2_bipartite_quadratic_transverse_pair_counts,
    gf2_bipartite_target_aware_quadratic_flag_orbit_stage,
    gf2_generated_bipartite_group_order,
    gf2_transform_bipartite_signature,
)
from lib.cartan_rank_two.flags import (
    bipartite_words,
    deserialize_bipartite_signature,
    gf2_minimal_bipartite_relation_layers,
    gf2_universal_bipartite_next,
    serialize_bipartite_signature,
)
from lib.cartan_rank_two.gf2 import (
    gf2_canonical_basis,
    gf2_standard_basis,
    gf2_subspace_count,
)
from lib.cartan_rank_two.gldim_four import (
    bipartite_projective_loewy_lengths,
    opposite_bipartite_layers,
    rank_two_degree_one_simple_free_certificate,
    rank_two_terminal_loewy_support,
)
from lib.cartan_rank_two.profile_exclusions import (
    rank_two_p3109_global_dimension_five_certificate,
)
from lib.cartan_rank_two.terminal_socle import (
    rank_two_terminal_socle_capacity_certificate,
)
from lib.cartan_rank_two.relation_capacity import (
    rank_two_partial_relation_valuation_capacity_certificate,
)
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_relation_components,
)
from lib.cartan_rank_two.unique_arrow import (
    rank_two_filtered_rank_certificate,
    rank_two_projective_radical_transition_certificate,
    rank_two_second_syzygy_betti_capacity_certificate,
    rank_two_second_syzygy_radical_landing_certificate,
    rank_two_second_syzygy_top_floors,
    unique_arrow_second_syzygy_certificate,
)
from lib.cartan_runner.route1 import expand_profile_bounds
from lib.cartan_search.finite_pd import (
    ExactRationalLPThenZ3FiltrationSolver,
    Z3FiltrationSolver,
)

from .cache import (
    PROFILE_RESULT_KIND_PRESENTATION,
    PROFILE_RESULT_KIND_ROUTE1_BOUND,
    SharedCampaignCache,
)
from .census import RankTwoProfile, census_dimension
from .known import certified_closure, certified_global_dimension_floor
from .models import (
    CampaignLimits,
    CampaignRequest,
    GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
    HH0_PRESENTATION_SCHEMA,
    PRESENTATION_SCHEMA,
    PRESENTATION_SCHEMAS,
    PREFIX_PRESENTATION_SCHEMA,
    PRETAIL_PRESENTATION_SCHEMA,
    PRIOR_PRESENTATION_SCHEMA,
    QUADRATIC_HH0_PRESENTATION_SCHEMA,
    QUARTIC_HH0_PRESENTATION_SCHEMA,
    TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
)
from .progress import ProgressCallback
from .report import build_summary, markdown_summary
from .route1 import (
    ROUTE1_SCHEMA,
    _runner_profile,
    _top_overlap_contradictions,
    projective_loewy_lengths,
    screen_profile_route1,
    terminal_degree_tuple_count,
    terminal_loewy_degree_tuples,
)


SCHEMA = "cartan-campaign-run-v2"
CENSUS_SCHEMA = "cartan-campaign-rank-two-census-v1"
PROFILE_RESULT_SCHEMA = "cartan-campaign-profile-result-v1"
CANDIDATE_CHECKPOINT_SCHEMA = "cartan-campaign-candidate-checkpoint-v2"
PROFILE_OUTCOMES = {"closed", "candidate", "parked", "error"}
LEGACY_ROUTE1_SCHEMA = "cartan-campaign-route1-v1"
PREVIOUS_ROUTE1_SCHEMA = "cartan-campaign-route1-v2"
PRIOR_ROUTE1_SCHEMA = "cartan-campaign-route1-v3"
# Route-1 v4 through v14 are intentionally absent: Claim 43's terminal diamond
# replaced independently ranged nonmaximal simple projective dimensions,
# Claim 14's saturation relay strengthened stored tensor certificates, and
# Claims 42, 43, and 53 then strengthened the numerical, terminal-socle, and
# line-parent systems, including both parities of the cyclic-defect screen.
ROUTE1_SCHEMAS = {
    LEGACY_ROUTE1_SCHEMA,
    PREVIOUS_ROUTE1_SCHEMA,
    PRIOR_ROUTE1_SCHEMA,
    ROUTE1_SCHEMA,
}
PROFILE_CHECKPOINT_VALIDATION_SCHEMA = (
    "cartan-campaign-profile-checkpoint-validation-v1"
    f"|profile={PROFILE_RESULT_SCHEMA}|census={CENSUS_SCHEMA}"
    f"|route1={ROUTE1_SCHEMA}"
    f"|presentation={PRESENTATION_SCHEMA}"
)
DIMENSION_CHECKPOINT_VALIDATION_SCHEMA = (
    "cartan-campaign-dimension-checkpoint-validation-v1"
    f"|run={SCHEMA}|profile-checkpoint={PROFILE_CHECKPOINT_VALIDATION_SCHEMA}"
)
_PROFILE_CHECKPOINT_BATCH_SIZE = 128
_PROFILE_CHECKPOINT_MAX_SECONDS = 5.0
COMPACT_ORBIT_AUDIT_CACHE_SCHEMA = "cartan-compact-orbit-audit-cache-v1"


class CampaignRunDirectoryError(ValueError):
    """An existing run directory does not match the requested campaign."""


class CampaignOperationalError(RuntimeError):
    """A checkpointed profile failed operationally and must be retried."""


def _emit_progress(
    callback: ProgressCallback | None,
    kind: str,
    **values: object,
) -> None:
    if callback is not None:
        callback({"kind": kind, **values})


def _progress_message(
    callback: ProgressCallback | None,
    text: str,
) -> None:
    if callback is None:
        print(text, file=sys.stderr, flush=True)
    else:
        _emit_progress(callback, "message", text=text)


def _read_json(path: Path) -> dict[str, object]:
    value = json.loads(path.read_text())
    if not isinstance(value, dict):
        raise ValueError(f"{path} does not contain a JSON object")
    return value


def _artifact_name(profile_id: str) -> str:
    return "".join(
        character.lower() if character.isalnum() else "-" for character in profile_id
    ).strip("-")


def _profile_artifact_path(
    run_dir: Path,
    profile: RankTwoProfile,
) -> Path:
    return (
        run_dir
        / f"dimension-{profile.dimension}"
        / "profiles"
        / f"{_artifact_name(profile.id)}.json"
    )


class _CompactOrbitAuditCache:
    """Resume exact compact-cover validation at homogeneous-orbit boundaries."""

    def __init__(self, artifact: Path, profile: RankTwoProfile) -> None:
        stat = artifact.stat()
        self._profile_id = profile.id
        self._source_identity = {
            "size": stat.st_size,
            "mtime_ns": stat.st_mtime_ns,
        }
        self._root = (
            artifact.parent
            / ".compact-orbit-audits"
            / artifact.stem
            / f"{stat.st_size}-{stat.st_mtime_ns}"
        )

    def _path(self, orbit_index: int) -> Path:
        return self._root / f"orbit-{orbit_index:06d}.json"

    def _is_current_payload(
        self,
        payload: object,
        *,
        kind: str,
    ) -> bool:
        return (
            isinstance(payload, dict)
            and payload.get("schema") == COMPACT_ORBIT_AUDIT_CACHE_SCHEMA
            and payload.get("kind") == kind
            and payload.get("profile") == self._profile_id
            and payload.get("source_identity") == self._source_identity
        )

    def load(self, orbit_index: int) -> object | None:
        path = self._path(orbit_index)
        if not path.is_file():
            return None
        try:
            payload = _read_json(path)
            if (
                not self._is_current_payload(payload, kind="orbit-audit")
                or payload.get("homogeneous_orbit") != orbit_index
            ):
                return None
            from .compact_cover import compact_orbit_audit_from_dict

            return compact_orbit_audit_from_dict(payload.get("audit"))
        except (OSError, TypeError, ValueError, json.JSONDecodeError):
            return None

    def save(self, audit: object) -> None:
        orbit_index = getattr(audit, "homogeneous_orbit", None)
        if (
            not isinstance(orbit_index, int)
            or isinstance(orbit_index, bool)
            or orbit_index < 1
        ):
            raise ValueError("a compact audit has no positive orbit index")
        atomic_write_json(
            self._path(orbit_index),
            {
                "schema": COMPACT_ORBIT_AUDIT_CACHE_SCHEMA,
                "kind": "orbit-audit",
                "profile": self._profile_id,
                "source_identity": self._source_identity,
                "homogeneous_orbit": orbit_index,
                "audit": asdict(audit),
            },
        )

    def prefix_cover_is_validated(self) -> bool:
        path = self._root / "homogeneous-prefix-cover.json"
        if not path.is_file():
            return False
        try:
            payload = _read_json(path)
        except (OSError, TypeError, ValueError, json.JSONDecodeError):
            return False
        return self._is_current_payload(
            payload,
            kind="homogeneous-prefix-cover-audit",
        ) and payload.get("validated") is True

    def mark_prefix_cover_validated(self) -> None:
        atomic_write_json(
            self._root / "homogeneous-prefix-cover.json",
            {
                "schema": COMPACT_ORBIT_AUDIT_CACHE_SCHEMA,
                "kind": "homogeneous-prefix-cover-audit",
                "profile": self._profile_id,
                "source_identity": self._source_identity,
                "validated": True,
            },
        )


def _preserve_invalid_profile_artifact(
    artifact: Path,
    *,
    run_dir: Path,
) -> str:
    """Move a rejected mathematical payload aside before writing its error row."""

    preserved = artifact.with_name(
        f"{artifact.stem}.invalid-{time.time_ns()}{artifact.suffix}"
    )
    artifact.replace(preserved)
    return str(preserved.relative_to(run_dir))


def _parse_profile(
    row: object,
    *,
    context: str,
) -> RankTwoProfile:
    if not isinstance(row, dict):
        raise ValueError(f"{context} must be a profile object")
    try:
        return RankTwoProfile.from_dict(row)
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"{context} is malformed") from error


def _validate_census(
    census: dict[str, object],
    *,
    dimension: int,
) -> tuple[RankTwoProfile, ...]:
    """Validate one reusable census and return its processable profiles."""

    if census.get("schema") != CENSUS_SCHEMA:
        raise ValueError("census has an incompatible schema")
    if census.get("dimension") != dimension:
        raise ValueError("census belongs to a different dimension")
    if census.get("determinant") != -1:
        raise ValueError("census has the wrong determinant")
    if not isinstance(census.get("complete"), bool):
        raise ValueError("census completeness flag is malformed")

    states = census.get("states")
    top_profiles = census.get("profiles")
    counts = census.get("counts")
    if not isinstance(states, list):
        raise ValueError("census states must be a list")
    if not isinstance(top_profiles, list):
        raise ValueError("census profiles must be a list")
    if not isinstance(counts, dict):
        raise ValueError("census counts must be an object")

    state_indices = []
    flattened: list[RankTwoProfile] = []
    complete_state_indices = set()
    for position, state in enumerate(states, start=1):
        if not isinstance(state, dict):
            raise ValueError("a census state is malformed")
        state_index = state.get("state_index")
        if (
            not isinstance(state_index, int)
            or isinstance(state_index, bool)
            or state_index != position
        ):
            raise ValueError("census state indices must be consecutive")
        if not isinstance(state.get("complete"), bool):
            raise ValueError("a census state completeness flag is malformed")
        state_profiles = state.get("profiles")
        if not isinstance(state_profiles, list):
            raise ValueError("census state profiles must be a list")
        parsed = tuple(
            _parse_profile(
                row,
                context=f"census state {state_index} profile",
            )
            for row in state_profiles
        )
        if any(
            profile.dimension != dimension
            or profile.state_index != state_index
            or profile.profile_index != profile_position
            for profile_position, profile in enumerate(parsed, start=1)
        ):
            raise ValueError("a census state profile has inconsistent indices")
        if state.get("canonical_profiles_seen") != len(parsed):
            raise ValueError("a census state profile count is inconsistent")
        state_indices.append(state_index)
        flattened.extend(parsed)
        if state["complete"]:
            complete_state_indices.add(state_index)

    parsed_top = tuple(
        _parse_profile(row, context="top-level census profile") for row in top_profiles
    )
    if tuple(flattened) != parsed_top:
        raise ValueError(
            "top-level census profiles disagree with the state profile lists"
        )
    profile_ids = tuple(profile.id for profile in parsed_top)
    if len(profile_ids) != len(set(profile_ids)):
        raise ValueError("census profile identifiers are not unique")
    if len(state_indices) != len(set(state_indices)):
        raise ValueError("census state indices are not unique")

    incomplete_count = sum(not bool(state["complete"]) for state in states)
    if bool(census["complete"]) != (incomplete_count == 0):
        raise ValueError("census and state completeness flags disagree")
    expected_counts = {
        "canonical_arrow_states": len(states),
        "canonical_profiles_seen": len(parsed_top),
        "incomplete_states": incomplete_count,
    }
    if any(counts.get(key) != value for key, value in expected_counts.items()):
        raise ValueError("census aggregate counts are inconsistent")

    return tuple(
        profile
        for profile in parsed_top
        if profile.state_index in complete_state_indices
    )


def _candidate_record(
    profile: RankTwoProfile,
    artifact: Path,
    *,
    run_dir: Path,
) -> dict[str, object]:
    return {
        "dimension": profile.dimension,
        "profile": profile.id,
        "artifact": str(artifact.relative_to(run_dir)),
    }


def _candidate_checkpoint_path(
    run_dir: Path,
    profile: RankTwoProfile,
) -> Path:
    return run_dir / "candidates" / f"{_artifact_name(profile.id)}.json"


def _checkpoint_candidate(
    profile: RankTwoProfile,
    profile_result: dict[str, object],
    *,
    run_dir: Path,
    global_dimension_bound: int,
) -> dict[str, object]:
    presentation = profile_result["presentation_qpa"]
    if not isinstance(presentation, dict):
        raise ValueError("candidate result has no presentation certificate")
    return _checkpoint_candidate_certificate(
        profile,
        presentation["candidate"],
        run_dir=run_dir,
        global_dimension_bound=global_dimension_bound,
    )


def _checkpoint_candidate_certificate(
    profile: RankTwoProfile,
    candidate: object,
    *,
    run_dir: Path,
    global_dimension_bound: int,
) -> dict[str, object]:
    """Atomically preserve one already-validated candidate certificate."""

    if not _candidate_certificate_is_valid(
        candidate,
        profile,
        global_dimension_bound=global_dimension_bound,
    ):
        raise ValueError("candidate certificate failed validation")
    if _rank_two_profile_candidate_contradicts_theory(profile, candidate):
        raise CampaignRunDirectoryError(
            "finite candidate contradicts a canonical profile-specific "
            "global-dimension-five exclusion"
        )
    checkpoint = _candidate_checkpoint_path(run_dir, profile)
    payload = {
        "schema": CANDIDATE_CHECKPOINT_SCHEMA,
        "profile": profile.to_dict(),
        "global_dimension_bound": global_dimension_bound,
        "candidate": candidate,
        "source_profile_artifact": str(
            _profile_artifact_path(run_dir, profile).relative_to(run_dir)
        ),
    }
    existing = None
    if checkpoint.exists():
        try:
            existing = _read_json(checkpoint)
        except (OSError, ValueError, json.JSONDecodeError):
            pass
    normalized_payload = json.loads(json.dumps(payload, allow_nan=False))
    if existing != normalized_payload:
        atomic_write_json(checkpoint, payload)
    return _candidate_record(profile, checkpoint, run_dir=run_dir)


def _validated_candidate_checkpoint(
    profile: RankTwoProfile,
    *,
    run_dir: Path,
    global_dimension_bound: int,
) -> dict[str, object] | None:
    checkpoint = _candidate_checkpoint_path(run_dir, profile)
    if not checkpoint.exists():
        return None
    try:
        payload = _read_json(checkpoint)
    except (OSError, ValueError, json.JSONDecodeError):
        return None
    try:
        checkpoint_profile = _parse_profile(
            payload.get("profile"),
            context="candidate checkpoint profile",
        )
    except ValueError:
        return None
    if (
        payload.get("schema") != CANDIDATE_CHECKPOINT_SCHEMA
        or checkpoint_profile != profile
        or payload.get("global_dimension_bound") != global_dimension_bound
        or not _candidate_certificate_is_valid(
            payload.get("candidate"),
            profile,
            global_dimension_bound=global_dimension_bound,
        )
    ):
        return None
    if _rank_two_profile_candidate_contradicts_theory(
        profile,
        payload.get("candidate"),
    ):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts a canonical "
            "profile-specific global-dimension-five exclusion"
        )
    if _degree_one_simple_free_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 43's "
            "degree-one simple-free exclusion"
        )
    if _unique_arrow_hh0_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 45's "
            "unique-arrow determinant-minus-one exclusion"
        )
    if _quadratic_cubic_transversality_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 46's cubic-overlap bounds"
        )
    if _cubic_quartic_contraction_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claims 52 and 53's "
            "cubic-quartic contraction bound"
        )
    if _opposite_cubic_line_quartic_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 52's "
            "opposite-cubic-line quartic bound"
        )
    if _opposite_cubic_line_saturation_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 52's "
            "opposite-cubic-line saturation bound"
        )
    if _three_by_two_quartic_capacity_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 52's "
            "three-by-two quartic capacity bound"
        )
    if _saturated_quartic_hh0_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 51's "
            "saturated quartic obstruction"
        )
    if _tensor_ceiling_cyclic_core_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 51's "
            "tensor-ceiling cyclic-core transition"
        )
    if _nonsaturated_quartic_transition_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 51's "
            "nonsaturated quartic transition"
        )
    if _all_degree_line_child_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 53's "
            "all-degree line-child bound or the all-degree transverse "
            "line collapse"
        )
    if _all_degree_tensor_saturation_gap_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claim 14's "
            "tensor saturation gap or two-step relay"
        )
    if _backward_saturation_closes_profile(profile):
        raise CampaignRunDirectoryError(
            "checkpointed finite candidate contradicts Claims 14 and "
            "46's backward tensor-saturation bounds"
        )
    return _candidate_record(profile, checkpoint, run_dir=run_dir)


def _first_checkpointed_candidate(
    profiles: tuple[RankTwoProfile, ...],
    *,
    run_dir: Path,
    global_dimension_bound: int,
) -> dict[str, object] | None:
    candidate_dir = run_dir / "candidates"
    try:
        checkpoint_names = {
            path.name for path in candidate_dir.iterdir() if path.is_file()
        }
    except FileNotFoundError:
        return None
    except OSError as error:
        raise CampaignRunDirectoryError(
            f"cannot inspect candidate checkpoints in {candidate_dir}: {error}"
        ) from error
    for profile in profiles:
        if f"{_artifact_name(profile.id)}.json" not in checkpoint_names:
            continue
        candidate = _validated_candidate_checkpoint(
            profile,
            run_dir=run_dir,
            global_dimension_bound=global_dimension_bound,
        )
        if candidate is not None:
            return candidate
    return None


def _engine_certificate_is_valid(engine: object) -> bool:
    return (
        isinstance(engine, dict)
        and engine.get("package") == "qpa-rust"
        and engine.get("api") == "Python binding import qpa"
        and engine.get("module_side") == "right"
    )


def _verification_matches_profile(
    verification: object,
    profile: RankTwoProfile,
) -> bool:
    if not isinstance(verification, dict):
        return False
    presentation = verification.get("presentation")
    structure = verification.get("structure")
    engine = verification.get("engine")
    return (
        verification.get("schema") == "gf2-bipartite-cartan-candidate-verification-v1"
        and verification.get("status") == "passed"
        and isinstance(presentation, dict)
        and presentation.get("field") == "GF(2)"
        and presentation.get("arrow_counts") == list(profile.arrows)
        and presentation.get("path_multiplication") == "left-to-right"
        and isinstance(presentation.get("relations"), list)
        and isinstance(structure, dict)
        and structure.get("finite_dimensional") is True
        and structure.get("admissible") is True
        and structure.get("dimension") == profile.dimension
        and structure.get("repository_cartan") == [list(row) for row in profile.cartan]
        and structure.get("cartan_determinant") == -1
        and _engine_certificate_is_valid(engine)
    )


def _candidate_certificate_is_valid(
    candidate: object,
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
) -> bool:
    if not isinstance(candidate, dict):
        return False
    verification = candidate.get("verification")
    if not isinstance(verification, dict):
        return False
    bounded = verification.get("bounded_right_global_dimension")
    matrix = verification.get("minimal_matrix_verification")
    global_dimension = (
        bounded.get("global_dimension") if isinstance(bounded, dict) else None
    )
    return (
        _verification_matches_profile(verification, profile)
        and verification.get("decision") == "candidate"
        and verification.get("passes_candidate_checks") is True
        and isinstance(bounded, dict)
        and bounded.get("status") == "finite_within_bound"
        and bounded.get("bound") == global_dimension_bound
        and bounded.get("module_side") == "right"
        and isinstance(global_dimension, int)
        and not isinstance(global_dimension, bool)
        and 0 <= global_dimension <= global_dimension_bound
        and isinstance(matrix, dict)
        and matrix.get("status") == "finite_within_bound"
        and matrix.get("bound") == global_dimension_bound
        and matrix.get("module_side") == "right"
        and matrix.get("global_dimension") == global_dimension
    )


def _former_quadratic_cubic_payload(
    certificate: RankTwoQuadraticCubicTransversalityCertificate,
) -> dict[str, object]:
    """Serialize the exact pre-generalization Claim-46 cache payload."""

    return {
        "arrows": list(certificate.arrows),
        "degree_two_quotient_dimensions": list(
            certificate.degree_two_quotient_dimensions
        ),
        "degree_three_quotient_dimensions": list(
            certificate.degree_three_quotient_dimensions
        ),
        "source_bounds": [
            {
                "source": bound.source,
                "outgoing_arrow_dimension": (bound.outgoing_arrow_dimension),
                "reverse_arrow_dimension": bound.reverse_arrow_dimension,
                "source_quadratic_dimension": (bound.source_quadratic_dimension),
                "opposite_quadratic_dimension": (bound.opposite_quadratic_dimension),
                "prescribed_cubic_dimension": (bound.prescribed_cubic_dimension),
                "universal_cubic_dimension_upper_bound": (
                    bound.universal_cubic_dimension_upper_bound
                ),
                "finite_global_dimension_compatible": (
                    bound.finite_global_dimension_compatible
                ),
            }
            for bound in certificate.source_bounds
        ],
        "violating_sources": list(certificate.violating_sources),
        "finite_global_dimension_compatible": (
            certificate.finite_global_dimension_compatible
        ),
    }


def _route1_closure_is_valid(
    route1: object,
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
) -> bool:
    if not isinstance(route1, dict):
        return False
    tuple_count = terminal_degree_tuple_count(global_dimension_bound)
    route1_schema = route1.get("schema")
    if not (
        route1_schema in ROUTE1_SCHEMAS
        and route1.get("profile") == profile.id
        and route1.get("decision") == "closed"
        and route1.get("terminal_tuple_cover") == "exhaustive"
        and route1.get("terminal_tuple_count") == tuple_count
        and route1.get("surviving_terminal_tuples") == []
    ):
        return False
    expected_floor = certified_global_dimension_floor(
        dimension=profile.dimension,
    )
    expected_floor_row = {
        **expected_floor,
        "excluded_terminal_tuple_count": terminal_degree_tuple_count(
            min(global_dimension_bound, int(expected_floor["minimum"]) - 1)
        ),
        "remaining_terminal_tuple_count": (
            tuple_count
            - terminal_degree_tuple_count(
                min(global_dimension_bound, int(expected_floor["minimum"]) - 1)
            )
        ),
    }
    floor_row = route1.get("global_dimension_floor")
    if floor_row is not None and floor_row != expected_floor_row:
        return False
    detail = route1.get("detail")
    recorded_loewy_lengths = route1.get("projective_loewy_lengths")
    recorded_opposite_loewy_lengths = route1.get("opposite_projective_loewy_lengths")
    recorded_unique_arrow = route1.get("unique_arrow_second_syzygy")
    recorded_filtered_rank = route1.get("rank_two_filtered_rank")
    expected_unique_arrow = None
    expected_filtered_rank = None
    expected_top_floors = None
    expected_betti_capacity = None
    expected_radical_landing = None
    expected_higher_syzygy_transition = None
    expected_terminal_socle_capacity = None
    expected_top_overlap_contradictions = None
    expected_quadratic_hh0 = None
    expected_quadratic_cubic = None
    expected_former_quadratic_cubic = None
    expected_cubic_overlap_dimension = None
    expected_cubic_quartic_contraction = None
    expected_opposite_cubic_line_quartic = None
    expected_opposite_cubic_line_saturation = None
    expected_three_by_two_quartic_capacity = None
    expected_saturated_quartic_hh0 = None
    expected_tensor_ceiling_cyclic_core = None
    expected_nonsaturated_quartic = None
    expected_all_degree_line_child = None
    expected_all_degree_tensor_saturation_gap = None
    expected_backward_saturation = None
    expected_unique_arrow_hh0 = None
    expected_degree_one_simple_free = None
    expected_p3109_gldim_five = None
    rank_two_recurrence_error = None
    if (
        route1.get("closure_kind")
        == "rank-two-p3109-global-dimension-five"
    ):
        try:
            expected_p3109_gldim_five = (
                rank_two_p3109_global_dimension_five_certificate(
                    profile.cartan,
                    profile.arrows,
                    profile.layers,
                )
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-degree-one-simple-free":
        try:
            expected_degree_one_simple_free = (
                rank_two_degree_one_simple_free_certificate(
                    profile.cartan,
                    profile.layers,
                )
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-quadratic-hh0-dimension":
        try:
            expected_quadratic_hh0 = rank_two_quadratic_hh0_profile_certificate(
                profile.layers
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-cubic-overlap-dimension":
        try:
            expected_cubic_overlap_dimension = (
                rank_two_cubic_overlap_dimension_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-cubic-quartic-contraction":
        try:
            expected_cubic_quartic_contraction = (
                rank_two_cubic_quartic_contraction_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-opposite-cubic-line-quartic":
        try:
            expected_opposite_cubic_line_quartic = (
                rank_two_opposite_cubic_line_quartic_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-opposite-cubic-line-saturation":
        try:
            expected_opposite_cubic_line_saturation = (
                rank_two_opposite_cubic_line_saturation_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-three-by-two-quartic-capacity":
        try:
            expected_three_by_two_quartic_capacity = (
                rank_two_three_by_two_quartic_capacity_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-saturated-quartic-hh0":
        try:
            expected_saturated_quartic_hh0 = rank_two_saturated_quartic_hh0_certificate(
                profile.layers
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-tensor-ceiling-cyclic-core":
        try:
            expected_tensor_ceiling_cyclic_core = (
                rank_two_tensor_ceiling_cyclic_core_certificate(
                    profile.layers
                )
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-nonsaturated-quartic-transition":
        try:
            expected_nonsaturated_quartic = (
                rank_two_nonsaturated_quartic_transition_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-all-degree-line-child":
        try:
            expected_all_degree_line_child = rank_two_all_degree_line_child_certificate(
                profile.layers
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-all-degree-tensor-saturation-gap":
        try:
            expected_all_degree_tensor_saturation_gap = (
                rank_two_all_degree_tensor_saturation_gap_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-backward-tensor-saturation":
        try:
            expected_backward_saturation = rank_two_backward_saturation_certificate(
                profile.layers
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-quadratic-cubic-transversality":
        try:
            expected_quadratic_cubic = (
                rank_two_quadratic_cubic_transversality_certificate(profile.layers)
            )
            expected_former_quadratic_cubic = (
                rank_two_quadratic_cubic_transversality_certificate(
                    profile.layers,
                    generalized=False,
                )
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-unique-arrow-hh0-propagation":
        try:
            expected_unique_arrow_hh0 = (
                rank_two_unique_arrow_hh0_propagation_certificate(profile.layers)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "unique-arrow-second-syzygy-split":
        try:
            expected_unique_arrow = unique_arrow_second_syzygy_certificate(
                profile.layers
            )
        except ValueError:
            return False
    if route1.get("closure_kind") in {
        "rank-two-filtered-rank-split",
        "rank-two-strict-kernel-impossible",
    }:
        try:
            expected_filtered_rank = rank_two_filtered_rank_certificate(profile.layers)
        except ValueError as error:
            rank_two_recurrence_error = str(error)
    if route1.get("closure_kind") == "rank-two-second-syzygy-top-capacity":
        try:
            top_floors = rank_two_second_syzygy_top_floors(profile.layers)
            betti_capacity = rank_two_second_syzygy_betti_capacity_certificate(
                profile.layers
            )
            bounds = expand_profile_bounds(
                _runner_profile(profile, global_dimension_bound)
            )
            expected_top_floors = [floor.to_dict() for floor in top_floors]
            expected_betti_capacity = betti_capacity.to_dict()
            expected_top_overlap_contradictions = list(
                _top_overlap_contradictions(top_floors, bounds)
            )
        except ValueError:
            return False
    if route1.get("closure_kind") == "rank-two-terminal-socle-profile-capacity":
        try:
            expected_terminal_socle_capacity = (
                rank_two_terminal_socle_capacity_certificate(profile.layers)
            )
        except ValueError:
            return False
    if isinstance(detail, str) and (
        (tuple_count == 0 and detail.startswith("Claim 10 forces"))
        or (
            floor_row == expected_floor_row
            and global_dimension_bound < int(expected_floor["minimum"])
            and detail
            == (
                f"{expected_floor['claim']} excludes finite global dimension "
                f"at most {global_dimension_bound}"
            )
        )
        or (
            detail
            == (
                "Claim 45 forces the radical-cube-zero quotient to have "
                "zeroth Hochschild homology of dimension greater than two"
            )
            and route1.get("closure_kind") == "rank-two-quadratic-hh0-dimension"
            and route1_schema in {PRIOR_ROUTE1_SCHEMA, ROUTE1_SCHEMA}
            and route1.get("evidence") == "cartan-determinant-counterexample:45"
            and expected_quadratic_hh0 is not None
            and expected_quadratic_hh0.closes_profile
            and route1.get("quadratic_hh0_profile") == expected_quadratic_hh0.to_dict()
        )
        or (
            detail
            == (
                "Claim 46 bounds the compatible universal cubic layer "
                "below the prescribed dimension"
            )
            and route1.get("closure_kind") == "rank-two-quadratic-cubic-transversality"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:46"
            and (
                (
                    expected_quadratic_cubic is not None
                    and expected_quadratic_cubic.closes_profile
                    and route1.get("quadratic_cubic_transversality")
                    == expected_quadratic_cubic.to_dict()
                )
                or (
                    expected_former_quadratic_cubic is not None
                    and expected_former_quadratic_cubic.closes_profile
                    and route1.get("quadratic_cubic_transversality")
                    == _former_quadratic_cubic_payload(expected_former_quadratic_cubic)
                )
            )
        )
        or (
            detail
            == (
                "Claim 46's dimension-sensitive contraction and "
                "outer-factor bounds place the universal cubic layer "
                "below the prescribed dimension"
            )
            and route1.get("closure_kind") == "rank-two-cubic-overlap-dimension"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:46"
            and expected_cubic_overlap_dimension is not None
            and expected_cubic_overlap_dimension.closes_profile
            and route1.get("cubic_overlap_dimension")
            == expected_cubic_overlap_dimension.to_dict()
        )
        or (
            detail
            == (
                "Claims 52 and 53's cubic contractions bound the quartic "
                "components and their universal coupled total"
            )
            and route1.get("closure_kind") == "rank-two-cubic-quartic-contraction"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence")
            == [
                "cartan-determinant-counterexample:52",
                "cartan-determinant-counterexample:53",
            ]
            and expected_cubic_quartic_contraction is not None
            and expected_cubic_quartic_contraction.closes_profile
            and route1.get("cubic_quartic_contraction")
            == expected_cubic_quartic_contraction.to_dict()
        )
        or (
            detail
            == (
                "Claim 52's opposite cubic line bounds both universal "
                "quartic components below the prescribed dimension"
            )
            and route1.get("closure_kind") == "rank-two-opposite-cubic-line-quartic"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:52"
            and expected_opposite_cubic_line_quartic is not None
            and expected_opposite_cubic_line_quartic.closes_profile
            and route1.get("opposite_cubic_line_quartic")
            == expected_opposite_cubic_line_quartic.to_dict()
        )
        or (
            detail
            == (
                "Claim 52's opposite cubic line saturation theorem "
                "bounds the universal quartic components and their "
                "total, and excludes saturated mixed pairs"
            )
            and route1.get("closure_kind") == "rank-two-opposite-cubic-line-saturation"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:52"
            and expected_opposite_cubic_line_saturation is not None
            and expected_opposite_cubic_line_saturation.closes_profile
            and route1.get("opposite_cubic_line_saturation")
            == expected_opposite_cubic_line_saturation.to_dict()
        )
        or (
            detail
            == (
                "Claim 52's three-by-two cubic hyperplane theorem "
                "bounds the universal quartic layer below the "
                "prescribed dimension"
            )
            and route1.get("closure_kind") == "rank-two-three-by-two-quartic-capacity"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:52"
            and expected_three_by_two_quartic_capacity is not None
            and expected_three_by_two_quartic_capacity.closes_profile
            and route1.get("three_by_two_quartic_capacity")
            == expected_three_by_two_quartic_capacity.to_dict()
        )
        or (
            detail
            == (
                "Claim 51's saturated two-by-two quartic theorem "
                "forces excess cyclic trace, violates overlap capacity, "
                "or forces the radical layers to terminate"
            )
            and route1.get("closure_kind") == "rank-two-saturated-quartic-hh0"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:51"
            and expected_saturated_quartic_hh0 is not None
            and expected_saturated_quartic_hh0.closes_profile
            and route1.get("saturated_quartic_hh0")
            == expected_saturated_quartic_hh0.to_dict()
        )
        or (
            detail
            == (
                "Claim 51's tensor-ceiling cyclic core forces a "
                "proper-child transition below the prescribed "
                "radical layers"
            )
            and route1.get("closure_kind")
            == "rank-two-tensor-ceiling-cyclic-core"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence")
            == "cartan-determinant-counterexample:51"
            and expected_tensor_ceiling_cyclic_core is not None
            and expected_tensor_ceiling_cyclic_core.closes_profile
            and route1.get("tensor_ceiling_cyclic_core")
            == expected_tensor_ceiling_cyclic_core.to_dict()
        )
        or (
            detail
            == (
                "Claim 51's nonsaturated two-by-two transition places "
                "the universal quartic layer below the prescribed "
                "dimension"
            )
            and route1.get("closure_kind") == "rank-two-nonsaturated-quartic-transition"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:51"
            and expected_nonsaturated_quartic is not None
            and expected_nonsaturated_quartic.closes_profile
            and route1.get("nonsaturated_quartic_transition")
            == expected_nonsaturated_quartic.to_dict()
        )
        or (
            detail
            == (
                "Claim 53's line-parent bounds, the all-degree transverse "
                "line collapse, cyclic-defect refinements, or two-step "
                "universal capacities are incompatible with the prescribed "
                "layers"
            )
            and route1.get("closure_kind") == "rank-two-all-degree-line-child"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence")
            == [
                "cartan-determinant-counterexample:53",
                "cartan-determinant-counterexample:61",
            ]
            and expected_all_degree_line_child is not None
            and expected_all_degree_line_child.closes_profile
            and route1.get("all_degree_line_child")
            == expected_all_degree_line_child.to_dict()
        )
        or (
            detail
            == (
                "Claim 14's tensor saturation gap or two-step relay is "
                "incompatible with the prescribed radical layers"
            )
            and route1.get("closure_kind")
            == "rank-two-all-degree-tensor-saturation-gap"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:14"
            and expected_all_degree_tensor_saturation_gap is not None
            and expected_all_degree_tensor_saturation_gap.closes_profile
            and route1.get("all_degree_tensor_saturation_gap")
            == expected_all_degree_tensor_saturation_gap.to_dict()
        )
        or (
            detail
            == (
                "Claims 14 and 46 force any following component above "
                "the saturation-gap ceiling into a universally saturated "
                "overlap that must fit backward inside its parent; "
                "quadratic transversality makes the cubic-parent bound "
                "strict"
            )
            and route1.get("closure_kind") == "rank-two-backward-tensor-saturation"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence")
            == [
                "cartan-determinant-counterexample:14",
                "cartan-determinant-counterexample:46",
            ]
            and expected_backward_saturation is not None
            and expected_backward_saturation.closes_profile
            and route1.get("backward_saturation")
            == expected_backward_saturation.to_dict()
        )
        or (
            detail
            == (
                "Claim 43 excludes the maximal-projective-dimension "
                "simple from every first syzygy"
            )
            and route1.get("closure_kind") == "rank-two-degree-one-simple-free"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:43"
            and expected_degree_one_simple_free is not None
            and expected_degree_one_simple_free.closes_profile
            and route1.get("degree_one_simple_free")
            == expected_degree_one_simple_free.to_dict()
        )
        or (
            detail
            == (
                "Claim 45 forces J^4=0 when one arrow direction is "
                "unique, contradicting the determinant-minus-one "
                "finite-global-dimension constraints"
            )
            and route1.get("closure_kind") == "rank-two-unique-arrow-hh0-propagation"
            and route1_schema in {PRIOR_ROUTE1_SCHEMA, ROUTE1_SCHEMA}
            and route1.get("evidence") == "cartan-determinant-counterexample:45"
            and expected_unique_arrow_hh0 is not None
            and rank_two_cartan_determinant(profile.cartan) == -1
            and expected_unique_arrow_hh0.closes_determinant_minus_one_profile
            and route1.get("unique_arrow_hh0_propagation")
            == expected_unique_arrow_hh0.to_dict()
        )
        or (
            detail
            == (
                "Claim 55's terminal-filtration lower bound and "
                "transverse-four-plane relation cap contradict on P3109"
            )
            and route1.get("closure_kind")
            == "rank-two-p3109-global-dimension-five"
            and route1_schema == ROUTE1_SCHEMA
            and global_dimension_bound <= 5
            and route1.get("evidence")
            == "cartan-determinant-counterexample:55"
            and expected_p3109_gldim_five is not None
            and (
                expected_p3109_gldim_five
                .closes_global_dimension_at_most_five
            )
            and route1.get("p3109_global_dimension_five")
            == expected_p3109_gldim_five.to_dict()
        )
        or (
            detail
            == (
                "Claim 8 forces every nonsemisimple algebra with uniform "
                "source-projective Loewy length to have infinite global "
                "dimension"
            )
            and route1.get("closure_kind") == "uniform-projective-loewy-length"
            and route1.get("evidence") == "cartan-determinant-counterexample:8"
            and isinstance(recorded_loewy_lengths, (list, tuple))
            and tuple(recorded_loewy_lengths) == projective_loewy_lengths(profile)
            and isinstance(
                recorded_opposite_loewy_lengths,
                (list, tuple),
            )
            and tuple(recorded_opposite_loewy_lengths)
            == bipartite_projective_loewy_lengths(
                opposite_bipartite_layers(profile.layers)
            )
            and (
                len(set(projective_loewy_lengths(profile))) == 1
                or len(
                    set(
                        bipartite_projective_loewy_lengths(
                            opposite_bipartite_layers(profile.layers)
                        )
                    )
                )
                == 1
            )
        )
        or (
            detail
            == (
                "Claim 43's terminal Ext diamond leaves no terminal "
                "projective-dimension tuple"
            )
            and route1.get("closure_kind") == "rank-two-terminal-loewy-support"
            and route1.get("evidence") == "cartan-determinant-counterexample:43"
            and not terminal_loewy_degree_tuples(
                bound=global_dimension_bound,
                minimum_global_dimension=int(expected_floor["minimum"]),
                support=rank_two_terminal_loewy_support(profile.layers),
            )
        )
        or (
            detail
            == (
                "Claim 42 forces the simple at a unique-arrow source to "
                "split from its second syzygy"
            )
            and route1.get("closure_kind") == "unique-arrow-second-syzygy-split"
            and route1.get("evidence") == "cartan-determinant-counterexample:42"
            and expected_unique_arrow is not None
            and recorded_unique_arrow == expected_unique_arrow.to_dict()
        )
        or (
            detail
            == (
                "profile violates the Claim-42 rank-two strict-kernel "
                f"recurrence: {rank_two_recurrence_error}"
            )
            and route1.get("closure_kind") == "rank-two-strict-kernel-impossible"
            and route1.get("evidence") == "cartan-determinant-counterexample:42"
            and rank_two_recurrence_error is not None
            and route1.get("rank_two_recurrence_error") == rank_two_recurrence_error
        )
        or (
            detail
            == (
                "Claim 42 forces a rank-two source simple to split "
                "from its second syzygy by filtered rank capacity"
            )
            and route1.get("closure_kind") == "rank-two-filtered-rank-split"
            and route1.get("evidence") == "cartan-determinant-counterexample:42"
            and expected_filtered_rank is not None
            and recorded_filtered_rank == expected_filtered_rank.to_dict()
        )
        or (
            detail
            == (
                "Claim 42's filtered-rank lower bound on a degree-two "
                "Betti coordinate exceeds Claim 14's relation-overlap "
                "upper bound"
            )
            and route1.get("closure_kind") == "rank-two-second-syzygy-top-capacity"
            and route1.get("evidence")
            == [
                "cartan-determinant-counterexample:14",
                "cartan-determinant-counterexample:42",
            ]
            and expected_top_overlap_contradictions
            and route1.get("second_syzygy_top_floors") == expected_top_floors
            and route1.get("second_syzygy_betti_capacity") == expected_betti_capacity
            and route1.get("top_overlap_contradictions")
            == expected_top_overlap_contradictions
        )
        or (
            detail
            == (
                "Claim 43's filtered projective-socle capacity is "
                "negative on a terminal module side"
            )
            and route1.get("closure_kind") == "rank-two-terminal-socle-profile-capacity"
            and route1_schema == ROUTE1_SCHEMA
            and route1.get("evidence") == "cartan-determinant-counterexample:43"
            and expected_terminal_socle_capacity is not None
            and expected_terminal_socle_capacity.closes_profile
            and route1.get("terminal_top_socle_capacity")
            == expected_terminal_socle_capacity.to_dict()
        )
        or detail.startswith("profile violates overlap capacity:")
    ):
        return True

    individual = route1.get("individual_systems")
    coupled = route1.get("coupled_rows")
    # Both older numerical schemas may contain off-diagonal Claim-42
    # Betti floors attached to the wrong module-side system.  Structural
    # closures above are recomputed independently, but numerical closures
    # must be regenerated under the corrected v3 convention.
    if route1_schema not in {PRIOR_ROUTE1_SCHEMA, ROUTE1_SCHEMA}:
        return False
    if not isinstance(individual, list) or not isinstance(coupled, list):
        return False
    expected_systems = {
        ("left", 0),
        ("left", 1),
        ("right", 0),
        ("right", 1),
    }
    actual_systems = {
        (row.get("side"), row.get("simple"))
        for row in individual
        if isinstance(row, dict)
    }
    audit_solver = route1.get("infeasibility_cross_check_solver")
    z3_label = (
        audit_solver
        if (
            isinstance(audit_solver, str)
            and audit_solver.startswith("Z3 ")
            and audit_solver.endswith(" QF_LIA")
        )
        else None
    )
    rational_label = None
    fallback_z3_label = None
    if (
        isinstance(audit_solver, str)
        and ", then Z3 " in audit_solver
        and audit_solver.startswith("swiglpk ")
        and " / GLPK " in audit_solver
        and " exact rational LP, then " in audit_solver
        and audit_solver.endswith(" QF_LIA")
    ):
        rational_label, fallback_z3_label = audit_solver.split(
            ", then ",
            maxsplit=1,
        )
    valid_audit_solver = (
        z3_label is not None
        if route1_schema == PRIOR_ROUTE1_SCHEMA
        else (z3_label is not None or rational_label is not None)
    )

    audit_mode = route1.get("prescreen_audit_mode") is True
    audited_rows = 0
    audit_kind_counts: dict[str, int] = {}

    def nonnegative_number(value: object) -> bool:
        if type(value) is int:
            try:
                return value >= 0 and math.isfinite(float(value))
            except OverflowError:
                return False
        if type(value) is float:
            return math.isfinite(value) and value >= 0
        return False

    def rational_payload_is_valid(
        payload: object,
        *,
        expected_status: str,
    ) -> bool:
        if not isinstance(payload, dict):
            return False
        exact_closure = (
            payload.get("coefficient_encoding") == "exact-integer-binary64-roundtrip"
            and payload.get("coefficient_roundtrip_checked") is True
            and payload.get("floating_status") == "no-feasible-solution"
            and payload.get("floating_return_code") == 0
            and payload.get("exact_status") == "no-feasible-solution"
            and payload.get("exact_return_code") == 0
            and payload.get("incomplete_reason") is None
        )
        return (
            payload.get("solver") == rational_label
            and payload.get("status") == expected_status
            and nonnegative_number(payload.get("seconds"))
            and (
                exact_closure if expected_status == "infeasible" else not exact_closure
            )
        )

    def structured_audit_is_valid(audit: object) -> bool:
        nonlocal audited_rows
        if not isinstance(audit, dict):
            return False
        if (
            audit.get("status") != "infeasible"
            or not isinstance(audit.get("solver"), str)
            or not nonnegative_number(audit.get("seconds"))
            or not isinstance(audit.get("audit"), dict)
        ):
            return False
        detail = audit["audit"]
        kind = detail.get("kind")
        if kind == "z3-qf-lia":
            valid = (
                z3_label is not None
                and audit.get("solver") == z3_label
                and detail.get("solver") == z3_label
            )
        elif kind == "glpk-exact-rational-lp":
            migration = detail.get("z3_migration_audit")
            valid_migration = migration is None or (
                isinstance(migration, dict)
                and migration.get("solver") == fallback_z3_label
                and migration.get("status") == "infeasible"
                and nonnegative_number(migration.get("seconds"))
            )
            valid = (
                rational_label is not None
                and audit.get("solver") == rational_label
                and rational_payload_is_valid(
                    detail.get("rational_lp"),
                    expected_status="infeasible",
                )
                and valid_migration
            )
        elif kind == "z3-qf-lia-fallback":
            rational = detail.get("rational_lp")
            error = detail.get("rational_lp_error")
            valid_rational_miss = (
                rational_payload_is_valid(
                    rational,
                    expected_status="undetermined",
                )
                and error is None
            ) or (rational is None and isinstance(error, str) and bool(error))
            z3 = detail.get("z3")
            valid = (
                fallback_z3_label is not None
                and audit.get("solver") == fallback_z3_label
                and valid_rational_miss
                and isinstance(z3, dict)
                and z3.get("solver") == fallback_z3_label
                and z3.get("status") == "infeasible"
                and nonnegative_number(z3.get("seconds"))
            )
        else:
            return False
        if valid:
            audited_rows += 1
            audit_kind_counts[kind] = audit_kind_counts.get(kind, 0) + 1
        return valid

    def valid_numerical_row(row: object) -> bool:
        nonlocal audited_rows
        if not isinstance(row, dict):
            return False
        status = row.get("status")
        if status in {"fixed_contradiction", "fixed_ext_contradiction"}:
            return True
        if status not in {"feasible", "infeasible"}:
            return False
        prescreen = row.get("prescreen")
        if isinstance(prescreen, dict):
            prescreen_status = prescreen.get("status")
            if prescreen_status not in {"infeasible", "undetermined"}:
                return False
        else:
            return False
        if "infeasibility_cross_check" in row:
            audit = row.get("infeasibility_cross_check")
        else:
            audit = row.get("cbc_infeasibility_cross_check")
        if audit is not None:
            if route1_schema == PRIOR_ROUTE1_SCHEMA:
                if audit != "infeasible":
                    return False
                audited_rows += 1
            elif not structured_audit_is_valid(audit):
                return False
        if status == "feasible":
            return prescreen_status != "infeasible" and audit is None
        if prescreen_status == "infeasible" and not audit_mode:
            return audit is None
        return audit is not None

    for row in individual:
        if not isinstance(row, dict):
            return False
        degree_rows = row.get("degrees")
        if not isinstance(degree_rows, list) or not all(
            valid_numerical_row(degree_row) for degree_row in degree_rows
        ):
            return False
    if not all(valid_numerical_row(row) for row in coupled):
        return False
    if route1.get("cross_check_calls") != audited_rows:
        return False
    if route1_schema == ROUTE1_SCHEMA and route1.get(
        "infeasibility_cross_check_counts"
    ) != dict(sorted(audit_kind_counts.items())):
        return False

    try:
        expected_top_floors = [
            floor.to_dict()
            for floor in rank_two_second_syzygy_top_floors(profile.layers)
        ]
        expected_betti_capacity = rank_two_second_syzygy_betti_capacity_certificate(
            profile.layers
        ).to_dict()
        expected_radical_landing = rank_two_second_syzygy_radical_landing_certificate(
            profile.layers
        ).to_dict()
        expected_higher_syzygy_transition = (
            rank_two_projective_radical_transition_certificate(profile.layers).to_dict()
        )
        expected_terminal_socle_capacity = rank_two_terminal_socle_capacity_certificate(
            profile.layers
        ).to_dict()
    except ValueError:
        return False

    return (
        actual_systems == expected_systems
        and len(individual) == len(expected_systems)
        and route1.get("coupled_tuple_count") == len(coupled)
        and route1.get("solver") == "GLPK"
        and valid_audit_solver
        and route1.get("second_syzygy_top_floors") == expected_top_floors
        and route1.get("second_syzygy_betti_capacity") == expected_betti_capacity
        and route1.get("second_syzygy_radical_landing") == expected_radical_landing
        and route1.get("higher_syzygy_transition") == expected_higher_syzygy_transition
        and route1.get("terminal_top_socle_capacity")
        == expected_terminal_socle_capacity
    )


def _rank_two_profile_global_dimension_five_floor(
    profile: RankTwoProfile,
) -> int | None:
    """Return a canonical exact-profile finite-global-dimension floor."""

    try:
        certificate = rank_two_p3109_global_dimension_five_certificate(
            profile.cartan,
            profile.arrows,
            profile.layers,
        )
    except ValueError:
        return None
    if (
        certificate is not None
        and certificate.closes_global_dimension_at_most_five
    ):
        return certificate.minimum_finite_global_dimension
    return None


def _rank_two_profile_gldim_five_closes_profile(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
) -> bool:
    """Return a canonical exact-profile exclusion at bounds through five."""

    minimum = _rank_two_profile_global_dimension_five_floor(profile)
    return (
        minimum is not None
        and global_dimension_bound < minimum
    )


def _rank_two_profile_candidate_contradicts_theory(
    profile: RankTwoProfile,
    candidate: object,
) -> bool:
    """Whether a finite candidate violates an exact-profile lower bound."""

    minimum = _rank_two_profile_global_dimension_five_floor(profile)
    if minimum is None:
        return False
    verification = (
        candidate.get("verification")
        if isinstance(candidate, dict)
        else None
    )
    bounded = (
        verification.get("bounded_right_global_dimension")
        if isinstance(verification, dict)
        else None
    )
    global_dimension = (
        bounded.get("global_dimension")
        if isinstance(bounded, dict)
        else None
    )
    return (
        isinstance(global_dimension, int)
        and not isinstance(global_dimension, bool)
        and global_dimension < minimum
    )


def _unique_arrow_hh0_closes_profile(profile: RankTwoProfile) -> bool:
    """Return the Claim-45 determinant-minus-one arrow-state exclusion."""

    return (
        rank_two_cartan_determinant(profile.cartan) == -1
        and rank_two_unique_arrow_hh0_propagation_certificate(
            profile.layers
        ).closes_determinant_minus_one_profile
    )


def _degree_one_simple_free_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-43 degree-one exclusion when both orders are strict."""

    try:
        certificate = rank_two_degree_one_simple_free_certificate(
            profile.cartan,
            profile.layers,
        )
    except ValueError:
        return False
    return certificate.closes_profile


def _quadratic_cubic_transversality_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the current complete Claim-46 cubic-overlap exclusion."""

    return (
        rank_two_quadratic_cubic_transversality_certificate(
            profile.layers
        ).closes_profile
        or rank_two_cubic_overlap_dimension_certificate(profile.layers).closes_profile
    )


def _saturated_quartic_hh0_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-51 saturated quartic profile exclusion."""

    return rank_two_saturated_quartic_hh0_certificate(profile.layers).closes_profile


def _tensor_ceiling_cyclic_core_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-51 tensor-ceiling cyclic-core exclusion."""

    return rank_two_tensor_ceiling_cyclic_core_certificate(
        profile.layers
    ).closes_profile


def _cubic_quartic_contraction_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-52 injective cubic contraction exclusion."""

    return rank_two_cubic_quartic_contraction_certificate(profile.layers).closes_profile


def _opposite_cubic_line_quartic_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-52 opposite-cubic-line exclusion."""

    return rank_two_opposite_cubic_line_quartic_certificate(
        profile.layers
    ).closes_profile


def _opposite_cubic_line_saturation_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-52 opposite-line saturation exclusion."""

    return rank_two_opposite_cubic_line_saturation_certificate(
        profile.layers
    ).closes_profile


def _three_by_two_quartic_capacity_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-52 three-by-two hyperplane exclusion."""

    return rank_two_three_by_two_quartic_capacity_certificate(
        profile.layers
    ).closes_profile


def _nonsaturated_quartic_transition_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-51 proper-cubic quartic profile exclusion."""

    return rank_two_nonsaturated_quartic_transition_certificate(
        profile.layers
    ).closes_profile


def _all_degree_line_child_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-53 all-degree line-child exclusion."""

    return rank_two_all_degree_line_child_certificate(profile.layers).closes_profile


def _all_degree_tensor_saturation_gap_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claim-14 tensor saturation-gap or relay exclusion."""

    return rank_two_all_degree_tensor_saturation_gap_certificate(
        profile.layers
    ).closes_profile


def _backward_saturation_closes_profile(
    profile: RankTwoProfile,
) -> bool:
    """Return the Claims 14/46 backward-saturation exclusion."""

    return rank_two_backward_saturation_certificate(profile.layers).closes_profile


def _over_bound_verification_is_valid(
    row: object,
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
) -> bool:
    if not isinstance(row, dict):
        return False
    verification = row.get("verification")
    if not isinstance(verification, dict):
        return False
    bounded = verification.get("bounded_right_global_dimension")
    witness = bounded.get("witness") if isinstance(bounded, dict) else None
    return (
        _verification_matches_profile(verification, profile)
        and verification.get("decision") == "exceeds_global_dimension_bound"
        and verification.get("passes_candidate_checks") is False
        and isinstance(bounded, dict)
        and bounded.get("status") == "exceeds_bound"
        and bounded.get("bound") == global_dimension_bound
        and bounded.get("module_side") == "right"
        and isinstance(witness, dict)
        and witness.get("projective_dimension_lower_bound")
        == global_dimension_bound + 1
    )


def _positive_grading_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Recompute one exact pre-QPA positive-grading certificate."""

    if not isinstance(row, dict):
        return False
    relations = row.get("relations")
    certificate = row.get("grading_certificate")
    if not isinstance(relations, list) or not isinstance(certificate, dict):
        return False
    try:
        recomputed = gf2_component_positive_grading_certificate(
            relations,
            profile.arrows,
        )
    except (TypeError, ValueError):
        return False
    return (
        row.get("closure") == "positive-grading"
        and row.get("evidence") == "cartan-determinant-counterexample:5"
        and recomputed is not None
        and certificate == recomputed.to_dict()
        and isinstance(row.get("homogeneous_orbit"), int)
        and isinstance(row.get("filtered_class"), int)
        and isinstance(row.get("covered_equal_ideal_classes"), list)
        and isinstance(row.get("covered_flat_tail_assignments"), int)
        and row.get("covered_flat_tail_assignments", 0) > 0
    )


def _qpa_grading_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Validate a grading closure computed from QPA's reduced basis."""

    if not isinstance(row, dict):
        return False
    verification = row.get("qpa_grading_verification")
    if not isinstance(verification, dict):
        return False
    presentation = verification.get("presentation")
    structure = verification.get("structure")
    groebner = verification.get("completely_reduced_groebner_basis")
    certificate = verification.get("grading_certificate")
    engine = verification.get("engine")
    decision = verification.get("decision")
    expected_closure = {
        "positive_grading": "positive-grading-reduced-groebner",
        "saorin_guard": "saorin-guard-reduced-groebner",
    }.get(decision)
    expected_evidence = {
        "positive_grading": ["cartan-determinant-counterexample:5"],
        "saorin_guard": [
            "cartan-determinant-counterexample:2",
            "cartan-determinant-proof:1",
        ],
    }.get(decision)
    if not (
        verification.get("schema") == "gf2-bipartite-grading-closure-verification-v1"
        and verification.get("status") == "passed"
        and row.get("closure") == expected_closure
        and verification.get("evidence") == expected_evidence
        and isinstance(presentation, dict)
        and presentation.get("field") == "GF(2)"
        and presentation.get("arrow_counts") == list(profile.arrows)
        and presentation.get("path_multiplication") == "left-to-right"
        and isinstance(presentation.get("relations"), list)
        and isinstance(structure, dict)
        and structure.get("finite_dimensional") is True
        and structure.get("admissible") is True
        and structure.get("dimension") == profile.dimension
        and structure.get("repository_cartan")
        == [list(values) for values in profile.cartan]
        and structure.get("cartan_determinant") == -1
        and isinstance(groebner, dict)
        and groebner.get("ordering") == "QPA quotient-attached ordering"
        and groebner.get("no_proper_subrelation") is True
        and isinstance(groebner.get("relations"), list)
        and isinstance(certificate, dict)
        and isinstance(engine, dict)
        and engine.get("package") == "qpa-rust"
        and engine.get("api") == "Python binding import qpa"
        and engine.get("module_side") is None
    ):
        return False
    try:
        support = tuple(
            tuple(tuple(map(int, vector)) for vector in relation)
            for relation in certificate["support_pattern"]
        )
    except (KeyError, TypeError, ValueError):
        return False
    arrow_count = sum(profile.arrows)
    rref = equation_rref(support, arrow_count)
    weight = positive_integral_weight(rref, arrow_count)
    guard = (
        None
        if weight is not None
        else saorin_guard_sequence(
            support,
            arrow_count,
        )
    )
    recomputed = RelationGradingCertificate(
        support_pattern=support,
        equation_rref=rref,
        positive_weight=weight,
        guard_sequence=guard,
    )
    return (
        certificate == recomputed.to_dict()
        and (
            (decision == "positive_grading" and weight is not None)
            or (decision == "saorin_guard" and weight is None and guard is not None)
        )
        and isinstance(row.get("homogeneous_orbit"), int)
        and isinstance(row.get("filtered_class"), int)
        and isinstance(row.get("covered_equal_ideal_classes"), list)
        and isinstance(row.get("covered_flat_tail_assignments"), int)
        and row.get("covered_flat_tail_assignments", 0) > 0
    )


def _nonnegative_dimension_vector(
    value: object,
    *,
    length: int,
) -> bool:
    return (
        isinstance(value, list)
        and len(value) == length
        and all(
            isinstance(entry, int) and not isinstance(entry, bool) and entry >= 0
            for entry in value
        )
    )


def _generic_module_recurrence_certificate_is_valid(
    certificate: dict[str, object],
    profile: RankTwoProfile,
) -> bool:
    template = certificate.get("template")
    module = certificate.get("module")
    recurrence = certificate.get("recurrence")
    bounds = certificate.get("bounds")
    if not (
        certificate.get("schema") == GF2_MODULE_RECURRENCE_REPLAY_SCHEMA
        and certificate.get("status") == "cycle_certified"
        and isinstance(template, dict)
        and template.get("schema") == GF2_MODULE_RECURRENCE_TEMPLATE_SCHEMA
        and template.get("field") == "GF(2)"
        and template.get("module_side") == "right"
        and template.get("path_multiplication") == "left-to-right"
        and template.get("ordered_vertices") == ["v0", "v1"]
        and isinstance(module, dict)
        and isinstance(recurrence, dict)
        and isinstance(bounds, dict)
    ):
        return False
    expected_arrows = [
        *(["v0", "v1", f"x{index}"] for index in range(profile.arrows[0])),
        *(["v1", "v0", f"y{index}"] for index in range(profile.arrows[1])),
    ]
    dimensions = template.get("dimension_vector")
    matrices = template.get("arrow_matrices")
    depth = template.get("recurrence_depth")
    if not (
        template.get("ordered_arrows") == expected_arrows
        and _nonnegative_dimension_vector(dimensions, length=2)
        and isinstance(dimensions, list)
        and sum(dimensions) > 0
        and isinstance(depth, int)
        and not isinstance(depth, bool)
        and 0 < depth <= 8
        and isinstance(matrices, list)
        and len(matrices) == sum(profile.arrows)
    ):
        return False
    arrow_dimensions = [
        *((dimensions[0], dimensions[1]) for _ in range(profile.arrows[0])),
        *((dimensions[1], dimensions[0]) for _ in range(profile.arrows[1])),
    ]
    for matrix, (rows, columns) in zip(
        matrices,
        arrow_dimensions,
        strict=True,
    ):
        if not (
            isinstance(matrix, list)
            and len(matrix) == rows
            and all(
                isinstance(row_values, list)
                and len(row_values) == columns
                and all(
                    isinstance(value, int)
                    and not isinstance(value, bool)
                    and value in {0, 1}
                    for value in row_values
                )
                for row_values in matrix
            )
        ):
            return False
    trace = recurrence.get("syzygy_trace")
    target_dimensions = recurrence.get("target_dimension_vector")
    max_target_dimension = bounds.get("max_target_dimension")
    replayed = recurrence.get("qpa_direct_summand_test_replayed")
    verification_runs = recurrence.get("qpa_direct_summand_verification_runs")
    return (
        module.get("dimension_vector") == dimensions
        and isinstance(max_target_dimension, int)
        and not isinstance(max_target_dimension, bool)
        and max_target_dimension >= 0
        and module.get("is_zero") is False
        and module.get("is_projective") is False
        and recurrence.get("source_dimension_vector") == dimensions
        and recurrence.get("target_syzygy_depth") == depth
        and isinstance(trace, list)
        and len(trace) == depth
        and all(
            isinstance(row, dict)
            and row.get("depth") == index
            and _nonnegative_dimension_vector(
                row.get("dimension_vector"),
                length=2,
            )
            and row.get("is_zero") is False
            and row.get("is_projective") is False
            and 0 < sum(row.get("dimension_vector")) <= max_target_dimension
            for index, row in enumerate(trace, start=1)
        )
        and _nonnegative_dimension_vector(
            target_dimensions,
            length=2,
        )
        and bool(sum(target_dimensions))
        and target_dimensions == trace[-1].get("dimension_vector")
        and recurrence.get("qpa_direct_summand_test") is True
        and (
            (replayed is False and verification_runs == 1)
            or (replayed is True and verification_runs == 2)
        )
    )


def _qpa_syzygy_recurrence_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Validate the serialized record of a QPA-replayed syzygy summand."""

    if not isinstance(row, dict):
        return False
    verification = row.get("qpa_syzygy_recurrence_verification")
    if not isinstance(verification, dict):
        return False
    presentation = verification.get("presentation")
    structure = verification.get("structure")
    certificate = verification.get("syzygy_recurrence_certificate")
    engine = verification.get("engine")
    relations = (
        presentation.get("relations") if isinstance(presentation, dict) else None
    )
    if not isinstance(relations, list) or not relations:
        return False
    try:
        gf2_component_relation_support_pattern(relations, profile.arrows)
    except (TypeError, ValueError):
        return False
    if not (
        verification.get("schema")
        == "gf2-bipartite-syzygy-recurrence-closure-verification-v1"
        and verification.get("status") == "passed"
        and verification.get("decision") == "syzygy_recurrence"
        and verification.get("evidence") == ["cartan-determinant-counterexample:44"]
        and row.get("closure") == "syzygy-recurrence-qpa"
        and isinstance(presentation, dict)
        and presentation.get("field") == "GF(2)"
        and presentation.get("arrow_counts") == list(profile.arrows)
        and presentation.get("path_multiplication") == "left-to-right"
        and isinstance(structure, dict)
        and structure.get("finite_dimensional") is True
        and structure.get("admissible") is True
        and structure.get("dimension") == profile.dimension
        and structure.get("repository_cartan")
        == [list(values) for values in profile.cartan]
        and structure.get("cartan_determinant") == -1
        and isinstance(certificate, dict)
        and isinstance(engine, dict)
        and engine.get("package") == "qpa-rust"
        and engine.get("api") == "Python binding import qpa"
        and engine.get("module_side") == "right"
        and isinstance(row.get("homogeneous_orbit"), int)
        and isinstance(row.get("filtered_class"), int)
        and isinstance(row.get("covered_equal_ideal_classes"), list)
        and isinstance(row.get("covered_flat_tail_assignments"), int)
        and row.get("covered_flat_tail_assignments", 0) > 0
    ):
        return False
    if certificate.get("schema") == "gf2-3x2-coordinate-module-cycle-screen-v1":
        template = certificate.get("template")
        module = certificate.get("module")
        recurrence = certificate.get("recurrence")
        expected_actions = {
            name: [list(values) for values in matrix]
            for name, matrix in GF2_3X2_COORDINATE_MODULE_ACTIONS
        }
        return (
            profile.arrows == (3, 2)
            and certificate.get("status") == "cycle_certified"
            and isinstance(template, dict)
            and template.get("field") == "GF(2)"
            and template.get("arrow_counts") == [3, 2]
            and template.get("arrow_order") == ["x0", "x1", "x2", "y0", "y1"]
            and template.get("dimension_vector")
            == list(GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR)
            and template.get("arrow_matrices") == expected_actions
            and isinstance(module, dict)
            and module.get("dimension_vector")
            == list(GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR)
            and module.get("is_zero") is False
            and module.get("is_projective") is False
            and isinstance(module.get("is_indecomposable"), bool)
            and isinstance(recurrence, dict)
            and recurrence.get("source_dimension_vector")
            == list(GF2_3X2_COORDINATE_MODULE_DIMENSION_VECTOR)
            and recurrence.get("target_syzygy_depth") == 2
            and _nonnegative_dimension_vector(
                recurrence.get("first_syzygy_dimension_vector"),
                length=2,
            )
            and _nonnegative_dimension_vector(
                recurrence.get("target_dimension_vector"),
                length=2,
            )
            and recurrence.get("qpa_direct_summand_test") is True
            and recurrence.get("qpa_direct_summand_test_replayed") is True
        )
    if certificate.get("schema") == GF2_MODULE_RECURRENCE_REPLAY_SCHEMA:
        return _generic_module_recurrence_certificate_is_valid(
            certificate,
            profile,
        )
    bounds = certificate.get("bounds")
    ordering = certificate.get("ordering")
    if not (
        certificate.get("status") == "recurrence_certified"
        and isinstance(bounds, dict)
        and bounds in SYZYGY_RECURRENCE_COMPATIBLE_BOUNDS
        and (
            ordering is None
            or (
                isinstance(ordering, str)
                and ordering
                in (
                    SIMPLE_SYZYGY_SCREEN_ORDERING,
                    ADAPTIVE_SIMPLE_SYZYGY_SCREEN_ORDERING,
                    PREVIOUS_SIMPLE_SYZYGY_SCREEN_ORDERING,
                )
            )
        )
    ):
        return False
    recurrence = certificate.get("recurrence")
    traces = certificate.get("traces")
    if not isinstance(recurrence, dict) or not isinstance(traces, list):
        return False
    simple_index = recurrence.get("simple_index")
    source_depth = recurrence.get("source_depth")
    target_depth = recurrence.get("target_depth")
    source_dimension = recurrence.get("source_dimension_vector")
    target_dimension = recurrence.get("target_dimension_vector")
    assert isinstance(bounds, dict)
    if not (
        isinstance(simple_index, int)
        and not isinstance(simple_index, bool)
        and 0 <= simple_index <= 1
        and isinstance(source_depth, int)
        and not isinstance(source_depth, bool)
        and isinstance(target_depth, int)
        and not isinstance(target_depth, bool)
        and 0 <= source_depth < target_depth <= bounds["max_depth"]
        and isinstance(source_dimension, list)
        and isinstance(target_dimension, list)
        and len(source_dimension) == 2
        and len(target_dimension) == 2
        and all(
            isinstance(value, int) and not isinstance(value, bool) and value >= 0
            for value in (*source_dimension, *target_dimension)
        )
        and 0 < sum(source_dimension) <= bounds["source_dimension_cap"]
        and 0 < sum(target_dimension) <= bounds["target_dimension_cap"]
        and recurrence.get("qpa_direct_summand_test") is True
        and recurrence.get("qpa_direct_summand_test_replayed") is True
    ):
        return False
    if not all(isinstance(trace, dict) for trace in traces):
        return False
    trace_indices = [trace.get("simple_index") for trace in traces]
    if (
        not all(
            isinstance(index, int) and not isinstance(index, bool) and 0 <= index <= 1
            for index in trace_indices
        )
        or trace_indices != sorted(trace_indices)
        or len(set(trace_indices)) != len(traces)
    ):
        return False
    matching_traces = [
        trace for trace in traces if trace.get("simple_index") == simple_index
    ]
    if len(matching_traces) != 1:
        return False
    recurrence_trace = matching_traces[0]
    trace_rows = recurrence_trace.get("rows")
    if (
        recurrence_trace.get("status") != "recurrence_certified"
        or not isinstance(trace_rows, list)
        or not all(isinstance(trace_row, dict) for trace_row in trace_rows)
        or len(trace_rows) != target_depth
    ):
        return False
    trace_depths = [trace_row.get("depth") for trace_row in trace_rows]
    if not all(
        isinstance(depth, int) and not isinstance(depth, bool) for depth in trace_depths
    ) or trace_depths != list(range(1, len(trace_rows) + 1)):
        return False
    for trace_row in trace_rows:
        dimension = trace_row.get("dimension_vector")
        earlier = trace_row.get("earlier_syzygy_summands")
        if not (
            isinstance(dimension, list)
            and len(dimension) == 2
            and all(
                isinstance(value, int) and not isinstance(value, bool) and value >= 0
                for value in dimension
            )
            and trace_row.get("total_dimension") == sum(dimension)
            and isinstance(trace_row.get("is_zero"), bool)
            and isinstance(trace_row.get("is_projective"), bool)
            and isinstance(earlier, list)
            and all(
                isinstance(depth, int)
                and not isinstance(depth, bool)
                and 0 <= depth < trace_row["depth"]
                for depth in earlier
            )
        ):
            return False
    target_rows = [
        trace_row
        for trace_row in trace_rows
        if isinstance(trace_row, dict) and trace_row.get("depth") == target_depth
    ]
    earlier_summands = (
        target_rows[0].get("earlier_syzygy_summands") if len(target_rows) == 1 else None
    )
    if (
        len(target_rows) != 1
        or target_rows[0].get("dimension_vector") != target_dimension
        or target_rows[0].get("is_zero") is not False
        or target_rows[0].get("is_projective") is not False
        or not isinstance(earlier_summands, list)
        or source_depth not in earlier_summands
    ):
        return False
    if source_depth == 0:
        expected_source_dimension = [int(simple_index == vertex) for vertex in range(2)]
    else:
        source_rows = [
            trace_row
            for trace_row in trace_rows
            if isinstance(trace_row, dict) and trace_row.get("depth") == source_depth
        ]
        if (
            len(source_rows) != 1
            or source_rows[0].get("is_zero") is not False
            or source_rows[0].get("is_projective") is not False
        ):
            return False
        expected_source_dimension = source_rows[0].get("dimension_vector")
    return source_dimension == expected_source_dimension


def _quadratic_top_socle_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Recompute one exact pure-quadratic syzygy recurrence."""

    if not isinstance(row, dict):
        return False
    relations = row.get("relations")
    certificate = row.get("quadratic_top_socle_certificate")
    if not isinstance(relations, list) or not isinstance(certificate, dict):
        return False
    try:
        recomputed = gf2_component_quadratic_top_socle_certificate(
            relations,
            profile.arrows,
        )
    except (TypeError, ValueError):
        return False
    return (
        row.get("closure") == "quadratic-top-socle"
        and row.get("evidence") == "cartan-determinant-counterexample:41"
        and recomputed.has_recurrence
        and certificate == recomputed.to_dict()
        and isinstance(row.get("homogeneous_orbit"), int)
        and isinstance(row.get("filtered_class"), int)
        and isinstance(row.get("covered_equal_ideal_classes"), list)
        and isinstance(row.get("covered_flat_tail_assignments"), int)
        and row.get("covered_flat_tail_assignments", 0) > 0
    )


def _minimal_relation_socle_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Recompute one cutoff-conditional minimal-relation recurrence."""

    if not isinstance(row, dict):
        return False
    relations = row.get("relations")
    certificate = row.get("minimal_relation_socle_certificate")
    if not isinstance(relations, list) or not isinstance(certificate, dict):
        return False
    try:
        recomputed = gf2_component_relation_socle_recurrence_certificate(
            relations,
            profile.arrows,
            loewy_length=len(profile.layers) + 1,
            search_phase=(
                "full-ideal"
                if row.get("outcome_kind") == "deferred-relation-socle"
                else "complete"
            ),
        )
    except (TypeError, ValueError):
        return False
    return (
        row.get("closure") == "minimal-relation-simple-summand"
        and row.get("evidence")
        == [
            "cartan-determinant-counterexample:41",
            "cartan-determinant-counterexample:43",
        ]
        and recomputed.closes_prescribed_profile
        and certificate == recomputed.to_dict()
        and isinstance(row.get("homogeneous_orbit"), int)
        and isinstance(row.get("filtered_class"), int)
        and isinstance(row.get("covered_equal_ideal_classes"), list)
        and isinstance(row.get("covered_flat_tail_assignments"), int)
        and row.get("covered_flat_tail_assignments", 0) > 0
    )


def _homogeneous_signature_is_valid(
    signature,
    expected_dimensions,
    profile: RankTwoProfile,
) -> bool:
    """Check one quotient-dual flag against fixed profile dimensions."""

    if len(signature) != len(expected_dimensions):
        return False
    for degree, (layer, dimensions) in enumerate(
        zip(signature, expected_dimensions, strict=True),
        start=1,
    ):
        for start in (0, 1):
            basis = layer[start]
            if len(gf2_canonical_basis(basis)) != len(basis):
                return False
            if len(basis) != dimensions[start]:
                return False
            ambient_dimension = len(bipartite_words(profile.arrows, start, degree))
            if any(vector >= 1 << ambient_dimension for vector in basis):
                return False
        if degree == 1:
            if any(
                gf2_canonical_basis(layer[start])
                != gf2_canonical_basis(gf2_standard_basis(profile.arrows[start]))
                for start in (0, 1)
            ):
                return False
            continue
        universal = gf2_universal_bipartite_next(
            signature[degree - 2],
            profile.arrows,
            degree - 1,
        )
        if any(
            gf2_canonical_basis((*universal[start], *layer[start]))
            != gf2_canonical_basis(universal[start])
            for start in (0, 1)
        ):
            return False
    return True


def _relation_valuation_capacity_orbit_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    """Recompute one homogeneous-orbit closure before tail enumeration."""

    if not isinstance(row, dict):
        return False
    closure = row.get("pre_tail_closure")
    if not isinstance(closure, dict):
        return False
    try:
        signature = deserialize_bipartite_signature(
            closure.get("homogeneous_signature")
        )
        expected_dimensions = (*profile.layers, (0, 0))
        if not _homogeneous_signature_is_valid(
            signature,
            expected_dimensions,
            profile,
        ):
            return False
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            profile.arrows,
        )
        relation_counts = [[len(layer[0]), len(layer[1])] for layer in minimal]
        certified_relation_counts = relation_counts[:2]
        slots = gf2_same_parity_tail_slots(
            signature,
            minimal,
            profile.arrows,
        )
        recomputed = rank_two_partial_relation_valuation_capacity_certificate(
            profile.layers,
            certified_relation_counts,
        )
    except (TypeError, ValueError):
        return False
    return (
        isinstance(row.get("homogeneous_orbit"), int)
        and row.get("homogeneous_orbit", 0) > 0
        and row.get("minimal_relation_counts") == relation_counts
        and row.get("tail_slot_count") == len(slots)
        and closure.get("closure") == "relation-valuation-forced-simple-summand"
        and closure.get("evidence")
        == [
            "cartan-determinant-counterexample:42",
            "cartan-determinant-counterexample:43",
        ]
        and closure.get("conclusion") == "profile-mismatch-or-infinite-global-dimension"
        and closure.get("homogeneous_signature")
        == serialize_bipartite_signature(signature)
        and closure.get("covered_raw_tail_assignments") == 1 << len(slots)
        and closure.get("relation_count_scope")
        == "degree-two-minimal-section-only"
        and closure.get("relation_valuation_capacity_certificate")
        == recomputed.to_dict()
        and recomputed.closes_all_completions
    )


def _deserialize_stabilizer_generators(
    serialized: object,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    if not isinstance(serialized, list):
        raise ValueError("stabilizer generators must be a list")
    generators = []
    for element in serialized:
        if not isinstance(element, list) or len(element) != 2:
            raise ValueError("a stabilizer generator needs two blocks")
        blocks = []
        for block in element:
            if (
                not isinstance(block, list)
                or not block
                or any(
                    not isinstance(value, int) or isinstance(value, bool) or value < 0
                    for value in block
                )
            ):
                raise ValueError("a stabilizer-generator block is malformed")
            blocks.append(tuple(block))
        generators.append((blocks[0], blocks[1]))
    if len(set(generators)) != len(generators):
        raise ValueError("stabilizer generators are duplicated")
    return tuple(generators)


def _partial_relation_valuation_capacity_closure_audit(
    row: object,
    profile: RankTwoProfile,
) -> dict[str, object] | None:
    """Recompute one completion-safe partial homogeneous-flag closure."""

    if not isinstance(row, dict):
        return None
    degree = row.get("degree")
    cutoff_degree = len(profile.layers) + 1
    if (
        not isinstance(degree, int)
        or isinstance(degree, bool)
        or not 2 <= degree <= cutoff_degree
    ):
        return None
    expected_dimensions = (*profile.layers, (0, 0))
    target = expected_dimensions[degree - 1]
    try:
        signature = deserialize_bipartite_signature(row.get("parent_signature"))
        if not _homogeneous_signature_is_valid(
            signature,
            expected_dimensions[: degree - 1],
            profile,
        ):
            return None
        universal = gf2_universal_bipartite_next(
            signature[-1],
            profile.arrows,
            degree - 1,
        )
        universal_dimensions = tuple(map(len, universal))
        if any(target[start] > universal_dimensions[start] for start in (0, 1)):
            return None
        prior_minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            profile.arrows,
        )
        if degree == 2:
            known_counts = (
                *((len(layer[0]), len(layer[1])) for layer in prior_minimal),
                (
                    universal_dimensions[0] - target[0],
                    universal_dimensions[1] - target[1],
                ),
            )
        elif len(prior_minimal) >= 2:
            known_counts = tuple(
                (len(layer[0]), len(layer[1]))
                for layer in prior_minimal[:2]
            )
        else:
            return None
        recomputed = rank_two_partial_relation_valuation_capacity_certificate(
            profile.layers,
            known_counts,
        )
        generators = _deserialize_stabilizer_generators(
            row.get("parent_stabilizer_generators")
        )
        stabilizer_order = row.get("parent_stabilizer_order")
        raw_weight = row.get("parent_raw_weight")
        if (
            not isinstance(stabilizer_order, int)
            or isinstance(stabilizer_order, bool)
            or stabilizer_order < 1
            or not isinstance(raw_weight, int)
            or isinstance(raw_weight, bool)
            or raw_weight < 1
        ):
            return None
        group_order = gf2_bipartite_arrow_change_order(profile.arrows)
        if (
            gf2_generated_bipartite_group_order(
                generators,
                profile.arrows,
            )
            != stabilizer_order
            or raw_weight * stabilizer_order != group_order
            or any(
                gf2_transform_bipartite_signature(signature, generator) != signature
                for generator in generators
            )
        ):
            return None
        representative_extensions = gf2_subspace_count(
            universal_dimensions[0], target[0]
        ) * gf2_subspace_count(universal_dimensions[1], target[1])
        raw_extensions = raw_weight * representative_extensions
    except (TypeError, ValueError, RuntimeError):
        return None
    if not (
        row.get("closure") == "partial-relation-valuation-forced-simple-summand"
        and row.get("evidence")
        == [
            "cartan-determinant-counterexample:42",
            "cartan-determinant-counterexample:43",
        ]
        and row.get("conclusion")
        == (
            "every compatible fixed-profile homogeneous completion is "
            "profile-mismatched or has infinite global dimension"
        )
        and row.get("target_dimensions") == list(target)
        and row.get("universal_dimensions") == list(universal_dimensions)
        and row.get("parent_signature") == serialize_bipartite_signature(signature)
        and row.get("known_minimal_relation_counts")
        == [list(counts) for counts in known_counts]
        and row.get("relation_count_scope")
        == "degree-two-minimal-section-only"
        and row.get("avoided_representative_child_extensions")
        == representative_extensions
        and row.get("avoided_raw_child_extensions") == raw_extensions
        and row.get("partial_relation_valuation_capacity_certificate")
        == recomputed.to_dict()
        and recomputed.closes_all_completions
    ):
        return None
    return {
        "kind": "capacity",
        "degree": degree,
        "signature": signature,
        "parent_raw_weight": raw_weight,
        "representative_extensions": representative_extensions,
        "raw_extensions": raw_extensions,
    }


def _quadratic_hh0_prefix_closure_audit(
    row: object,
    profile: RankTwoProfile,
) -> dict[str, object] | None:
    """Recompute one degree-two-prefix quadratic HH0 closure."""

    if not isinstance(row, dict):
        return None
    degree = row.get("degree")
    expected_dimensions = (*profile.layers, (0, 0))
    if (
        not isinstance(degree, int)
        or isinstance(degree, bool)
        or not 3 <= degree <= len(expected_dimensions)
    ):
        return None
    target = expected_dimensions[degree - 1]
    try:
        signature = deserialize_bipartite_signature(row.get("parent_signature"))
        if not _homogeneous_signature_is_valid(
            signature,
            expected_dimensions[: degree - 1],
            profile,
        ):
            return None
        universal = gf2_universal_bipartite_next(
            signature[-1],
            profile.arrows,
            degree - 1,
        )
        universal_dimensions = tuple(map(len, universal))
        if any(target[start] > universal_dimensions[start] for start in (0, 1)):
            return None
        certificate = gf2_bipartite_quadratic_hh0_certificate(
            profile.arrows,
            signature[1],
        )
        generators = _deserialize_stabilizer_generators(
            row.get("parent_stabilizer_generators")
        )
        stabilizer_order = row.get("parent_stabilizer_order")
        raw_weight = row.get("parent_raw_weight")
        if (
            not isinstance(stabilizer_order, int)
            or isinstance(stabilizer_order, bool)
            or stabilizer_order < 1
            or not isinstance(raw_weight, int)
            or isinstance(raw_weight, bool)
            or raw_weight < 1
        ):
            return None
        group_order = gf2_bipartite_arrow_change_order(profile.arrows)
        if (
            gf2_generated_bipartite_group_order(
                generators,
                profile.arrows,
            )
            != stabilizer_order
            or raw_weight * stabilizer_order != group_order
            or any(
                gf2_transform_bipartite_signature(
                    signature,
                    generator,
                )
                != signature
                for generator in generators
            )
        ):
            return None
        representative_extensions = gf2_subspace_count(
            universal_dimensions[0],
            target[0],
        ) * gf2_subspace_count(
            universal_dimensions[1],
            target[1],
        )
        raw_extensions = raw_weight * representative_extensions
    except (TypeError, ValueError, RuntimeError):
        return None
    if not (
        row.get("closure") == "quadratic-zeroth-hochschild-homology"
        and row.get("evidence") == "cartan-determinant-counterexample:45"
        and row.get("conclusion")
        == ("every compatible homogeneous completion has infinite global dimension")
        and row.get("target_dimensions") == list(target)
        and row.get("universal_dimensions") == list(universal_dimensions)
        and row.get("parent_signature") == serialize_bipartite_signature(signature)
        and row.get("avoided_representative_child_extensions")
        == representative_extensions
        and row.get("avoided_raw_child_extensions") == raw_extensions
        and row.get("quadratic_hh0_certificate") == certificate.to_dict()
        and certificate.closes_all_completions
    ):
        return None
    return {
        "kind": "quadratic",
        "degree": degree,
        "signature": signature,
        "parent_raw_weight": raw_weight,
        "representative_extensions": representative_extensions,
        "raw_extensions": raw_extensions,
    }


def _quartic_hh0_prefix_closure_audit(
    row: object,
    profile: RankTwoProfile,
) -> dict[str, object] | None:
    """Recompute one tail-aware quartic HH0 prefix closure."""

    if not isinstance(row, dict) or row.get("degree") != 4:
        return None
    screened_degree = row.get("screened_before_degree")
    expected_dimensions = (*profile.layers, (0, 0))
    if (
        not isinstance(screened_degree, int)
        or isinstance(screened_degree, bool)
        or not 4 <= screened_degree <= len(expected_dimensions)
        or len(expected_dimensions) <= 3
    ):
        return None
    quartic_target = expected_dimensions[3]
    stage_target = expected_dimensions[screened_degree - 1]
    try:
        signature = deserialize_bipartite_signature(row.get("parent_signature"))
        if not _homogeneous_signature_is_valid(
            signature,
            expected_dimensions[: screened_degree - 1],
            profile,
        ):
            return None
        stage_universal = gf2_universal_bipartite_next(
            signature[-1],
            profile.arrows,
            screened_degree - 1,
        )
        stage_universal_dimensions = tuple(map(len, stage_universal))
        if any(
            stage_target[start] > stage_universal_dimensions[start] for start in (0, 1)
        ):
            return None
        certificate = gf2_bipartite_quartic_hh0_prefix_certificate(
            profile.arrows,
            signature[1],
            signature[2],
            quartic_target,
        )
        generators = _deserialize_stabilizer_generators(
            row.get("parent_stabilizer_generators")
        )
        stabilizer_order = row.get("parent_stabilizer_order")
        raw_weight = row.get("parent_raw_weight")
        if (
            not isinstance(stabilizer_order, int)
            or isinstance(stabilizer_order, bool)
            or stabilizer_order < 1
            or not isinstance(raw_weight, int)
            or isinstance(raw_weight, bool)
            or raw_weight < 1
        ):
            return None
        group_order = gf2_bipartite_arrow_change_order(profile.arrows)
        if (
            gf2_generated_bipartite_group_order(
                generators,
                profile.arrows,
            )
            != stabilizer_order
            or raw_weight * stabilizer_order != group_order
            or any(
                gf2_transform_bipartite_signature(
                    signature,
                    generator,
                )
                != signature
                for generator in generators
            )
        ):
            return None
        representative_extensions = gf2_subspace_count(
            stage_universal_dimensions[0],
            stage_target[0],
        ) * gf2_subspace_count(
            stage_universal_dimensions[1],
            stage_target[1],
        )
        raw_extensions = raw_weight * representative_extensions
    except (TypeError, ValueError, RuntimeError):
        return None
    if not (
        row.get("closure") == "quartic-zeroth-hochschild-homology"
        and row.get("evidence") == "cartan-determinant-counterexample:45"
        and row.get("conclusion")
        == ("every compatible filtered completion has infinite global dimension")
        and row.get("target_dimensions") == list(quartic_target)
        and row.get("universal_dimensions")
        == list(certificate.universal_quartic_dimensions)
        and row.get("parent_signature") == serialize_bipartite_signature(signature)
        and row.get("avoided_representative_child_extensions")
        == representative_extensions
        and row.get("avoided_raw_child_extensions") == raw_extensions
        and row.get("quartic_hh0_prefix_certificate") == certificate.to_dict()
        and certificate.closes_all_filtered_completions
    ):
        return None
    return {
        "kind": "quartic",
        "degree": screened_degree,
        "signature": signature,
        "parent_raw_weight": raw_weight,
        "representative_extensions": representative_extensions,
        "raw_extensions": raw_extensions,
    }


def _partial_relation_valuation_capacity_closure_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    return _partial_relation_valuation_capacity_closure_audit(row, profile) is not None


def _serialized_integer_histogram(
    value: object,
    *,
    positive_keys: bool,
) -> dict[int, int] | None:
    if not isinstance(value, dict):
        return None
    histogram = {}
    for serialized_key, count in value.items():
        if not isinstance(serialized_key, str):
            return None
        try:
            key = int(serialized_key)
        except ValueError:
            return None
        if str(key) != serialized_key or key < int(positive_keys):
            return None
        if not isinstance(count, int) or isinstance(count, bool) or count < 1:
            return None
        histogram[key] = count
    return histogram


def _serialized_dimension_pair_histogram(
    value: object,
) -> dict[tuple[int, int], int] | None:
    if not isinstance(value, dict):
        return None
    histogram = {}
    for serialized_key, count in value.items():
        if not isinstance(serialized_key, str):
            return None
        try:
            key = ast.literal_eval(serialized_key)
        except (SyntaxError, ValueError):
            return None
        if (
            not isinstance(key, tuple)
            or len(key) != 2
            or any(
                not isinstance(item, int) or isinstance(item, bool) or item < 0
                for item in key
            )
            or str(key) != serialized_key
            or not isinstance(count, int)
            or isinstance(count, bool)
            or count < 1
        ):
            return None
        histogram[key] = count
    return histogram


def _v5_extension_stage_audit(
    stage: object,
    *,
    profile: RankTwoProfile,
    require_quadratic_hh0_timing: bool = False,
    require_quartic_hh0_timing: bool = False,
) -> dict[str, int] | None:
    """Recompute extension and orbit-weight totals in one v5 stage."""

    if not isinstance(stage, dict):
        return None
    degree = stage.get("degree")
    expected_dimensions = (*profile.layers, (0, 0))
    if (
        not isinstance(degree, int)
        or isinstance(degree, bool)
        or not 2 <= degree <= len(expected_dimensions)
        or stage.get("target_dimensions") != list(expected_dimensions[degree - 1])
    ):
        return None
    integer_fields = (
        "input_orbit_count",
        "input_raw_flag_count",
        "representative_extension_count",
        "raw_output_flag_count",
        "output_orbit_count",
        "estimated_representative_extensions",
    )
    if any(
        not isinstance(stage.get(key), int)
        or isinstance(stage.get(key), bool)
        or stage[key] < 0
        for key in integer_fields
    ):
        return None
    timing_keys = ["partial_relation_valuation_capacity_screen_seconds"]
    if require_quadratic_hh0_timing:
        timing_keys.append("quadratic_zeroth_hochschild_homology_screen_seconds")
    if require_quartic_hh0_timing:
        timing_keys.append("quartic_zeroth_hochschild_homology_screen_seconds")
    for key in timing_keys:
        seconds = stage.get(key)
        if (
            not isinstance(seconds, (int, float))
            or isinstance(seconds, bool)
            or not math.isfinite(seconds)
            or seconds < 0
        ):
            return None
    universal_histogram = _serialized_dimension_pair_histogram(
        stage.get("universal_dimension_distribution_on_orbit_reps")
    )
    choice_histogram = _serialized_integer_histogram(
        stage.get("choice_count_distribution_on_orbit_reps"),
        positive_keys=False,
    )
    parent_stabilizers = _serialized_integer_histogram(
        stage.get("parent_stabilizer_order_distribution"),
        positive_keys=True,
    )
    child_raw_weights = _serialized_integer_histogram(
        stage.get("child_raw_weight_distribution"),
        positive_keys=True,
    )
    child_stabilizers = _serialized_integer_histogram(
        stage.get("child_stabilizer_order_distribution"),
        positive_keys=True,
    )
    if any(
        histogram is None
        for histogram in (
            universal_histogram,
            choice_histogram,
            parent_stabilizers,
            child_raw_weights,
            child_stabilizers,
        )
    ):
        return None
    target = expected_dimensions[degree - 1]
    expected_choice_histogram: Counter[int] = Counter()
    for universal, count in universal_histogram.items():
        choices = (
            gf2_subspace_count(universal[0], target[0])
            * gf2_subspace_count(universal[1], target[1])
            if all(target[start] <= universal[start] for start in (0, 1))
            else 0
        )
        expected_choice_histogram[choices] += count
    group_order = gf2_bipartite_arrow_change_order(profile.arrows)
    if any(group_order % order for order in parent_stabilizers):
        return None
    expected_parent_raw = sum(
        group_order // order * count for order, count in parent_stabilizers.items()
    )
    expected_child_stabilizers: Counter[int] = Counter()
    for raw_weight, count in child_raw_weights.items():
        if group_order % raw_weight:
            return None
        expected_child_stabilizers[group_order // raw_weight] += count
    input_count = int(stage["input_orbit_count"])
    output_count = int(stage["output_orbit_count"])
    representative_extensions = int(stage["representative_extension_count"])
    raw_output = int(stage["raw_output_flag_count"])
    has_lookahead = "required_next_dimensions" in stage
    if has_lookahead:
        # A stage with next-target lookahead partitions its closed-form
        # extension totals into the compatible children it kept and the
        # rejected remainder; the children must reconstruct exactly the
        # compatible side while the closed-form checks below still pin the
        # unconstrained totals.
        if (
            degree >= len(expected_dimensions)
            or not any(expected_dimensions[degree])
            or stage.get("required_next_dimensions")
            != list(expected_dimensions[degree])
        ):
            return None
        lookahead_keys = (
            "lookahead_compatible_representative_extension_count",
            "lookahead_rejected_representative_extension_count",
            "lookahead_compatible_raw_output_flag_count",
            "lookahead_rejected_raw_output_flag_count",
        )
        if any(
            not isinstance(stage.get(key), int)
            or isinstance(stage.get(key), bool)
            or stage[key] < 0
            for key in lookahead_keys
        ):
            return None
        compatible_extensions = int(
            stage["lookahead_compatible_representative_extension_count"]
        )
        compatible_raw = int(stage["lookahead_compatible_raw_output_flag_count"])
        if (
            compatible_extensions
            + int(stage["lookahead_rejected_representative_extension_count"])
            != representative_extensions
            or compatible_raw
            + int(stage["lookahead_rejected_raw_output_flag_count"])
            != raw_output
        ):
            return None
    else:
        compatible_extensions = representative_extensions
        compatible_raw = raw_output
    if not (
        sum(universal_histogram.values()) == input_count
        and dict(expected_choice_histogram) == choice_histogram
        and sum(choice_histogram.values()) == input_count
        and sum(parent_stabilizers.values()) == input_count
        and expected_parent_raw == stage["input_raw_flag_count"]
        and sum(child_raw_weights.values()) == output_count
        and sum(raw_weight * count for raw_weight, count in child_raw_weights.items())
        == compatible_raw
        and dict(expected_child_stabilizers) == child_stabilizers
        and sum(child_stabilizers.values()) == output_count
        and sum(choices * count for choices, count in choice_histogram.items())
        == representative_extensions
        and stage["estimated_representative_extensions"] == representative_extensions
    ):
        return None
    answer = {
        "degree": degree,
        "input_orbits": input_count,
        "input_raw": int(stage["input_raw_flag_count"]),
        "infeasible_parents": choice_histogram.get(0, 0),
        "representative_extensions": compatible_extensions,
        "raw_output": compatible_raw,
        "output_orbits": output_count,
    }
    if has_lookahead:
        answer["unconstrained_representative_extensions"] = (
            representative_extensions
        )
        answer["unconstrained_raw_output"] = raw_output
    return answer


def _v9_transverse_quadratic_stage_audit(
    stage: object,
    *,
    profile: RankTwoProfile,
) -> dict[str, int] | None:
    """Recompute the exact v9 quadratic transversality accounting."""

    if not isinstance(stage, dict):
        return None
    target = profile.layers[1]
    integer_fields = (
        "input_orbit_count",
        "input_raw_flag_count",
        "ambient_pair_count",
        "transverse_pair_count",
        "obstructed_pair_count",
        "unconstrained_representative_extension_count",
        "unconstrained_raw_output_flag_count",
        "quadratic_hh0_rejected_representative_extensions",
        "quadratic_hh0_rejected_raw_flags",
        "representative_extension_count",
        "estimated_representative_extensions",
        "raw_output_flag_count",
        "output_orbit_count",
        "primary_subspace_count",
        "primary_orbit_count",
        "quotient_subspace_choices_on_primary_representatives",
        "quotient_subspace_orbits_on_primary_representatives",
        "graph_choices_on_quotient_representatives",
    )
    if (
        stage.get("kind") != "quadratic-hh0-transverse-flag-orbit-stage"
        or stage.get("extension_constraint") != "quadratic-hh0-transverse"
        or stage.get("degree") != 2
        or stage.get("target_dimensions") != list(target)
        or any(
            not isinstance(stage.get(key), int)
            or isinstance(stage.get(key), bool)
            or stage[key] < 0
            for key in integer_fields
        )
    ):
        return None
    for key in (
        "partial_relation_valuation_capacity_screen_seconds",
        "quadratic_zeroth_hochschild_homology_screen_seconds",
        "quartic_zeroth_hochschild_homology_screen_seconds",
    ):
        seconds = stage.get(key)
        if (
            not isinstance(seconds, (int, float))
            or isinstance(seconds, bool)
            or not math.isfinite(seconds)
            or seconds < 0
        ):
            return None
    try:
        full, transverse, obstructed = gf2_bipartite_quadratic_transverse_pair_counts(
            profile.arrows,
            target,
        )
    except ValueError:
        return None
    ambient_dimension = math.prod(profile.arrows)
    primary_start = min(
        (0, 1),
        key=lambda start: (
            gf2_subspace_count(
                ambient_dimension,
                target[start],
            ),
            start,
        ),
    )
    primary_count = gf2_subspace_count(
        ambient_dimension,
        target[primary_start],
    )
    child_raw_weights = _serialized_integer_histogram(
        stage.get("child_raw_weight_distribution"),
        positive_keys=True,
    )
    child_stabilizers = _serialized_integer_histogram(
        stage.get("child_stabilizer_order_distribution"),
        positive_keys=True,
    )
    if child_raw_weights is None or child_stabilizers is None:
        return None
    group_order = gf2_bipartite_arrow_change_order(profile.arrows)
    expected_stabilizers: Counter[int] = Counter()
    for raw_weight, count in child_raw_weights.items():
        if group_order % raw_weight:
            return None
        expected_stabilizers[group_order // raw_weight] += count
    output_orbits = int(stage["output_orbit_count"])
    if not (
        stage["input_orbit_count"] == 1
        and stage["input_raw_flag_count"] == 1
        and stage.get("primary_start") == primary_start
        and stage["ambient_pair_count"] == full
        and stage["transverse_pair_count"] == transverse
        and stage["obstructed_pair_count"] == obstructed
        and stage["unconstrained_representative_extension_count"] == full
        and stage["unconstrained_raw_output_flag_count"] == full
        and stage["quadratic_hh0_rejected_representative_extensions"] == obstructed
        and stage["quadratic_hh0_rejected_raw_flags"] == obstructed
        and stage["representative_extension_count"] == transverse
        and stage["estimated_representative_extensions"] == transverse
        and stage["raw_output_flag_count"] == transverse
        and stage["primary_subspace_count"] == primary_count
        and 0 <= stage["primary_orbit_count"] <= primary_count
        and stage["quotient_subspace_orbits_on_primary_representatives"]
        <= stage["quotient_subspace_choices_on_primary_representatives"]
        and stage["graph_choices_on_quotient_representatives"]
        >= stage["quotient_subspace_orbits_on_primary_representatives"]
        and sum(child_raw_weights.values()) == output_orbits
        and sum(raw_weight * count for raw_weight, count in child_raw_weights.items())
        == transverse
        and dict(expected_stabilizers) == child_stabilizers
        and sum(child_stabilizers.values()) == output_orbits
    ):
        return None
    return {
        "degree": 2,
        "input_orbits": 1,
        "input_raw": 1,
        "infeasible_parents": 0,
        "representative_extensions": transverse,
        "unconstrained_representative_extensions": full,
        "in_stage_rejected_representative_extensions": obstructed,
        "raw_output": transverse,
        "unconstrained_raw_output": full,
        "in_stage_rejected_raw": obstructed,
        "output_orbits": output_orbits,
    }


def _v11_target_aware_quadratic_stage_audit(
    stage: object,
    *,
    profile: RankTwoProfile,
) -> dict[str, int] | None:
    """Recompute the exact v11 cubic-target-aware quadratic cover."""

    if (
        not isinstance(stage, dict)
        or len(profile.layers) < 3
        or not any(profile.layers[2])
    ):
        return None
    try:
        expected_stage = gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
            profile.arrows,
            quadratic_target_dimensions=profile.layers[1],
            required_cubic_dimensions=profile.layers[2],
        )
    except (RuntimeError, TypeError, ValueError):
        return None
    expected = expected_stage.summary_dict()
    if any(stage.get(key) != value for key, value in expected.items()):
        return None
    for key in (
        "partial_relation_valuation_capacity_screen_seconds",
        "quadratic_zeroth_hochschild_homology_screen_seconds",
        "quartic_zeroth_hochschild_homology_screen_seconds",
    ):
        seconds = stage.get(key)
        if (
            not isinstance(seconds, (int, float))
            or isinstance(seconds, bool)
            or not math.isfinite(seconds)
            or seconds < 0
        ):
            return None
    return {
        "degree": 2,
        "input_orbits": 1,
        "input_raw": 1,
        "infeasible_parents": 0,
        "representative_extensions": (expected_stage.transverse_pair_count),
        "unconstrained_representative_extensions": (expected_stage.ambient_pair_count),
        "in_stage_rejected_representative_extensions": (
            expected_stage.obstructed_pair_count
        ),
        "cubic_target_compatible_representative_extensions": (
            expected_stage.cubic_compatible_pair_count
        ),
        "cubic_target_rejected_representative_extensions": (
            expected_stage.cubic_incompatible_pair_count
        ),
        "raw_output": expected_stage.cubic_compatible_pair_count,
        "unconstrained_raw_output": expected_stage.ambient_pair_count,
        "in_stage_rejected_raw": expected_stage.obstructed_pair_count,
        "cubic_target_compatible_raw": (expected_stage.cubic_compatible_pair_count),
        "cubic_target_rejected_raw": (expected_stage.cubic_incompatible_pair_count),
        "output_orbits": len(expected_stage.orbits),
    }


def _presentation_v5_prefix_cover_is_valid(
    presentation: object,
    profile: RankTwoProfile,
) -> bool:
    """Validate completion-pruned homogeneous stages from schemas v5--v8."""

    if not isinstance(presentation, dict):
        return False
    schema = presentation.get("schema")
    if schema not in {
        PREFIX_PRESENTATION_SCHEMA,
        HH0_PRESENTATION_SCHEMA,
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    }:
        return False
    has_quadratic_hh0 = schema in {
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    }
    has_quartic_hh0 = schema in {
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    }
    has_transverse_quadratic = schema in {
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    }
    has_target_aware_quadratic = schema == PRESENTATION_SCHEMA
    closures = presentation.get("homogeneous_prefix_closures")
    stages = presentation.get("flag_stages")
    counts = presentation.get("counts")
    timings = presentation.get("timings")
    if not (
        isinstance(closures, list)
        and isinstance(stages, list)
        and all(isinstance(stage, dict) for stage in stages)
        and isinstance(counts, dict)
        and isinstance(timings, dict)
        and isinstance(
            timings.get("partial_relation_valuation_capacity_screen"),
            (int, float),
        )
        and not isinstance(
            timings.get("partial_relation_valuation_capacity_screen"),
            bool,
        )
        and math.isfinite(timings["partial_relation_valuation_capacity_screen"])
        and timings["partial_relation_valuation_capacity_screen"] >= 0
    ):
        return False
    target_count_keys = (
        "quadratic_cubic_target_aware_stages",
        "quadratic_cubic_target_compatible_representative_extensions",
        "quadratic_cubic_target_compatible_raw_flags",
        "quadratic_cubic_target_rejected_representative_extensions",
        "quadratic_cubic_target_rejected_raw_flags",
    )
    if has_target_aware_quadratic and any(
        not isinstance(counts.get(key), int)
        or isinstance(counts.get(key), bool)
        or counts[key] < 0
        for key in target_count_keys
    ):
        return False
    if not has_target_aware_quadratic and (
        any(key in counts for key in target_count_keys)
        or any(
            stage.get("kind") == "quadratic-hh0-cubic-target-aware-flag-orbit-stage"
            for stage in stages
        )
    ):
        return False
    if has_quadratic_hh0:
        quadratic_seconds = timings.get("quadratic_zeroth_hochschild_homology_screen")
        if (
            not isinstance(quadratic_seconds, (int, float))
            or isinstance(quadratic_seconds, bool)
            or not math.isfinite(quadratic_seconds)
            or quadratic_seconds < 0
        ):
            return False
    if has_quartic_hh0:
        quartic_seconds = timings.get("quartic_zeroth_hochschild_homology_screen")
        if (
            not isinstance(quartic_seconds, (int, float))
            or isinstance(quartic_seconds, bool)
            or not math.isfinite(quartic_seconds)
            or quartic_seconds < 0
        ):
            return False

    audited_closures = []
    for row in closures:
        if not isinstance(row, dict):
            return False
        closure_kind = row.get("closure")
        if closure_kind == "partial-relation-valuation-forced-simple-summand":
            audit = _partial_relation_valuation_capacity_closure_audit(
                row,
                profile,
            )
        elif (
            has_quadratic_hh0 and closure_kind == "quadratic-zeroth-hochschild-homology"
        ):
            audit = _quadratic_hh0_prefix_closure_audit(
                row,
                profile,
            )
        elif has_quartic_hh0 and closure_kind == "quartic-zeroth-hochschild-homology":
            audit = _quartic_hh0_prefix_closure_audit(
                row,
                profile,
            )
        else:
            return False
        if audit is None:
            return False
        audited_closures.append(audit)

    capacity_closures = [
        audit for audit in audited_closures if audit["kind"] == "capacity"
    ]
    quadratic_closures = [
        audit for audit in audited_closures if audit["kind"] == "quadratic"
    ]
    quartic_closures = [
        audit for audit in audited_closures if audit["kind"] == "quartic"
    ]
    closure_keys = {(audit["degree"], audit["signature"]) for audit in audited_closures}
    if len(closure_keys) != len(audited_closures):
        return False
    if not (
        counts.get("homogeneous_prefix_capacity_closed_parent_orbits")
        == len(capacity_closures)
        and counts.get("homogeneous_prefix_capacity_avoided_representative_extensions")
        == sum(int(audit["representative_extensions"]) for audit in capacity_closures)
        and counts.get("homogeneous_prefix_capacity_avoided_raw_extensions")
        == sum(int(audit["raw_extensions"]) for audit in capacity_closures)
    ):
        return False
    if has_quadratic_hh0 and not (
        counts.get("homogeneous_prefix_closed_parent_orbits") == len(audited_closures)
        and counts.get("homogeneous_prefix_avoided_representative_extensions")
        == sum(int(audit["representative_extensions"]) for audit in audited_closures)
        and counts.get("homogeneous_prefix_avoided_raw_extensions")
        == sum(int(audit["raw_extensions"]) for audit in audited_closures)
        and counts.get("quadratic_hh0_closed_parent_orbits") == len(quadratic_closures)
        and counts.get("quadratic_hh0_avoided_representative_extensions")
        == sum(int(audit["representative_extensions"]) for audit in quadratic_closures)
        and counts.get("quadratic_hh0_avoided_raw_extensions")
        == sum(int(audit["raw_extensions"]) for audit in quadratic_closures)
    ):
        return False
    if has_quartic_hh0 and not (
        counts.get("quartic_hh0_closed_parent_orbits") == len(quartic_closures)
        and counts.get("quartic_hh0_avoided_representative_extensions")
        == sum(int(audit["representative_extensions"]) for audit in quartic_closures)
        and counts.get("quartic_hh0_avoided_raw_extensions")
        == sum(int(audit["raw_extensions"]) for audit in quartic_closures)
    ):
        return False

    extension_stages = [
        stage
        for stage in stages
        if isinstance(stage, dict) and "representative_extension_count" in stage
    ]
    prefix_stages = [stage for stage in extension_stages if "prefix_partition" in stage]
    if not prefix_stages:
        if audited_closures or extension_stages or len(stages) != 1:
            return False
        if has_target_aware_quadratic and any(
            counts[key] != 0 for key in target_count_keys
        ):
            return False
        descriptor = stages[0]
        orbits = presentation.get("orbits")
        return (
            descriptor.get("kind") == "precomputed-homogeneous-orbit-cover"
            and descriptor.get("profile") == profile.id
            and descriptor.get("output_orbit_count")
            == (len(orbits) if isinstance(orbits, list) else None)
            and descriptor.get("seconds") == 0.0
            and descriptor.get("completeness")
            == "relative to the caller-supplied validated orbit cover"
        )
    if len(prefix_stages) != len(extension_stages):
        return False
    prefix_descriptors = [
        stage
        for stage in stages
        if stage.get("kind") == "precomputed-homogeneous-orbit-prefix"
    ]
    if any(
        stage not in extension_stages and stage not in prefix_descriptors
        for stage in stages
    ):
        return False
    stage_audits = [
        (
            _v11_target_aware_quadratic_stage_audit(
                stage,
                profile=profile,
            )
            if (
                has_target_aware_quadratic
                and stage.get("kind")
                == "quadratic-hh0-cubic-target-aware-flag-orbit-stage"
            )
            else _v9_transverse_quadratic_stage_audit(
                stage,
                profile=profile,
            )
            if (
                has_transverse_quadratic
                and stage.get("kind") == "quadratic-hh0-transverse-flag-orbit-stage"
            )
            else _v5_extension_stage_audit(
                stage,
                profile=profile,
                require_quadratic_hh0_timing=has_quadratic_hh0,
                require_quartic_hh0_timing=has_quartic_hh0,
            )
        )
        for stage in prefix_stages
    ]
    if any(audit is None for audit in stage_audits):
        return False
    transverse_audits = [
        audit
        for audit in stage_audits
        if "in_stage_rejected_representative_extensions" in audit
    ]
    target_aware_audits = [
        audit for audit in stage_audits if "cubic_target_compatible_raw" in audit
    ]
    if has_transverse_quadratic and not (
        counts.get("quadratic_hh0_transverse_stages") == len(transverse_audits)
        and counts.get("quadratic_hh0_unconstrained_representative_extensions")
        == sum(
            int(audit["unconstrained_representative_extensions"])
            for audit in transverse_audits
        )
        and counts.get("quadratic_hh0_transverse_representative_extensions")
        == sum(int(audit["representative_extensions"]) for audit in transverse_audits)
        and counts.get("quadratic_hh0_transverse_rejected_representative_extensions")
        == sum(
            int(audit["in_stage_rejected_representative_extensions"])
            for audit in transverse_audits
        )
        and counts.get("quadratic_hh0_transverse_rejected_raw_flags")
        == sum(int(audit["in_stage_rejected_raw"]) for audit in transverse_audits)
    ):
        return False
    if has_target_aware_quadratic and not (
        counts.get("quadratic_cubic_target_aware_stages") == len(target_aware_audits)
        and counts.get("quadratic_cubic_target_compatible_representative_extensions")
        == sum(
            int(audit["cubic_target_compatible_representative_extensions"])
            for audit in target_aware_audits
        )
        and counts.get("quadratic_cubic_target_compatible_raw_flags")
        == sum(
            int(audit["cubic_target_compatible_raw"]) for audit in target_aware_audits
        )
        and counts.get("quadratic_cubic_target_rejected_representative_extensions")
        == sum(
            int(audit["cubic_target_rejected_representative_extensions"])
            for audit in target_aware_audits
        )
        and counts.get("quadratic_cubic_target_rejected_raw_flags")
        == sum(int(audit["cubic_target_rejected_raw"]) for audit in target_aware_audits)
    ):
        return False
    degrees = [int(audit["degree"]) for audit in stage_audits]
    final_stage_empty = (
        int(stage_audits[-1]["output_orbits"]) == 0
        and int(stage_audits[-1]["raw_output"]) == 0
    )
    if degrees != list(range(degrees[0], degrees[0] + len(degrees))) or (
        degrees[-1] != len((*profile.layers, (0, 0))) and not final_stage_empty
    ):
        return False

    previous_output_orbits = None
    previous_output_raw = None
    if degrees[0] == 2:
        if prefix_descriptors:
            return False
        previous_output_orbits = 1
        previous_output_raw = 1
    else:
        if len(prefix_descriptors) != 1 or stages[0] is not prefix_descriptors[0]:
            return False
        descriptor = prefix_descriptors[0]
        prefix_degree = degrees[0] - 1
        expected_dimensions = (*profile.layers, (0, 0))
        if not (
            descriptor.get("degree") == prefix_degree
            and descriptor.get("target_dimensions")
            == list(expected_dimensions[prefix_degree - 1])
            and descriptor.get("profile") == profile.id
            and isinstance(descriptor.get("output_orbit_count"), int)
            and not isinstance(
                descriptor.get("output_orbit_count"),
                bool,
            )
            and descriptor["output_orbit_count"] > 0
            and isinstance(
                descriptor.get("output_raw_flag_count"),
                int,
            )
            and not isinstance(
                descriptor.get("output_raw_flag_count"),
                bool,
            )
            and descriptor["output_raw_flag_count"] > 0
        ):
            return False
        previous_output_orbits = int(descriptor["output_orbit_count"])
        previous_output_raw = int(descriptor["output_raw_flag_count"])

    closures_by_degree: dict[int, list[dict[str, object]]] = {}
    for audit in audited_closures:
        closures_by_degree.setdefault(
            int(audit["degree"]),
            [],
        ).append(audit)
    for stage_index, (stage, audit) in enumerate(
        zip(
            prefix_stages,
            stage_audits,
            strict=True,
        )
    ):
        degree = int(audit["degree"])
        degree_closures = closures_by_degree.pop(degree, [])
        partition = stage.get("prefix_partition")
        if not isinstance(partition, dict):
            return False
        capacity_enabled = partition.get(
            "partial_relation_valuation_capacity_closure_enabled"
        )
        partition_integer_keys = (
            "input_parent_orbit_count",
            "input_parent_raw_flag_count",
            "infeasible_parent_orbit_count",
            "viable_parent_orbit_count",
            "capacity_closed_parent_orbit_count",
            "open_viable_parent_orbit_count",
            "retained_parent_orbit_count",
            "representative_child_extensions_before_pruning",
            "raw_child_extensions_before_pruning",
            "avoided_representative_child_extensions",
            "avoided_raw_child_extensions",
            "retained_representative_child_extensions",
            "retained_raw_child_extensions",
        )
        if not isinstance(capacity_enabled, bool) or any(
            not isinstance(partition.get(key), int)
            or isinstance(partition.get(key), bool)
            or partition[key] < 0
            for key in partition_integer_keys
        ):
            return False
        if has_quadratic_hh0:
            quadratic_enabled = partition.get("quadratic_hh0_prefix_closure_enabled")
            v7_integer_keys = (
                "partial_relation_capacity_certificate_cache_entries",
                "quadratic_hh0_closed_parent_orbit_count",
                "closed_parent_orbit_count",
                "quadratic_hh0_avoided_representative_child_extensions",
                "quadratic_hh0_avoided_raw_child_extensions",
                "relation_capacity_avoided_representative_child_extensions",
                "relation_capacity_avoided_raw_child_extensions",
            )
            if (
                partition.get("universal_dimension_method") != "rank-only-span-rank"
                or not isinstance(quadratic_enabled, bool)
                or any(
                    not isinstance(partition.get(key), int)
                    or isinstance(partition.get(key), bool)
                    or partition[key] < 0
                    for key in v7_integer_keys
                )
            ):
                return False
        else:
            quadratic_enabled = False
        if has_quartic_hh0:
            quartic_enabled = partition.get("quartic_hh0_prefix_closure_enabled")
            quartic_integer_keys = (
                "quartic_hh0_closed_parent_orbit_count",
                "quartic_hh0_avoided_representative_child_extensions",
                "quartic_hh0_avoided_raw_child_extensions",
            )
            if not isinstance(quartic_enabled, bool) or any(
                not isinstance(partition.get(key), int)
                or isinstance(partition.get(key), bool)
                or partition[key] < 0
                for key in quartic_integer_keys
            ):
                return False
        else:
            quartic_enabled = False
        resumed_first_stage = bool(prefix_descriptors) and stage_index == 0
        if (
            quadratic_enabled
            and degree != 3
            and not (resumed_first_stage and degree >= 3)
        ):
            return False
        if (
            quartic_enabled
            and degree != 4
            and not (resumed_first_stage and degree >= 4)
        ):
            return False
        closed_parent_count = len(degree_closures)
        capacity_degree_closures = [
            row for row in degree_closures if row["kind"] == "capacity"
        ]
        quadratic_degree_closures = [
            row for row in degree_closures if row["kind"] == "quadratic"
        ]
        quartic_degree_closures = [
            row for row in degree_closures if row["kind"] == "quartic"
        ]
        closed_parent_raw = sum(
            int(row["parent_raw_weight"]) for row in degree_closures
        )
        avoided_representative = sum(
            int(row["representative_extensions"]) for row in degree_closures
        )
        avoided_raw = sum(int(row["raw_extensions"]) for row in degree_closures)
        capacity_avoided_representative = sum(
            int(row["representative_extensions"]) for row in capacity_degree_closures
        )
        capacity_avoided_raw = sum(
            int(row["raw_extensions"]) for row in capacity_degree_closures
        )
        quadratic_avoided_representative = sum(
            int(row["representative_extensions"]) for row in quadratic_degree_closures
        )
        quadratic_avoided_raw = sum(
            int(row["raw_extensions"]) for row in quadratic_degree_closures
        )
        quartic_avoided_representative = sum(
            int(row["representative_extensions"]) for row in quartic_degree_closures
        )
        quartic_avoided_raw = sum(
            int(row["raw_extensions"]) for row in quartic_degree_closures
        )
        input_orbits = int(audit["input_orbits"])
        input_raw = int(audit["input_raw"])
        infeasible = int(audit["infeasible_parents"])
        unconstrained_representative = int(
            audit.get(
                "unconstrained_representative_extensions",
                audit["representative_extensions"],
            )
        )
        unconstrained_raw = int(
            audit.get(
                "unconstrained_raw_output",
                audit["raw_output"],
            )
        )
        open_viable = input_orbits - infeasible
        if not (
            partition["input_parent_orbit_count"]
            == previous_output_orbits
            == input_orbits + closed_parent_count
            and partition["input_parent_raw_flag_count"]
            == previous_output_raw
            == input_raw + closed_parent_raw
            and partition["infeasible_parent_orbit_count"] == infeasible
            and partition["viable_parent_orbit_count"]
            == closed_parent_count + open_viable
            and partition["capacity_closed_parent_orbit_count"]
            == len(capacity_degree_closures)
            and partition["open_viable_parent_orbit_count"] == open_viable
            and partition["retained_parent_orbit_count"] == input_orbits
            and partition["representative_child_extensions_before_pruning"]
            == unconstrained_representative + avoided_representative
            and partition["raw_child_extensions_before_pruning"]
            == unconstrained_raw + avoided_raw
            and partition["avoided_representative_child_extensions"]
            == avoided_representative
            and partition["avoided_raw_child_extensions"] == avoided_raw
            and partition["retained_representative_child_extensions"]
            == unconstrained_representative
            and partition["retained_raw_child_extensions"] == unconstrained_raw
            and (capacity_enabled or not capacity_degree_closures)
            and (quadratic_enabled or not quadratic_degree_closures)
            and (quartic_enabled or not quartic_degree_closures)
        ):
            return False
        if has_quadratic_hh0 and not (
            partition["quadratic_hh0_closed_parent_orbit_count"]
            == len(quadratic_degree_closures)
            and partition["closed_parent_orbit_count"] == closed_parent_count
            and partition["quadratic_hh0_avoided_representative_child_extensions"]
            == quadratic_avoided_representative
            and partition["quadratic_hh0_avoided_raw_child_extensions"]
            == quadratic_avoided_raw
            and partition["relation_capacity_avoided_representative_child_extensions"]
            == capacity_avoided_representative
            and partition["relation_capacity_avoided_raw_child_extensions"]
            == capacity_avoided_raw
            and partition["avoided_representative_child_extensions"]
            == (
                quadratic_avoided_representative
                + quartic_avoided_representative
                + capacity_avoided_representative
            )
            and partition["avoided_raw_child_extensions"]
            == (quadratic_avoided_raw + quartic_avoided_raw + capacity_avoided_raw)
        ):
            return False
        if has_quartic_hh0 and not (
            partition["quartic_hh0_closed_parent_orbit_count"]
            == len(quartic_degree_closures)
            and partition["quartic_hh0_avoided_representative_child_extensions"]
            == quartic_avoided_representative
            and partition["quartic_hh0_avoided_raw_child_extensions"]
            == quartic_avoided_raw
            and partition["avoided_representative_child_extensions"]
            == (
                quadratic_avoided_representative
                + quartic_avoided_representative
                + capacity_avoided_representative
            )
            and partition["avoided_raw_child_extensions"]
            == (quadratic_avoided_raw + quartic_avoided_raw + capacity_avoided_raw)
        ):
            return False
        previous_output_orbits = int(audit["output_orbits"])
        previous_output_raw = int(audit["raw_output"])
    if closures_by_degree:
        return False

    orbits = presentation.get("orbits")
    if not isinstance(orbits, list):
        return False
    if previous_output_orbits != len(orbits):
        return False
    terminal_raw_weights = []
    for orbit in orbits:
        if (
            not isinstance(orbit, dict)
            or not isinstance(orbit.get("raw_weight"), int)
            or isinstance(orbit.get("raw_weight"), bool)
            or orbit["raw_weight"] < 1
        ):
            return False
        terminal_raw_weights.append(int(orbit["raw_weight"]))
    return previous_output_raw == sum(terminal_raw_weights)


def _presentation_v4_orbits_are_valid(
    orbits: object,
    counts: object,
    profile: RankTwoProfile,
) -> bool:
    """Validate the orbit-level accounting introduced by schema v4."""

    if not isinstance(orbits, list) or not isinstance(counts, dict):
        return False
    if [
        orbit.get("homogeneous_orbit") if isinstance(orbit, dict) else None
        for orbit in orbits
    ] != list(range(1, len(orbits) + 1)):
        return False
    universal_rows = [
        orbit
        for orbit in orbits
        if isinstance(orbit, dict) and isinstance(orbit.get("pre_tail_closure"), dict)
    ]
    if any(
        orbit.get("theory_rows") != []
        or orbit.get("qpa_rows") != []
        or not _relation_valuation_capacity_orbit_is_valid(
            orbit,
            profile,
        )
        for orbit in universal_rows
    ):
        return False
    return (
        counts.get("homogeneous_orbits") == len(orbits)
        and counts.get("homogeneous_orbits_processed") == len(orbits)
        and counts.get(
            "relation_valuation_capacity_closed_homogeneous_orbits",
            0,
        )
        == len(universal_rows)
        and counts.get(
            "relation_valuation_capacity_closed_raw_tail_assignments",
            0,
        )
        == sum(
            int(orbit["pre_tail_closure"]["covered_raw_tail_assignments"])
            for orbit in universal_rows
        )
    )


def _zeroth_hochschild_homology_orbit_closure_is_valid(
    orbit: dict[str, object],
    profile: RankTwoProfile,
) -> bool:
    """Reconstruct one schema-v6 pre-tail or pre-action commutator closure."""

    closure = orbit.get("zeroth_hochschild_homology_closure")
    serialized_signature = orbit.get("homogeneous_signature")
    if not isinstance(closure, dict) or not isinstance(serialized_signature, list):
        return False
    try:
        signature = deserialize_bipartite_signature(serialized_signature)
        if not _homogeneous_signature_is_valid(
            signature,
            (*profile.layers, (0, 0)),
            profile,
        ):
            return False
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            profile.arrows,
        )
        slots = gf2_same_parity_tail_slots(
            signature,
            minimal,
            profile.arrows,
        )
        if orbit.get("minimal_relation_counts") != [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ]:
            return False
        templates = filtered_ideal_row_templates(
            profile.arrows,
            minimal,
            slots,
            len(profile.layers),
        )
    except (RuntimeError, TypeError, ValueError):
        return False
    expected_common = {
        "homogeneous_orbit": orbit.get("homogeneous_orbit"),
        "closure": "zeroth-hochschild-homology",
        "evidence": "cartan-determinant-counterexample:45",
        "conclusion": "infinite-dimensional-or-infinite-global-dimension",
    }

    universal_payload = closure.get("affine_ideal_hh0_universal_certificate")
    if universal_payload is not None:
        try:
            certificate = gf2_bipartite_affine_ideal_hh0_universal_certificate(
                profile.arrows,
                templates,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
        except (RuntimeError, TypeError, ValueError):
            return False
        expected = {
            **expected_common,
            "affine_ideal_hh0_universal_certificate": (certificate.to_dict()),
        }
        return (
            certificate.closes_prescribed_profile
            and closure == expected
            and orbit.get("tail_slot_count") == len(slots)
            and orbit.get("zeroth_hochschild_homology_closed_raw_tail_assignments")
            == certificate.tail_assignment_count
            and orbit.get(
                "zeroth_hochschild_homology_closed_flat_tail_assignments",
                0,
            )
            == 0
            and "tail_census" not in orbit
        )

    tail_census = orbit.get("tail_census")
    if not isinstance(tail_census, dict) or orbit.get("tail_slots") != [
        asdict(slot) for slot in slots
    ]:
        return False
    try:
        expected_tail_census = stagewise_flat_tail_census(
            profile.arrows,
            profile.layers,
            minimal,
            slots,
        ).to_dict()
    except (RuntimeError, TypeError, ValueError):
        return False
    if tail_census != expected_tail_census:
        return False
    flat_tails = tail_census.get("terminal_flat_tails")
    if not isinstance(flat_tails, list):
        return False
    try:
        screen = gf2_bipartite_affine_ideal_hh0_screen(
            profile.arrows,
            templates,
            tuple(flat_tails),
            max_degree=len(profile.layers),
            tail_coordinate_count=len(slots),
        )
    except (RuntimeError, TypeError, ValueError):
        return False
    expected = {
        **expected_common,
        "affine_ideal_hh0_screen": screen.to_dict(),
    }
    return (
        screen.closed_tail_count > 0
        and closure == expected
        and orbit.get("zeroth_hochschild_homology_closed_flat_tail_assignments")
        == screen.closed_tail_count
        and orbit.get("zeroth_hochschild_homology_compatible_flat_tail_assignments")
        == len(screen.compatible_tails)
        and orbit.get(
            "zeroth_hochschild_homology_closed_raw_tail_assignments",
            0,
        )
        == 0
    )


def _presentation_v6_hh0_closures_are_valid(
    presentation: dict[str, object],
    profile: RankTwoProfile,
) -> bool:
    """Validate every aggregate pre-action HH0 closure and its accounting."""

    orbits = presentation.get("orbits")
    counts = presentation.get("counts")
    flattened = presentation.get("zeroth_hochschild_homology_closures", [])
    if (
        not isinstance(orbits, list)
        or not isinstance(counts, dict)
        or not isinstance(flattened, list)
    ):
        return False
    closures = []
    for orbit in orbits:
        if not isinstance(orbit, dict):
            return False
        closure = orbit.get("zeroth_hochschild_homology_closure")
        if closure is None:
            if (
                orbit.get(
                    "zeroth_hochschild_homology_closed_flat_tail_assignments",
                    0,
                )
                != 0
                or orbit.get(
                    "zeroth_hochschild_homology_closed_raw_tail_assignments",
                    0,
                )
                != 0
            ):
                return False
            continue
        if not _zeroth_hochschild_homology_orbit_closure_is_valid(
            orbit,
            profile,
        ):
            return False
        closures.append(closure)
    universal_closures = [
        closure
        for closure in closures
        if isinstance(
            closure.get("affine_ideal_hh0_universal_certificate"),
            dict,
        )
    ]
    evaluated_closures = [
        closure
        for closure in closures
        if isinstance(closure.get("affine_ideal_hh0_screen"), dict)
    ]
    return (
        flattened == closures
        and counts.get(
            "zeroth_hochschild_homology_closed_homogeneous_orbits",
            0,
        )
        == len(universal_closures)
        and counts.get(
            "zeroth_hochschild_homology_closed_raw_tail_assignments",
            0,
        )
        == sum(
            int(
                closure["affine_ideal_hh0_universal_certificate"].get(
                    "tail_assignment_count",
                    0,
                )
            )
            for closure in universal_closures
        )
        and counts.get(
            "zeroth_hochschild_homology_closed_flat_tail_assignments",
            0,
        )
        == sum(
            int(closure["affine_ideal_hh0_screen"]["closed_tail_count"])
            for closure in evaluated_closures
        )
    )


def _single_jump_gauge_transitivity_orbit_is_valid(
    orbit: dict[str, object],
    profile: RankTwoProfile,
) -> bool:
    """Reconstruct one schema-v10 gauge-transitive flat-tail closure."""

    closure = orbit.get("single_jump_gauge_transitivity_closure")
    serialized_signature = orbit.get("homogeneous_signature")
    if (
        not isinstance(closure, dict)
        or not isinstance(serialized_signature, list)
        or closure.get("homogeneous_signature") != serialized_signature
    ):
        return False
    try:
        signature = deserialize_bipartite_signature(serialized_signature)
        if not _homogeneous_signature_is_valid(
            signature,
            (*profile.layers, (0, 0)),
            profile,
        ):
            return False
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            profile.arrows,
        )
        slots = gf2_same_parity_tail_slots(
            signature,
            minimal,
            profile.arrows,
        )
        certificate = gf2_single_jump_gauge_transitivity_certificate(
            signature,
            profile.arrows,
            profile.layers,
            minimal,
            slots,
        )
        if certificate is None:
            return False
        relations = json.loads(
            json.dumps(
                gf2_multi_filtered_relation_components(
                    minimal,
                    slots,
                    0,
                )
            )
        )
        grading = gf2_component_positive_grading_certificate(
            relations,
            profile.arrows,
        )
    except (RuntimeError, TypeError, ValueError):
        return False
    if grading is None:
        return False
    expected_closure = {
        "closure": "single-jump-gauge-transitivity-positive-grading",
        "evidence": [
            "cartan-determinant-counterexample:5",
            "cartan-determinant-counterexample:50",
        ],
        "conclusion": "profile-mismatch-or-infinite-global-dimension",
        "homogeneous_signature": serialized_signature,
        "covered_raw_tail_assignments": (certificate.raw_tail_assignment_count),
        "covered_flat_tail_assignments": (certificate.flat_tail_assignment_count),
        "rejected_nonflat_tail_assignments": (
            certificate.nonflat_tail_assignment_count
        ),
        "gauge_transitivity_certificate": certificate.to_dict(),
    }
    expected_theory_row = {
        "homogeneous_orbit": orbit.get("homogeneous_orbit"),
        "filtered_class": 1,
        "representative_tail": 0,
        "covered_equal_ideal_classes": [],
        "covered_flat_tail_assignments": (certificate.flat_tail_assignment_count),
        "closure": "positive-grading",
        "evidence": "cartan-determinant-counterexample:5",
        "relations": relations,
        "grading_certificate": grading.to_dict(),
    }
    expected_filtered_classes = [
        {
            "filtered_class": 1,
            "equal_ideal_classes": [],
            "flat_tail_weight": (certificate.flat_tail_assignment_count),
            "representative_tail": 0,
            "closed_by": "positive-grading",
        }
    ]
    return (
        closure == expected_closure
        and orbit.get("minimal_relation_counts")
        == [[len(layer[0]), len(layer[1])] for layer in minimal]
        and orbit.get("tail_slot_count") == len(slots)
        and orbit.get("flat_tail_assignments") == certificate.flat_tail_assignment_count
        and orbit.get("equal_ideal_classes") == 0
        and orbit.get("filtered_isomorphism_classes") == 1
        and orbit.get("filtered_classes") == expected_filtered_classes
        and orbit.get("theory_rows") == [expected_theory_row]
        and orbit.get("qpa_rows") == []
        and "tail_slots" not in orbit
        and "tail_census" not in orbit
        and "filtered_action_generator_count" not in orbit
    )


def _presentation_v10_gauge_closures_are_valid(
    presentation: dict[str, object],
    profile: RankTwoProfile,
) -> bool:
    """Validate schema-v10 gauge closures and their exact accounting."""

    orbits = presentation.get("orbits")
    counts = presentation.get("counts")
    flattened = presentation.get(
        "single_jump_gauge_transitivity_closures",
        [],
    )
    if (
        not isinstance(orbits, list)
        or not isinstance(counts, dict)
        or not isinstance(flattened, list)
    ):
        return False
    closures = []
    for orbit in orbits:
        if not isinstance(orbit, dict):
            return False
        closure = orbit.get("single_jump_gauge_transitivity_closure")
        if closure is None:
            continue
        if not _single_jump_gauge_transitivity_orbit_is_valid(
            orbit,
            profile,
        ):
            return False
        closures.append(closure)
    gauge_flat_tails = sum(
        int(closure["covered_flat_tail_assignments"]) for closure in closures
    )
    gauge_nonflat_tails = sum(
        int(closure["rejected_nonflat_tail_assignments"]) for closure in closures
    )
    all_terminal_orbits_are_gauge_closed = bool(orbits) and len(closures) == len(orbits)
    return (
        flattened == closures
        and counts.get(
            "single_jump_gauge_transitivity_closed_homogeneous_orbits",
            0,
        )
        == len(closures)
        and counts.get(
            "single_jump_gauge_transitivity_closed_flat_tail_assignments",
            0,
        )
        == gauge_flat_tails
        and counts.get(
            "single_jump_gauge_transitivity_rejected_nonflat_tail_assignments",
            0,
        )
        == gauge_nonflat_tails
        and counts.get("flat_tail_assignments", 0) >= gauge_flat_tails
        and (
            not all_terminal_orbits_are_gauge_closed
            or (
                counts.get("flat_tail_assignments") == gauge_flat_tails
                and counts.get("equal_ideal_classes") == 0
                and counts.get("filtered_isomorphism_classes") == len(closures)
                and counts.get("filtered_action_steps") == 0
            )
        )
    )


def _presentation_has_no_v10_gauge_fields(
    presentation: dict[str, object],
) -> bool:
    """Reject schema downgrades that retain unaudited v10 coverage rows."""

    orbits = presentation.get("orbits")
    if (
        presentation.get(
            "single_jump_gauge_transitivity_closures",
            [],
        )
        != []
    ):
        return False
    if not isinstance(orbits, list):
        return True
    return all(
        not isinstance(orbit, dict)
        or "single_jump_gauge_transitivity_closure" not in orbit
        for orbit in orbits
    )


def _terminal_orbits_have_coverage_provenance(
    presentation: dict[str, object],
) -> bool:
    """Require an auditable closure or concrete QPA row for every terminal orbit."""

    def has_explicit_concrete_class_cover(
        orbit: dict[str, object],
    ) -> bool:
        filtered_classes = orbit.get("filtered_classes")
        qpa_rows = orbit.get("qpa_rows")
        theory_rows = orbit.get("theory_rows", [])
        if (
            not isinstance(filtered_classes, list)
            or not filtered_classes
            or not isinstance(qpa_rows, list)
            or not isinstance(theory_rows, list)
        ):
            return False
        rows = [*qpa_rows, *theory_rows]
        if len(rows) != len(filtered_classes):
            return False
        for filtered_class in filtered_classes:
            if not isinstance(filtered_class, dict):
                return False
            class_index = filtered_class.get("filtered_class")
            equal_ideal_classes = filtered_class.get("equal_ideal_classes")
            matching_rows = [
                row
                for row in rows
                if isinstance(row, dict) and row.get("filtered_class") == class_index
            ]
            if (
                not isinstance(equal_ideal_classes, list)
                or not equal_ideal_classes
                or len(matching_rows) != 1
                or matching_rows[0].get("covered_equal_ideal_classes")
                != equal_ideal_classes
                or matching_rows[0].get("covered_flat_tail_assignments")
                != filtered_class.get("flat_tail_weight")
            ):
                return False
        return True

    orbits = presentation.get("orbits")
    if not isinstance(orbits, list):
        return True
    for orbit in orbits:
        if not isinstance(orbit, dict):
            continue
        if isinstance(
            orbit.get("single_jump_gauge_transitivity_closure"),
            dict,
        ):
            continue
        if isinstance(
            orbit.get("filtered_family_relation_socle_closure"),
            dict,
        ):
            continue
        if isinstance(orbit.get("pre_tail_closure"), dict):
            continue
        hh0_closure = orbit.get("zeroth_hochschild_homology_closure")
        if isinstance(hh0_closure, dict) and isinstance(
            hh0_closure.get("affine_ideal_hh0_universal_certificate"),
            dict,
        ):
            continue
        if isinstance(orbit.get("tail_census"), dict):
            continue
        if has_explicit_concrete_class_cover(orbit):
            continue
        if isinstance(orbit.get("qpa_rows"), list) and bool(orbit["qpa_rows"]):
            continue
        return False
    return True


def _theory_grading_row_is_valid(
    row: object,
    profile: RankTwoProfile,
) -> bool:
    if not isinstance(row, dict):
        return False
    if row.get("closure") == "positive-grading":
        return _positive_grading_row_is_valid(row, profile)
    if row.get("closure") == "quadratic-top-socle":
        return _quadratic_top_socle_row_is_valid(row, profile)
    if row.get("closure") == "minimal-relation-simple-summand":
        return _minimal_relation_socle_row_is_valid(row, profile)
    if row.get("closure") == "syzygy-recurrence-qpa":
        return _qpa_syzygy_recurrence_row_is_valid(row, profile)
    return _qpa_grading_row_is_valid(row, profile)


def _positive_grading_row_count(rows: list[object]) -> int:
    return sum(
        isinstance(row, dict)
        and row.get("closure")
        in {
            "positive-grading",
            "positive-grading-reduced-groebner",
        }
        for row in rows
    )


def _saorin_guard_row_count(rows: list[object]) -> int:
    return sum(
        isinstance(row, dict) and row.get("closure") == "saorin-guard-reduced-groebner"
        for row in rows
    )


def _quadratic_top_socle_row_count(rows: list[object]) -> int:
    return sum(
        isinstance(row, dict) and row.get("closure") == "quadratic-top-socle"
        for row in rows
    )


def _minimal_relation_socle_row_count(
    rows: list[object],
) -> int:
    return sum(
        isinstance(row, dict)
        and row.get("closure") == "minimal-relation-simple-summand"
        for row in rows
    )


def _syzygy_recurrence_row_count(rows: list[object]) -> int:
    return sum(
        isinstance(row, dict) and row.get("closure") == "syzygy-recurrence-qpa"
        for row in rows
    )


def _embedded_qpa_bound(row: dict[str, object]) -> int | None:
    verification = row.get("verification")
    bounded = (
        verification.get("bounded_right_global_dimension")
        if isinstance(verification, dict)
        else None
    )
    bound = bounded.get("bound") if isinstance(bounded, dict) else None
    return (
        bound
        if isinstance(bound, int) and not isinstance(bound, bool) and bound >= 0
        else None
    )


def _presentation_v14_sparse_rows_are_valid(
    presentation: dict[str, object],
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int | None,
    on_progress: ProgressCallback | None = None,
    diagnostics: list[str] | None = None,
    orbit_audit_cache: _CompactOrbitAuditCache | None = None,
) -> bool:
    """Audit the exact compact cover and every retained post-screen certificate."""

    try:
        from .compact_cover import audit_compact_presentation_cover

        audit_compact_presentation_cover(
            presentation,
            profile,
            on_progress=on_progress,
            load_orbit_audit=(
                orbit_audit_cache.load
                if orbit_audit_cache is not None
                else None
            ),
            save_orbit_audit=(
                orbit_audit_cache.save
                if orbit_audit_cache is not None
                else None
            ),
        )
    except (RuntimeError, TypeError, ValueError) as error:
        if diagnostics is not None:
            diagnostics.append(f"compact cover audit failed: {error}")
        return False
    prefix_audit_cached = (
        orbit_audit_cache is not None
        and orbit_audit_cache.prefix_cover_is_validated()
    )
    if on_progress is not None:
        on_progress(
            {
                "kind": "stage",
                "stage": "homogeneous-prefix-cover-audit",
                "current": 0 if not prefix_audit_cached else 1,
                "total": 1,
                "detail": (
                    "reusing exact homogeneous-prefix audit checkpoint"
                    if prefix_audit_cached
                    else "reconstructing exact homogeneous-prefix checkpoint"
                ),
            }
        )
    if not prefix_audit_cached:
        if not _presentation_v5_prefix_cover_is_valid(
            presentation,
            profile,
        ):
            if diagnostics is not None:
                diagnostics.append("homogeneous prefix cover audit failed")
            return False
        if orbit_audit_cache is not None:
            orbit_audit_cache.mark_prefix_cover_validated()
        if on_progress is not None:
            on_progress(
                {
                    "kind": "stage",
                    "stage": "homogeneous-prefix-cover-audit",
                    "current": 1,
                    "total": 1,
                    "detail": "completed exact homogeneous-prefix audit",
                }
            )

    orbits = presentation.get("orbits")
    if not isinstance(orbits, list):
        if diagnostics is not None:
            diagnostics.append("compact orbit rows are malformed")
        return False
    rows = [
        row
        for orbit in orbits
        if isinstance(orbit, dict)
        for row in orbit.get("post_screen_rows", [])
    ]
    if not all(isinstance(row, dict) for row in rows):
        if diagnostics is not None:
            diagnostics.append("a compact post-screen row is malformed")
        return False

    candidate_rows = []
    for row_index, row in enumerate(rows, start=1):
        outcome_kind = row.get("outcome_kind")
        if outcome_kind == "deferred-relation-socle":
            valid = _minimal_relation_socle_row_is_valid(row, profile)
        elif outcome_kind in {
            "qpa-positive-grading",
            "qpa-saorin",
        }:
            valid = _qpa_grading_row_is_valid(row, profile)
        elif outcome_kind == "qpa-syzygy-recurrence":
            valid = _qpa_syzygy_recurrence_row_is_valid(row, profile)
        elif outcome_kind in {"qpa-over-bound", "candidate"}:
            embedded_bound = _embedded_qpa_bound(row)
            expected_bound = (
                global_dimension_bound
                if global_dimension_bound is not None
                else embedded_bound
            )
            if expected_bound is None or embedded_bound != expected_bound:
                if diagnostics is not None:
                    diagnostics.append(
                        f"sparse row {row_index} has the wrong QPA bound"
                    )
                return False
            if outcome_kind == "qpa-over-bound":
                valid = _over_bound_verification_is_valid(
                    row,
                    profile,
                    global_dimension_bound=expected_bound,
                )
            else:
                valid = _candidate_certificate_is_valid(
                    row,
                    profile,
                    global_dimension_bound=expected_bound,
                )
                candidate_rows.append(row)
        else:
            if diagnostics is not None:
                diagnostics.append(
                    f"sparse row {row_index} has an unknown outcome kind"
                )
            return False
        if not valid:
            if diagnostics is not None:
                diagnostics.append(f"sparse row {row_index} certificate audit failed")
            return False

    decision = presentation.get("decision")
    candidate = presentation.get("candidate")
    if decision == "closed":
        return candidate is None and not candidate_rows
    if decision == "candidate":
        return bool(candidate_rows) and candidate == candidate_rows[0]
    return False


def _presentation_closure_is_valid(
    presentation: object,
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    on_progress: ProgressCallback | None = None,
    diagnostics: list[str] | None = None,
    orbit_audit_cache: _CompactOrbitAuditCache | None = None,
) -> bool:
    if not isinstance(presentation, dict):
        return False
    if presentation.get("schema") == PRESENTATION_SCHEMA:
        return (
            presentation.get("profile") == profile.id
            and presentation.get("decision") == "closed"
            and presentation.get("complete") is True
            and _presentation_v14_sparse_rows_are_valid(
                presentation,
                profile,
                global_dimension_bound=global_dimension_bound,
                on_progress=on_progress,
                diagnostics=diagnostics,
                orbit_audit_cache=orbit_audit_cache,
            )
        )
    orbits = presentation.get("orbits")
    qpa_rows = presentation.get("qpa_rows")
    theory_rows = presentation.get("theory_rows", [])
    counts = presentation.get("counts")
    schema = presentation.get("schema")
    recurrence_count = _syzygy_recurrence_row_count(theory_rows)
    return (
        schema in PRESENTATION_SCHEMAS
        and (
            schema
            in {
                PRIOR_PRESENTATION_SCHEMA,
                PRETAIL_PRESENTATION_SCHEMA,
                PREFIX_PRESENTATION_SCHEMA,
                HH0_PRESENTATION_SCHEMA,
                QUADRATIC_HH0_PRESENTATION_SCHEMA,
                QUARTIC_HH0_PRESENTATION_SCHEMA,
                TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
                GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                PRESENTATION_SCHEMA,
            }
            or recurrence_count == 0
        )
        and presentation.get("profile") == profile.id
        and presentation.get("decision") == "closed"
        and presentation.get("complete") is True
        and presentation.get("candidate") is None
        and isinstance(qpa_rows, list)
        and isinstance(theory_rows, list)
        and (
            schema
            not in {
                PRETAIL_PRESENTATION_SCHEMA,
                PREFIX_PRESENTATION_SCHEMA,
                HH0_PRESENTATION_SCHEMA,
                QUADRATIC_HH0_PRESENTATION_SCHEMA,
                QUARTIC_HH0_PRESENTATION_SCHEMA,
                TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
                GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                PRESENTATION_SCHEMA,
            }
            or _presentation_v4_orbits_are_valid(
                orbits,
                counts,
                profile,
            )
        )
        and (
            schema
            not in {
                PREFIX_PRESENTATION_SCHEMA,
                HH0_PRESENTATION_SCHEMA,
                QUADRATIC_HH0_PRESENTATION_SCHEMA,
                QUARTIC_HH0_PRESENTATION_SCHEMA,
                TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
                GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                PRESENTATION_SCHEMA,
            }
            or _presentation_v5_prefix_cover_is_valid(
                presentation,
                profile,
            )
        )
        and (
            schema
            not in {
                HH0_PRESENTATION_SCHEMA,
                QUADRATIC_HH0_PRESENTATION_SCHEMA,
                QUARTIC_HH0_PRESENTATION_SCHEMA,
                TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
                GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                PRESENTATION_SCHEMA,
            }
            or _presentation_v6_hh0_closures_are_valid(
                presentation,
                profile,
            )
        )
        and (
            (
                schema
                in {
                    GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                    PRESENTATION_SCHEMA,
                }
                and _presentation_v10_gauge_closures_are_valid(
                    presentation,
                    profile,
                )
            )
            or (
                schema
                not in {
                    GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
                    PRESENTATION_SCHEMA,
                }
                and _presentation_has_no_v10_gauge_fields(presentation)
            )
        )
        and _terminal_orbits_have_coverage_provenance(presentation)
        and all(
            _over_bound_verification_is_valid(
                row,
                profile,
                global_dimension_bound=global_dimension_bound,
            )
            for row in qpa_rows
        )
        and all(_theory_grading_row_is_valid(row, profile) for row in theory_rows)
        and isinstance(counts, dict)
        and counts.get("qpa_representatives") == len(qpa_rows)
        and counts.get("positive_grading_representatives", 0)
        == _positive_grading_row_count(theory_rows)
        and counts.get("saorin_guard_representatives", 0)
        == _saorin_guard_row_count(theory_rows)
        and counts.get("quadratic_top_socle_representatives", 0)
        == _quadratic_top_socle_row_count(theory_rows)
        and counts.get(
            "minimal_relation_socle_representatives",
            0,
        )
        == _minimal_relation_socle_row_count(theory_rows)
        and counts.get("syzygy_recurrence_representatives", 0) == recurrence_count
        and counts.get("filtered_isomorphism_classes")
        == len(qpa_rows) + len(theory_rows)
    )


def _presentation_cover_is_reusable(
    presentation: object,
    profile: RankTwoProfile,
    *,
    on_progress: ProgressCallback | None = None,
    orbit_audit_cache: _CompactOrbitAuditCache | None = None,
) -> bool:
    """Validate the bound-independent concrete quotient cover."""

    if not isinstance(presentation, dict):
        return False
    if presentation.get("schema") == PRESENTATION_SCHEMA:
        return (
            presentation.get("profile") == profile.id
            and presentation.get("decision") in {"closed", "candidate"}
            and presentation.get("complete") is True
            and _presentation_v14_sparse_rows_are_valid(
                presentation,
                profile,
                global_dimension_bound=None,
                on_progress=on_progress,
                orbit_audit_cache=orbit_audit_cache,
            )
        )
    orbits = presentation.get("orbits")
    qpa_rows = presentation.get("qpa_rows")
    theory_rows = presentation.get("theory_rows", [])
    counts = presentation.get("counts")
    schema = presentation.get("schema")
    if not (
        schema in PRESENTATION_SCHEMAS
        and presentation.get("profile") == profile.id
        and presentation.get("decision") in {"closed", "candidate"}
        and presentation.get("complete") is True
        and isinstance(orbits, list)
        and isinstance(qpa_rows, list)
        and isinstance(theory_rows, list)
        and isinstance(counts, dict)
    ):
        return False
    if (
        schema
        not in {
            PRIOR_PRESENTATION_SCHEMA,
            PRETAIL_PRESENTATION_SCHEMA,
            PREFIX_PRESENTATION_SCHEMA,
            HH0_PRESENTATION_SCHEMA,
            QUADRATIC_HH0_PRESENTATION_SCHEMA,
            QUARTIC_HH0_PRESENTATION_SCHEMA,
            TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
            GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
            PRESENTATION_SCHEMA,
        }
        and _syzygy_recurrence_row_count(theory_rows) != 0
    ):
        return False
    flattened = []
    flattened_theory = []
    for orbit in orbits:
        if not isinstance(orbit, dict) or not isinstance(orbit.get("qpa_rows"), list):
            return False
        flattened.extend(orbit["qpa_rows"])
        orbit_theory = orbit.get("theory_rows", [])
        if not isinstance(orbit_theory, list):
            return False
        flattened_theory.extend(orbit_theory)
    if (
        flattened != qpa_rows
        or flattened_theory != theory_rows
        or counts.get("qpa_representatives") != len(qpa_rows)
        or counts.get("positive_grading_representatives", 0)
        != _positive_grading_row_count(theory_rows)
        or counts.get("saorin_guard_representatives", 0)
        != _saorin_guard_row_count(theory_rows)
        or counts.get("quadratic_top_socle_representatives", 0)
        != _quadratic_top_socle_row_count(theory_rows)
        or counts.get(
            "minimal_relation_socle_representatives",
            0,
        )
        != _minimal_relation_socle_row_count(theory_rows)
        or counts.get("syzygy_recurrence_representatives", 0)
        != _syzygy_recurrence_row_count(theory_rows)
        or counts.get("filtered_isomorphism_classes")
        != len(qpa_rows) + len(theory_rows)
    ):
        return False
    if schema in {
        PRETAIL_PRESENTATION_SCHEMA,
        PREFIX_PRESENTATION_SCHEMA,
        HH0_PRESENTATION_SCHEMA,
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and not _presentation_v4_orbits_are_valid(
        orbits,
        counts,
        profile,
    ):
        return False
    if schema in {
        PREFIX_PRESENTATION_SCHEMA,
        HH0_PRESENTATION_SCHEMA,
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and not _presentation_v5_prefix_cover_is_valid(
        presentation,
        profile,
    ):
        return False
    if schema in {
        HH0_PRESENTATION_SCHEMA,
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and not _presentation_v6_hh0_closures_are_valid(
        presentation,
        profile,
    ):
        return False
    if schema in {
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and not _presentation_v10_gauge_closures_are_valid(
        presentation,
        profile,
    ):
        return False
    if schema not in {
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and not _presentation_has_no_v10_gauge_fields(presentation):
        return False
    if not _terminal_orbits_have_coverage_provenance(presentation):
        return False
    if not all(_theory_grading_row_is_valid(row, profile) for row in theory_rows):
        return False
    for row in qpa_rows:
        if not isinstance(row, dict):
            return False
        verification = row.get("verification")
        if not _verification_matches_profile(verification, profile):
            return False
        serialized_presentation = (
            verification.get("presentation") if isinstance(verification, dict) else None
        )
        if not isinstance(serialized_presentation, dict) or not isinstance(
            serialized_presentation.get("relations"),
            list,
        ):
            return False
    return True


def _reusable_cached_presentation(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    prior_results: tuple[tuple[int, dict[str, object]], ...],
    on_progress: ProgressCallback | None = None,
) -> tuple[int, dict[str, object]] | None:
    for source_bound, result in prior_results:
        if source_bound >= global_dimension_bound:
            continue
        try:
            result_profile = _parse_profile(
                result.get("profile"),
                context="shared-cache profile result",
            )
        except ValueError:
            continue
        presentation = result.get("presentation_qpa")
        if (
            result.get("schema") == PROFILE_RESULT_SCHEMA
            and result_profile == profile
            and result.get("global_dimension_bound") == source_bound
            and _presentation_cover_is_reusable(
                presentation,
                profile,
                on_progress=on_progress,
            )
        ):
            return source_bound, presentation
    return None


def _reusable_cached_candidate(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    prior_results: tuple[tuple[int, dict[str, object]], ...],
) -> tuple[int, dict[str, object]] | None:
    """Return a finite candidate whose known dimension fits the new bound."""

    for source_bound, result in prior_results:
        try:
            result_profile = _parse_profile(
                result.get("profile"),
                context="shared-cache candidate profile result",
            )
        except ValueError:
            continue
        presentation = result.get("presentation_qpa")
        route1 = result.get("route1")
        candidate = (
            presentation.get("candidate") if isinstance(presentation, dict) else None
        )
        verification = (
            candidate.get("verification") if isinstance(candidate, dict) else None
        )
        bounded = (
            verification.get("bounded_right_global_dimension")
            if isinstance(verification, dict)
            else None
        )
        known_dimension = (
            bounded.get("global_dimension") if isinstance(bounded, dict) else None
        )
        if (
            result.get("schema") == PROFILE_RESULT_SCHEMA
            and result_profile == profile
            and result.get("global_dimension_bound") == source_bound
            and isinstance(route1, dict)
            and route1.get("schema") == ROUTE1_SCHEMA
            and route1.get("profile") == profile.id
            and route1.get("decision") == "survives"
            and not _rank_two_profile_candidate_contradicts_theory(
                profile,
                candidate,
            )
            and _candidate_certificate_is_valid(
                candidate,
                profile,
                global_dimension_bound=source_bound,
            )
            and isinstance(known_dimension, int)
            and not isinstance(known_dimension, bool)
            and known_dimension <= global_dimension_bound
        ):
            return source_bound, candidate
    return None


def _validated_profile_artifact(
    row: object,
    profile: RankTwoProfile,
    *,
    run_dir: Path,
    global_dimension_bound: int,
    limits: CampaignLimits,
    stop_on_candidate: bool,
    artifact_payload: dict[str, object] | None = None,
    on_progress: ProgressCallback | None = None,
    diagnostics: list[str] | None = None,
) -> tuple[dict[str, object], bool] | None:
    """Validate a saved/new payload and return normalized operational metadata."""

    if not isinstance(row, dict) or not row.get("finished"):
        return None
    artifact = _profile_artifact_path(run_dir, profile)
    relative_artifact = str(artifact.relative_to(run_dir))
    if row.get("artifact") != relative_artifact or not artifact.exists():
        return None
    if artifact_payload is None:
        try:
            result = _read_json(artifact)
        except (OSError, ValueError, json.JSONDecodeError):
            return None
    else:
        result = artifact_payload
    try:
        result_profile = _parse_profile(
            result.get("profile"),
            context="profile artifact profile",
        )
    except ValueError:
        return None
    if (
        result.get("schema") != PROFILE_RESULT_SCHEMA
        or result_profile != profile
        or result.get("global_dimension_bound") != global_dimension_bound
        or result.get("outcome") not in PROFILE_OUTCOMES
        or row.get("outcome") != result.get("outcome")
    ):
        return None

    outcome = str(result["outcome"])
    route1 = result.get("route1")
    if outcome in {"candidate", "parked"} and not (
        isinstance(route1, dict)
        and route1.get("schema") == ROUTE1_SCHEMA
        and route1.get("profile") == profile.id
        and route1.get("decision") == "survives"
    ):
        # Numerical Route-1 restrictions can strengthen without becoming a
        # profile-only structural closure. Candidate and parked artifacts
        # therefore require the current numerical schema rather than merely
        # replaying their older presentation state.
        return None
    if outcome == "parked" and (
        _rank_two_profile_gldim_five_closes_profile(
            profile,
            global_dimension_bound=global_dimension_bound,
        )
        or _degree_one_simple_free_closes_profile(profile)
        or _unique_arrow_hh0_closes_profile(profile)
        or _quadratic_cubic_transversality_closes_profile(profile)
        or _cubic_quartic_contraction_closes_profile(profile)
        or _opposite_cubic_line_quartic_closes_profile(profile)
        or _opposite_cubic_line_saturation_closes_profile(profile)
        or _three_by_two_quartic_capacity_closes_profile(profile)
        or _saturated_quartic_hh0_closes_profile(profile)
        or _tensor_ceiling_cyclic_core_closes_profile(profile)
        or _nonsaturated_quartic_transition_closes_profile(profile)
        or _all_degree_line_child_closes_profile(profile)
        or _all_degree_tensor_saturation_gap_closes_profile(profile)
        or _backward_saturation_closes_profile(profile)
    ):
        # Requeue an old capped artifact now settled structurally;
        # completed closures remain reusable.
        return None
    presentation = result.get("presentation_qpa")
    orbit_audit_cache = _CompactOrbitAuditCache(artifact, profile)
    scan_complete = False
    candidate = None
    if outcome == "closed":
        route1 = result.get("route1")
        route1_closed = (
            _route1_closure_is_valid(
                route1,
                profile,
                global_dimension_bound=global_dimension_bound,
            )
            and presentation is None
        )
        presentation_closed = _presentation_closure_is_valid(
            presentation,
            profile,
            global_dimension_bound=global_dimension_bound,
            on_progress=on_progress,
            diagnostics=diagnostics,
            orbit_audit_cache=orbit_audit_cache,
        )
        if not (route1_closed or presentation_closed):
            return None
        scan_complete = True
    elif outcome == "candidate":
        if (
            not isinstance(presentation, dict)
            or presentation.get("schema") not in PRESENTATION_SCHEMAS
            or presentation.get("profile") != profile.id
            or presentation.get("decision") != "candidate"
            or not _candidate_certificate_is_valid(
                presentation.get("candidate"),
                profile,
                global_dimension_bound=global_dimension_bound,
            )
            or not isinstance(presentation.get("complete"), bool)
            or (
                presentation.get("schema") == PRESENTATION_SCHEMA
                and presentation.get("complete") is True
                and not _presentation_v14_sparse_rows_are_valid(
                    presentation,
                    profile,
                    global_dimension_bound=global_dimension_bound,
                    on_progress=on_progress,
                    diagnostics=diagnostics,
                    orbit_audit_cache=orbit_audit_cache,
                )
            )
        ):
            return None
        if _rank_two_profile_candidate_contradicts_theory(
            profile,
            presentation.get("candidate"),
        ):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts a canonical "
                "profile-specific global-dimension-five exclusion"
            )
        if _degree_one_simple_free_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 43's "
                "degree-one simple-free exclusion"
            )
        if _unique_arrow_hh0_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 45's "
                "unique-arrow determinant-minus-one exclusion"
            )
        if _quadratic_cubic_transversality_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 46's cubic-overlap bounds"
            )
        if _cubic_quartic_contraction_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claims 52 and 53's "
                "cubic-quartic contraction bound"
            )
        if _opposite_cubic_line_quartic_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 52's "
                "opposite-cubic-line quartic bound"
            )
        if _opposite_cubic_line_saturation_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 52's "
                "opposite-cubic-line saturation bound"
            )
        if _three_by_two_quartic_capacity_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 52's "
                "three-by-two quartic capacity bound"
            )
        if _saturated_quartic_hh0_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 51's "
                "saturated quartic obstruction"
            )
        if _tensor_ceiling_cyclic_core_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 51's "
                "tensor-ceiling cyclic-core transition"
            )
        if _nonsaturated_quartic_transition_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 51's "
                "nonsaturated quartic transition"
            )
        if _all_degree_line_child_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 53's "
                "all-degree line-child bound"
            )
        if _all_degree_tensor_saturation_gap_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claim 14's "
                "tensor saturation gap or two-step relay"
            )
        if _backward_saturation_closes_profile(profile):
            raise CampaignRunDirectoryError(
                "validated finite candidate contradicts Claims 14 and "
                "46's backward tensor-saturation bounds"
            )
        candidate = _checkpoint_candidate(
            profile,
            result,
            run_dir=run_dir,
            global_dimension_bound=global_dimension_bound,
        )
        residual_outcome = presentation.get("residual_outcome")
        if (
            not stop_on_candidate
            and presentation.get("complete") is not True
            and residual_outcome in {None, "stopped-after-candidate"}
        ):
            return None
        scan_complete = presentation.get("complete") is True
    elif outcome == "parked":
        if not limits.has_coverage_caps:
            return None
        if (
            not isinstance(presentation, dict)
            or presentation.get("schema") != PRESENTATION_SCHEMA
            or presentation.get("profile") != profile.id
            or presentation.get("decision") != "parked"
            or presentation.get("complete") is not False
            or not isinstance(presentation.get("parked_stage"), str)
            or not isinstance(presentation.get("parked_reason"), str)
        ):
            return None
    elif outcome == "error" and not isinstance(result.get("error"), str):
        return None
    operational_error = outcome == "error" or (
        isinstance(presentation, dict)
        and (
            isinstance(presentation.get("error"), str)
            or presentation.get("residual_outcome") == "error"
        )
    )
    normalized = {
        "finished": True,
        "outcome": outcome,
        "artifact": relative_artifact,
        "candidate": candidate,
        "operational_error": operational_error,
        "scan_complete": scan_complete,
        "validation_schema": PROFILE_CHECKPOINT_VALIDATION_SCHEMA,
    }
    reuse = result.get("reuse")
    if isinstance(reuse, dict) and isinstance(reuse.get("kind"), str):
        normalized["reuse"] = reuse
    return normalized, operational_error


@dataclass(frozen=True)
class _ProfileReconciliation:
    changed: bool
    trusted_closed: int
    deeply_validated: int
    requeued: int


def _trusted_closed_profile_row(
    row: object,
    profile: RankTwoProfile,
    *,
    run_dir: Path,
) -> bool:
    """Trust a normalized completed closure without rereading its artifact."""

    expected_artifact = str(
        _profile_artifact_path(run_dir, profile).relative_to(run_dir)
    )
    return (
        isinstance(row, dict)
        and _profile_artifact_path(run_dir, profile).is_file()
        and row.get("finished") is True
        and row.get("outcome") == "closed"
        and row.get("artifact") == expected_artifact
        and row.get("candidate") is None
        and row.get("operational_error") is False
        and row.get("scan_complete") is True
        and row.get("validation_schema")
        == PROFILE_CHECKPOINT_VALIDATION_SCHEMA
    )


def _reconcile_profile_rows(
    rows: dict[str, object],
    profiles: tuple[RankTwoProfile, ...],
    *,
    run_dir: Path,
    global_dimension_bound: int,
    limits: CampaignLimits,
    stop_on_candidate: bool,
    verify_checkpoints: bool,
    progress: ProgressCallback | None,
    dimension: int,
) -> _ProfileReconciliation:
    """Drop stale rows and automatically requeue operational failures."""

    changed = False
    trusted_closed = 0
    deeply_validated = 0
    requeued = 0
    expected = {profile.id: profile for profile in profiles}
    for profile_id in tuple(rows):
        if profile_id not in expected:
            del rows[profile_id]
            changed = True
            requeued += 1
    checkpoint_count = sum(profile.id in rows for profile in profiles)
    if verify_checkpoints and checkpoint_count:
        _emit_progress(
            progress,
            "checkpoint-audit-start",
            dimension=dimension,
            total=checkpoint_count,
        )
    audit_current = 0
    audit_stride = max(1, checkpoint_count // 500)
    for profile in profiles:
        profile_id = profile.id
        old = rows.get(profile_id)
        if old is None:
            continue
        if not verify_checkpoints and _trusted_closed_profile_row(
            old,
            profile,
            run_dir=run_dir,
        ):
            trusted_closed += 1
            continue
        deeply_validated += 1
        checked = _validated_profile_artifact(
            old,
            profile,
            run_dir=run_dir,
            global_dimension_bound=global_dimension_bound,
            limits=limits,
            stop_on_candidate=stop_on_candidate,
        )
        if checked is None:
            if profile_id in rows:
                del rows[profile_id]
                changed = True
                requeued += 1
        else:
            normalized, operational_error = checked
            if operational_error:
                del rows[profile_id]
                changed = True
                requeued += 1
            elif old != normalized:
                rows[profile_id] = normalized
                changed = True
        if verify_checkpoints:
            audit_current += 1
            if audit_current == checkpoint_count or audit_current % audit_stride == 0:
                _emit_progress(
                    progress,
                    "checkpoint-audit-progress",
                    dimension=dimension,
                    current=audit_current,
                    total=checkpoint_count,
                )
    if verify_checkpoints and checkpoint_count:
        _emit_progress(
            progress,
            "checkpoint-audit-complete",
            dimension=dimension,
            total=checkpoint_count,
        )
    return _ProfileReconciliation(
        changed=changed,
        trusted_closed=trusted_closed,
        deeply_validated=deeply_validated,
        requeued=requeued,
    )


def _import_exact_cached_profiles(
    rows: dict[str, object],
    profiles: tuple[RankTwoProfile, ...],
    *,
    cache: SharedCampaignCache | None,
    run_dir: Path,
    global_dimension_bound: int,
    limits: CampaignLimits,
    stop_on_candidate: bool,
) -> int:
    """Install validated same-bound profile results from another run."""

    if cache is None:
        return 0
    imported = 0
    for profile in profiles:
        if profile.id in rows:
            continue
        payload = cache.read_exact_profile_result(
            global_dimension_bound,
            profile,
        )
        if payload is None:
            continue
        payload["reuse"] = {
            "kind": "exact-profile-result",
            "source_global_dimension_bound": global_dimension_bound,
        }
        artifact = _profile_artifact_path(run_dir, profile)
        try:
            atomic_write_json(artifact, payload)
        except (TypeError, ValueError, RecursionError):
            continue
        provisional = {
            "finished": True,
            "outcome": payload.get("outcome"),
            "artifact": str(artifact.relative_to(run_dir)),
        }
        checked = _validated_profile_artifact(
            provisional,
            profile,
            run_dir=run_dir,
            global_dimension_bound=global_dimension_bound,
            limits=limits,
            stop_on_candidate=stop_on_candidate,
        )
        if checked is None:
            artifact.unlink(missing_ok=True)
            continue
        normalized, operational_error = checked
        if operational_error:
            artifact.unlink(missing_ok=True)
            continue
        rows[profile.id] = normalized
        imported += 1
    return imported


def _shared_cache_profile_result_kind(
    payload: dict[str, object],
) -> str | None:
    """Keep expensive reusable work; recompute cheaper exact profile gates."""

    if isinstance(payload.get("presentation_qpa"), dict):
        return PROFILE_RESULT_KIND_PRESENTATION
    route1 = payload.get("route1")
    if not isinstance(route1, dict):
        return None
    if any(
        isinstance(value, int) and not isinstance(value, bool) and value > 0
        for value in (
            route1.get("solver_calls"),
            route1.get("cross_check_calls"),
        )
    ):
        return PROFILE_RESULT_KIND_ROUTE1_BOUND
    return None


def _publish_profile_to_cache(
    cache: SharedCampaignCache | None,
    profile: RankTwoProfile,
    *,
    run_dir: Path,
    global_dimension_bound: int,
    row: dict[str, object],
    artifact_payload: dict[str, object] | None = None,
) -> None:
    """Publish one locally validated non-error result for later requests.

    A newly written result supplies ``artifact_payload`` to avoid rereading
    the same atomic file. Resume and audit callers leave it unset.
    """

    if cache is None or row.get("operational_error") is True:
        return
    if artifact_payload is None:
        artifact = _profile_artifact_path(run_dir, profile)
        try:
            payload = _read_json(artifact)
        except (OSError, ValueError, json.JSONDecodeError):
            return
    else:
        payload = artifact_payload
    kind = _shared_cache_profile_result_kind(payload)
    if kind is None:
        return
    cache.write_profile_result(
        global_dimension_bound,
        profile,
        payload,
        kind=kind,
    )


def _first_candidate(
    dimension_rows: dict[str, object],
) -> dict[str, object] | None:
    candidates = []
    for dimension in sorted(dimension_rows, key=int):
        state = dimension_rows[dimension]
        if not isinstance(state, dict):
            continue
        state_candidate = state.get("candidate")
        if isinstance(state_candidate, dict):
            candidates.append(state_candidate)
        profiles = state.get("profiles", {})
        if not isinstance(profiles, dict):
            continue
        for profile_id in sorted(profiles):
            row = profiles[profile_id]
            if (
                isinstance(row, dict)
                and row.get("outcome") == "candidate"
                and isinstance(row.get("candidate"), dict)
            ):
                candidates.append(row["candidate"])
    return candidates[0] if candidates else None


def _profile_scan_complete(
    *,
    census_complete: bool,
    profiles: tuple[RankTwoProfile, ...],
    rows: dict[str, object],
) -> bool:
    expected = {profile.id for profile in profiles}
    return (
        census_complete
        and set(rows) == expected
        and all(
            isinstance(rows[profile_id], dict)
            and rows[profile_id].get("scan_complete") is True
            for profile_id in expected
        )
    )


def _completed_closed_dimension_checkpoint_is_reusable(
    state: object,
    *,
    dimension: int,
    run_dir: Path,
) -> bool:
    """Recognize a runner-produced closed dimension from manifest metadata."""

    if not isinstance(state, dict):
        return False
    profile_count = state.get("profile_count")
    profiles = state.get("profiles")
    expected_outcomes = {} if profile_count == 0 else {"closed": profile_count}
    expected_census = Path(f"dimension-{dimension}") / "census.json"
    return (
        isinstance(profile_count, int)
        and not isinstance(profile_count, bool)
        and profile_count >= 0
        and isinstance(profiles, dict)
        and len(profiles) == profile_count
        and all(
            isinstance(profile_id, str)
            and isinstance(row, dict)
            and row.get("artifact")
            == str(
                Path(f"dimension-{dimension}")
                / "profiles"
                / f"{_artifact_name(profile_id)}.json"
            )
            and (run_dir / row["artifact"]).is_file()
            and row.get("finished") is True
            and row.get("outcome") == "closed"
            and row.get("candidate") is None
            and row.get("operational_error") is False
            and row.get("scan_complete") is True
            and row.get("validation_schema")
            == PROFILE_CHECKPOINT_VALIDATION_SCHEMA
            for profile_id, row in profiles.items()
        )
        and state.get("dimension") == dimension
        and state.get("finished") is True
        and state.get("outcome") == "closed"
        and state.get("method") == "generated-census-route1-presentations-qpa"
        and state.get("validation_schema")
        == DIMENSION_CHECKPOINT_VALIDATION_SCHEMA
        and state.get("census") == str(expected_census)
        and (run_dir / expected_census).is_file()
        and state.get("census_complete") is True
        and state.get("profile_scan_complete") is True
        and state.get("profile_outcomes") == expected_outcomes
        and state.get("candidate") is None
    )


def _profile_outcomes(rows: dict[str, object]) -> Counter:
    return Counter(
        row["outcome"]
        for row in rows.values()
        if isinstance(row, dict)
        and row.get("finished") is True
        and isinstance(row.get("outcome"), str)
    )


def _initial_manifest(
    request: CampaignRequest,
    limits: CampaignLimits,
    run_dir: Path,
    *,
    reuse_certified_frontier: bool,
) -> dict[str, object]:
    return {
        "schema": SCHEMA,
        "status": "running",
        "outcome": None,
        "request": request.to_dict(),
        "limits": limits.to_dict(),
        "reuse_certified_frontier": reuse_certified_frontier,
        "run_dir": str(run_dir),
        "dimensions": {},
        "candidate": None,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }


def _load_or_initialize(
    request: CampaignRequest,
    limits: CampaignLimits,
    run_dir: Path,
    *,
    reuse_certified_frontier: bool,
) -> dict[str, object]:
    manifest_path = run_dir / "manifest.json"
    if not manifest_path.exists():
        manifest = _initial_manifest(
            request,
            limits,
            run_dir,
            reuse_certified_frontier=reuse_certified_frontier,
        )
        atomic_write_json(manifest_path, manifest)
        return manifest
    try:
        manifest = _read_json(manifest_path)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        raise CampaignRunDirectoryError(
            f"cannot read run manifest {manifest_path}: {error}"
        ) from error
    if manifest.get("schema") != SCHEMA:
        raise CampaignRunDirectoryError(
            "run directory has an incompatible manifest schema"
        )
    expected = _initial_manifest(
        request,
        limits,
        run_dir,
        reuse_certified_frontier=reuse_certified_frontier,
    )
    for key in ("request", "limits", "reuse_certified_frontier"):
        if manifest.get(key) != expected[key]:
            raise CampaignRunDirectoryError(
                f"run directory was created with different {key}"
            )
    manifest["status"] = "running"
    manifest["outcome"] = None
    manifest["updated_unix"] = time.time()
    atomic_write_json(manifest_path, manifest)
    return manifest


def _write_reports(run_dir: Path, manifest: dict[str, object]) -> dict[str, object]:
    summary = build_summary(manifest)
    atomic_write_json(run_dir / "summary.json", summary)
    atomic_write_text(
        run_dir / "summary.md",
        markdown_summary(summary),
    )
    return summary


class _CampaignCheckpointWriter:
    """Batch large manifest/report rewrites while preserving safe boundaries."""

    def __init__(self, run_dir: Path) -> None:
        self._run_dir = run_dir
        self._manifest: dict[str, object] | None = None
        self._prepare: Callable[[], None] | None = None
        self._pending_profiles = 0
        self._last_flush = time.monotonic()

    def bind(self, manifest: dict[str, object]) -> None:
        self._manifest = manifest
        self._last_flush = time.monotonic()

    def set_prepare(self, prepare: Callable[[], None] | None) -> None:
        self._prepare = prepare

    def mark_interrupted(self) -> None:
        if self._manifest is not None and self._manifest.get("status") == "running":
            self._manifest["status"] = "interrupted"
            self._manifest["outcome"] = None

    def profile_completed(
        self,
        *,
        force: bool = False,
    ) -> dict[str, object] | None:
        self._pending_profiles += 1
        return self.flush(force=force)

    def flush(self, *, force: bool = False) -> dict[str, object] | None:
        manifest = self._manifest
        if manifest is None:
            return None
        elapsed = time.monotonic() - self._last_flush
        if (
            not force
            and self._pending_profiles < _PROFILE_CHECKPOINT_BATCH_SIZE
            and (
                self._pending_profiles == 0 or elapsed < _PROFILE_CHECKPOINT_MAX_SECONDS
            )
        ):
            return None
        if self._prepare is not None:
            self._prepare()
        manifest["updated_unix"] = time.time()
        atomic_write_json(self._run_dir / "manifest.json", manifest)
        summary = _write_reports(self._run_dir, manifest)
        self._pending_profiles = 0
        self._last_flush = time.monotonic()
        return summary


def _profile_result(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    limits: CampaignLimits,
    stop_on_candidate: bool,
    z3_solver: Z3FiltrationSolver | None = None,
    reusable_presentation: tuple[int, dict[str, object]] | None = None,
    reusable_candidate: tuple[int, dict[str, object]] | None = None,
    qpa_executor: Executor | None = None,
    qpa_workers: int = 1,
    on_progress: ProgressCallback | None = None,
    on_candidate: Callable[[dict[str, object]], None] | None = None,
) -> dict[str, object]:
    if (
        reusable_candidate is not None
        and _rank_two_profile_candidate_contradicts_theory(
            profile,
            reusable_candidate[1],
        )
    ):
        raise RuntimeError(
            "cached finite candidate contradicts a canonical "
            "profile-specific global-dimension-five exclusion"
        )
    if reusable_candidate is not None and _degree_one_simple_free_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 43's "
            "degree-one simple-free exclusion"
        )
    if reusable_candidate is not None and _unique_arrow_hh0_closes_profile(profile):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 45's unique-arrow "
            "determinant-minus-one exclusion"
        )
    if (
        reusable_candidate is not None
        and _quadratic_cubic_transversality_closes_profile(profile)
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 46's cubic-overlap bounds"
        )
    if reusable_candidate is not None and _cubic_quartic_contraction_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claims 52 and 53's "
            "cubic-quartic contraction bound"
        )
    if reusable_candidate is not None and _opposite_cubic_line_quartic_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 52's "
            "opposite-cubic-line quartic bound"
        )
    if (
        reusable_candidate is not None
        and _opposite_cubic_line_saturation_closes_profile(profile)
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 52's "
            "opposite-cubic-line saturation bound"
        )
    if reusable_candidate is not None and _three_by_two_quartic_capacity_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 52's "
            "three-by-two quartic capacity bound"
        )
    if reusable_candidate is not None and _saturated_quartic_hh0_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 51's "
            "saturated quartic obstruction"
        )
    if (
        reusable_candidate is not None
        and _tensor_ceiling_cyclic_core_closes_profile(profile)
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 51's "
            "tensor-ceiling cyclic-core transition"
        )
    if (
        reusable_candidate is not None
        and _nonsaturated_quartic_transition_closes_profile(profile)
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 51's "
            "nonsaturated quartic transition"
        )
    if reusable_candidate is not None and _all_degree_line_child_closes_profile(
        profile
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 53's all-degree line-child bound"
        )
    if (
        reusable_candidate is not None
        and _all_degree_tensor_saturation_gap_closes_profile(profile)
    ):
        raise RuntimeError(
            "cached finite candidate contradicts Claim 14's all-degree "
            "tensor saturation gap or two-step relay"
        )
    if reusable_candidate is not None and _backward_saturation_closes_profile(profile):
        raise RuntimeError(
            "cached finite candidate contradicts Claims 14 and 46's "
            "backward tensor-saturation bounds"
        )
    _emit_progress(
        on_progress,
        "stage",
        stage="route1",
        detail=f"terminal degrees through {global_dimension_bound}",
    )
    route1 = screen_profile_route1(
        profile,
        global_dimension_bound=global_dimension_bound,
        z3_solver=z3_solver,
    )
    if route1["decision"] == "closed":
        return {
            "schema": "cartan-campaign-profile-result-v1",
            "profile": profile.to_dict(),
            "global_dimension_bound": global_dimension_bound,
            "outcome": "closed",
            "closed_by": "route1",
            "route1": route1,
            "presentation_qpa": None,
        }
    from .presentations import (
        analyze_profile_presentations,
        reverify_cached_candidate,
        reverify_cached_presentation_cover,
    )

    if reusable_candidate is not None and stop_on_candidate:
        source_bound, cached_candidate = reusable_candidate
        concrete = reverify_cached_candidate(
            profile,
            cached_candidate=cached_candidate,
            source_global_dimension_bound=source_bound,
            global_dimension_bound=global_dimension_bound,
            on_progress=on_progress,
            on_candidate=on_candidate,
        )
        reuse = {
            "kind": "finite-candidate",
            "source_global_dimension_bound": source_bound,
        }
    elif reusable_presentation is None:
        concrete = analyze_profile_presentations(
            profile,
            global_dimension_bound=global_dimension_bound,
            limits=limits,
            stop_on_candidate=stop_on_candidate,
            qpa_executor=qpa_executor,
            qpa_workers=qpa_workers,
            on_progress=on_progress,
            on_candidate=on_candidate,
        )
        reuse = None
    else:
        source_bound, cached_presentation = reusable_presentation
        concrete = reverify_cached_presentation_cover(
            profile,
            cached_presentation=cached_presentation,
            source_global_dimension_bound=source_bound,
            global_dimension_bound=global_dimension_bound,
            stop_on_candidate=stop_on_candidate,
            qpa_executor=qpa_executor,
            qpa_workers=qpa_workers,
            on_progress=on_progress,
            on_candidate=on_candidate,
        )
        reuse = {
            "kind": "presentation-cover",
            "source_global_dimension_bound": source_bound,
        }
    result = {
        "schema": "cartan-campaign-profile-result-v1",
        "profile": profile.to_dict(),
        "global_dimension_bound": global_dimension_bound,
        "outcome": concrete["decision"],
        "closed_by": ("presentation-qpa" if concrete["decision"] == "closed" else None),
        "route1": route1,
        "presentation_qpa": concrete,
    }
    if reuse is not None:
        result["reuse"] = reuse
    return result


def run_campaign(
    request: CampaignRequest,
    *,
    run_dir: Path,
    limits: CampaignLimits | None = None,
    reuse_certified_frontier: bool = True,
    stop_on_candidate: bool = True,
    verify_checkpoints: bool = False,
    shared_cache_dir: Path | None = None,
    workers: int = 1,
    progress: ProgressCallback | None = None,
) -> dict[str, object]:
    """Run or resume the exact requested finite search envelope."""

    limits = limits or CampaignLimits()
    if not isinstance(workers, int) or isinstance(workers, bool) or workers <= 0:
        raise ValueError("workers must be a positive integer")
    run_dir = run_dir.resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    cache = None
    if shared_cache_dir is not None:
        cache = SharedCampaignCache(
            root=shared_cache_dir.resolve(),
            limits=limits,
        )
        try:
            cache.initialize()
        except ValueError as error:
            raise CampaignRunDirectoryError(str(error)) from error
    with RunLock(run_dir / ".run.lock"):
        checkpoint_writer = _CampaignCheckpointWriter(run_dir)

        def run_locked(executor: Executor | None) -> dict[str, object]:
            try:
                return _run_campaign_locked(
                    request,
                    run_dir=run_dir,
                    limits=limits,
                    reuse_certified_frontier=reuse_certified_frontier,
                    stop_on_candidate=stop_on_candidate,
                    verify_checkpoints=verify_checkpoints,
                    cache=cache,
                    qpa_executor=executor,
                    workers=workers,
                    progress=progress,
                    checkpoint_writer=checkpoint_writer,
                )
            except BaseException as error:
                checkpoint_writer.mark_interrupted()
                try:
                    checkpoint_writer.flush(force=True)
                except Exception as checkpoint_error:
                    error.add_note(
                        "failed to flush the campaign checkpoint while "
                        f"propagating {type(error).__name__}: "
                        f"{type(checkpoint_error).__name__}: {checkpoint_error}"
                    )
                raise

        if workers == 1:
            return run_locked(None)
        with ProcessPoolExecutor(
            max_workers=workers,
            mp_context=get_context("spawn"),
        ) as executor:
            return run_locked(executor)


def _run_campaign_locked(
    request: CampaignRequest,
    *,
    run_dir: Path,
    limits: CampaignLimits,
    reuse_certified_frontier: bool,
    stop_on_candidate: bool,
    verify_checkpoints: bool,
    cache: SharedCampaignCache | None,
    qpa_executor: Executor | None,
    workers: int,
    progress: ProgressCallback | None,
    checkpoint_writer: _CampaignCheckpointWriter,
) -> dict[str, object]:
    """Run with exclusive ownership of ``run_dir``."""

    manifest = _load_or_initialize(
        request,
        limits,
        run_dir,
        reuse_certified_frontier=reuse_certified_frontier,
    )
    checkpoint_writer.bind(manifest)
    manifest["shared_cache"] = (
        {"enabled": False} if cache is None else cache.description
    )
    manifest["execution"] = {
        "qpa_workers": workers,
        "qpa_parallelism": ("sequential" if workers == 1 else "spawned-process-pool"),
    }
    z3_solver = ExactRationalLPThenZ3FiltrationSolver()
    manifest["execution"]["route1_infeasibility_audit"] = z3_solver.label
    dimension_rows = manifest.get("dimensions")
    if not isinstance(dimension_rows, dict):
        raise CampaignRunDirectoryError("manifest dimension rows are malformed")
    manifest["candidate"] = None

    for dimension in range(
        request.min_dimension,
        request.max_dimension + 1,
    ):
        dimension_key = str(dimension)
        existing = dimension_rows.get(dimension_key)

        if reuse_certified_frontier:
            known = certified_closure(
                dimension=dimension,
                global_dimension_bound=request.global_dimension_bound,
            )
            if known is not None:
                dimension_rows[dimension_key] = {
                    "dimension": dimension,
                    "finished": True,
                    "outcome": "closed",
                    "method": "certified-frontier",
                    "detail": known["scope"],
                    "evidence": known,
                    "profile_count": 0,
                    "profile_outcomes": {},
                    "profiles": {},
                    "profile_scan_complete": True,
                }
                manifest["updated_unix"] = time.time()
                _progress_message(
                    progress,
                    f"D={dimension}: closed by {known['claim']}",
                )
                continue

        if (
            not verify_checkpoints
            and _completed_closed_dimension_checkpoint_is_reusable(
                existing,
                dimension=dimension,
                run_dir=run_dir,
            )
        ):
            profile_count = existing["profile_count"]
            _progress_message(
                progress,
                f"D={dimension}: reusing completed checkpoint "
                f"({profile_count} closed profiles; no artifact rescan)",
            )
            continue

        dimension_dir = run_dir / f"dimension-{dimension}"
        profile_dir = dimension_dir / "profiles"
        profile_dir.mkdir(parents=True, exist_ok=True)
        census_path = dimension_dir / "census.json"
        census_source = "run-checkpoint"
        census_operation = (
            "validating saved numerical census"
            if census_path.exists()
            else "loading or generating numerical census"
        )
        _emit_progress(
            progress,
            "operation-start",
            dimension=dimension,
            operation=census_operation,
        )
        if census_path.exists():
            try:
                census = _read_json(census_path)
                profiles = _validate_census(census, dimension=dimension)
            except (OSError, ValueError, json.JSONDecodeError) as error:
                raise CampaignRunDirectoryError(
                    f"cannot reuse census {census_path}: {error}"
                ) from error
        else:
            cached_census = cache.read_census(dimension) if cache is not None else None
            try:
                cached_profiles = (
                    _validate_census(cached_census, dimension=dimension)
                    if isinstance(cached_census, dict)
                    and cached_census.get("complete") is True
                    else None
                )
            except ValueError:
                cached_profiles = None
            if cached_profiles is not None:
                try:
                    atomic_write_json(census_path, cached_census)
                except (TypeError, ValueError, RecursionError):
                    cached_profiles = None
            if cached_profiles is not None:
                census = cached_census
                profiles = cached_profiles
                census_source = "shared-cache"
                _progress_message(
                    progress,
                    f"D={dimension}: reusing exact numerical census",
                )
            else:
                _progress_message(
                    progress,
                    f"D={dimension}: generating exact numerical census",
                )
                census = census_dimension(dimension, limits=limits)
                profiles = _validate_census(census, dimension=dimension)
                census_source = "generated"
                atomic_write_json(census_path, census)
        if (
            cache is not None
            and census.get("complete") is True
            and (
                census_source == "generated"
                or not cache.census_path(dimension).exists()
            )
        ):
            cache.write_census(dimension, census)
        _emit_progress(
            progress,
            "operation-complete",
            dimension=dimension,
            operation=census_operation,
            detail=census_source,
        )

        state = existing if isinstance(existing, dict) else {}
        profile_rows = state.get("profiles", {})
        if not isinstance(profile_rows, dict):
            raise CampaignRunDirectoryError("manifest profile rows are malformed")
        reconciliation = _reconcile_profile_rows(
            profile_rows,
            profiles,
            run_dir=run_dir,
            global_dimension_bound=request.global_dimension_bound,
            limits=limits,
            stop_on_candidate=stop_on_candidate,
            verify_checkpoints=verify_checkpoints,
            progress=progress,
            dimension=dimension,
        )
        if (
            reconciliation.trusted_closed
            or reconciliation.deeply_validated
            or reconciliation.requeued
        ):
            parts = []
            if reconciliation.trusted_closed:
                parts.append(
                    f"trusted {reconciliation.trusted_closed} completed "
                    "closure checkpoints"
                )
            if reconciliation.deeply_validated:
                parts.append(
                    f"deeply validated {reconciliation.deeply_validated} "
                    "nonclosed or untrusted checkpoints"
                )
            if reconciliation.requeued:
                parts.append(f"requeued {reconciliation.requeued}")
            _progress_message(progress, f"D={dimension}: " + "; ".join(parts))
        missing_profile_count = sum(
            profile.id not in profile_rows for profile in profiles
        )
        imported_profile_count = 0
        if cache is not None and missing_profile_count:
            cache_operation = (
                "checking shared cache for "
                f"{missing_profile_count} missing profile checkpoints"
            )
            _emit_progress(
                progress,
                "operation-start",
                dimension=dimension,
                operation=cache_operation,
            )
            imported_profile_count = _import_exact_cached_profiles(
                profile_rows,
                profiles,
                cache=cache,
                run_dir=run_dir,
                global_dimension_bound=request.global_dimension_bound,
                limits=limits,
                stop_on_candidate=stop_on_candidate,
            )
            _emit_progress(
                progress,
                "operation-complete",
                dimension=dimension,
                operation=cache_operation,
                detail=f"{imported_profile_count} reused",
            )
        if imported_profile_count:
            _progress_message(
                progress,
                f"D={dimension}: reused {imported_profile_count} exact profile "
                f"result{'s' if imported_profile_count != 1 else ''}",
            )
        checkpointed_candidate = _first_checkpointed_candidate(
            profiles,
            run_dir=run_dir,
            global_dimension_bound=request.global_dimension_bound,
        )
        state.pop("validation_schema", None)
        state.update(
            {
                "dimension": dimension,
                "finished": False,
                "outcome": None,
                "method": "generated-census-route1-presentations-qpa",
                "census": str(census_path.relative_to(run_dir)),
                "census_source": census_source,
                "census_complete": bool(census["complete"]),
                "profile_count": len(profiles),
                "profiles": profile_rows,
                "candidate": checkpointed_candidate,
                "profile_outcomes": dict(
                    sorted(_profile_outcomes(profile_rows).items())
                ),
                "profile_scan_complete": _profile_scan_complete(
                    census_complete=bool(census["complete"]),
                    profiles=profiles,
                    rows=profile_rows,
                ),
            }
        )
        dimension_rows[dimension_key] = state

        def prepare_dimension_checkpoint() -> None:
            state["profiles"] = profile_rows
            state["profile_outcomes"] = dict(
                sorted(_profile_outcomes(profile_rows).items())
            )
            state["profile_scan_complete"] = _profile_scan_complete(
                census_complete=bool(census["complete"]),
                profiles=profiles,
                rows=profile_rows,
            )

        checkpoint_writer.set_prepare(prepare_dimension_checkpoint)
        checkpoint_writer.flush(force=True)
        _emit_progress(
            progress,
            "dimension",
            dimension=dimension,
            total=len(profiles),
            initial=sum(
                isinstance(row, dict) and row.get("finished") is True
                for row in profile_rows.values()
            ),
        )

        found_candidate = checkpointed_candidate or next(
            (
                row["candidate"]
                for profile_id in sorted(profile_rows)
                if isinstance((row := profile_rows[profile_id]), dict)
                and row.get("outcome") == "candidate"
                and isinstance(row.get("candidate"), dict)
            ),
            None,
        )
        if found_candidate is not None and manifest["candidate"] is None:
            manifest["candidate"] = found_candidate

        for ordinal, profile in enumerate(profiles, start=1):
            old_row = profile_rows.get(profile.id)
            if isinstance(old_row, dict) and old_row.get("finished"):
                if old_row.get("outcome") == "candidate":
                    found_candidate = old_row.get("candidate")
                    if manifest["candidate"] is None:
                        manifest["candidate"] = found_candidate
                    if stop_on_candidate:
                        break
                continue
            artifact = _profile_artifact_path(run_dir, profile)
            profile_started = time.perf_counter()
            _emit_progress(
                progress,
                "profile-start",
                dimension=dimension,
                profile=profile.id,
                ordinal=ordinal,
                total=len(profiles),
            )

            def checkpoint_discovered_candidate(
                candidate_certificate: dict[str, object],
            ) -> None:
                nonlocal found_candidate
                record = _checkpoint_candidate_certificate(
                    profile,
                    candidate_certificate,
                    run_dir=run_dir,
                    global_dimension_bound=request.global_dimension_bound,
                )
                found_candidate = record
                state["candidate"] = record
                if manifest["candidate"] is None:
                    manifest["candidate"] = record
                checkpoint_writer.flush(force=True)

            prior_results = (
                cache.prior_presentation_results(
                    profile,
                    excluding_bound=request.global_dimension_bound,
                )
                if cache is not None
                else ()
            )
            reusable_candidate = (
                _reusable_cached_candidate(
                    profile,
                    global_dimension_bound=request.global_dimension_bound,
                    prior_results=prior_results,
                )
                if stop_on_candidate
                else None
            )
            reusable_presentation = (
                None
                if reusable_candidate is not None
                else _reusable_cached_presentation(
                    profile,
                    global_dimension_bound=request.global_dimension_bound,
                    prior_results=prior_results,
                    on_progress=progress,
                )
            )
            if reusable_candidate is not None:
                _progress_message(
                    progress,
                    "  reusing finite candidate from "
                    f"G<={reusable_candidate[0]}; rechecking it in QPA",
                )
            elif reusable_presentation is not None:
                _progress_message(
                    progress,
                    "  reusing presentation cover from "
                    f"G<={reusable_presentation[0]}; recomputing Route 1 and QPA",
                )
            try:
                profile_kwargs = {
                    "global_dimension_bound": request.global_dimension_bound,
                    "limits": limits,
                    "stop_on_candidate": stop_on_candidate,
                    "z3_solver": z3_solver,
                    "on_candidate": checkpoint_discovered_candidate,
                }
                if reusable_presentation is not None:
                    profile_kwargs["reusable_presentation"] = reusable_presentation
                if reusable_candidate is not None:
                    profile_kwargs["reusable_candidate"] = reusable_candidate
                if qpa_executor is not None:
                    profile_kwargs["qpa_executor"] = qpa_executor
                    profile_kwargs["qpa_workers"] = workers
                if progress is not None:
                    profile_kwargs["on_progress"] = progress
                result = _profile_result(profile, **profile_kwargs)
                if (
                    isinstance(result, dict)
                    and result.get("outcome") == "parked"
                    and not limits.has_coverage_caps
                ):
                    raise RuntimeError(
                        "an exhaustive profile scan returned an incomplete "
                        "parked result without any explicit coverage cap"
                    )
            except Exception as error:  # operational failure is retryable
                result = {
                    "schema": PROFILE_RESULT_SCHEMA,
                    "profile": profile.to_dict(),
                    "global_dimension_bound": (request.global_dimension_bound),
                    "outcome": "error",
                    "error": f"{type(error).__name__}: {error}",
                    "traceback": traceback.format_exc(),
                }
            try:
                atomic_write_json(artifact, result)
            except (TypeError, ValueError) as error:
                result = {
                    "schema": PROFILE_RESULT_SCHEMA,
                    "profile": profile.to_dict(),
                    "global_dimension_bound": request.global_dimension_bound,
                    "outcome": "error",
                    "error": (
                        "internal profile result was not JSON-compatible: "
                        f"{type(error).__name__}: {error}"
                    ),
                }
                atomic_write_json(artifact, result)

            outcome = result.get("outcome") if isinstance(result, dict) else None
            provisional = {
                "finished": True,
                "outcome": outcome,
                "artifact": str(artifact.relative_to(run_dir)),
            }
            validation_diagnostics: list[str] = []
            checked = _validated_profile_artifact(
                provisional,
                profile,
                run_dir=run_dir,
                global_dimension_bound=request.global_dimension_bound,
                limits=limits,
                stop_on_candidate=stop_on_candidate,
                artifact_payload=(result if isinstance(result, dict) else None),
                on_progress=progress,
                diagnostics=validation_diagnostics,
            )
            if checked is None:
                invalid_artifact = _preserve_invalid_profile_artifact(
                    artifact,
                    run_dir=run_dir,
                )
                result = {
                    "schema": PROFILE_RESULT_SCHEMA,
                    "profile": profile.to_dict(),
                    "global_dimension_bound": request.global_dimension_bound,
                    "outcome": "error",
                    "error": "internal profile result failed artifact validation",
                    "invalid_artifact": invalid_artifact,
                    "validation_diagnostics": (
                        validation_diagnostics
                        or ["profile result normalization failed"]
                    ),
                }
                atomic_write_json(artifact, result)
                provisional["outcome"] = "error"
                checked = _validated_profile_artifact(
                    provisional,
                    profile,
                    run_dir=run_dir,
                    global_dimension_bound=request.global_dimension_bound,
                    limits=limits,
                    stop_on_candidate=stop_on_candidate,
                    artifact_payload=result,
                )
                if checked is None:
                    raise RuntimeError(
                        "failed to construct a valid operational-error artifact"
                    )
            normalized, operational_error = checked
            profile_rows[profile.id] = normalized
            candidate = normalized.get("candidate")
            if isinstance(candidate, dict):
                found_candidate = candidate
                state["candidate"] = candidate
                if manifest["candidate"] is None:
                    manifest["candidate"] = candidate
            _publish_profile_to_cache(
                cache,
                profile,
                run_dir=run_dir,
                global_dimension_bound=request.global_dimension_bound,
                row=normalized,
                artifact_payload=result,
            )
            checkpoint_writer.profile_completed(
                force=operational_error or isinstance(candidate, dict),
            )
            _emit_progress(
                progress,
                "profile-complete",
                profile=profile.id,
                outcome=normalized.get("outcome"),
                seconds=time.perf_counter() - profile_started,
            )
            if operational_error:
                raise CampaignOperationalError(
                    f"profile {profile.id} failed operationally; details are "
                    f"checkpointed in {artifact}. Repeat the same command to retry."
                )
            if found_candidate is not None and stop_on_candidate:
                break

        profile_outcomes = _profile_outcomes(profile_rows)
        profile_scan_complete = _profile_scan_complete(
            census_complete=bool(census["complete"]),
            profiles=profiles,
            rows=profile_rows,
        )
        if found_candidate is not None:
            outcome = "candidate"
            detail = "QPA verified a determinant-minus-one quotient within bound"
            if not profile_scan_complete:
                if stop_on_candidate:
                    detail += "; the remaining scan stopped at the first candidate"
                elif profile_outcomes["error"]:
                    detail += "; the residual scan contains an operational error"
                else:
                    detail += (
                        "; the residual scan hit an explicitly configured coverage cap"
                    )
        elif (
            census["complete"]
            and profile_scan_complete
            and profile_outcomes["closed"] == len(profiles)
        ):
            outcome = "closed"
            detail = "every exact numerical profile is closed"
        else:
            outcome = "parked"
            detail = (
                "the census or at least one surviving concrete profile is "
                "incomplete; inspect its artifact"
            )
        state.update(
            {
                "finished": True,
                "outcome": outcome,
                "detail": detail,
                "profile_outcomes": dict(sorted(profile_outcomes.items())),
                "profile_scan_complete": profile_scan_complete,
                "candidate": found_candidate,
            }
        )
        if outcome == "closed":
            state["validation_schema"] = (
                DIMENSION_CHECKPOINT_VALIDATION_SCHEMA
            )
        else:
            state.pop("validation_schema", None)
        manifest["candidate"] = _first_candidate(dimension_rows)
        checkpoint_writer.flush(force=True)
        checkpoint_writer.set_prepare(None)
        _emit_progress(
            progress,
            "dimension-complete",
            dimension=dimension,
            outcome=outcome,
        )
        if outcome == "candidate" and stop_on_candidate:
            break

    requested_dimensions = tuple(
        str(dimension)
        for dimension in range(
            request.min_dimension,
            request.max_dimension + 1,
        )
    )
    rows = [dimension_rows.get(dimension) for dimension in requested_dimensions]
    if any(isinstance(row, dict) and row.get("outcome") == "candidate" for row in rows):
        outcome = "candidate"
    elif all(
        isinstance(row, dict) and row.get("finished") and row.get("outcome") == "closed"
        for row in rows
    ):
        outcome = "closed"
    else:
        outcome = "parked"
    manifest["outcome"] = outcome
    manifest["status"] = "finished"
    summary = checkpoint_writer.flush(force=True)
    if summary is None:
        raise RuntimeError("campaign checkpoint writer is not initialized")
    _emit_progress(progress, "campaign-complete", outcome=outcome)
    return summary


def campaign_status(run_dir: Path) -> dict[str, object]:
    resolved = run_dir.resolve()
    manifest = _read_json(resolved / "manifest.json")
    if manifest.get("schema") != SCHEMA:
        raise CampaignRunDirectoryError(
            "run directory has an incompatible manifest schema"
        )
    lock_path = resolved / ".run.lock"
    lock_active = False
    if lock_path.exists():
        with lock_path.open("r") as stream:
            try:
                fcntl.flock(
                    stream.fileno(),
                    fcntl.LOCK_SH | fcntl.LOCK_NB,
                )
            except BlockingIOError:
                lock_active = True
            else:
                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
    snapshot = dict(manifest)
    if lock_active:
        snapshot["status"] = "running"
        snapshot["outcome"] = None
    elif manifest.get("status") == "running":
        snapshot["status"] = "interrupted"
        snapshot["outcome"] = None
    return build_summary(snapshot)
