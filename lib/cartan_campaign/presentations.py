"""Exact GF(2) realization, deduplication, and bounded-QPA funnel."""

from __future__ import annotations

import copy
import time
from concurrent.futures import Executor, as_completed
from dataclasses import asdict, dataclass
from typing import Callable, Sequence

from lib.cartan_rank_two.candidate_verifier import (
    CartanCandidateVerificationError,
    GF2BipartiteGradingClosureVerification,
    GF2BipartiteSyzygyRecurrenceClosureVerification,
    harvest_gf2_bipartite_cartan_module_templates,
    replay_gf2_bipartite_cartan_module_templates,
    verify_gf2_bipartite_cartan_candidate,
)
from lib.cartan_rank_two.filtered import (
    gf2_component_quadratic_top_socle_certificate,
    gf2_component_relation_socle_recurrence_certificate,
    gf2_component_relation_socle_recurrence_from_exact_ideal,
)
from lib.cartan_rank_two.filtered_family import (
    gf2_complete_linear_family_relation_socle_certificate,
    gf2_filtered_family_relation_socle_certificate,
)
from lib.cartan_rank_two.filtered_tail_action import (
    filtered_ideal_action_components,
    filtered_ideal_class_space,
    gf2_filtered_arrow_action_generators,
)
from lib.cartan_rank_two.commutators import (
    gf2_bipartite_affine_ideal_hh0_screen,
    gf2_bipartite_affine_ideal_hh0_universal_certificate,
    gf2_bipartite_quadratic_hh0_certificate,
    gf2_bipartite_quartic_hh0_prefix_certificate,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    StagewiseFlatTailCensusWorkLimitExceeded,
    filtered_ideal_row_templates,
    gf2_same_parity_tail_slot_count,
    gf2_same_parity_tail_slots,
    gf2_single_jump_gauge_transitivity_certificate,
    stagewise_flat_tail_census,
)
from lib.cartan_rank_two.flag_orbits import (
    GF2BipartiteFlagOrbit,
    GF2BipartiteOrdinaryStageWorkLimitExceeded,
    GF2BipartiteTargetAwareQuadraticWorkLimitExceeded,
    GF2BipartiteTargetAwareQuadraticWorkLimits,
    GF2FlagOrbitProgressEvent,
    gf2_bipartite_arrow_change_order,
    gf2_bipartite_flag_orbit_stage,
    gf2_bipartite_quadratic_transverse_pair_counts,
    gf2_bipartite_target_aware_quadratic_flag_orbit_stage,
    gf2_bipartite_transverse_quadratic_flag_orbit_stage,
    gf2_initial_bipartite_flag_orbit,
)
from lib.cartan_rank_two.flags import (
    gf2_minimal_bipartite_relation_dimensions,
    gf2_minimal_bipartite_relation_layers,
    gf2_universal_bipartite_next_dimensions,
    serialize_bipartite_signature,
)
from lib.cartan_rank_two.gf2 import gf2_subspace_count
from lib.cartan_rank_two.gradings import (
    gf2_component_positive_grading_certificate,
)
from lib.cartan_rank_two.module_cycles import GF2ModuleRecurrenceTemplate
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_relation_components,
    gf2_prepare_multi_filtered_relation_encoder,
)
from lib.cartan_rank_two.relation_capacity import (
    rank_two_partial_relation_valuation_capacity_certificate,
)

from .automatic_recurrence import automatic_gf2_line_omega2_recurrence
from .census import RankTwoProfile
from .known import certified_presentation_orbit_closure
from .models import (
    CampaignLimits,
    GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
    PRESENTATION_SCHEMA,
    QUADRATIC_HH0_PRESENTATION_SCHEMA,
    QUARTIC_HH0_PRESENTATION_SCHEMA,
    TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
)
from .progress import ProgressCallback


QPA_TEMPLATE_BATCH_REPRESENTATIVES = 128
QPA_TEMPLATE_HARVESTS_PER_GROUP = 4
QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS = 3
QPA_PROFILE_TEMPLATE_BANK_SIZE = 4
QPA_PROFILE_TEMPLATE_MINIMUM_HITS = 2
QPA_TEMPLATE_HARVEST_POLICY = "residual-amortization-v1"
QPA_TEMPLATE_ALWAYS_HARVEST_CONTROL = "always-harvest-control-v1"
REPRESENTATIVE_SCREEN_PILOT_POLICY = "fixed-even-strong-dominance-v1"
REPRESENTATIVE_SCREEN_PILOT_SIZE = 64
REPRESENTATIVE_SCREEN_PILOT_MINIMUM_CLASSES = 4096


def _representative_screen_pilot_indices(
    representative_count: int,
) -> tuple[int, ...]:
    """Return a deterministic even pilot for a large representative family."""

    if representative_count < REPRESENTATIVE_SCREEN_PILOT_MINIMUM_CLASSES:
        return ()
    size = min(REPRESENTATIVE_SCREEN_PILOT_SIZE, representative_count)
    if size == 1:
        return (0,)
    return tuple(
        index * (representative_count - 1) // (size - 1) for index in range(size)
    )


def _pilot_prefers_relation_first(
    *,
    pilot_size: int,
    grading_or_quadratic_closures: int,
    relation_socle_closures: int,
) -> bool:
    """Use relation first only after strong deterministic pilot dominance."""

    return (
        pilot_size > 0
        and relation_socle_closures * 4 >= pilot_size * 3
        and relation_socle_closures >= 4 * grading_or_quadratic_closures
    )


def _run_ordered_representative_screens(
    record: dict[str, object],
    *,
    relation_first: bool,
    run_grading_and_quadratic: Callable[[dict[str, object]], None],
    run_relation_socle: Callable[[dict[str, object]], None],
) -> str | None:
    """Run the exact representative screens in the selected short-circuit order."""

    if relation_first:
        run_relation_socle(record)
        if bool(record["relation_socle_closes"]):
            return "relation-socle"
        run_grading_and_quadratic(record)
        if bool(record["grading_or_quadratic_closes"]):
            return "grading-quadratic"
        return None

    run_grading_and_quadratic(record)
    if bool(record["grading_or_quadratic_closes"]):
        return "grading-quadratic"
    run_relation_socle(record)
    if bool(record["relation_socle_closes"]):
        return "relation-socle"
    return None


_PRE_QPA_SCREEN_CLOSURES = (
    "positive-grading",
    "quadratic-top-socle",
    "minimal-relation-simple-summand",
)


def _new_pre_qpa_screen_cover(
    *,
    representative_count: int,
    scheduler: dict[str, object] | None,
) -> dict[str, object]:
    """Start one compact exact cover summary for defining-section screens."""

    return {
        "schema": "gf2-bipartite-pre-qpa-screen-cover-v1",
        "scheduler": scheduler,
        "representative_count": representative_count,
        "closed_representatives": 0,
        "residual_representatives": 0,
        "equal_ideal_classes": 0,
        "closed_equal_ideal_classes": 0,
        "residual_equal_ideal_classes": 0,
        "flat_tail_assignments": 0,
        "closed_flat_tail_assignments": 0,
        "residual_flat_tail_assignments": 0,
        "closures": {
            closure: {
                "representatives": 0,
                "equal_ideal_classes": 0,
                "flat_tail_assignments": 0,
            }
            for closure in _PRE_QPA_SCREEN_CLOSURES
        },
    }


def _record_pre_qpa_screen_closure(
    cover: dict[str, object],
    *,
    closure: str,
    equal_ideal_classes: int,
    flat_tail_assignments: int,
) -> None:
    """Add one exact representative weight without retaining its certificate."""

    closures = cover["closures"]
    if not isinstance(closures, dict) or closure not in closures:
        raise RuntimeError("unknown compact pre-QPA screen closure")
    row = closures[closure]
    if not isinstance(row, dict):
        raise RuntimeError("malformed compact pre-QPA screen cover")
    row["representatives"] = int(row["representatives"]) + 1
    row["equal_ideal_classes"] = int(row["equal_ideal_classes"]) + equal_ideal_classes
    row["flat_tail_assignments"] = (
        int(row["flat_tail_assignments"]) + flat_tail_assignments
    )
    cover["closed_representatives"] = int(cover["closed_representatives"]) + 1
    cover["closed_equal_ideal_classes"] = (
        int(cover["closed_equal_ideal_classes"]) + equal_ideal_classes
    )
    cover["closed_flat_tail_assignments"] = (
        int(cover["closed_flat_tail_assignments"]) + flat_tail_assignments
    )


def _finish_pre_qpa_screen_cover(
    cover: dict[str, object],
    *,
    residual_representatives: int,
    residual_equal_ideal_classes: int,
    residual_flat_tail_assignments: int,
    equal_ideal_classes: int,
    flat_tail_assignments: int,
) -> None:
    """Finish and audit the exact compact representative partition."""

    if cover.get("schema") != "gf2-bipartite-pre-qpa-screen-cover-v1":
        raise RuntimeError("unknown compact pre-QPA screen-cover schema")
    cover["residual_representatives"] = residual_representatives
    cover["residual_equal_ideal_classes"] = residual_equal_ideal_classes
    cover["residual_flat_tail_assignments"] = residual_flat_tail_assignments
    cover["equal_ideal_classes"] = equal_ideal_classes
    cover["flat_tail_assignments"] = flat_tail_assignments

    representative_count = int(cover["representative_count"])
    closed_representatives = int(cover["closed_representatives"])
    if closed_representatives + residual_representatives != representative_count:
        raise RuntimeError(
            "compact pre-QPA cover does not reconstruct the representative count"
        )
    if (
        int(cover["closed_equal_ideal_classes"]) + residual_equal_ideal_classes
        != equal_ideal_classes
    ):
        raise RuntimeError(
            "compact pre-QPA cover does not reconstruct the equality-class count"
        )
    if (
        int(cover["closed_flat_tail_assignments"]) + residual_flat_tail_assignments
        != flat_tail_assignments
    ):
        raise RuntimeError(
            "compact pre-QPA cover does not reconstruct the flat-tail count"
        )

    closures = cover["closures"]
    if not isinstance(closures, dict):
        raise RuntimeError("malformed compact pre-QPA closure counters")
    if (
        sum(int(closures[name]["representatives"]) for name in closures)
        != closed_representatives
    ):
        raise RuntimeError(
            "compact pre-QPA closure counters do not reconstruct closed representatives"
        )
    if sum(int(closures[name]["equal_ideal_classes"]) for name in closures) != int(
        cover["closed_equal_ideal_classes"]
    ):
        raise RuntimeError(
            "compact pre-QPA closure counters do not reconstruct equality classes"
        )
    if sum(int(closures[name]["flat_tail_assignments"]) for name in closures) != int(
        cover["closed_flat_tail_assignments"]
    ):
        raise RuntimeError(
            "compact pre-QPA closure counters do not reconstruct flat tails"
        )

    scheduler = cover.get("scheduler")
    if representative_count:
        if (
            not isinstance(scheduler, dict)
            or scheduler.get("representative_count") != representative_count
            or not isinstance(scheduler.get("policy"), str)
            or not isinstance(scheduler.get("order"), str)
        ):
            raise RuntimeError(
                "compact pre-QPA cover is missing its exact scheduler policy"
            )
    elif scheduler is not None:
        if (
            not isinstance(scheduler, dict)
            or scheduler.get("representative_count") != 0
        ):
            raise RuntimeError(
                "empty compact pre-QPA cover has an inconsistent scheduler"
            )


def _emit_progress(
    callback: ProgressCallback | None,
    *,
    stage: str,
    current: int | None = None,
    total: int | None = None,
    detail: str | None = None,
) -> None:
    if callback is None:
        return
    event: dict[str, object] = {
        "kind": "stage",
        "stage": stage,
    }
    if current is not None:
        event["current"] = current
    if total is not None:
        event["total"] = total
    if detail is not None:
        event["detail"] = detail
    callback(event)


def _forward_flag_orbit_progress(
    callback: ProgressCallback | None,
    event: GF2FlagOrbitProgressEvent,
    *,
    degree: int,
) -> None:
    """Adapt campaign-independent flag events to the owner-facing renderer."""

    detail_parts = [f"degree {degree}"]
    detail_parts.extend(
        f"{key.replace('_', ' ')}={value}"
        for key, value in event.detail.items()
        if value is not None
    )
    _emit_progress(
        callback,
        stage=f"flag-orbits:{event.phase}",
        current=event.current,
        total=event.total,
        detail="; ".join(detail_parts),
    )


class _FlagOrbitProgressForwarder:
    """Rate-limit fine orbit events before terminal and file-log rendering."""

    _MIN_INTERVAL_SECONDS = 0.5

    def __init__(
        self,
        callback: ProgressCallback,
        *,
        degree: int,
    ) -> None:
        self._callback = callback
        self._degree = degree
        self._last_sent: float | None = None
        self._pending: GF2FlagOrbitProgressEvent | None = None

    def __call__(self, event: GF2FlagOrbitProgressEvent) -> None:
        self._pending = event
        now = time.monotonic()
        if (
            self._last_sent is None
            or now - self._last_sent >= self._MIN_INTERVAL_SECONDS
        ):
            self._flush(now)

    def flush(self) -> None:
        """Forward the newest pending event, including stage completion."""

        self._flush(time.monotonic())

    def _flush(self, now: float) -> None:
        event = self._pending
        if event is None:
            return
        _forward_flag_orbit_progress(
            self._callback,
            event,
            degree=self._degree,
        )
        self._pending = None
        self._last_sent = now


def _verify_qpa_task(payload: dict[str, object]) -> dict[str, object]:
    """Process-safe QPA boundary returning JSON-compatible data only."""

    started = time.perf_counter()
    try:
        verification = verify_gf2_bipartite_cartan_candidate(
            arrow_counts=payload["arrows"],
            relations=payload["relations"],
            expected_repository_cartan=payload["cartan"],
            bound=payload["bound"],
            allow_reduced_grading_closure=True,
            allow_coordinate_module_cycle_closure=True,
            allow_syzygy_recurrence_closure=True,
            allow_residual_full_syzygy_recurrence_closure=True,
        )
    except CartanCandidateVerificationError as error:
        return {
            "error": str(error),
            "seconds": time.perf_counter() - started,
        }
    if isinstance(
        verification,
        (
            GF2BipartiteGradingClosureVerification,
            GF2BipartiteSyzygyRecurrenceClosureVerification,
        ),
    ):
        return {
            "theory_verification": verification.to_dict(),
            "seconds": time.perf_counter() - started,
        }
    return {
        "verification": verification.to_dict(),
        "passes_candidate_checks": verification.passes_candidate_checks,
        "seconds": time.perf_counter() - started,
    }


def _harvest_qpa_module_template_task(
    payload: dict[str, object],
) -> dict[str, object]:
    """Process-safe bounded source discovery with an exact source test."""

    started = time.perf_counter()
    try:
        closure, harvest = harvest_gf2_bipartite_cartan_module_templates(
            arrow_counts=payload["arrows"],
            relations=payload["relations"],
            expected_repository_cartan=payload["cartan"],
            allow_reduced_grading_closure=False,
        )
    except (CartanCandidateVerificationError, ValueError) as error:
        return {
            "error": str(error),
            "seconds": time.perf_counter() - started,
        }
    result: dict[str, object] = {
        "residual": closure is None,
        "templates": (
            []
            if harvest is None
            else [template.to_dict() for template in harvest.templates]
        ),
        "seconds": time.perf_counter() - started,
    }
    if closure is not None:
        result["theory_verification"] = closure.to_dict()
    return result


def _replay_qpa_module_template_task(
    payload: dict[str, object],
) -> dict[str, object]:
    """Process-safe exact replay of an ordered template list on one target."""

    started = time.perf_counter()
    try:
        templates = tuple(
            GF2ModuleRecurrenceTemplate.from_dict(value)
            for value in payload["module_templates"]
        )
        closure, replays = replay_gf2_bipartite_cartan_module_templates(
            arrow_counts=payload["arrows"],
            relations=payload["relations"],
            expected_repository_cartan=payload["cartan"],
            templates=templates,
            allow_reduced_grading_closure=False,
            fresh_replay=False,
        )
    except (CartanCandidateVerificationError, TypeError, ValueError) as error:
        return {
            "error": str(error),
            "seconds": time.perf_counter() - started,
        }
    matched_template_index = next(
        (
            index
            for index, replay in enumerate(replays)
            if replay.get("status") == "cycle_certified"
        ),
        None,
    )
    result: dict[str, object] = {
        "residual": closure is None,
        "template_replay_statuses": [replay.get("status") for replay in replays],
        "matched_template_index": matched_template_index,
        "seconds": time.perf_counter() - started,
    }
    if closure is not None:
        result["theory_verification"] = closure.to_dict()
    return result


def _verify_qpa_batch(
    payloads: list[dict[str, object]],
    *,
    executor: Executor | None,
    workers: int,
    on_progress: ProgressCallback | None,
    detail: str,
) -> tuple[list[dict[str, object]], float]:
    """Verify independent presentations, retaining deterministic input order."""

    started = time.perf_counter()
    results: list[dict[str, object] | None] = [None] * len(payloads)
    active_workers = 1 if executor is None else workers
    worker_detail = (
        f"{detail}; {active_workers} worker{'s' if active_workers != 1 else ''}"
    )
    if payloads:
        _emit_progress(
            on_progress,
            stage="qpa-verification",
            current=0,
            total=len(payloads),
            detail=worker_detail,
        )
    if executor is None:
        for index, payload in enumerate(payloads):
            results[index] = _verify_qpa_task(payload)
            _emit_progress(
                on_progress,
                stage="qpa-verification",
                current=index + 1,
                total=len(payloads),
                detail=worker_detail,
            )
    else:
        futures = {
            executor.submit(_verify_qpa_task, payload): index
            for index, payload in enumerate(payloads)
        }
        completed = 0
        for future in as_completed(futures):
            results[futures[future]] = future.result()
            completed += 1
            _emit_progress(
                on_progress,
                stage="qpa-verification",
                current=completed,
                total=len(payloads),
                detail=worker_detail,
            )
    if any(result is None for result in results):
        raise RuntimeError("a QPA worker returned no result")
    return [result for result in results if result is not None], (
        time.perf_counter() - started
    )


@dataclass
class _TemplateSchedule:
    """Ordered partial outcomes from bounded template harvest and replay."""

    results: list[dict[str, object] | None]
    residual_indices: list[int]
    row_seconds: list[float]
    wall_seconds: float
    diagnostics: dict[str, object]
    template_bank: list[dict[str, object]]


def _schedule_qpa_batch_with_module_templates(
    payloads: list[dict[str, object]],
    *,
    executor: Executor | None,
    workers: int,
    on_progress: ProgressCallback | None,
    detail: str,
    inherited_template_bank: list[dict[str, object]],
    _always_harvest_for_benchmark: bool = False,
) -> _TemplateSchedule:
    """Learn bounded module templates, retaining ordinary misses as residuals."""

    started = time.perf_counter()
    results: list[dict[str, object] | None] = [None] * len(payloads)
    row_seconds = [0.0] * len(payloads)
    remaining = set(range(len(payloads)))
    groups: dict[object, list[int]] = {}
    for index, payload in enumerate(payloads):
        group = payload.get("template_group")
        if group is None:
            raise ValueError("a template-harvest payload has no learning group")
        groups.setdefault(group, []).append(index)

    harvest_tasks = 0
    harvest_worker_seconds = 0.0
    replay_tasks = 0
    replay_worker_seconds = 0.0
    replay_attempts = 0
    replay_statuses: dict[str, int] = {}
    template_closures = 0
    profile_template_closures = 0
    harvest_source_closures = 0
    local_template_transfer_closures = 0
    harvests_with_target_transfers = 0
    harvests_without_target_transfers = 0
    attempted_seeds: dict[object, set[int]] = {group: set() for group in groups}
    local_banks: dict[object, list[dict[str, object]]] = {group: [] for group in groups}
    carried_bank = [dict(entry) for entry in inherited_template_bank]
    last_harvest_transfer_hits: dict[object, int | None] = {
        group: None for group in groups
    }
    harvested_groups: set[object] = set()
    gate_stop_reason: dict[object, str] = {}
    gate_stop_group_counts: dict[str, int] = {}
    gate_stop_representative_counts: dict[str, int] = {}

    def stop_group(group: object, *, reason: str, residual_count: int) -> None:
        if group in gate_stop_reason:
            return
        gate_stop_reason[group] = reason
        gate_stop_group_counts[reason] = gate_stop_group_counts.get(reason, 0) + 1
        gate_stop_representative_counts[reason] = (
            gate_stop_representative_counts.get(reason, 0) + residual_count
        )

    def run_stage(
        function,
        indexed_payloads: list[tuple[int, dict[str, object]]],
        *,
        stage: str,
    ) -> dict[int, dict[str, object]]:
        stage_results: dict[int, dict[str, object]] = {}
        active_workers = 1 if executor is None else workers
        worker_detail = (
            f"{detail}; {active_workers} worker{'s' if active_workers != 1 else ''}"
        )
        if indexed_payloads:
            _emit_progress(
                on_progress,
                stage=stage,
                current=0,
                total=len(indexed_payloads),
                detail=worker_detail,
            )
        if executor is None:
            for completed, (index, payload) in enumerate(
                indexed_payloads,
                start=1,
            ):
                stage_results[index] = function(payload)
                _emit_progress(
                    on_progress,
                    stage=stage,
                    current=completed,
                    total=len(indexed_payloads),
                    detail=worker_detail,
                )
            return stage_results
        futures = {
            executor.submit(function, payload): index
            for index, payload in indexed_payloads
        }
        for completed, future in enumerate(as_completed(futures), start=1):
            stage_results[futures[future]] = future.result()
            _emit_progress(
                on_progress,
                stage=stage,
                current=completed,
                total=len(indexed_payloads),
                detail=worker_detail,
            )
        return stage_results

    def record_replay_attempts(
        stage_result: dict[str, object],
        entries: list[dict[str, object]],
    ) -> None:
        nonlocal replay_attempts
        statuses = stage_result.get("template_replay_statuses")
        if not isinstance(statuses, list):
            return
        replay_attempts += len(statuses)
        for template_index, status in enumerate(statuses):
            if not isinstance(status, str):
                raise RuntimeError("a QPA template replay returned no status")
            replay_statuses[status] = replay_statuses.get(status, 0) + 1
            entries[template_index]["attempts"] = (
                int(entries[template_index].get("attempts", 0)) + 1
            )
        matched = stage_result.get("matched_template_index")
        if matched is not None:
            if (
                not isinstance(matched, int)
                or isinstance(matched, bool)
                or matched < 0
                or matched >= len(entries)
            ):
                raise RuntimeError("a QPA template replay matched an invalid index")
            entries[matched]["hits"] = int(entries[matched].get("hits", 0)) + 1

    active_profile_entries = carried_bank[:QPA_PROFILE_TEMPLATE_BANK_SIZE]
    if active_profile_entries and remaining:
        profile_templates = [entry["template"] for entry in active_profile_entries]
        indexed = [
            (
                index,
                {
                    **payloads[index],
                    "module_templates": profile_templates,
                },
            )
            for index in sorted(remaining)
        ]
        profile_results = run_stage(
            _replay_qpa_module_template_task,
            indexed,
            stage="qpa-template-replay",
        )
        replay_tasks += len(indexed)
        for index in sorted(profile_results):
            stage_result = profile_results[index]
            seconds = float(stage_result.get("seconds", 0.0))
            row_seconds[index] += seconds
            replay_worker_seconds += seconds
            error = stage_result.get("error")
            if isinstance(error, str):
                results[index] = stage_result
                remaining.discard(index)
                continue
            record_replay_attempts(stage_result, active_profile_entries)
            theory = stage_result.get("theory_verification")
            if isinstance(theory, dict):
                results[index] = stage_result
                remaining.discard(index)
                if theory.get("decision") == "syzygy_recurrence":
                    template_closures += 1
                    profile_template_closures += 1

    initial_residual_group_sizes = {
        group: sum(index in remaining for index in indices)
        for group, indices in groups.items()
    }
    initial_residual_group_sizes = {
        group: size for group, size in initial_residual_group_sizes.items() if size > 0
    }
    initial_size_histogram: dict[str, int] = {}
    for size in initial_residual_group_sizes.values():
        key = str(size)
        initial_size_histogram[key] = initial_size_histogram.get(key, 0) + 1

    for _round in range(QPA_TEMPLATE_HARVESTS_PER_GROUP):
        seeds = []
        for group, indices in groups.items():
            if group in gate_stop_reason:
                continue
            unresolved = [index for index in indices if index in remaining]
            if not unresolved:
                continue
            if not _always_harvest_for_benchmark:
                if last_harvest_transfer_hits[group] == 0:
                    stop_group(
                        group,
                        reason="zero-target-transfers",
                        residual_count=len(unresolved),
                    )
                    continue
                if len(unresolved) < QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS:
                    stop_group(
                        group,
                        reason="below-minimum-residuals",
                        residual_count=len(unresolved),
                    )
                    continue
            seed = next(
                (index for index in unresolved if index not in attempted_seeds[group]),
                None,
            )
            if seed is not None:
                attempted_seeds[group].add(seed)
                harvested_groups.add(group)
                seeds.append(seed)
            else:
                stop_group(
                    group,
                    reason="no-unattempted-seed",
                    residual_count=len(unresolved),
                )
        if not seeds:
            break
        harvest_results = run_stage(
            _harvest_qpa_module_template_task,
            [(index, payloads[index]) for index in seeds],
            stage="qpa-template-harvest",
        )
        harvest_tasks += len(seeds)
        new_entries_by_group: dict[object, list[dict[str, object]]] = {}
        round_transfer_hits = {payloads[index]["template_group"]: 0 for index in seeds}
        for index in seeds:
            stage_result = harvest_results[index]
            seconds = float(stage_result.get("seconds", 0.0))
            row_seconds[index] += seconds
            harvest_worker_seconds += seconds
            error = stage_result.get("error")
            if isinstance(error, str):
                results[index] = stage_result
                remaining.discard(index)
                continue
            serialized_templates = stage_result.get("templates")
            if not isinstance(serialized_templates, list):
                raise RuntimeError("a QPA harvest returned malformed templates")
            group = payloads[index]["template_group"]
            group_bank = local_banks[group]
            new_entries = []
            for template in serialized_templates:
                if not isinstance(template, dict):
                    raise RuntimeError("a QPA harvest returned a malformed template")
                if any(
                    entry.get("template") == template
                    for entry in (*carried_bank, *group_bank)
                ):
                    continue
                entry = {
                    "template": template,
                    "source": payloads[index].get("template_key"),
                    "hits": 0,
                    "attempts": 0,
                }
                group_bank.append(entry)
                new_entries.append(entry)
            if new_entries:
                new_entries_by_group[group] = new_entries
            theory = stage_result.get("theory_verification")
            if isinstance(theory, dict):
                results[index] = stage_result
                remaining.discard(index)
                if theory.get("decision") == "syzygy_recurrence":
                    template_closures += 1
                    harvest_source_closures += 1

        indexed_replays = []
        replay_entries: dict[int, list[dict[str, object]]] = {}
        for index in sorted(remaining):
            group = payloads[index]["template_group"]
            entries = new_entries_by_group.get(group, [])
            if not entries:
                continue
            replay_entries[index] = entries
            indexed_replays.append(
                (
                    index,
                    {
                        **payloads[index],
                        "module_templates": [entry["template"] for entry in entries],
                    },
                )
            )
        if indexed_replays:
            target_results = run_stage(
                _replay_qpa_module_template_task,
                indexed_replays,
                stage="qpa-template-replay",
            )
            replay_tasks += len(indexed_replays)
            for index in sorted(target_results):
                stage_result = target_results[index]
                seconds = float(stage_result.get("seconds", 0.0))
                row_seconds[index] += seconds
                replay_worker_seconds += seconds
                error = stage_result.get("error")
                if isinstance(error, str):
                    results[index] = stage_result
                    remaining.discard(index)
                    continue
                record_replay_attempts(
                    stage_result,
                    replay_entries[index],
                )
                theory = stage_result.get("theory_verification")
                if isinstance(theory, dict):
                    results[index] = stage_result
                    remaining.discard(index)
                    if theory.get("decision") == "syzygy_recurrence":
                        template_closures += 1
                        local_template_transfer_closures += 1
                        group = payloads[index]["template_group"]
                        round_transfer_hits[group] += 1

        for group, transfer_hits in round_transfer_hits.items():
            last_harvest_transfer_hits[group] = transfer_hits
            if transfer_hits:
                harvests_with_target_transfers += 1
            else:
                harvests_without_target_transfers += 1

    for group, indices in groups.items():
        unresolved_count = sum(index in remaining for index in indices)
        if unresolved_count == 0 or group in gate_stop_reason:
            continue
        reason = (
            "harvest-cap"
            if len(attempted_seeds[group]) >= QPA_TEMPLATE_HARVESTS_PER_GROUP
            else "no-unattempted-seed"
        )
        stop_group(
            group,
            reason=reason,
            residual_count=unresolved_count,
        )

    for index, result in enumerate(results):
        if result is not None:
            result["seconds"] = row_seconds[index]

    all_entries = [
        *carried_bank,
        *(entry for group in groups for entry in local_banks[group]),
    ]
    merged_entries: list[dict[str, object]] = []
    for entry in all_entries:
        matching = next(
            (
                existing
                for existing in merged_entries
                if existing.get("template") == entry.get("template")
            ),
            None,
        )
        if matching is None:
            merged_entries.append(dict(entry))
        elif matching is not entry:
            matching["hits"] = int(matching.get("hits", 0)) + int(entry.get("hits", 0))
            matching["attempts"] = int(matching.get("attempts", 0)) + int(
                entry.get("attempts", 0)
            )
    next_bank = [
        entry
        for entry in merged_entries
        if int(entry.get("hits", 0)) >= QPA_PROFILE_TEMPLATE_MINIMUM_HITS
    ]
    next_bank.sort(
        key=lambda entry: (
            -int(entry.get("hits", 0)),
            int(entry.get("attempts", 0)),
            str(entry.get("template")),
        )
    )
    next_bank = next_bank[:QPA_PROFILE_TEMPLATE_BANK_SIZE]
    if template_closures != (
        profile_template_closures
        + harvest_source_closures
        + local_template_transfer_closures
    ):
        raise RuntimeError("inconsistent template-closure diagnostics")
    if harvest_tasks != (
        harvests_with_target_transfers + harvests_without_target_transfers
    ):
        raise RuntimeError("inconsistent template-harvest diagnostics")
    diagnostics = {
        "harvest_tasks": harvest_tasks,
        "harvest_worker_seconds": harvest_worker_seconds,
        "templates_learned": sum(len(entries) for entries in local_banks.values()),
        "replay_tasks": replay_tasks,
        "replay_attempts": replay_attempts,
        "replay_statuses": dict(sorted(replay_statuses.items())),
        "replay_worker_seconds": replay_worker_seconds,
        "template_closures": template_closures,
        "profile_template_closures": profile_template_closures,
        "harvest_source_closures": harvest_source_closures,
        "local_template_transfer_closures": local_template_transfer_closures,
        "harvests_with_target_transfers": harvests_with_target_transfers,
        "harvests_without_target_transfers": (harvests_without_target_transfers),
        "harvest_policy": (
            QPA_TEMPLATE_ALWAYS_HARVEST_CONTROL
            if _always_harvest_for_benchmark
            else QPA_TEMPLATE_HARVEST_POLICY
        ),
        "harvest_minimum_residual_representatives": (
            None
            if _always_harvest_for_benchmark
            else QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS
        ),
        "harvest_gate_initial_group_size_histogram": dict(
            sorted(
                initial_size_histogram.items(),
                key=lambda item: int(item[0]),
            )
        ),
        "harvest_gate_groups_considered": len(initial_residual_group_sizes),
        "harvest_gate_representatives_considered": sum(
            initial_residual_group_sizes.values()
        ),
        "harvest_gate_groups_harvested": len(harvested_groups),
        "harvest_gate_stop_groups": dict(sorted(gate_stop_group_counts.items())),
        "harvest_gate_stop_representatives": dict(
            sorted(gate_stop_representative_counts.items())
        ),
        "residual_representatives": len(remaining),
        "profile_bank_size": len(next_bank),
    }
    return _TemplateSchedule(
        results=results,
        residual_indices=sorted(remaining),
        row_seconds=row_seconds,
        wall_seconds=time.perf_counter() - started,
        diagnostics=diagnostics,
        template_bank=next_bank,
    )


def _verify_qpa_batch_with_module_templates(
    payloads: list[dict[str, object]],
    *,
    executor: Executor | None,
    workers: int,
    on_progress: ProgressCallback | None,
    detail: str,
    inherited_template_bank: list[dict[str, object]],
    _always_harvest_for_benchmark: bool = False,
) -> tuple[
    list[dict[str, object]],
    float,
    dict[str, object],
    list[dict[str, object]],
]:
    """Learn bounded module templates and fall back on every exact miss."""

    schedule = _schedule_qpa_batch_with_module_templates(
        payloads,
        executor=executor,
        workers=workers,
        on_progress=on_progress,
        detail=detail,
        inherited_template_bank=inherited_template_bank,
        _always_harvest_for_benchmark=_always_harvest_for_benchmark,
    )
    fallback_wall_seconds = 0.0
    fallback_worker_seconds = 0.0
    if schedule.residual_indices:
        fallback_results, fallback_wall_seconds = _verify_qpa_batch(
            [payloads[index] for index in schedule.residual_indices],
            executor=executor,
            workers=workers,
            on_progress=on_progress,
            detail=f"{detail}; template residual",
        )
        fallback_worker_seconds = sum(
            float(result.get("seconds", 0.0)) for result in fallback_results
        )
        for index, fallback in zip(
            schedule.residual_indices,
            fallback_results,
            strict=True,
        ):
            schedule.row_seconds[index] += float(fallback.get("seconds", 0.0))
            fallback["seconds"] = schedule.row_seconds[index]
            schedule.results[index] = fallback

    if any(result is None for result in schedule.results):
        raise RuntimeError("the QPA template scheduler returned no result")
    diagnostics = {
        **schedule.diagnostics,
        "fallback_representatives": len(schedule.residual_indices),
        "fallback_wall_seconds": fallback_wall_seconds,
        "fallback_worker_seconds": fallback_worker_seconds,
    }
    diagnostics.pop("residual_representatives")
    return (
        [result for result in schedule.results if result is not None],
        schedule.wall_seconds + fallback_wall_seconds,
        diagnostics,
        schedule.template_bank,
    )


def _verify_qpa_batch_with_deferred_relation_socle(
    payloads: list[dict[str, object]],
    relation_contexts: list[dict[str, object]],
    *,
    executor: Executor | None,
    workers: int,
    on_progress: ProgressCallback | None,
    detail: str,
    inherited_template_bank: list[dict[str, object]],
    _always_harvest_for_benchmark: bool = False,
) -> tuple[
    list[dict[str, object]],
    float,
    dict[str, object],
    list[dict[str, object]],
]:
    """Run templates, then the full relation screen, then exact QPA fallback."""

    if len(payloads) != len(relation_contexts):
        raise ValueError("relation contexts must align with QPA payloads")
    schedule = _schedule_qpa_batch_with_module_templates(
        payloads,
        executor=executor,
        workers=workers,
        on_progress=on_progress,
        detail=detail,
        inherited_template_bank=inherited_template_bank,
        _always_harvest_for_benchmark=_always_harvest_for_benchmark,
    )
    relation_socle_seconds = 0.0
    relation_socle_closures = 0
    fallback_indices = []
    relation_seconds_by_index: dict[int, float] = {}
    if schedule.residual_indices:
        _emit_progress(
            on_progress,
            stage="minimal-relation-socle-residual",
            current=0,
            total=len(schedule.residual_indices),
            detail=detail,
        )
    for completed, index in enumerate(schedule.residual_indices, start=1):
        payload = payloads[index]
        context = relation_contexts[index]
        relation_started = time.perf_counter()
        has_ideal_basis = "truncated_ideal_basis" in context
        has_ideal_annihilator = "truncated_ideal_annihilator" in context
        if has_ideal_basis != has_ideal_annihilator:
            raise ValueError("a relation context must supply both exact-ideal values")
        if has_ideal_basis:
            if (
                context.get("relations") != payload["relations"]
                or context.get("arrows") != payload["arrows"]
            ):
                raise ValueError(
                    "an exact-ideal relation context does not match its payload"
                )
            certificate = gf2_component_relation_socle_recurrence_from_exact_ideal(
                payload["relations"],
                payload["arrows"],
                loewy_length=context["loewy_length"],
                truncated_ideal_basis=context["truncated_ideal_basis"],
                truncated_ideal_annihilator=context["truncated_ideal_annihilator"],
                search_phase="full-ideal",
            )
        else:
            certificate = gf2_component_relation_socle_recurrence_certificate(
                payload["relations"],
                payload["arrows"],
                loewy_length=context["loewy_length"],
                search_phase="full-ideal",
            )
        relation_seconds = time.perf_counter() - relation_started
        relation_socle_seconds += relation_seconds
        relation_seconds_by_index[index] = relation_seconds
        _emit_progress(
            on_progress,
            stage="minimal-relation-socle-residual",
            current=completed,
            total=len(schedule.residual_indices),
            detail=detail,
        )
        if certificate.closes_prescribed_profile:
            relation_socle_closures += 1
            schedule.results[index] = {
                "relation_socle_certificate": certificate.to_dict(),
                "relation_socle_seconds": relation_seconds,
                "seconds": schedule.row_seconds[index],
            }
        else:
            fallback_indices.append(index)

    fallback_wall_seconds = 0.0
    fallback_worker_seconds = 0.0
    if fallback_indices:
        fallback_results, fallback_wall_seconds = _verify_qpa_batch(
            [payloads[index] for index in fallback_indices],
            executor=executor,
            workers=workers,
            on_progress=on_progress,
            detail=f"{detail}; relation-socle residual",
        )
        fallback_worker_seconds = sum(
            float(result.get("seconds", 0.0)) for result in fallback_results
        )
        for index, fallback in zip(
            fallback_indices,
            fallback_results,
            strict=True,
        ):
            schedule.row_seconds[index] += float(fallback.get("seconds", 0.0))
            fallback["seconds"] = schedule.row_seconds[index]
            fallback["relation_socle_seconds"] = relation_seconds_by_index[index]
            schedule.results[index] = fallback

    if any(result is None for result in schedule.results):
        raise RuntimeError("the staged QPA scheduler returned no result")
    diagnostics = {
        **schedule.diagnostics,
        "template_residual_representatives": len(schedule.residual_indices),
        "deferred_relation_socle_representatives": len(schedule.residual_indices),
        "deferred_relation_socle_closures": relation_socle_closures,
        "deferred_relation_socle_seconds": relation_socle_seconds,
        "fallback_representatives": len(fallback_indices),
        "fallback_wall_seconds": fallback_wall_seconds,
        "fallback_worker_seconds": fallback_worker_seconds,
    }
    diagnostics.pop("residual_representatives")
    return (
        [result for result in schedule.results if result is not None],
        schedule.wall_seconds + fallback_wall_seconds,
        diagnostics,
        schedule.template_bank,
    )


def _qpa_theory_row(
    *,
    homogeneous_orbit: object,
    filtered_class: object,
    representative_tail: object,
    covered_equal_ideal_classes: object,
    covered_flat_tail_assignments: object,
    verification: dict[str, object],
    seconds: float,
) -> dict[str, object]:
    decision = verification.get("decision")
    closures = {
        "positive_grading": "positive-grading-reduced-groebner",
        "saorin_guard": "saorin-guard-reduced-groebner",
        "syzygy_recurrence": "syzygy-recurrence-qpa",
    }
    closure = closures.get(decision)
    if closure is None:
        raise RuntimeError("QPA returned an unknown theory closure")
    row = {
        "homogeneous_orbit": homogeneous_orbit,
        "filtered_class": filtered_class,
        "representative_tail": representative_tail,
        "covered_equal_ideal_classes": list(copy.deepcopy(covered_equal_ideal_classes)),
        "covered_flat_tail_assignments": covered_flat_tail_assignments,
        "closure": closure,
        "seconds": seconds,
    }
    if decision == "syzygy_recurrence":
        row["qpa_syzygy_recurrence_verification"] = verification
    else:
        row["qpa_grading_verification"] = verification
    return row


def _serialized_relation_rows(relations: object) -> list[list[list[int]]]:
    """Return the canonical JSON-native shape used by saved certificates."""

    if not isinstance(relations, (list, tuple)):
        raise TypeError("relations must be a sequence")
    return [[list(component) for component in relation] for relation in relations]


def _quadratic_top_socle_theory_row(
    *,
    homogeneous_orbit: object,
    filtered_class: object,
    representative_tail: object,
    covered_equal_ideal_classes: object,
    covered_flat_tail_assignments: object,
    relations: object,
    certificate: dict[str, object],
) -> dict[str, object]:
    return {
        "homogeneous_orbit": homogeneous_orbit,
        "filtered_class": filtered_class,
        "representative_tail": representative_tail,
        "covered_equal_ideal_classes": list(copy.deepcopy(covered_equal_ideal_classes)),
        "covered_flat_tail_assignments": covered_flat_tail_assignments,
        "closure": "quadratic-top-socle",
        "evidence": "cartan-determinant-counterexample:41",
        "relations": _serialized_relation_rows(relations),
        "quadratic_top_socle_certificate": certificate,
    }


def _minimal_relation_socle_theory_row(
    *,
    homogeneous_orbit: object,
    filtered_class: object,
    representative_tail: object,
    covered_equal_ideal_classes: object,
    covered_flat_tail_assignments: object,
    relations: object,
    certificate: dict[str, object],
) -> dict[str, object]:
    return {
        "homogeneous_orbit": homogeneous_orbit,
        "filtered_class": filtered_class,
        "representative_tail": representative_tail,
        "covered_equal_ideal_classes": list(copy.deepcopy(covered_equal_ideal_classes)),
        "covered_flat_tail_assignments": covered_flat_tail_assignments,
        "closure": "minimal-relation-simple-summand",
        "evidence": [
            "cartan-determinant-counterexample:41",
            "cartan-determinant-counterexample:43",
        ],
        "relations": _serialized_relation_rows(relations),
        "minimal_relation_socle_certificate": certificate,
    }


def _zeroth_hochschild_homology_closure(
    *,
    homogeneous_orbit: int,
    screen: object,
) -> dict[str, object]:
    return {
        "homogeneous_orbit": homogeneous_orbit,
        "closure": "zeroth-hochschild-homology",
        "evidence": "cartan-determinant-counterexample:45",
        "conclusion": "infinite-dimensional-or-infinite-global-dimension",
        "affine_ideal_hh0_screen": screen.to_dict(),
    }


def _universal_zeroth_hochschild_homology_closure(
    *,
    homogeneous_orbit: int,
    certificate: object,
) -> dict[str, object]:
    return {
        "homogeneous_orbit": homogeneous_orbit,
        "closure": "zeroth-hochschild-homology",
        "evidence": "cartan-determinant-counterexample:45",
        "conclusion": "infinite-dimensional-or-infinite-global-dimension",
        "affine_ideal_hh0_universal_certificate": certificate.to_dict(),
    }


def _filtered_family_relation_socle_closure(
    *,
    homogeneous_orbit: int,
    certificate: object,
) -> dict[str, object]:
    return {
        "homogeneous_orbit": homogeneous_orbit,
        "closure": "filtered-family-minimal-relation-simple-summand",
        "evidence": [
            "cartan-determinant-counterexample:41",
            "cartan-determinant-counterexample:43",
            "cartan-determinant-counterexample:45",
        ],
        "conclusion": "profile-mismatch-or-infinite-global-dimension",
        "filtered_family_relation_socle_certificate": certificate.to_dict(),
    }


def _serialize_stabilizer_generators(
    orbit: GF2BipartiteFlagOrbit,
) -> list[list[list[int]]]:
    return [
        [list(component) for component in generator]
        for generator in orbit.stabilizer_generators
    ]


def _partition_homogeneous_prefix_parents(
    parents: Sequence[GF2BipartiteFlagOrbit],
    *,
    arrows: tuple[int, int],
    layers: Sequence[Sequence[int]],
    degree: int,
    target: tuple[int, int],
    allow_capacity_closure: bool,
    allow_quadratic_hh0_closure: bool,
    allow_quartic_hh0_closure: bool,
    quartic_target_dimensions: tuple[int, int] | None,
) -> tuple[
    tuple[GF2BipartiteFlagOrbit, ...],
    list[dict[str, object]],
    dict[str, object],
    float,
    float,
    float,
]:
    """Remove completion-closed parents before choosing the next layer."""

    retained = []
    closures = []
    infeasible_parent_count = 0
    viable_parent_count = 0
    open_viable_parent_count = 0
    representative_extensions = 0
    raw_extensions = 0
    avoided_representative_extensions = 0
    avoided_raw_extensions = 0
    quadratic_avoided_representative_extensions = 0
    quadratic_avoided_raw_extensions = 0
    quartic_avoided_representative_extensions = 0
    quartic_avoided_raw_extensions = 0
    capacity_avoided_representative_extensions = 0
    capacity_avoided_raw_extensions = 0
    capacity_seconds = 0.0
    quadratic_hh0_seconds = 0.0
    quartic_hh0_seconds = 0.0
    capacity_certificates = {}

    for parent in parents:
        dimensions = gf2_universal_bipartite_next_dimensions(
            parent.signature[-1],
            arrows,
            degree - 1,
        )
        if any(target[index] > dimensions[index] for index in (0, 1)):
            infeasible_parent_count += 1
            retained.append(parent)
            continue

        viable_parent_count += 1
        child_extensions = gf2_subspace_count(
            dimensions[0], target[0]
        ) * gf2_subspace_count(dimensions[1], target[1])
        raw_child_extensions = parent.raw_weight * child_extensions
        representative_extensions += child_extensions
        raw_extensions += raw_child_extensions

        if allow_quadratic_hh0_closure:
            quadratic_started = time.perf_counter()
            quadratic_hh0 = gf2_bipartite_quadratic_hh0_certificate(
                arrows,
                parent.signature[1],
            )
            quadratic_hh0_seconds += time.perf_counter() - quadratic_started
            if quadratic_hh0.closes_all_completions:
                avoided_representative_extensions += child_extensions
                avoided_raw_extensions += raw_child_extensions
                quadratic_avoided_representative_extensions += child_extensions
                quadratic_avoided_raw_extensions += raw_child_extensions
                closures.append(
                    {
                        "closure": ("quadratic-zeroth-hochschild-homology"),
                        "evidence": "cartan-determinant-counterexample:45",
                        "conclusion": (
                            "every compatible homogeneous completion has "
                            "infinite global dimension"
                        ),
                        "degree": degree,
                        "target_dimensions": list(target),
                        "universal_dimensions": list(dimensions),
                        "parent_signature": (
                            serialize_bipartite_signature(parent.signature)
                        ),
                        "parent_raw_weight": parent.raw_weight,
                        "parent_stabilizer_order": (parent.stabilizer_order),
                        "parent_stabilizer_generators": (
                            _serialize_stabilizer_generators(parent)
                        ),
                        "avoided_representative_child_extensions": (child_extensions),
                        "avoided_raw_child_extensions": (raw_child_extensions),
                        "quadratic_hh0_certificate": (quadratic_hh0.to_dict()),
                    }
                )
                continue

        if allow_quartic_hh0_closure:
            if quartic_target_dimensions is None or len(parent.signature) < 3:
                raise RuntimeError(
                    "quartic HH0 screening needs a degree-three prefix "
                    "and quartic target"
                )
            quartic_started = time.perf_counter()
            quartic_hh0 = gf2_bipartite_quartic_hh0_prefix_certificate(
                arrows,
                parent.signature[1],
                parent.signature[2],
                quartic_target_dimensions,
            )
            quartic_hh0_seconds += time.perf_counter() - quartic_started
            if quartic_hh0.closes_all_filtered_completions:
                avoided_representative_extensions += child_extensions
                avoided_raw_extensions += raw_child_extensions
                quartic_avoided_representative_extensions += child_extensions
                quartic_avoided_raw_extensions += raw_child_extensions
                closures.append(
                    {
                        "closure": ("quartic-zeroth-hochschild-homology"),
                        "evidence": "cartan-determinant-counterexample:45",
                        "conclusion": (
                            "every compatible filtered completion has "
                            "infinite global dimension"
                        ),
                        "degree": 4,
                        "screened_before_degree": degree,
                        "target_dimensions": list(quartic_target_dimensions),
                        "universal_dimensions": list(
                            quartic_hh0.universal_quartic_dimensions
                        ),
                        "parent_signature": (
                            serialize_bipartite_signature(parent.signature)
                        ),
                        "parent_raw_weight": parent.raw_weight,
                        "parent_stabilizer_order": (parent.stabilizer_order),
                        "parent_stabilizer_generators": (
                            _serialize_stabilizer_generators(parent)
                        ),
                        "avoided_representative_child_extensions": (child_extensions),
                        "avoided_raw_child_extensions": (raw_child_extensions),
                        "quartic_hh0_prefix_certificate": (quartic_hh0.to_dict()),
                    }
                )
                continue

        certificate = None
        known_relation_counts = None
        if allow_capacity_closure:
            capacity_started = time.perf_counter()
            prior_minimal = gf2_minimal_bipartite_relation_dimensions(
                parent.signature,
                arrows,
            )
            if degree == 2:
                known_relation_counts = (
                    *prior_minimal,
                    (
                        dimensions[0] - target[0],
                        dimensions[1] - target[1],
                    ),
                )
            elif len(prior_minimal) >= 2:
                known_relation_counts = prior_minimal[:2]
            else:
                raise RuntimeError("the quadratic relation section is unavailable")
            certificate = capacity_certificates.get(known_relation_counts)
            if certificate is None:
                certificate = rank_two_partial_relation_valuation_capacity_certificate(
                    layers,
                    known_relation_counts,
                )
                capacity_certificates[known_relation_counts] = certificate
            capacity_seconds += time.perf_counter() - capacity_started

        if certificate is None or not certificate.closes_all_completions:
            open_viable_parent_count += 1
            retained.append(parent)
            continue

        avoided_representative_extensions += child_extensions
        avoided_raw_extensions += raw_child_extensions
        capacity_avoided_representative_extensions += child_extensions
        capacity_avoided_raw_extensions += raw_child_extensions
        closures.append(
            {
                "closure": ("partial-relation-valuation-forced-simple-summand"),
                "evidence": [
                    "cartan-determinant-counterexample:42",
                    "cartan-determinant-counterexample:43",
                ],
                "conclusion": (
                    "every compatible fixed-profile homogeneous completion "
                    "is profile-mismatched or has infinite global dimension"
                ),
                "degree": degree,
                "target_dimensions": list(target),
                "universal_dimensions": list(dimensions),
                "parent_signature": serialize_bipartite_signature(parent.signature),
                "parent_raw_weight": parent.raw_weight,
                "parent_stabilizer_order": parent.stabilizer_order,
                "parent_stabilizer_generators": (
                    _serialize_stabilizer_generators(parent)
                ),
                "known_minimal_relation_counts": [
                    list(row) for row in known_relation_counts
                ],
                "relation_count_scope": ("degree-two-minimal-section-only"),
                "avoided_representative_child_extensions": (child_extensions),
                "avoided_raw_child_extensions": raw_child_extensions,
                "partial_relation_valuation_capacity_certificate": (
                    certificate.to_dict()
                ),
            }
        )

    quadratic_hh0_closed_parent_count = sum(
        row.get("closure") == "quadratic-zeroth-hochschild-homology" for row in closures
    )
    capacity_closed_parent_count = sum(
        row.get("closure") == "partial-relation-valuation-forced-simple-summand"
        for row in closures
    )
    quartic_hh0_closed_parent_count = sum(
        row.get("closure") == "quartic-zeroth-hochschild-homology" for row in closures
    )
    closed_parent_count = (
        quadratic_hh0_closed_parent_count
        + quartic_hh0_closed_parent_count
        + capacity_closed_parent_count
    )
    if (
        infeasible_parent_count + open_viable_parent_count + closed_parent_count
        != len(parents)
        or representative_extensions < avoided_representative_extensions
        or raw_extensions < avoided_raw_extensions
    ):
        raise RuntimeError("inconsistent homogeneous-prefix partition")
    partition = {
        "universal_dimension_method": "rank-only-span-rank",
        "quadratic_hh0_prefix_closure_enabled": (allow_quadratic_hh0_closure),
        "quartic_hh0_prefix_closure_enabled": (allow_quartic_hh0_closure),
        "partial_relation_valuation_capacity_closure_enabled": (allow_capacity_closure),
        "partial_relation_capacity_certificate_cache_entries": (
            len(capacity_certificates)
        ),
        "input_parent_orbit_count": len(parents),
        "input_parent_raw_flag_count": sum(parent.raw_weight for parent in parents),
        "infeasible_parent_orbit_count": infeasible_parent_count,
        "viable_parent_orbit_count": viable_parent_count,
        "quadratic_hh0_closed_parent_orbit_count": (quadratic_hh0_closed_parent_count),
        "quartic_hh0_closed_parent_orbit_count": (quartic_hh0_closed_parent_count),
        "capacity_closed_parent_orbit_count": (capacity_closed_parent_count),
        "closed_parent_orbit_count": closed_parent_count,
        "open_viable_parent_orbit_count": open_viable_parent_count,
        "retained_parent_orbit_count": len(retained),
        "representative_child_extensions_before_pruning": (representative_extensions),
        "raw_child_extensions_before_pruning": raw_extensions,
        "avoided_representative_child_extensions": (avoided_representative_extensions),
        "avoided_raw_child_extensions": avoided_raw_extensions,
        "quadratic_hh0_avoided_representative_child_extensions": (
            quadratic_avoided_representative_extensions
        ),
        "quadratic_hh0_avoided_raw_child_extensions": (
            quadratic_avoided_raw_extensions
        ),
        "quartic_hh0_avoided_representative_child_extensions": (
            quartic_avoided_representative_extensions
        ),
        "quartic_hh0_avoided_raw_child_extensions": (quartic_avoided_raw_extensions),
        "relation_capacity_avoided_representative_child_extensions": (
            capacity_avoided_representative_extensions
        ),
        "relation_capacity_avoided_raw_child_extensions": (
            capacity_avoided_raw_extensions
        ),
        "retained_representative_child_extensions": (
            representative_extensions - avoided_representative_extensions
        ),
        "retained_raw_child_extensions": (raw_extensions - avoided_raw_extensions),
    }
    return (
        tuple(retained),
        closures,
        partition,
        capacity_seconds,
        quadratic_hh0_seconds,
        quartic_hh0_seconds,
    )


def _homogeneous_prefix_closure_counts(
    closures: Sequence[dict[str, object]],
) -> dict[str, int]:
    """Return theorem-specific and total prefix-closure accounting."""

    quadratic = [
        row
        for row in closures
        if row.get("closure") == "quadratic-zeroth-hochschild-homology"
    ]
    quartic = [
        row
        for row in closures
        if row.get("closure") == "quartic-zeroth-hochschild-homology"
    ]
    capacity = [
        row
        for row in closures
        if row.get("closure") == "partial-relation-valuation-forced-simple-summand"
    ]

    def total(rows, key):
        return sum(int(row.get(key, 0)) for row in rows)

    return {
        "homogeneous_prefix_closed_parent_orbits": len(closures),
        "homogeneous_prefix_avoided_representative_extensions": total(
            closures,
            "avoided_representative_child_extensions",
        ),
        "homogeneous_prefix_avoided_raw_extensions": total(
            closures,
            "avoided_raw_child_extensions",
        ),
        "quadratic_hh0_closed_parent_orbits": len(quadratic),
        "quadratic_hh0_avoided_representative_extensions": total(
            quadratic,
            "avoided_representative_child_extensions",
        ),
        "quadratic_hh0_avoided_raw_extensions": total(
            quadratic,
            "avoided_raw_child_extensions",
        ),
        "quartic_hh0_closed_parent_orbits": len(quartic),
        "quartic_hh0_avoided_representative_extensions": total(
            quartic,
            "avoided_representative_child_extensions",
        ),
        "quartic_hh0_avoided_raw_extensions": total(
            quartic,
            "avoided_raw_child_extensions",
        ),
        "homogeneous_prefix_capacity_closed_parent_orbits": len(capacity),
        "homogeneous_prefix_capacity_avoided_representative_extensions": total(
            capacity,
            "avoided_representative_child_extensions",
        ),
        "homogeneous_prefix_capacity_avoided_raw_extensions": total(
            capacity,
            "avoided_raw_child_extensions",
        ),
    }


def _quadratic_transverse_stage_counts(
    stages: Sequence[dict[str, object]],
) -> dict[str, int]:
    """Aggregate exact in-stage quadratic transversality accounting."""

    transverse_kinds = {
        "quadratic-hh0-transverse-flag-orbit-stage",
        "quadratic-hh0-cubic-target-aware-flag-orbit-stage",
    }
    transverse = [stage for stage in stages if stage.get("kind") in transverse_kinds]
    target_aware = [
        stage
        for stage in transverse
        if stage.get("kind") == "quadratic-hh0-cubic-target-aware-flag-orbit-stage"
    ]

    def total(rows: Sequence[dict[str, object]], key: str) -> int:
        return sum(int(stage.get(key, 0)) for stage in rows)

    return {
        "quadratic_hh0_transverse_stages": len(transverse),
        "quadratic_hh0_unconstrained_representative_extensions": total(
            transverse, "unconstrained_representative_extension_count"
        ),
        "quadratic_hh0_transverse_representative_extensions": sum(
            int(
                stage.get(
                    "transverse_pair_count",
                    stage.get("representative_extension_count", 0),
                )
            )
            for stage in transverse
        ),
        "quadratic_hh0_transverse_rejected_representative_extensions": (
            total(
                transverse,
                "quadratic_hh0_rejected_representative_extensions",
            )
        ),
        "quadratic_hh0_transverse_rejected_raw_flags": total(
            transverse, "quadratic_hh0_rejected_raw_flags"
        ),
        "quadratic_cubic_target_aware_stages": len(target_aware),
        "quadratic_cubic_target_compatible_representative_extensions": total(
            target_aware,
            "cubic_compatible_pair_count",
        ),
        "quadratic_cubic_target_compatible_raw_flags": total(
            target_aware,
            "cubic_compatible_pair_count",
        ),
        "quadratic_cubic_target_rejected_representative_extensions": total(
            target_aware,
            "cubic_target_rejected_representative_extensions",
        ),
        "quadratic_cubic_target_rejected_raw_flags": total(
            target_aware,
            "cubic_target_rejected_raw_flags",
        ),
    }


def _empty_homogeneous_flag_stage_summary(
    *,
    degree: int,
    target: tuple[int, int],
    partition: dict[str, object],
) -> dict[str, object]:
    """Represent an extension stage whose viable parents were all pruned."""

    return {
        "degree": degree,
        "target_dimensions": list(target),
        "input_orbit_count": int(partition["retained_parent_orbit_count"]),
        "input_raw_flag_count": 0,
        "representative_extension_count": 0,
        "raw_output_flag_count": 0,
        "output_orbit_count": 0,
        "universal_dimension_distribution_on_orbit_reps": {},
        "choice_count_distribution_on_orbit_reps": {},
        "parent_stabilizer_order_distribution": {},
        "child_raw_weight_distribution": {},
        "child_stabilizer_order_distribution": {},
    }


def _parked(
    profile: RankTwoProfile,
    *,
    stage: str,
    reason: str,
    started: float,
    flag_stages=(),
    orbit_rows=(),
    timings=None,
    candidate=None,
    operational_error: str | None = None,
    homogeneous_prefix_closures=(),
) -> dict[str, object]:
    elapsed = time.perf_counter() - started
    timing_rows = dict(timings or {})
    timing_rows["total"] = elapsed
    result = {
        "schema": PRESENTATION_SCHEMA,
        "profile": profile.id,
        "decision": "candidate" if candidate is not None else "parked",
        "complete": False,
        "parked_stage": stage,
        "parked_reason": reason,
        "candidate": candidate,
        "residual_outcome": (
            "error"
            if operational_error is not None
            else ("parked" if candidate is not None else None)
        ),
        "flag_stages": list(flag_stages),
        "homogeneous_prefix_closures": list(homogeneous_prefix_closures),
        "homogeneous_orbits_processed": len(orbit_rows),
        "orbits": list(orbit_rows),
        "timings": timing_rows,
        "seconds": elapsed,
    }
    if operational_error is not None:
        result["error"] = operational_error
    return result


def _empty_cached_cover_template_diagnostics() -> dict[str, object]:
    """Return fresh QPA-template accounting for compact-cover replay."""

    return {
        "harvest_tasks": 0,
        "harvest_worker_seconds": 0.0,
        "templates_learned": 0,
        "replay_tasks": 0,
        "replay_attempts": 0,
        "replay_worker_seconds": 0.0,
        "template_closures": 0,
        "profile_template_closures": 0,
        "harvest_source_closures": 0,
        "local_template_transfer_closures": 0,
        "harvests_with_target_transfers": 0,
        "harvests_without_target_transfers": 0,
        "harvest_gate_groups_considered": 0,
        "harvest_gate_representatives_considered": 0,
        "harvest_gate_groups_harvested": 0,
        "harvest_gate_initial_group_size_histogram": {},
        "harvest_gate_stop_groups": {},
        "harvest_gate_stop_representatives": {},
        "fallback_representatives": 0,
        "fallback_wall_seconds": 0.0,
        "fallback_worker_seconds": 0.0,
        "replay_statuses": {},
    }


def _merge_cached_cover_template_diagnostics(
    aggregate: dict[str, object],
    batch: dict[str, object],
) -> None:
    """Accumulate one compact-cover QPA batch without inherited counters."""

    for key in (
        "harvest_tasks",
        "templates_learned",
        "replay_tasks",
        "replay_attempts",
        "template_closures",
        "profile_template_closures",
        "harvest_source_closures",
        "local_template_transfer_closures",
        "harvests_with_target_transfers",
        "harvests_without_target_transfers",
        "harvest_gate_groups_considered",
        "harvest_gate_representatives_considered",
        "harvest_gate_groups_harvested",
        "fallback_representatives",
    ):
        aggregate[key] = int(aggregate[key]) + int(batch.get(key, 0))
    for key in (
        "harvest_worker_seconds",
        "replay_worker_seconds",
        "fallback_wall_seconds",
        "fallback_worker_seconds",
    ):
        aggregate[key] = float(aggregate[key]) + float(batch.get(key, 0.0))
    for key in (
        "harvest_gate_initial_group_size_histogram",
        "harvest_gate_stop_groups",
        "harvest_gate_stop_representatives",
        "replay_statuses",
    ):
        target = aggregate[key]
        values = batch.get(key, {})
        if not isinstance(target, dict) or not isinstance(values, dict):
            raise RuntimeError("malformed compact-cover template diagnostics")
        for value, count in values.items():
            target[value] = int(target.get(value, 0)) + int(count)


def _compact_cover_flat_tail_count(orbit: dict[str, object]) -> int:
    """Recover the original exact flat-tail count from one compact orbit."""

    tail_census = orbit.get("tail_census")
    if isinstance(tail_census, dict):
        count = tail_census.get("terminal_flat_tail_count")
        if isinstance(count, int) and not isinstance(count, bool) and count >= 0:
            return count
        tails = tail_census.get("terminal_flat_tails")
        if isinstance(tails, list):
            return len(tails)
        raise ValueError("compact presentation orbit has malformed tail census")
    count = orbit.get("flat_tail_assignments", 0)
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        raise ValueError("compact presentation orbit has malformed flat-tail count")
    return count


def _compact_cover_nonnegative_count(
    row: dict[str, object],
    key: str,
    *,
    default: int = 0,
) -> int:
    value = row.get(key, default)
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"compact presentation has malformed {key}")
    return value


def _recomputed_compact_cover_counts(
    *,
    homogeneous_orbit_count: int,
    orbit_rows: list[dict[str, object]],
    homogeneous_prefix_closures: list[dict[str, object]],
    flag_stages: list[dict[str, object]],
    template_diagnostics: dict[str, object],
    profile_template_bank: list[dict[str, object]],
) -> dict[str, object]:
    """Fold current accounting from compact cover evidence."""

    relation_capacity_closures = []
    certified_recurrence_closures = []
    gauge_closures = []
    hh0_closures = []
    filtered_family_relation_socle_closures = []
    flat_tail_assignments = 0
    equal_ideal_classes = 0
    filtered_isomorphism_classes = 0
    filtered_action_steps = 0
    positive_grading = 0
    quadratic_top_socle = 0
    minimal_relation_socle = 0
    deferred_relation_socle = 0
    saorin_guard = 0
    syzygy_recurrence = 0
    qpa_representatives = 0

    for orbit in orbit_rows:
        pre_qpa_cover = orbit.get("pre_qpa_screen_cover")
        post_screen_rows = orbit.get("post_screen_rows")
        if not isinstance(pre_qpa_cover, dict) or not isinstance(
            post_screen_rows,
            list,
        ):
            raise ValueError("compact presentation orbit has malformed cover rows")
        if not all(isinstance(row, dict) for row in post_screen_rows):
            raise ValueError("compact presentation orbit has malformed post-screen row")
        representative_count = _compact_cover_nonnegative_count(
            pre_qpa_cover,
            "representative_count",
        )
        closed_representatives = _compact_cover_nonnegative_count(
            pre_qpa_cover,
            "closed_representatives",
        )
        residual_representatives = _compact_cover_nonnegative_count(
            pre_qpa_cover,
            "residual_representatives",
        )
        if (
            closed_representatives + residual_representatives != representative_count
            or residual_representatives != len(post_screen_rows)
            or _compact_cover_nonnegative_count(
                orbit,
                "filtered_isomorphism_classes",
            )
            != representative_count
        ):
            raise ValueError(
                "compact presentation orbit has inconsistent representative cover"
            )

        closures = pre_qpa_cover.get("closures")
        if not isinstance(closures, dict):
            raise ValueError("compact presentation orbit has malformed screen counts")
        try:
            positive_grading += _compact_cover_nonnegative_count(
                closures["positive-grading"],
                "representatives",
            )
            quadratic_top_socle += _compact_cover_nonnegative_count(
                closures["quadratic-top-socle"],
                "representatives",
            )
            minimal_relation_socle += _compact_cover_nonnegative_count(
                closures["minimal-relation-simple-summand"],
                "representatives",
            )
        except (KeyError, TypeError) as error:
            raise ValueError(
                "compact presentation orbit has malformed closure counts"
            ) from error

        for row in post_screen_rows:
            outcome = row.get("outcome")
            closure = row.get("closure")
            if outcome == "qpa-bounded-resolution":
                qpa_representatives += 1
            elif closure in {
                "positive-grading",
                "positive-grading-reduced-groebner",
            }:
                positive_grading += 1
            elif closure == "quadratic-top-socle":
                quadratic_top_socle += 1
            elif closure == "minimal-relation-simple-summand":
                minimal_relation_socle += 1
                if row.get("outcome_kind") == "deferred-relation-socle":
                    deferred_relation_socle += 1
            elif closure == "saorin-guard-reduced-groebner":
                saorin_guard += 1
            elif closure == "syzygy-recurrence-qpa":
                syzygy_recurrence += 1
            else:
                raise ValueError(
                    "compact presentation has an unknown post-screen outcome"
                )

        flat_tail_assignments += _compact_cover_flat_tail_count(orbit)
        equal_ideal_classes += _compact_cover_nonnegative_count(
            orbit,
            "equal_ideal_classes",
        )
        filtered_isomorphism_classes += representative_count
        filtered_action_steps += _compact_cover_nonnegative_count(
            orbit,
            "filtered_action_steps",
        )
        pre_tail = orbit.get("pre_tail_closure")
        if isinstance(pre_tail, dict):
            pre_tail_kind = pre_tail.get("closure")
            if pre_tail_kind == "certified-flat-family-syzygy-recurrence":
                certified_recurrence_closures.append(pre_tail)
            elif pre_tail_kind == "relation-valuation-forced-simple-summand":
                relation_capacity_closures.append(pre_tail)
            else:
                raise ValueError("compact presentation has an unknown pre-tail closure")
        gauge = orbit.get("single_jump_gauge_transitivity_closure")
        if isinstance(gauge, dict):
            gauge_closures.append(gauge)
        hh0 = orbit.get("zeroth_hochschild_homology_closure")
        if isinstance(hh0, dict):
            hh0_closures.append(hh0)
        family_relation_socle = orbit.get("filtered_family_relation_socle_closure")
        if isinstance(family_relation_socle, dict):
            filtered_family_relation_socle_closures.append(family_relation_socle)

    universal_hh0_closures = [
        closure
        for closure in hh0_closures
        if isinstance(
            closure.get("affine_ideal_hh0_universal_certificate"),
            dict,
        )
    ]
    counts: dict[str, object] = {
        "homogeneous_orbits": homogeneous_orbit_count,
        "homogeneous_orbits_processed": len(orbit_rows),
        **_homogeneous_prefix_closure_counts(homogeneous_prefix_closures),
        **_quadratic_transverse_stage_counts(flag_stages),
        "relation_valuation_capacity_closed_homogeneous_orbits": len(
            relation_capacity_closures
        ),
        "relation_valuation_capacity_closed_raw_tail_assignments": sum(
            int(closure.get("covered_raw_tail_assignments", 0))
            for closure in relation_capacity_closures
        ),
        "certified_syzygy_recurrence_closed_homogeneous_orbits": len(
            certified_recurrence_closures
        ),
        "certified_syzygy_recurrence_covered_raw_tail_assignments": sum(
            int(closure.get("covered_raw_tail_assignments", 0))
            for closure in certified_recurrence_closures
        ),
        "certified_syzygy_recurrence_rejected_nonflat_tail_assignments": sum(
            int(closure.get("rejected_nonflat_tail_assignments", 0))
            for closure in certified_recurrence_closures
        ),
        "certified_syzygy_recurrence_closed_flat_tail_assignments": sum(
            int(closure.get("closed_flat_tail_assignments", 0))
            for closure in certified_recurrence_closures
        ),
        "single_jump_gauge_transitivity_closed_homogeneous_orbits": len(gauge_closures),
        "single_jump_gauge_transitivity_closed_flat_tail_assignments": sum(
            int(closure.get("covered_flat_tail_assignments", 0))
            for closure in gauge_closures
        ),
        "single_jump_gauge_transitivity_rejected_nonflat_tail_assignments": sum(
            int(closure.get("rejected_nonflat_tail_assignments", 0))
            for closure in gauge_closures
        ),
        "flat_tail_assignments": flat_tail_assignments,
        "equal_ideal_classes": equal_ideal_classes,
        "filtered_isomorphism_classes": filtered_isomorphism_classes,
        "filtered_action_steps": filtered_action_steps,
        "zeroth_hochschild_homology_closed_homogeneous_orbits": len(
            universal_hh0_closures
        ),
        "zeroth_hochschild_homology_closed_raw_tail_assignments": sum(
            int(
                closure["affine_ideal_hh0_universal_certificate"].get(
                    "tail_assignment_count",
                    0,
                )
            )
            for closure in universal_hh0_closures
        ),
        "zeroth_hochschild_homology_closed_flat_tail_assignments": sum(
            int(
                closure.get("affine_ideal_hh0_screen", {}).get(
                    "closed_tail_count",
                    0,
                )
            )
            for closure in hh0_closures
            if isinstance(closure.get("affine_ideal_hh0_screen"), dict)
        ),
        "filtered_family_relation_socle_closed_homogeneous_orbits": len(
            filtered_family_relation_socle_closures
        ),
        "filtered_family_relation_socle_closed_raw_tail_assignments": sum(
            int(
                closure["filtered_family_relation_socle_certificate"].get(
                    "raw_tail_assignment_count", 0
                )
            )
            for closure in filtered_family_relation_socle_closures
            if isinstance(
                closure.get("filtered_family_relation_socle_certificate"),
                dict,
            )
        ),
        "positive_grading_representatives": positive_grading,
        "quadratic_top_socle_representatives": quadratic_top_socle,
        "minimal_relation_socle_representatives": minimal_relation_socle,
        "saorin_guard_representatives": saorin_guard,
        "syzygy_recurrence_representatives": syzygy_recurrence,
        "qpa_representatives": qpa_representatives,
        "qpa_template_harvest_tasks": int(template_diagnostics["harvest_tasks"]),
        "qpa_templates_learned": int(template_diagnostics["templates_learned"]),
        "qpa_template_replay_tasks": int(template_diagnostics["replay_tasks"]),
        "qpa_template_replay_attempts": int(template_diagnostics["replay_attempts"]),
        "qpa_template_replay_statuses": dict(
            sorted(template_diagnostics["replay_statuses"].items())
        ),
        "qpa_template_closure_representatives": int(
            template_diagnostics["template_closures"]
        ),
        "qpa_profile_template_closure_representatives": int(
            template_diagnostics["profile_template_closures"]
        ),
        "qpa_template_harvest_source_closure_representatives": int(
            template_diagnostics["harvest_source_closures"]
        ),
        "qpa_local_template_transfer_closure_representatives": int(
            template_diagnostics["local_template_transfer_closures"]
        ),
        "qpa_template_harvests_with_target_transfers": int(
            template_diagnostics["harvests_with_target_transfers"]
        ),
        "qpa_template_harvests_without_target_transfers": int(
            template_diagnostics["harvests_without_target_transfers"]
        ),
        "qpa_template_harvest_policy": QPA_TEMPLATE_HARVEST_POLICY,
        "qpa_template_harvest_minimum_residual_representatives": (
            QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS
        ),
        "qpa_template_harvest_gate_initial_group_size_histogram": dict(
            sorted(
                template_diagnostics[
                    "harvest_gate_initial_group_size_histogram"
                ].items(),
                key=lambda item: int(item[0]),
            )
        ),
        "qpa_template_harvest_gate_groups_considered": int(
            template_diagnostics["harvest_gate_groups_considered"]
        ),
        "qpa_template_harvest_gate_representatives_considered": int(
            template_diagnostics["harvest_gate_representatives_considered"]
        ),
        "qpa_template_harvest_gate_groups_harvested": int(
            template_diagnostics["harvest_gate_groups_harvested"]
        ),
        "qpa_template_harvest_gate_stop_groups": dict(
            sorted(template_diagnostics["harvest_gate_stop_groups"].items())
        ),
        "qpa_template_harvest_gate_stop_representatives": dict(
            sorted(template_diagnostics["harvest_gate_stop_representatives"].items())
        ),
        "qpa_template_residual_representatives": int(
            template_diagnostics["fallback_representatives"]
        ),
        "deferred_relation_socle_representatives": deferred_relation_socle,
        "deferred_relation_socle_closure_representatives": (deferred_relation_socle),
        "qpa_template_fallback_representatives": int(
            template_diagnostics["fallback_representatives"]
        ),
        "qpa_profile_template_bank_size": len(profile_template_bank),
    }
    return counts


def _reverify_cached_v14_presentation_cover(
    profile: RankTwoProfile,
    *,
    cached_presentation: dict[str, object],
    source_global_dimension_bound: int,
    global_dimension_bound: int,
    stop_on_candidate: bool,
    qpa_executor: Executor | None,
    qpa_workers: int,
    on_progress: ProgressCallback | None,
    on_candidate: Callable[[dict[str, object]], None] | None,
) -> dict[str, object]:
    """Replay only the sparse post-screen rows of a validated v14 cover."""

    started = time.perf_counter()
    if (
        not isinstance(source_global_dimension_bound, int)
        or isinstance(source_global_dimension_bound, bool)
        or not isinstance(global_dimension_bound, int)
        or isinstance(global_dimension_bound, bool)
        or source_global_dimension_bound < 0
        or global_dimension_bound <= source_global_dimension_bound
    ):
        raise ValueError("compact presentation reuse needs a strictly larger bound")
    source_orbits = cached_presentation.get("orbits")
    source_prefix_closures = cached_presentation.get(
        "homogeneous_prefix_closures",
        [],
    )
    source_flag_stages = cached_presentation.get("flag_stages", [])
    if (
        not isinstance(source_orbits, list)
        or not all(isinstance(orbit, dict) for orbit in source_orbits)
        or not isinstance(source_prefix_closures, list)
        or not all(isinstance(row, dict) for row in source_prefix_closures)
        or not isinstance(source_flag_stages, list)
        or not all(isinstance(stage, dict) for stage in source_flag_stages)
    ):
        raise ValueError("cached compact presentation cover is malformed")

    homogeneous_prefix_closures = copy.deepcopy(source_prefix_closures)
    flag_stages = copy.deepcopy(source_flag_stages)
    source_used_quadratic_hh0 = any(
        isinstance((partition := stage.get("prefix_partition")), dict)
        and partition.get("quadratic_hh0_prefix_closure_enabled") is True
        for stage in source_flag_stages
    )
    source_used_quartic_hh0 = any(
        isinstance((partition := stage.get("prefix_partition")), dict)
        and partition.get("quartic_hh0_prefix_closure_enabled") is True
        for stage in source_flag_stages
    )

    orbit_rows: list[dict[str, object]] = []
    candidate = None
    stopped = False
    qpa_seconds_total = 0.0
    qpa_worker_seconds_total = 0.0
    profile_template_bank: list[dict[str, object]] = []
    template_diagnostics = _empty_cached_cover_template_diagnostics()

    for orbit_position, source_orbit in enumerate(source_orbits, start=1):
        source_post_screen_rows = source_orbit.get("post_screen_rows")
        pre_qpa_screen_cover = source_orbit.get("pre_qpa_screen_cover")
        if (
            not isinstance(source_post_screen_rows, list)
            or not all(isinstance(row, dict) for row in source_post_screen_rows)
            or not isinstance(pre_qpa_screen_cover, dict)
        ):
            raise ValueError("cached compact orbit has malformed cover rows")
        orbit_row = {
            key: copy.deepcopy(value)
            for key, value in source_orbit.items()
            if key != "post_screen_rows"
        }
        refreshed_rows: list[dict[str, object] | None] = [None] * len(
            source_post_screen_rows
        )
        replay_positions = []
        replay_source_rows = []
        payloads = []
        for row_position, source_row in enumerate(source_post_screen_rows):
            outcome = source_row.get("outcome")
            outcome_kind = source_row.get("outcome_kind")
            if outcome != "qpa-bounded-resolution":
                if not isinstance(source_row.get("closure"), str):
                    raise ValueError(
                        "cached compact cover has an unknown post-screen row"
                    )
                refreshed_rows[row_position] = copy.deepcopy(source_row)
                continue
            if outcome_kind not in {"qpa-over-bound", "candidate"}:
                raise ValueError(
                    "cached compact cover has malformed bounded-QPA outcome"
                )
            relations = source_row.get("relations")
            if not isinstance(relations, (list, tuple)):
                raise ValueError("cached compact QPA row has no relations")
            replay_positions.append(row_position)
            replay_source_rows.append(source_row)
            payloads.append(
                {
                    "arrows": profile.arrows,
                    "relations": copy.deepcopy(relations),
                    "cartan": profile.cartan,
                    "bound": global_dimension_bound,
                    "template_group": orbit_position,
                    "template_key": {
                        "homogeneous_orbit": source_row.get("homogeneous_orbit"),
                        "filtered_class": source_row.get("filtered_class"),
                    },
                }
            )

        if source_post_screen_rows:
            _emit_progress(
                on_progress,
                stage="cached-post-screen-cover",
                current=0,
                total=len(source_post_screen_rows),
                detail=f"cached orbit {orbit_position}/{len(source_orbits)}",
            )
        if payloads:
            (
                refreshed_results,
                batch_seconds,
                batch_template_diagnostics,
                profile_template_bank,
            ) = _verify_qpa_batch_with_module_templates(
                payloads,
                executor=qpa_executor,
                workers=qpa_workers,
                on_progress=on_progress,
                detail=f"cached orbit {orbit_position}/{len(source_orbits)}",
                inherited_template_bank=profile_template_bank,
            )
            _merge_cached_cover_template_diagnostics(
                template_diagnostics,
                batch_template_diagnostics,
            )
        else:
            refreshed_results = []
            batch_seconds = 0.0
        qpa_seconds_total += batch_seconds
        qpa_worker_seconds_total += sum(
            float(result.get("seconds", 0.0)) for result in refreshed_results
        )

        for row_position, source_row, result in zip(
            replay_positions,
            replay_source_rows,
            refreshed_results,
            strict=True,
        ):
            error = result.get("error")
            if isinstance(error, str):
                raise RuntimeError(
                    "QPA structure verification failed while reusing the "
                    f"presentation cover from G<={source_global_dimension_bound}: "
                    f"{error}"
                )
            source_was_candidate = source_row.get("outcome_kind") == "candidate"
            theory_verification = result.get("theory_verification")
            if isinstance(theory_verification, dict):
                if source_was_candidate:
                    raise CartanCandidateVerificationError(
                        "a cached finite candidate became a theory closure"
                    )
                qpa_seconds = float(result.get("seconds", 0.0))
                refreshed = _qpa_theory_row(
                    homogeneous_orbit=source_row.get("homogeneous_orbit"),
                    filtered_class=source_row.get("filtered_class"),
                    representative_tail=source_row.get("representative_tail"),
                    covered_equal_ideal_classes=source_row.get(
                        "covered_equal_ideal_classes",
                        [],
                    ),
                    covered_flat_tail_assignments=source_row.get(
                        "covered_flat_tail_assignments"
                    ),
                    verification=theory_verification,
                    seconds=qpa_seconds,
                )
                outcome_kinds = {
                    "positive_grading": "qpa-positive-grading",
                    "saorin_guard": "qpa-saorin",
                    "syzygy_recurrence": "qpa-syzygy-recurrence",
                }
                outcome_kind = outcome_kinds.get(theory_verification.get("decision"))
                if outcome_kind is None:
                    raise RuntimeError("QPA returned an unknown theory closure")
                refreshed["outcome"] = refreshed["closure"]
                refreshed["outcome_kind"] = outcome_kind
                refreshed["representative_equal_ideal_class"] = source_row.get(
                    "representative_equal_ideal_class"
                )
                refreshed["relations"] = _serialized_relation_rows(
                    source_row.get("relations")
                )
                refreshed_rows[row_position] = refreshed
                continue

            certificate = result.get("verification")
            if not isinstance(certificate, dict):
                raise RuntimeError("a QPA worker returned a malformed certificate")
            passes_candidate_checks = result.get("passes_candidate_checks") is True
            if source_was_candidate and not passes_candidate_checks:
                raise CartanCandidateVerificationError(
                    "a lower-bound finite candidate failed at the larger bound"
                )
            refreshed = copy.deepcopy(source_row)
            refreshed["verification"] = certificate
            refreshed["seconds"] = float(result.get("seconds", 0.0))
            refreshed["outcome"] = "qpa-bounded-resolution"
            refreshed["outcome_kind"] = (
                "candidate" if passes_candidate_checks else "qpa-over-bound"
            )
            refreshed_rows[row_position] = refreshed
            if passes_candidate_checks and candidate is None:
                candidate = refreshed
                if on_candidate is not None:
                    on_candidate(candidate)
                if stop_on_candidate:
                    stopped = True

        if any(row is None for row in refreshed_rows):
            raise RuntimeError("compact QPA replay did not return every row")
        compact_rows = [row for row in refreshed_rows if isinstance(row, dict)]
        orbit_row["post_screen_rows"] = compact_rows
        orbit_timings = orbit_row.get("timings")
        if isinstance(orbit_timings, dict):
            orbit_timings = dict(orbit_timings)
        else:
            orbit_timings = {}
        orbit_timings["qpa_verification"] = sum(
            float(result.get("seconds", 0.0)) for result in refreshed_results
        )
        orbit_timings["reused_presentation_cover"] = True
        orbit_row["timings"] = orbit_timings
        orbit_rows.append(orbit_row)
        if source_post_screen_rows:
            _emit_progress(
                on_progress,
                stage="cached-post-screen-cover",
                current=len(source_post_screen_rows),
                total=len(source_post_screen_rows),
                detail=f"cached orbit {orbit_position}/{len(source_orbits)}",
            )
        if stopped:
            break

    elapsed = time.perf_counter() - started
    counts = _recomputed_compact_cover_counts(
        homogeneous_orbit_count=len(source_orbits),
        orbit_rows=orbit_rows,
        homogeneous_prefix_closures=homogeneous_prefix_closures,
        flag_stages=flag_stages,
        template_diagnostics=template_diagnostics,
        profile_template_bank=profile_template_bank,
    )
    gauge_closures = [
        closure
        for orbit in orbit_rows
        if isinstance(
            closure := orbit.get("single_jump_gauge_transitivity_closure"),
            dict,
        )
    ]
    filtered_family_relation_socle_closures = [
        closure
        for orbit in orbit_rows
        if isinstance(
            closure := orbit.get("filtered_family_relation_socle_closure"),
            dict,
        )
    ]
    complete = not stopped
    return {
        "schema": PRESENTATION_SCHEMA,
        "profile": profile.id,
        "decision": "candidate" if candidate is not None else "closed",
        "complete": complete,
        "closure": (
            None
            if candidate is not None
            else (
                "every concrete quotient is theory-closed or has global "
                f"dimension > {global_dimension_bound}"
            )
        ),
        "candidate": candidate,
        "residual_outcome": "stopped-after-candidate" if stopped else None,
        "cover_scope": cached_presentation.get("cover_scope"),
        "flag_stages": flag_stages,
        "homogeneous_prefix_closures": homogeneous_prefix_closures,
        "orbits": orbit_rows,
        "zeroth_hochschild_homology_closures": [
            closure
            for orbit in orbit_rows
            if isinstance(
                closure := orbit.get("zeroth_hochschild_homology_closure"),
                dict,
            )
        ],
        "single_jump_gauge_transitivity_closures": gauge_closures,
        "filtered_family_relation_socle_closures": (
            filtered_family_relation_socle_closures
        ),
        "counts": counts,
        "timings": {
            "homogeneous_cover": 0.0,
            "partial_relation_valuation_capacity_screen": 0.0,
            "quadratic_zeroth_hochschild_homology_screen": 0.0,
            "quartic_zeroth_hochschild_homology_screen": 0.0,
            "relation_valuation_capacity_screen": 0.0,
            "single_jump_gauge_transitivity_screen": 0.0,
            "filtered_tail_census": 0.0,
            "ideal_equality_deduplication": 0.0,
            "zeroth_hochschild_homology_screen": 0.0,
            "filtered_family_relation_socle_screen": 0.0,
            "filtered_action_deduplication": 0.0,
            "positive_grading_screen": 0.0,
            "quadratic_top_socle_screen": 0.0,
            "minimal_relation_socle_screen": 0.0,
            "minimal_relation_socle_defining_section_seconds": 0.0,
            "minimal_relation_socle_deferred_seconds": 0.0,
            "qpa_verification": qpa_seconds_total,
            "qpa_verification_worker_seconds": qpa_worker_seconds_total,
            "qpa_template_harvest_worker_seconds": float(
                template_diagnostics["harvest_worker_seconds"]
            ),
            "qpa_template_replay_worker_seconds": float(
                template_diagnostics["replay_worker_seconds"]
            ),
            "qpa_template_fallback_wall_seconds": float(
                template_diagnostics["fallback_wall_seconds"]
            ),
            "qpa_template_fallback_worker_seconds": float(
                template_diagnostics["fallback_worker_seconds"]
            ),
            "total": elapsed,
        },
        "reuse": {
            "kind": "presentation-cover",
            "source_global_dimension_bound": source_global_dimension_bound,
            "reused_stages": (
                [
                    "homogeneous-cover",
                    "partial-relation-valuation-capacity-screen",
                ]
                + (
                    ["quadratic-zeroth-hochschild-homology-prefix-screen"]
                    if source_used_quadratic_hh0
                    else []
                )
                + (
                    ["quartic-zeroth-hochschild-homology-prefix-screen"]
                    if source_used_quartic_hh0
                    else []
                )
                + [
                    "relation-valuation-capacity-closures",
                ]
                + (
                    ["certified-flat-family-syzygy-recurrence-closures"]
                    if any(
                        isinstance(orbit, dict)
                        and isinstance(
                            (pre_tail := orbit.get("pre_tail_closure")),
                            dict,
                        )
                        and pre_tail.get("closure")
                        == "certified-flat-family-syzygy-recurrence"
                        for orbit in source_orbits
                    )
                    else []
                )
                + (
                    ["single-jump-gauge-transitivity-closures"]
                    if gauge_closures
                    else []
                )
                + (
                    ["filtered-family-relation-socle-closures"]
                    if filtered_family_relation_socle_closures
                    else []
                )
                + [
                    "filtered-tail-census",
                    "ideal-equality-deduplication",
                    "zeroth-hochschild-homology-screen",
                    "filtered-action-deduplication",
                    "pre-qpa-representative-screen-cover",
                    "bound-independent-post-screen-closures",
                    "quotient-representatives",
                ]
            ),
            "recomputed_stages": [
                "qpa-module-template-harvest-and-replay",
                "qpa-syzygy-recurrence-screen",
                "qpa-bounded-resolution",
            ],
        },
        "seconds": elapsed,
    }


def reverify_cached_presentation_cover(
    profile: RankTwoProfile,
    *,
    cached_presentation: dict[str, object],
    source_global_dimension_bound: int,
    global_dimension_bound: int,
    stop_on_candidate: bool = True,
    qpa_executor: Executor | None = None,
    qpa_workers: int = 1,
    on_progress: ProgressCallback | None = None,
    on_candidate: Callable[[dict[str, object]], None] | None = None,
) -> dict[str, object]:
    """Apply a new homological bound to an already validated complete cover.

    The homogeneous flags, filtered tails, and quotient representatives are
    independent of the requested global-dimension bound.  The runner validates
    that ``cached_presentation`` is a complete cover before calling this
    function.  We reconstruct every retained quotient in QPA and replace only
    the bound-specific verification rows.
    """

    if cached_presentation.get("schema") == PRESENTATION_SCHEMA:
        return _reverify_cached_v14_presentation_cover(
            profile,
            cached_presentation=cached_presentation,
            source_global_dimension_bound=source_global_dimension_bound,
            global_dimension_bound=global_dimension_bound,
            stop_on_candidate=stop_on_candidate,
            qpa_executor=qpa_executor,
            qpa_workers=qpa_workers,
            on_progress=on_progress,
            on_candidate=on_candidate,
        )

    started = time.perf_counter()
    source_schema = cached_presentation.get("schema")
    source_orbits = cached_presentation.get("orbits")
    if not isinstance(source_orbits, list):
        raise ValueError("cached presentation cover has malformed orbit rows")
    source_prefix_closures = cached_presentation.get(
        "homogeneous_prefix_closures",
        [],
    )
    if not isinstance(source_prefix_closures, list) or not all(
        isinstance(row, dict) for row in source_prefix_closures
    ):
        raise ValueError("cached presentation cover has malformed prefix closures")
    homogeneous_prefix_closures = copy.deepcopy(source_prefix_closures)
    source_flag_stages = cached_presentation.get("flag_stages", [])
    if not isinstance(source_flag_stages, list):
        raise ValueError("cached presentation cover has malformed flag stages")
    source_used_quadratic_hh0 = source_schema in {
        QUADRATIC_HH0_PRESENTATION_SCHEMA,
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and any(
        isinstance(stage, dict)
        and isinstance(
            (partition := stage.get("prefix_partition")),
            dict,
        )
        and partition.get("quadratic_hh0_prefix_closure_enabled") is True
        for stage in source_flag_stages
    )
    source_used_quartic_hh0 = source_schema in {
        QUARTIC_HH0_PRESENTATION_SCHEMA,
        TRANSVERSE_QUADRATIC_PRESENTATION_SCHEMA,
        GAUGE_TRANSITIVITY_PRESENTATION_SCHEMA,
        PRESENTATION_SCHEMA,
    } and any(
        isinstance(stage, dict)
        and isinstance(
            (partition := stage.get("prefix_partition")),
            dict,
        )
        and partition.get("quartic_hh0_prefix_closure_enabled") is True
        for stage in source_flag_stages
    )
    flag_stages = copy.deepcopy(source_flag_stages)
    if not flag_stages:
        flag_stages.append(
            {
                "kind": "precomputed-homogeneous-orbit-cover",
                "output_orbit_count": len(source_orbits),
                "profile": profile.id,
                "seconds": 0.0,
                "completeness": (
                    "relative to the caller-supplied validated orbit cover"
                ),
            }
        )
    for stage in flag_stages:
        if isinstance(stage, dict) and "representative_extension_count" in stage:
            stage.setdefault(
                "partial_relation_valuation_capacity_screen_seconds",
                0.0,
            )
            stage.setdefault(
                "quadratic_zeroth_hochschild_homology_screen_seconds",
                0.0,
            )
            stage.setdefault(
                "quartic_zeroth_hochschild_homology_screen_seconds",
                0.0,
            )
            if "prefix_partition" not in stage:
                choice_distribution = stage.get(
                    "choice_count_distribution_on_orbit_reps"
                )
                input_orbits = stage.get("input_orbit_count")
                input_raw = stage.get("input_raw_flag_count")
                representative_extensions = stage.get("representative_extension_count")
                raw_extensions = stage.get("raw_output_flag_count")
                infeasible = (
                    choice_distribution.get("0")
                    if isinstance(choice_distribution, dict)
                    else None
                )
                if infeasible is None and isinstance(choice_distribution, dict):
                    infeasible = 0
                if any(
                    not isinstance(value, int) or isinstance(value, bool) or value < 0
                    for value in (
                        input_orbits,
                        input_raw,
                        representative_extensions,
                        raw_extensions,
                        infeasible,
                    )
                ):
                    raise ValueError(
                        "cached legacy homogeneous stage has malformed accounting"
                    )
                if infeasible > input_orbits:
                    raise ValueError(
                        "cached legacy homogeneous stage has too many "
                        "infeasible parents"
                    )
                stage["prefix_partition"] = {
                    "universal_dimension_method": "rank-only-span-rank",
                    "quadratic_hh0_prefix_closure_enabled": False,
                    "quartic_hh0_prefix_closure_enabled": False,
                    "partial_relation_valuation_capacity_closure_enabled": (False),
                    "partial_relation_capacity_certificate_cache_entries": 0,
                    "input_parent_orbit_count": input_orbits,
                    "input_parent_raw_flag_count": input_raw,
                    "infeasible_parent_orbit_count": infeasible,
                    "viable_parent_orbit_count": input_orbits - infeasible,
                    "quadratic_hh0_closed_parent_orbit_count": 0,
                    "quartic_hh0_closed_parent_orbit_count": 0,
                    "capacity_closed_parent_orbit_count": 0,
                    "closed_parent_orbit_count": 0,
                    "open_viable_parent_orbit_count": input_orbits - infeasible,
                    "retained_parent_orbit_count": input_orbits,
                    "representative_child_extensions_before_pruning": (
                        representative_extensions
                    ),
                    "raw_child_extensions_before_pruning": raw_extensions,
                    "avoided_representative_child_extensions": 0,
                    "avoided_raw_child_extensions": 0,
                    "quadratic_hh0_avoided_representative_child_extensions": 0,
                    "quadratic_hh0_avoided_raw_child_extensions": 0,
                    "quartic_hh0_avoided_representative_child_extensions": 0,
                    "quartic_hh0_avoided_raw_child_extensions": 0,
                    "relation_capacity_avoided_representative_child_extensions": 0,
                    "relation_capacity_avoided_raw_child_extensions": 0,
                    "retained_representative_child_extensions": (
                        representative_extensions
                    ),
                    "retained_raw_child_extensions": raw_extensions,
                }
            partition = stage.get("prefix_partition")
            if isinstance(partition, dict):
                partition.setdefault(
                    "universal_dimension_method",
                    "rank-only-span-rank",
                )
                partition.setdefault(
                    "partial_relation_capacity_certificate_cache_entries",
                    0,
                )
                partition.setdefault(
                    "quadratic_hh0_prefix_closure_enabled",
                    False,
                )
                partition.setdefault(
                    "quartic_hh0_prefix_closure_enabled",
                    False,
                )
                partition.setdefault(
                    "quadratic_hh0_closed_parent_orbit_count",
                    0,
                )
                partition.setdefault(
                    "quartic_hh0_closed_parent_orbit_count",
                    0,
                )
                partition.setdefault(
                    "closed_parent_orbit_count",
                    int(
                        partition.get(
                            "capacity_closed_parent_orbit_count",
                            0,
                        )
                    ),
                )
                partition.setdefault(
                    "quadratic_hh0_avoided_representative_child_extensions",
                    0,
                )
                partition.setdefault(
                    "quadratic_hh0_avoided_raw_child_extensions",
                    0,
                )
                partition.setdefault(
                    "quartic_hh0_avoided_representative_child_extensions",
                    0,
                )
                partition.setdefault(
                    "quartic_hh0_avoided_raw_child_extensions",
                    0,
                )
                partition.setdefault(
                    "relation_capacity_avoided_representative_child_extensions",
                    int(
                        partition.get(
                            "avoided_representative_child_extensions",
                            0,
                        )
                    ),
                )
                partition.setdefault(
                    "relation_capacity_avoided_raw_child_extensions",
                    int(
                        partition.get(
                            "avoided_raw_child_extensions",
                            0,
                        )
                    ),
                )

    orbit_rows = []
    theory_rows = []
    qpa_rows = []
    candidate = None
    qpa_seconds_total = 0.0
    qpa_worker_seconds_total = 0.0
    profile_template_bank: list[dict[str, object]] = []
    template_diagnostics = {
        "harvest_tasks": 0,
        "harvest_worker_seconds": 0.0,
        "templates_learned": 0,
        "replay_tasks": 0,
        "replay_attempts": 0,
        "replay_worker_seconds": 0.0,
        "template_closures": 0,
        "profile_template_closures": 0,
        "harvest_source_closures": 0,
        "local_template_transfer_closures": 0,
        "harvests_with_target_transfers": 0,
        "harvests_without_target_transfers": 0,
        "harvest_gate_groups_considered": 0,
        "harvest_gate_representatives_considered": 0,
        "harvest_gate_groups_harvested": 0,
        "harvest_gate_initial_group_size_histogram": {},
        "harvest_gate_stop_groups": {},
        "harvest_gate_stop_representatives": {},
        "fallback_representatives": 0,
        "fallback_wall_seconds": 0.0,
        "fallback_worker_seconds": 0.0,
        "replay_statuses": {},
    }
    stopped = False
    for orbit_position, source_orbit in enumerate(source_orbits, start=1):
        if not isinstance(source_orbit, dict):
            raise ValueError("cached presentation cover has a malformed orbit")
        source_qpa_rows = source_orbit.get("qpa_rows")
        if not isinstance(source_qpa_rows, list):
            raise ValueError("cached presentation orbit has malformed QPA rows")
        source_theory_rows = source_orbit.get("theory_rows", [])
        if not isinstance(source_theory_rows, list):
            raise ValueError("cached presentation orbit has malformed theory rows")
        if not all(isinstance(row, dict) for row in source_theory_rows):
            raise ValueError("cached presentation has a malformed theory row")
        orbit_row = copy.deepcopy(source_orbit)
        refreshed_theory_rows = copy.deepcopy(source_theory_rows)
        refreshed_rows = []
        residual_source_rows = []
        payloads = []
        cached_screen_detail = f"cached orbit {orbit_position}/{len(source_orbits)}"
        if source_qpa_rows:
            _emit_progress(
                on_progress,
                stage="quotient-representative-screens",
                current=0,
                total=len(source_qpa_rows),
                detail=cached_screen_detail,
            )
        last_cached_screen_progress = time.monotonic()

        def emit_cached_screen_progress(completed: int) -> None:
            nonlocal last_cached_screen_progress
            progress_now = time.monotonic()
            if (
                completed == len(source_qpa_rows)
                or progress_now - last_cached_screen_progress >= 0.5
            ):
                _emit_progress(
                    on_progress,
                    stage="quotient-representative-screens",
                    current=completed,
                    total=len(source_qpa_rows),
                    detail=(
                        f"{cached_screen_detail}; "
                        f"{len(refreshed_theory_rows) - len(source_theory_rows)} "
                        f"newly theory-closed, {len(payloads)} residual"
                    ),
                )
                last_cached_screen_progress = progress_now

        for source_row_position, source_row in enumerate(
            source_qpa_rows,
            start=1,
        ):
            if not isinstance(source_row, dict):
                raise ValueError("cached presentation has a malformed QPA row")
            source_verification = source_row.get("verification")
            source_serialized_presentation = (
                source_verification.get("presentation")
                if isinstance(source_verification, dict)
                else None
            )
            relations = (
                source_serialized_presentation.get("relations")
                if isinstance(source_serialized_presentation, dict)
                else None
            )
            if not isinstance(relations, list):
                raise ValueError("cached QPA row has no serialized relations")
            grading = gf2_component_positive_grading_certificate(
                relations,
                profile.arrows,
            )
            if grading is not None:
                refreshed_theory_rows.append(
                    {
                        "homogeneous_orbit": source_row.get("homogeneous_orbit"),
                        "filtered_class": source_row.get("filtered_class"),
                        "representative_tail": source_row.get("representative_tail"),
                        "covered_equal_ideal_classes": copy.deepcopy(
                            source_row.get(
                                "covered_equal_ideal_classes",
                                [],
                            )
                        ),
                        "covered_flat_tail_assignments": source_row.get(
                            "covered_flat_tail_assignments"
                        ),
                        "closure": "positive-grading",
                        "evidence": "cartan-determinant-counterexample:5",
                        "relations": relations,
                        "grading_certificate": grading.to_dict(),
                    }
                )
                emit_cached_screen_progress(source_row_position)
                continue
            quadratic_top_socle = gf2_component_quadratic_top_socle_certificate(
                relations,
                profile.arrows,
            )
            if quadratic_top_socle.has_recurrence:
                refreshed_theory_rows.append(
                    _quadratic_top_socle_theory_row(
                        homogeneous_orbit=source_row.get("homogeneous_orbit"),
                        filtered_class=source_row.get("filtered_class"),
                        representative_tail=source_row.get("representative_tail"),
                        covered_equal_ideal_classes=source_row.get(
                            "covered_equal_ideal_classes",
                            [],
                        ),
                        covered_flat_tail_assignments=source_row.get(
                            "covered_flat_tail_assignments"
                        ),
                        relations=relations,
                        certificate=quadratic_top_socle.to_dict(),
                    )
                )
                emit_cached_screen_progress(source_row_position)
                continue
            relation_socle = gf2_component_relation_socle_recurrence_certificate(
                relations,
                profile.arrows,
                loewy_length=len(profile.layers) + 1,
            )
            if relation_socle.closes_prescribed_profile:
                refreshed_theory_rows.append(
                    _minimal_relation_socle_theory_row(
                        homogeneous_orbit=source_row.get("homogeneous_orbit"),
                        filtered_class=source_row.get("filtered_class"),
                        representative_tail=source_row.get("representative_tail"),
                        covered_equal_ideal_classes=source_row.get(
                            "covered_equal_ideal_classes",
                            [],
                        ),
                        covered_flat_tail_assignments=source_row.get(
                            "covered_flat_tail_assignments"
                        ),
                        relations=relations,
                        certificate=relation_socle.to_dict(),
                    )
                )
                emit_cached_screen_progress(source_row_position)
                continue
            residual_source_rows.append(source_row)
            payloads.append(
                {
                    "arrows": profile.arrows,
                    "relations": relations,
                    "cartan": profile.cartan,
                    "bound": global_dimension_bound,
                    "template_group": orbit_position,
                    "template_key": {
                        "homogeneous_orbit": source_row.get("homogeneous_orbit"),
                        "filtered_class": source_row.get("filtered_class"),
                    },
                }
            )
            emit_cached_screen_progress(source_row_position)
        (
            refreshed_results,
            batch_seconds,
            batch_template_diagnostics,
            profile_template_bank,
        ) = _verify_qpa_batch_with_module_templates(
            payloads,
            executor=qpa_executor,
            workers=qpa_workers,
            on_progress=on_progress,
            detail=f"cached orbit {orbit_position}/{len(source_orbits)}",
            inherited_template_bank=profile_template_bank,
        )
        for key in (
            "harvest_tasks",
            "templates_learned",
            "replay_tasks",
            "replay_attempts",
            "template_closures",
            "fallback_representatives",
        ):
            template_diagnostics[key] = int(template_diagnostics[key]) + int(
                batch_template_diagnostics[key]
            )
        for key in (
            "profile_template_closures",
            "harvest_source_closures",
            "local_template_transfer_closures",
            "harvests_with_target_transfers",
            "harvests_without_target_transfers",
            "harvest_gate_groups_considered",
            "harvest_gate_representatives_considered",
            "harvest_gate_groups_harvested",
        ):
            template_diagnostics[key] = int(template_diagnostics[key]) + int(
                batch_template_diagnostics.get(key, 0)
            )
        for key in (
            "harvest_worker_seconds",
            "replay_worker_seconds",
            "fallback_wall_seconds",
            "fallback_worker_seconds",
        ):
            template_diagnostics[key] = float(template_diagnostics[key]) + float(
                batch_template_diagnostics.get(key, 0.0)
            )
        for key in (
            "harvest_gate_initial_group_size_histogram",
            "harvest_gate_stop_groups",
            "harvest_gate_stop_representatives",
        ):
            aggregate = template_diagnostics[key]
            values = batch_template_diagnostics.get(key, {})
            if not isinstance(aggregate, dict) or not isinstance(values, dict):
                raise RuntimeError("malformed aggregate harvest-gate diagnostics")
            for value, count in values.items():
                aggregate[value] = int(aggregate.get(value, 0)) + int(count)
        statuses = template_diagnostics["replay_statuses"]
        if not isinstance(statuses, dict):
            raise RuntimeError("malformed aggregate template diagnostics")
        for status, count in batch_template_diagnostics["replay_statuses"].items():
            statuses[status] = int(statuses.get(status, 0)) + int(count)
        qpa_seconds_total += batch_seconds
        qpa_worker_seconds_total += sum(
            float(result.get("seconds", 0.0)) for result in refreshed_results
        )
        for source_row, result in zip(
            residual_source_rows,
            refreshed_results,
            strict=True,
        ):
            error = result.get("error")
            if isinstance(error, str):
                raise RuntimeError(
                    "QPA structure verification failed while reusing the "
                    f"presentation cover from G<={source_global_dimension_bound}: "
                    f"{error}"
                )
            theory_verification = result.get("theory_verification")
            if isinstance(theory_verification, dict):
                refreshed_theory_rows.append(
                    _qpa_theory_row(
                        homogeneous_orbit=source_row.get("homogeneous_orbit"),
                        filtered_class=source_row.get("filtered_class"),
                        representative_tail=source_row.get("representative_tail"),
                        covered_equal_ideal_classes=source_row.get(
                            "covered_equal_ideal_classes",
                            [],
                        ),
                        covered_flat_tail_assignments=source_row.get(
                            "covered_flat_tail_assignments"
                        ),
                        verification=theory_verification,
                        seconds=float(result.get("seconds", 0.0)),
                    )
                )
                continue
            certificate = result.get("verification")
            if not isinstance(certificate, dict):
                raise RuntimeError("a QPA worker returned a malformed certificate")
            qpa_seconds = float(result.get("seconds", 0.0))
            refreshed = copy.deepcopy(source_row)
            refreshed["verification"] = certificate
            refreshed["seconds"] = qpa_seconds
            refreshed_rows.append(refreshed)
            qpa_rows.append(refreshed)
            if result.get("passes_candidate_checks") is True:
                if candidate is None:
                    candidate = refreshed
                    if on_candidate is not None:
                        on_candidate(candidate)
                if stop_on_candidate:
                    stopped = True
                    break

        refreshed_theory_rows.sort(key=lambda row: int(row["filtered_class"]))
        theory_rows.extend(refreshed_theory_rows)
        orbit_row["theory_rows"] = refreshed_theory_rows
        orbit_row["qpa_rows"] = refreshed_rows
        orbit_row["filtered_classes"] = sorted(
            [
                {
                    "filtered_class": row["filtered_class"],
                    "equal_ideal_classes": copy.deepcopy(
                        row.get("covered_equal_ideal_classes", [])
                    ),
                    "flat_tail_weight": row.get("covered_flat_tail_assignments"),
                    "representative_tail": row.get("representative_tail"),
                    "closed_by": row.get(
                        "closure",
                        "qpa-bounded-resolution",
                    ),
                }
                for row in (*refreshed_theory_rows, *refreshed_rows)
            ],
            key=lambda component: int(component["filtered_class"]),
        )
        orbit_timings = orbit_row.get("timings")
        if isinstance(orbit_timings, dict):
            orbit_timings = dict(orbit_timings)
            orbit_timings["qpa_verification"] = sum(
                float(result.get("seconds", 0.0)) for result in refreshed_results
            )
            orbit_timings["reused_presentation_cover"] = True
            orbit_row["timings"] = orbit_timings
        orbit_rows.append(orbit_row)
        if stopped:
            break

    complete = not stopped
    elapsed = time.perf_counter() - started
    counts = copy.deepcopy(cached_presentation.get("counts"))
    if not isinstance(counts, dict):
        counts = {}
    counts["homogeneous_orbits_processed"] = len(orbit_rows)
    counts.update(_homogeneous_prefix_closure_counts(homogeneous_prefix_closures))
    counts.update(_quadratic_transverse_stage_counts(flag_stages))
    pre_tail_closures = [
        orbit.get("pre_tail_closure")
        for orbit in orbit_rows
        if isinstance(orbit, dict) and isinstance(orbit.get("pre_tail_closure"), dict)
    ]
    counts["relation_valuation_capacity_closed_homogeneous_orbits"] = len(
        pre_tail_closures
    )
    counts["relation_valuation_capacity_closed_raw_tail_assignments"] = sum(
        int(closure.get("covered_raw_tail_assignments", 0))
        for closure in pre_tail_closures
    )
    gauge_closures = [
        orbit.get("single_jump_gauge_transitivity_closure")
        for orbit in orbit_rows
        if isinstance(orbit, dict)
        and isinstance(
            orbit.get("single_jump_gauge_transitivity_closure"),
            dict,
        )
    ]
    counts["single_jump_gauge_transitivity_closed_homogeneous_orbits"] = len(
        gauge_closures
    )
    counts["single_jump_gauge_transitivity_closed_flat_tail_assignments"] = sum(
        int(closure.get("covered_flat_tail_assignments", 0))
        for closure in gauge_closures
    )
    counts["single_jump_gauge_transitivity_rejected_nonflat_tail_assignments"] = sum(
        int(closure.get("rejected_nonflat_tail_assignments", 0))
        for closure in gauge_closures
    )
    hh0_closures = [
        orbit.get("zeroth_hochschild_homology_closure")
        for orbit in orbit_rows
        if isinstance(orbit, dict)
        and isinstance(
            orbit.get("zeroth_hochschild_homology_closure"),
            dict,
        )
    ]
    universal_hh0_closures = [
        closure
        for closure in hh0_closures
        if isinstance(
            closure.get("affine_ideal_hh0_universal_certificate"),
            dict,
        )
    ]
    counts["zeroth_hochschild_homology_closed_homogeneous_orbits"] = len(
        universal_hh0_closures
    )
    counts["zeroth_hochschild_homology_closed_raw_tail_assignments"] = sum(
        int(
            closure["affine_ideal_hh0_universal_certificate"].get(
                "tail_assignment_count",
                0,
            )
        )
        for closure in universal_hh0_closures
    )
    counts["zeroth_hochschild_homology_closed_flat_tail_assignments"] = sum(
        int(
            closure.get("affine_ideal_hh0_screen", {}).get(
                "closed_tail_count",
                0,
            )
        )
        for closure in hh0_closures
        if isinstance(closure.get("affine_ideal_hh0_screen"), dict)
    )
    counts["positive_grading_representatives"] = sum(
        row.get("closure")
        in {
            "positive-grading",
            "positive-grading-reduced-groebner",
        }
        for row in theory_rows
    )
    counts["saorin_guard_representatives"] = sum(
        row.get("closure") == "saorin-guard-reduced-groebner" for row in theory_rows
    )
    counts["syzygy_recurrence_representatives"] = sum(
        row.get("closure") == "syzygy-recurrence-qpa" for row in theory_rows
    )
    counts["quadratic_top_socle_representatives"] = sum(
        row.get("closure") == "quadratic-top-socle" for row in theory_rows
    )
    counts["minimal_relation_socle_representatives"] = sum(
        row.get("closure") == "minimal-relation-simple-summand" for row in theory_rows
    )
    counts["qpa_representatives"] = len(qpa_rows)
    counts["qpa_template_harvest_tasks"] = int(template_diagnostics["harvest_tasks"])
    counts["qpa_templates_learned"] = int(template_diagnostics["templates_learned"])
    counts["qpa_template_replay_tasks"] = int(template_diagnostics["replay_tasks"])
    counts["qpa_template_replay_attempts"] = int(
        template_diagnostics["replay_attempts"]
    )
    counts["qpa_template_replay_statuses"] = dict(
        sorted(template_diagnostics["replay_statuses"].items())
    )
    counts["qpa_template_closure_representatives"] = int(
        template_diagnostics["template_closures"]
    )
    counts["qpa_profile_template_closure_representatives"] = int(
        template_diagnostics["profile_template_closures"]
    )
    counts["qpa_template_harvest_source_closure_representatives"] = int(
        template_diagnostics["harvest_source_closures"]
    )
    counts["qpa_local_template_transfer_closure_representatives"] = int(
        template_diagnostics["local_template_transfer_closures"]
    )
    counts["qpa_template_harvests_with_target_transfers"] = int(
        template_diagnostics["harvests_with_target_transfers"]
    )
    counts["qpa_template_harvests_without_target_transfers"] = int(
        template_diagnostics["harvests_without_target_transfers"]
    )
    counts["qpa_template_harvest_policy"] = QPA_TEMPLATE_HARVEST_POLICY
    counts["qpa_template_harvest_minimum_residual_representatives"] = (
        QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS
    )
    counts["qpa_template_harvest_gate_initial_group_size_histogram"] = dict(
        sorted(
            template_diagnostics["harvest_gate_initial_group_size_histogram"].items(),
            key=lambda item: int(item[0]),
        )
    )
    counts["qpa_template_harvest_gate_groups_considered"] = int(
        template_diagnostics["harvest_gate_groups_considered"]
    )
    counts["qpa_template_harvest_gate_representatives_considered"] = int(
        template_diagnostics["harvest_gate_representatives_considered"]
    )
    counts["qpa_template_harvest_gate_groups_harvested"] = int(
        template_diagnostics["harvest_gate_groups_harvested"]
    )
    counts["qpa_template_harvest_gate_stop_groups"] = dict(
        sorted(template_diagnostics["harvest_gate_stop_groups"].items())
    )
    counts["qpa_template_harvest_gate_stop_representatives"] = dict(
        sorted(template_diagnostics["harvest_gate_stop_representatives"].items())
    )
    counts["qpa_template_residual_representatives"] = int(
        template_diagnostics["fallback_representatives"]
    )
    counts["deferred_relation_socle_representatives"] = 0
    counts["deferred_relation_socle_closure_representatives"] = 0
    counts["qpa_template_fallback_representatives"] = int(
        template_diagnostics["fallback_representatives"]
    )
    counts["qpa_profile_template_bank_size"] = len(profile_template_bank)
    return {
        "schema": source_schema,
        "profile": profile.id,
        "decision": "candidate" if candidate is not None else "closed",
        "complete": complete,
        "closure": (
            None
            if candidate is not None
            else (
                "every concrete quotient is theory-closed or has global "
                f"dimension > {global_dimension_bound}"
            )
        ),
        "candidate": candidate,
        "residual_outcome": "stopped-after-candidate" if stopped else None,
        "cover_scope": cached_presentation.get("cover_scope"),
        "flag_stages": flag_stages,
        "homogeneous_prefix_closures": homogeneous_prefix_closures,
        "orbits": orbit_rows,
        "zeroth_hochschild_homology_closures": [
            orbit["zeroth_hochschild_homology_closure"]
            for orbit in orbit_rows
            if isinstance(
                orbit.get("zeroth_hochschild_homology_closure"),
                dict,
            )
        ],
        "single_jump_gauge_transitivity_closures": gauge_closures,
        "theory_rows": theory_rows,
        "qpa_rows": qpa_rows,
        "counts": counts,
        "timings": {
            "homogeneous_cover": 0.0,
            "partial_relation_valuation_capacity_screen": 0.0,
            "quadratic_zeroth_hochschild_homology_screen": 0.0,
            "quartic_zeroth_hochschild_homology_screen": 0.0,
            "relation_valuation_capacity_screen": 0.0,
            "single_jump_gauge_transitivity_screen": 0.0,
            "filtered_tail_census": 0.0,
            "ideal_equality_deduplication": 0.0,
            "zeroth_hochschild_homology_screen": 0.0,
            "filtered_family_relation_socle_screen": 0.0,
            "filtered_action_deduplication": 0.0,
            "positive_grading_screen": 0.0,
            "quadratic_top_socle_screen": 0.0,
            "minimal_relation_socle_screen": 0.0,
            "qpa_verification": qpa_seconds_total,
            "qpa_verification_worker_seconds": qpa_worker_seconds_total,
            "qpa_template_harvest_worker_seconds": float(
                template_diagnostics["harvest_worker_seconds"]
            ),
            "qpa_template_replay_worker_seconds": float(
                template_diagnostics["replay_worker_seconds"]
            ),
            "qpa_template_fallback_wall_seconds": float(
                template_diagnostics["fallback_wall_seconds"]
            ),
            "qpa_template_fallback_worker_seconds": float(
                template_diagnostics["fallback_worker_seconds"]
            ),
            "total": elapsed,
        },
        "reuse": {
            "kind": "presentation-cover",
            "source_global_dimension_bound": source_global_dimension_bound,
            "reused_stages": (
                [
                    "homogeneous-cover",
                    "partial-relation-valuation-capacity-screen",
                ]
                + (
                    ["quadratic-zeroth-hochschild-homology-prefix-screen"]
                    if source_used_quadratic_hh0
                    else []
                )
                + (
                    ["quartic-zeroth-hochschild-homology-prefix-screen"]
                    if source_used_quartic_hh0
                    else []
                )
                + [
                    "relation-valuation-capacity-closures",
                ]
                + (
                    ["certified-flat-family-syzygy-recurrence-closures"]
                    if any(
                        isinstance(orbit, dict)
                        and isinstance(
                            (pre_tail := orbit.get("pre_tail_closure")),
                            dict,
                        )
                        and pre_tail.get("closure")
                        == "certified-flat-family-syzygy-recurrence"
                        for orbit in source_orbits
                    )
                    else []
                )
                + (
                    ["single-jump-gauge-transitivity-closures"]
                    if gauge_closures
                    else []
                )
                + [
                    "filtered-tail-census",
                    "ideal-equality-deduplication",
                    "zeroth-hochschild-homology-screen",
                    "filtered-action-deduplication",
                    "quotient-representatives",
                ]
            ),
            "recomputed_stages": [
                "positive-grading-screen",
                "quadratic-top-socle-screen",
                "minimal-relation-socle-screen",
                "qpa-module-template-harvest-and-replay",
                "qpa-syzygy-recurrence-screen",
                "qpa-bounded-resolution",
            ],
        },
        "seconds": elapsed,
    }


def reverify_cached_candidate(
    profile: RankTwoProfile,
    *,
    cached_candidate: dict[str, object],
    source_global_dimension_bound: int,
    global_dimension_bound: int,
    on_progress: ProgressCallback | None = None,
    on_candidate: Callable[[dict[str, object]], None] | None = None,
) -> dict[str, object]:
    """Recheck one lower-bound finite candidate at the requested bound."""

    started = time.perf_counter()
    source_verification = cached_candidate.get("verification")
    serialized_presentation = (
        source_verification.get("presentation")
        if isinstance(source_verification, dict)
        else None
    )
    relations = (
        serialized_presentation.get("relations")
        if isinstance(serialized_presentation, dict)
        else None
    )
    if not isinstance(relations, list):
        raise ValueError("cached candidate has no serialized relations")
    _emit_progress(
        on_progress,
        stage="qpa-candidate-verification",
        current=0,
        total=1,
        detail=f"candidate from G<={source_global_dimension_bound}",
    )
    verification = verify_gf2_bipartite_cartan_candidate(
        arrow_counts=profile.arrows,
        relations=relations,
        expected_repository_cartan=profile.cartan,
        bound=global_dimension_bound,
    )
    if not verification.passes_candidate_checks:
        raise CartanCandidateVerificationError(
            "a lower-bound finite candidate failed at the larger requested bound"
        )
    elapsed = time.perf_counter() - started
    _emit_progress(
        on_progress,
        stage="qpa-candidate-verification",
        current=1,
        total=1,
        detail="candidate rechecked",
    )
    candidate = copy.deepcopy(cached_candidate)
    candidate["verification"] = verification.to_dict()
    candidate["seconds"] = elapsed
    candidate["outcome"] = "qpa-bounded-resolution"
    candidate["outcome_kind"] = "candidate"
    candidate["relations"] = copy.deepcopy(relations)
    if on_candidate is not None:
        on_candidate(candidate)
    orbit_index = candidate.get("homogeneous_orbit")
    return {
        "schema": PRESENTATION_SCHEMA,
        "profile": profile.id,
        "decision": "candidate",
        "complete": False,
        "closure": None,
        "candidate": candidate,
        "residual_outcome": "stopped-after-candidate",
        "cover_scope": (
            "one previously QPA-certified finite quotient; the residual "
            "presentation cover was not rescanned"
        ),
        "flag_stages": [],
        "orbits": [
            {
                "homogeneous_orbit": orbit_index,
                "post_screen_rows": [candidate],
                "timings": {
                    "qpa_verification": elapsed,
                    "total": elapsed,
                },
            }
        ],
        "counts": {
            "homogeneous_orbits_processed": 1,
            "qpa_representatives": 1,
        },
        "timings": {
            "homogeneous_cover": 0.0,
            "relation_valuation_capacity_screen": 0.0,
            "filtered_tail_census": 0.0,
            "ideal_equality_deduplication": 0.0,
            "zeroth_hochschild_homology_screen": 0.0,
            "filtered_family_relation_socle_screen": 0.0,
            "filtered_action_deduplication": 0.0,
            "qpa_verification": elapsed,
            "total": elapsed,
        },
        "reuse": {
            "kind": "finite-candidate",
            "source_global_dimension_bound": source_global_dimension_bound,
            "recomputed_stages": ["qpa-candidate-verification"],
        },
        "seconds": elapsed,
    }


def analyze_profile_presentations(
    profile: RankTwoProfile,
    *,
    global_dimension_bound: int,
    limits: CampaignLimits,
    stop_on_candidate: bool = True,
    allow_relation_valuation_capacity_closure: bool = True,
    allow_partial_relation_valuation_capacity_closure: bool = True,
    allow_quadratic_zeroth_hochschild_homology_closure: bool = True,
    allow_quartic_zeroth_hochschild_homology_closure: bool = True,
    allow_zeroth_hochschild_homology_closure: bool = True,
    allow_universal_zeroth_hochschild_homology_closure: bool = True,
    allow_filtered_family_relation_socle_closure: bool = True,
    allow_single_jump_gauge_transitivity_closure: bool = True,
    allow_automatic_line_recurrence_closure: bool = True,
    allow_cubic_target_aware_quadratic_stage: bool = True,
    homogeneous_orbits: Sequence[GF2BipartiteFlagOrbit] | None = None,
    homogeneous_prefix_orbits: (Sequence[GF2BipartiteFlagOrbit] | None) = None,
    _always_harvest_for_benchmark: bool = False,
    _stop_after_homogeneous_degree: int | None = None,
    qpa_executor: Executor | None = None,
    qpa_workers: int = 1,
    on_progress: ProgressCallback | None = None,
    on_candidate: Callable[[dict[str, object]], None] | None = None,
) -> dict[str, object]:
    """Exhaust one supported binary profile, subject only to explicit caps."""

    started = time.perf_counter()
    timings = {
        "homogeneous_cover": 0.0,
        "partial_relation_valuation_capacity_screen": 0.0,
        "quadratic_zeroth_hochschild_homology_screen": 0.0,
        "quartic_zeroth_hochschild_homology_screen": 0.0,
        "relation_valuation_capacity_screen": 0.0,
        "automatic_line_recurrence_screen": 0.0,
        "single_jump_gauge_transitivity_screen": 0.0,
        "filtered_tail_census": 0.0,
        "ideal_equality_deduplication": 0.0,
        "zeroth_hochschild_homology_screen": 0.0,
        "filtered_family_relation_socle_screen": 0.0,
        "filtered_action_deduplication": 0.0,
        "positive_grading_screen": 0.0,
        "quadratic_top_socle_screen": 0.0,
        "minimal_relation_socle_screen": 0.0,
        "qpa_verification": 0.0,
        "qpa_verification_worker_seconds": 0.0,
    }
    arrows = profile.arrows
    flag_stages = []
    homogeneous_prefix_closures: list[dict[str, object]] = []
    if homogeneous_orbits is not None and homogeneous_prefix_orbits is not None:
        raise ValueError(
            "terminal homogeneous orbits and homogeneous-prefix orbits "
            "are mutually exclusive"
        )
    expected_dimensions = (*profile.layers, (0, 0))
    if _stop_after_homogeneous_degree is not None and (
        not isinstance(_stop_after_homogeneous_degree, int)
        or isinstance(_stop_after_homogeneous_degree, bool)
        or not 2 <= _stop_after_homogeneous_degree < len(expected_dimensions)
    ):
        raise ValueError(
            "the homogeneous benchmark boundary must be a nonterminal "
            "degree at least two"
        )
    if _stop_after_homogeneous_degree is not None and homogeneous_orbits is not None:
        raise ValueError(
            "a homogeneous benchmark boundary cannot follow a terminal cover"
        )
    if homogeneous_orbits is None:
        if homogeneous_prefix_orbits is None:
            parents = (gf2_initial_bipartite_flag_orbit(arrows),)
            first_degree = 2
            targets = expected_dimensions[1:]
        else:
            parents = tuple(homogeneous_prefix_orbits)
            if not parents:
                raise ValueError(
                    "a precomputed homogeneous-orbit prefix cover is empty"
                )
            if (
                limits.homogeneous_orbits_per_profile is not None
                and len(parents) > limits.homogeneous_orbits_per_profile
            ):
                raise ValueError(
                    "the precomputed homogeneous-orbit prefix cover exceeds "
                    "the configured profile cap"
                )
            prefix_degree = len(parents[0].signature)
            if not 1 <= prefix_degree < len(expected_dimensions):
                raise ValueError(
                    "a precomputed homogeneous-orbit prefix must stop "
                    "before the terminal homogeneous cover"
                )
            for orbit in parents:
                if (
                    not isinstance(orbit, GF2BipartiteFlagOrbit)
                    or len(orbit.signature) != prefix_degree
                    or tuple(
                        (len(layer[0]), len(layer[1])) for layer in orbit.signature
                    )
                    != expected_dimensions[:prefix_degree]
                ):
                    raise ValueError(
                        "a precomputed homogeneous-orbit prefix does not "
                        "match the profile"
                    )
            if len({orbit.signature for orbit in parents}) != len(parents):
                raise ValueError(
                    "a precomputed homogeneous-orbit prefix cover contains "
                    "duplicate representatives"
                )
            first_degree = prefix_degree + 1
            targets = expected_dimensions[prefix_degree:]
            flag_stages.append(
                {
                    "kind": "precomputed-homogeneous-orbit-prefix",
                    "degree": prefix_degree,
                    "target_dimensions": list(expected_dimensions[prefix_degree - 1]),
                    "output_orbit_count": len(parents),
                    "output_raw_flag_count": sum(
                        parent.raw_weight for parent in parents
                    ),
                    "profile": profile.id,
                    "seconds": 0.0,
                    "completeness": (
                        "relative to the caller-supplied validated "
                        "homogeneous-prefix orbit cover"
                    ),
                }
            )
        if (
            _stop_after_homogeneous_degree is not None
            and _stop_after_homogeneous_degree < first_degree
        ):
            raise ValueError(
                "the homogeneous benchmark boundary precedes the first generated degree"
            )
        for stage_index, (degree, target) in enumerate(
            zip(
                range(first_degree, first_degree + len(targets)),
                targets,
                strict=True,
            )
        ):
            _emit_progress(
                on_progress,
                stage="homogeneous-cover",
                current=stage_index,
                total=len(targets),
                detail=f"building degree {degree}",
            )
            stage_started = time.perf_counter()
            (
                retained_parents,
                prefix_closures,
                prefix_partition,
                partial_capacity_seconds,
                quadratic_hh0_prefix_seconds,
                quartic_hh0_prefix_seconds,
            ) = _partition_homogeneous_prefix_parents(
                parents,
                arrows=arrows,
                layers=profile.layers,
                degree=degree,
                target=target,
                allow_capacity_closure=(
                    allow_partial_relation_valuation_capacity_closure
                ),
                allow_quadratic_hh0_closure=(
                    allow_quadratic_zeroth_hochschild_homology_closure
                    and (
                        degree == 3
                        or (
                            homogeneous_prefix_orbits is not None
                            and stage_index == 0
                            and len(parents[0].signature) >= 2
                        )
                    )
                ),
                allow_quartic_hh0_closure=(
                    allow_quartic_zeroth_hochschild_homology_closure
                    and (
                        degree == 4
                        or (
                            homogeneous_prefix_orbits is not None
                            and stage_index == 0
                            and len(parents[0].signature) >= 3
                        )
                    )
                ),
                quartic_target_dimensions=(
                    expected_dimensions[3] if len(expected_dimensions) > 3 else None
                ),
            )
            homogeneous_prefix_closures.extend(prefix_closures)
            extension_count = int(
                prefix_partition["retained_representative_child_extensions"]
            )
            transverse_quadratic_stage = (
                degree == 2
                and homogeneous_prefix_orbits is None
                and allow_quadratic_zeroth_hochschild_homology_closure
                and bool(retained_parents)
            )
            cubic_target = (
                expected_dimensions[degree]
                if degree < len(expected_dimensions)
                else None
            )
            ordinary_next_target = (
                cubic_target
                if cubic_target is not None
                and any(cubic_target)
                else None
            )
            target_aware_quadratic_stage = (
                transverse_quadratic_stage
                and allow_cubic_target_aware_quadratic_stage
                and cubic_target is not None
                and any(cubic_target)
            )
            transverse_counts = None
            transverse_orbit_lower_bound = None
            if transverse_quadratic_stage:
                transverse_counts = gf2_bipartite_quadratic_transverse_pair_counts(
                    arrows,
                    target,
                )
                (
                    unconstrained_quadratic_flags,
                    transverse_quadratic_flags,
                    _obstructed_quadratic_flags,
                ) = transverse_counts
                if (
                    extension_count != unconstrained_quadratic_flags
                    or int(prefix_partition["retained_raw_child_extensions"])
                    != unconstrained_quadratic_flags
                    or len(retained_parents) != 1
                    or retained_parents[0].raw_weight != 1
                ):
                    raise RuntimeError(
                        "the transverse quadratic stage did not begin from "
                        "the unique degree-one flag"
                    )
                group_order = gf2_bipartite_arrow_change_order(arrows)
                transverse_orbit_lower_bound = (
                    transverse_quadratic_flags + group_order - 1
                ) // group_order
            timings["partial_relation_valuation_capacity_screen"] += (
                partial_capacity_seconds
            )
            timings["quadratic_zeroth_hochschild_homology_screen"] += (
                quadratic_hh0_prefix_seconds
            )
            timings["quartic_zeroth_hochschild_homology_screen"] += (
                quartic_hh0_prefix_seconds
            )
            if (
                transverse_quadratic_stage
                and not target_aware_quadratic_stage
                and transverse_orbit_lower_bound is not None
                and limits.homogeneous_orbits_per_profile is not None
                and transverse_orbit_lower_bound > limits.homogeneous_orbits_per_profile
            ):
                stage_wall_seconds = time.perf_counter() - stage_started
                stage_seconds = (
                    stage_wall_seconds
                    - partial_capacity_seconds
                    - quadratic_hh0_prefix_seconds
                    - quartic_hh0_prefix_seconds
                )
                timings["homogeneous_cover"] += stage_seconds
                flag_stages.append(
                    {
                        "kind": ("quadratic-hh0-transverse-orbit-lower-bound-cap"),
                        "degree": degree,
                        "target_dimensions": list(target),
                        "unconstrained_representative_extension_count": (
                            transverse_counts[0]
                        ),
                        "transverse_representative_extension_count": (
                            transverse_counts[1]
                        ),
                        "quadratic_hh0_rejected_representative_extensions": (
                            transverse_counts[2]
                        ),
                        "output_orbit_count_lower_bound": (
                            transverse_orbit_lower_bound
                        ),
                        "homogeneous_orbit_cap": (
                            limits.homogeneous_orbits_per_profile
                        ),
                        "cap_scope": (
                            "conservative-pre-lookahead-full-transverse-cover"
                            if target_aware_quadratic_stage
                            else "full-transverse-cover"
                        ),
                        "cubic_target_aware_eligible": (target_aware_quadratic_stage),
                        **(
                            {"required_cubic_dimensions": list(cubic_target)}
                            if target_aware_quadratic_stage
                            else {}
                        ),
                        "prefix_partition": prefix_partition,
                        "partial_relation_valuation_capacity_screen_seconds": (
                            partial_capacity_seconds
                        ),
                        "quadratic_zeroth_hochschild_homology_screen_seconds": (
                            quadratic_hh0_prefix_seconds
                        ),
                        "quartic_zeroth_hochschild_homology_screen_seconds": (
                            quartic_hh0_prefix_seconds
                        ),
                        "seconds": stage_seconds,
                    }
                )
                return _parked(
                    profile,
                    stage="homogeneous-cover",
                    reason=(
                        (
                            "conservative pre-lookahead full-transverse "
                            if target_aware_quadratic_stage
                            else "degree-2 transverse "
                        )
                        + "orbit-count lower bound "
                        f"{transverse_orbit_lower_bound} exceeds cap "
                        f"{limits.homogeneous_orbits_per_profile}"
                    ),
                    started=started,
                    flag_stages=flag_stages,
                    timings=timings,
                    homogeneous_prefix_closures=(homogeneous_prefix_closures),
                )
            if (
                not transverse_quadratic_stage
                and limits.homogeneous_extensions_per_stage is not None
                and extension_count > limits.homogeneous_extensions_per_stage
            ):
                stage_wall_seconds = time.perf_counter() - stage_started
                stage_seconds = (
                    stage_wall_seconds
                    - partial_capacity_seconds
                    - quadratic_hh0_prefix_seconds
                    - quartic_hh0_prefix_seconds
                )
                timings["homogeneous_cover"] += stage_seconds
                flag_stages.append(
                    {
                        "kind": "homogeneous-flag-extension-cap",
                        "degree": degree,
                        "target_dimensions": list(target),
                        "estimated_representative_extensions": (extension_count),
                        "prefix_partition": prefix_partition,
                        "partial_relation_valuation_capacity_screen_seconds": (
                            partial_capacity_seconds
                        ),
                        "quadratic_zeroth_hochschild_homology_screen_seconds": (
                            quadratic_hh0_prefix_seconds
                        ),
                        "quartic_zeroth_hochschild_homology_screen_seconds": (
                            quartic_hh0_prefix_seconds
                        ),
                        "seconds": stage_seconds,
                    }
                )
                return _parked(
                    profile,
                    stage="homogeneous-cover",
                    reason=(
                        f"degree-{degree} representative-extension estimate "
                        f"{extension_count} exceeds cap "
                        f"{limits.homogeneous_extensions_per_stage}"
                    ),
                    started=started,
                    flag_stages=flag_stages,
                    timings=timings,
                    homogeneous_prefix_closures=(homogeneous_prefix_closures),
                )
            if retained_parents:
                progress_forwarder = (
                    _FlagOrbitProgressForwarder(
                        on_progress,
                        degree=degree,
                    )
                    if on_progress is not None
                    else None
                )
                progress_callback = progress_forwarder
                if target_aware_quadratic_stage:
                    work_limit_values = (
                        limits.homogeneous_extensions_per_stage,
                        limits.target_aware_graph_rank_tests_per_stage,
                        limits.homogeneous_extensions_per_stage,
                        limits.homogeneous_orbits_per_profile,
                    )
                    work_limits = (
                        None
                        if all(value is None for value in work_limit_values)
                        else GF2BipartiteTargetAwareQuadraticWorkLimits(
                            factorized_subspace_choices=(
                                limits.homogeneous_extensions_per_stage
                            ),
                            graph_rank_tests=(
                                limits.target_aware_graph_rank_tests_per_stage
                            ),
                            compatible_graph_choices=(
                                limits.homogeneous_extensions_per_stage
                            ),
                            output_orbits=(limits.homogeneous_orbits_per_profile),
                        )
                    )
                    try:
                        stage = gf2_bipartite_target_aware_quadratic_flag_orbit_stage(
                            arrows,
                            quadratic_target_dimensions=target,
                            required_cubic_dimensions=cubic_target,
                            work_limits=work_limits,
                            progress=progress_callback,
                        )
                    except GF2BipartiteTargetAwareQuadraticWorkLimitExceeded as error:
                        if progress_forwarder is not None:
                            progress_forwarder.flush()
                        stage_wall_seconds = time.perf_counter() - stage_started
                        stage_seconds = (
                            stage_wall_seconds
                            - partial_capacity_seconds
                            - quadratic_hh0_prefix_seconds
                            - quartic_hh0_prefix_seconds
                        )
                        timings["homogeneous_cover"] += stage_seconds
                        flag_stages.append(
                            {
                                "kind": ("quadratic-hh0-cubic-target-aware-work-cap"),
                                "degree": degree,
                                "target_dimensions": list(target),
                                "required_cubic_dimensions": list(cubic_target),
                                "work_limits": work_limits.to_dict(),
                                "work_limit_stop": error.to_dict(),
                                "prefix_partition": prefix_partition,
                                "partial_relation_valuation_capacity_screen_seconds": (
                                    partial_capacity_seconds
                                ),
                                "quadratic_zeroth_hochschild_homology_screen_seconds": (
                                    quadratic_hh0_prefix_seconds
                                ),
                                "quartic_zeroth_hochschild_homology_screen_seconds": (
                                    quartic_hh0_prefix_seconds
                                ),
                                "seconds": stage_seconds,
                            }
                        )
                        return _parked(
                            profile,
                            stage="homogeneous-cover",
                            reason=str(error),
                            started=started,
                            flag_stages=flag_stages,
                            timings=timings,
                            homogeneous_prefix_closures=(homogeneous_prefix_closures),
                        )
                elif transverse_quadratic_stage:
                    stage = gf2_bipartite_transverse_quadratic_flag_orbit_stage(
                        arrows,
                        target_dimensions=target,
                        progress=progress_callback,
                    )
                else:
                    try:
                        stage = gf2_bipartite_flag_orbit_stage(
                            retained_parents,
                            arrows,
                            degree=degree,
                            target_dimensions=target,
                            required_next_dimensions=ordinary_next_target,
                            max_parent_subspace_choices=(
                                limits.homogeneous_extensions_per_stage
                            ),
                            progress=progress_callback,
                        )
                    except GF2BipartiteOrdinaryStageWorkLimitExceeded as error:
                        if progress_forwarder is not None:
                            progress_forwarder.flush()
                        stage_wall_seconds = time.perf_counter() - stage_started
                        stage_seconds = (
                            stage_wall_seconds
                            - partial_capacity_seconds
                            - quadratic_hh0_prefix_seconds
                            - quartic_hh0_prefix_seconds
                        )
                        timings["homogeneous_cover"] += stage_seconds
                        flag_stages.append(
                            {
                                "kind": "homogeneous-flag-parent-work-cap",
                                "degree": degree,
                                "target_dimensions": list(target),
                                "estimated_representative_extensions": (
                                    extension_count
                                ),
                                "work_limit_stop": error.to_dict(),
                                "prefix_partition": prefix_partition,
                                "partial_relation_valuation_capacity_screen_seconds": (
                                    partial_capacity_seconds
                                ),
                                "quadratic_zeroth_hochschild_homology_screen_seconds": (
                                    quadratic_hh0_prefix_seconds
                                ),
                                "quartic_zeroth_hochschild_homology_screen_seconds": (
                                    quartic_hh0_prefix_seconds
                                ),
                                "seconds": stage_seconds,
                            }
                        )
                        return _parked(
                            profile,
                            stage="homogeneous-cover",
                            reason=str(error),
                            started=started,
                            flag_stages=flag_stages,
                            timings=timings,
                            homogeneous_prefix_closures=(
                                homogeneous_prefix_closures
                            ),
                        )
                if progress_forwarder is not None:
                    progress_forwarder.flush()
                summary = stage.summary_dict()
                parents = stage.orbits
            else:
                summary = _empty_homogeneous_flag_stage_summary(
                    degree=degree,
                    target=target,
                    partition=prefix_partition,
                )
                parents = ()
            if transverse_quadratic_stage:
                if summary.get(
                    "unconstrained_representative_extension_count"
                ) != extension_count or summary.get(
                    "unconstrained_raw_output_flag_count"
                ) != int(prefix_partition["retained_raw_child_extensions"]):
                    raise RuntimeError(
                        "the quadratic transverse stage does not reconstruct "
                        "its unconstrained prefix partition"
                    )
            elif int(
                summary["representative_extension_count"]
            ) != extension_count or int(summary["raw_output_flag_count"]) != int(
                prefix_partition["retained_raw_child_extensions"]
            ):
                raise RuntimeError(
                    "homogeneous-prefix partition does not reconstruct "
                    "the retained extension stage"
                )
            if not transverse_quadratic_stage:
                summary["estimated_representative_extensions"] = extension_count
            summary["prefix_partition"] = prefix_partition
            stage_wall_seconds = time.perf_counter() - stage_started
            stage_seconds = (
                stage_wall_seconds
                - partial_capacity_seconds
                - quadratic_hh0_prefix_seconds
                - quartic_hh0_prefix_seconds
            )
            summary["seconds"] = stage_seconds
            summary["partial_relation_valuation_capacity_screen_seconds"] = (
                partial_capacity_seconds
            )
            summary["quadratic_zeroth_hochschild_homology_screen_seconds"] = (
                quadratic_hh0_prefix_seconds
            )
            summary["quartic_zeroth_hochschild_homology_screen_seconds"] = (
                quartic_hh0_prefix_seconds
            )
            timings["homogeneous_cover"] += stage_seconds
            flag_stages.append(summary)
            _emit_progress(
                on_progress,
                stage="homogeneous-cover",
                current=stage_index + 1,
                total=len(targets),
                detail=f"degree {degree}: {len(parents)} orbits",
            )
            if (
                limits.homogeneous_orbits_per_profile is not None
                and len(parents) > limits.homogeneous_orbits_per_profile
            ):
                return _parked(
                    profile,
                    stage="homogeneous-cover",
                    reason=(
                        f"degree-{degree} orbit count {len(parents)} exceeds "
                        f"cap {limits.homogeneous_orbits_per_profile}"
                    ),
                    started=started,
                    flag_stages=flag_stages,
                    timings=timings,
                    homogeneous_prefix_closures=(homogeneous_prefix_closures),
                )
            if not parents:
                elapsed = time.perf_counter() - started
                timings["total"] = elapsed
                prefix_closed = bool(homogeneous_prefix_closures)
                return {
                    "schema": PRESENTATION_SCHEMA,
                    "profile": profile.id,
                    "decision": "closed",
                    "complete": True,
                    "closure": (
                        "homogeneous-prefix-theory-or-nonrealizable"
                        if prefix_closed
                        else "nonrealizable"
                    ),
                    "detail": (
                        (
                            "every realizable branch is closed by the "
                            "homogeneous-prefix theory screens "
                            "and every retained branch is nonrealizable"
                        )
                        if prefix_closed
                        else (
                            "the exact homogeneous quotient-flag cover is "
                            f"empty at degree {degree}"
                        )
                    ),
                    "flag_stages": flag_stages,
                    "homogeneous_prefix_closures": (homogeneous_prefix_closures),
                    "orbits": [],
                    "counts": {
                        "homogeneous_orbits": 0,
                        "homogeneous_orbits_processed": 0,
                        **_homogeneous_prefix_closure_counts(
                            homogeneous_prefix_closures
                        ),
                        **_quadratic_transverse_stage_counts(flag_stages),
                        "relation_valuation_capacity_closed_homogeneous_orbits": 0,
                        "relation_valuation_capacity_closed_raw_tail_assignments": 0,
                        "certified_syzygy_recurrence_closed_homogeneous_orbits": 0,
                        "certified_syzygy_recurrence_covered_raw_tail_assignments": 0,
                        "certified_syzygy_recurrence_rejected_nonflat_tail_assignments": 0,
                        "certified_syzygy_recurrence_closed_flat_tail_assignments": 0,
                        "single_jump_gauge_transitivity_closed_homogeneous_orbits": 0,
                        "single_jump_gauge_transitivity_closed_flat_tail_assignments": 0,
                        "single_jump_gauge_transitivity_rejected_nonflat_tail_assignments": 0,
                        "zeroth_hochschild_homology_closed_homogeneous_orbits": 0,
                        "zeroth_hochschild_homology_closed_raw_tail_assignments": 0,
                        "zeroth_hochschild_homology_closed_flat_tail_assignments": 0,
                        "filtered_family_relation_socle_closed_homogeneous_orbits": 0,
                        "filtered_family_relation_socle_closed_raw_tail_assignments": 0,
                        "flat_tail_assignments": 0,
                        "equal_ideal_classes": 0,
                        "filtered_isomorphism_classes": 0,
                        "filtered_action_steps": 0,
                        "positive_grading_representatives": 0,
                        "quadratic_top_socle_representatives": 0,
                        "minimal_relation_socle_representatives": 0,
                        "saorin_guard_representatives": 0,
                        "syzygy_recurrence_representatives": 0,
                        "qpa_representatives": 0,
                    },
                    "timings": timings,
                    "seconds": elapsed,
                }
            if _stop_after_homogeneous_degree == degree:
                elapsed = time.perf_counter() - started
                timings["total"] = elapsed
                output_orbit_counts = [
                    int(row["output_orbit_count"])
                    for row in flag_stages
                    if "output_orbit_count" in row
                ]
                output_raw_flag_counts = [
                    int(row["raw_output_flag_count"])
                    for row in flag_stages
                    if "raw_output_flag_count" in row
                ]
                return {
                    "schema": PRESENTATION_SCHEMA,
                    "profile": profile.id,
                    "decision": "stage-complete",
                    "complete": False,
                    "stage_complete": True,
                    "profile_complete": False,
                    "closure": None,
                    "detail": (
                        "the exact homogeneous prefix is complete through "
                        f"degree {degree}; no profile closure is claimed"
                    ),
                    "benchmark_boundary_degree": degree,
                    "flag_stages": flag_stages,
                    "homogeneous_prefix_closures": (homogeneous_prefix_closures),
                    "orbits": [],
                    "counts": {
                        "completed_homogeneous_degree": degree,
                        "homogeneous_prefix_orbits": len(parents),
                        "homogeneous_prefix_raw_flag_weight": sum(
                            parent.raw_weight for parent in parents
                        ),
                        "homogeneous_stage_output_orbits": (output_orbit_counts),
                        "homogeneous_stage_output_raw_flags": (output_raw_flag_counts),
                        "homogeneous_orbits": 0,
                        "homogeneous_orbits_processed": 0,
                        **_homogeneous_prefix_closure_counts(
                            homogeneous_prefix_closures
                        ),
                        **_quadratic_transverse_stage_counts(flag_stages),
                    },
                    "timings": timings,
                    "seconds": elapsed,
                }
    else:
        parents = tuple(homogeneous_orbits)
        if not parents:
            raise ValueError("a precomputed homogeneous-orbit cover is empty")
        if (
            limits.homogeneous_orbits_per_profile is not None
            and len(parents) > limits.homogeneous_orbits_per_profile
        ):
            raise ValueError(
                "the precomputed homogeneous-orbit cover exceeds the "
                "configured profile cap"
            )
        for orbit in parents:
            if (
                not isinstance(orbit, GF2BipartiteFlagOrbit)
                or len(orbit.signature) != len(expected_dimensions)
                or tuple((len(layer[0]), len(layer[1])) for layer in orbit.signature)
                != expected_dimensions
            ):
                raise ValueError(
                    "a precomputed homogeneous orbit does not match the profile"
                )
        flag_stages.append(
            {
                "kind": "precomputed-homogeneous-orbit-cover",
                "output_orbit_count": len(parents),
                "profile": profile.id,
                "seconds": 0.0,
                "completeness": (
                    "relative to the caller-supplied validated orbit cover"
                ),
            }
        )

    orbit_rows = []
    total_flat_tails = 0
    total_relation_capacity_orbits = 0
    total_relation_capacity_raw_tails = 0
    total_certified_recurrence_orbits = 0
    total_certified_recurrence_raw_tails = 0
    total_certified_recurrence_nonflat_tails = 0
    total_certified_recurrence_flat_tails = 0
    total_single_jump_gauge_orbits = 0
    total_single_jump_gauge_flat_tails = 0
    total_single_jump_gauge_nonflat_tails = 0
    total_equal_classes = 0
    total_zeroth_hochschild_homology_universal_orbits = 0
    total_zeroth_hochschild_homology_raw_tails = 0
    total_zeroth_hochschild_homology_flat_tails = 0
    total_filtered_family_relation_socle_orbits = 0
    total_filtered_family_relation_socle_raw_tails = 0
    total_filtered_classes = 0
    total_positive_grading = 0
    total_quadratic_top_socle = 0
    total_minimal_relation_socle = 0
    total_saorin_guard = 0
    total_syzygy_recurrence = 0
    total_qpa = 0
    action_steps = 0
    seen_equal_classes = 0
    seen_filtered_classes = 0
    seen_action_steps = 0
    candidate = None
    stopped = False
    prepared_orbits: list[dict[str, object]] = []
    prepared_qpa_count = 0
    qpa_batch_target = QPA_TEMPLATE_BATCH_REPRESENTATIVES
    profile_template_bank: list[dict[str, object]] = []
    template_diagnostics = {
        "harvest_tasks": 0,
        "harvest_worker_seconds": 0.0,
        "templates_learned": 0,
        "replay_tasks": 0,
        "replay_attempts": 0,
        "replay_worker_seconds": 0.0,
        "template_closures": 0,
        "profile_template_closures": 0,
        "harvest_source_closures": 0,
        "local_template_transfer_closures": 0,
        "harvests_with_target_transfers": 0,
        "harvests_without_target_transfers": 0,
        "harvest_gate_groups_considered": 0,
        "harvest_gate_representatives_considered": 0,
        "harvest_gate_groups_harvested": 0,
        "harvest_gate_initial_group_size_histogram": {},
        "harvest_gate_stop_groups": {},
        "harvest_gate_stop_representatives": {},
        "template_residual_representatives": 0,
        "deferred_relation_socle_representatives": 0,
        "deferred_relation_socle_closures": 0,
        "deferred_relation_socle_seconds": 0.0,
        "fallback_representatives": 0,
        "fallback_wall_seconds": 0.0,
        "fallback_worker_seconds": 0.0,
        "replay_statuses": {},
    }

    def flush_prepared_orbits() -> dict[str, object] | None:
        nonlocal action_steps
        nonlocal candidate
        nonlocal prepared_qpa_count
        nonlocal profile_template_bank
        nonlocal stopped
        nonlocal total_equal_classes
        nonlocal total_filtered_classes
        nonlocal total_flat_tails
        nonlocal total_certified_recurrence_orbits
        nonlocal total_certified_recurrence_raw_tails
        nonlocal total_certified_recurrence_nonflat_tails
        nonlocal total_certified_recurrence_flat_tails
        nonlocal total_single_jump_gauge_orbits
        nonlocal total_single_jump_gauge_flat_tails
        nonlocal total_single_jump_gauge_nonflat_tails
        nonlocal total_zeroth_hochschild_homology_universal_orbits
        nonlocal total_zeroth_hochschild_homology_raw_tails
        nonlocal total_zeroth_hochschild_homology_flat_tails
        nonlocal total_filtered_family_relation_socle_orbits
        nonlocal total_filtered_family_relation_socle_raw_tails
        nonlocal total_positive_grading
        nonlocal total_quadratic_top_socle
        nonlocal total_minimal_relation_socle
        nonlocal total_saorin_guard
        nonlocal total_syzygy_recurrence
        nonlocal total_qpa

        if not prepared_orbits:
            return None
        payloads = [
            payload for prepared in prepared_orbits for payload in prepared["payloads"]
        ]
        relation_contexts = [
            metadata["relation_socle_context"]
            for prepared in prepared_orbits
            for metadata in prepared["metadata"]
        ]
        first_orbit = prepared_orbits[0]["orbit_index"]
        last_orbit = prepared_orbits[-1]["orbit_index"]
        if payloads:
            (
                qpa_results,
                qpa_batch_seconds,
                batch_template_diagnostics,
                profile_template_bank,
            ) = _verify_qpa_batch_with_deferred_relation_socle(
                payloads,
                relation_contexts,
                executor=qpa_executor,
                workers=qpa_workers,
                on_progress=on_progress,
                detail=f"orbits {first_orbit}-{last_orbit}/{len(parents)}",
                inherited_template_bank=profile_template_bank,
                _always_harvest_for_benchmark=(_always_harvest_for_benchmark),
            )
            for key in (
                "harvest_tasks",
                "templates_learned",
                "replay_tasks",
                "replay_attempts",
                "template_closures",
                "template_residual_representatives",
                "deferred_relation_socle_representatives",
                "deferred_relation_socle_closures",
                "fallback_representatives",
            ):
                template_diagnostics[key] = int(template_diagnostics[key]) + int(
                    batch_template_diagnostics[key]
                )
            for key in (
                "profile_template_closures",
                "harvest_source_closures",
                "local_template_transfer_closures",
                "harvests_with_target_transfers",
                "harvests_without_target_transfers",
                "harvest_gate_groups_considered",
                "harvest_gate_representatives_considered",
                "harvest_gate_groups_harvested",
            ):
                template_diagnostics[key] = int(template_diagnostics[key]) + int(
                    batch_template_diagnostics.get(key, 0)
                )
            for key in (
                "harvest_worker_seconds",
                "replay_worker_seconds",
                "deferred_relation_socle_seconds",
                "fallback_wall_seconds",
                "fallback_worker_seconds",
            ):
                template_diagnostics[key] = float(template_diagnostics[key]) + float(
                    batch_template_diagnostics.get(key, 0.0)
                )
            for key in (
                "harvest_gate_initial_group_size_histogram",
                "harvest_gate_stop_groups",
                "harvest_gate_stop_representatives",
            ):
                aggregate = template_diagnostics[key]
                values = batch_template_diagnostics.get(key, {})
                if not isinstance(aggregate, dict) or not isinstance(values, dict):
                    raise RuntimeError("malformed aggregate harvest-gate diagnostics")
                for value, count in values.items():
                    aggregate[value] = int(aggregate.get(value, 0)) + int(count)
            statuses = template_diagnostics["replay_statuses"]
            if not isinstance(statuses, dict):
                raise RuntimeError("malformed aggregate template diagnostics")
            for status, count in batch_template_diagnostics["replay_statuses"].items():
                statuses[status] = int(statuses.get(status, 0)) + int(count)
        else:
            qpa_results = []
            qpa_batch_seconds = 0.0
        batch_worker_seconds = sum(
            float(result.get("seconds", 0.0)) for result in qpa_results
        )
        batch_relation_socle_seconds = sum(
            float(result.get("relation_socle_seconds", 0.0)) for result in qpa_results
        )
        timings["qpa_verification"] += qpa_batch_seconds
        timings["qpa_verification_worker_seconds"] += batch_worker_seconds
        timings["minimal_relation_socle_screen"] += batch_relation_socle_seconds

        result_offset = 0
        for prepared in prepared_orbits:
            metadata_rows = prepared["metadata"]
            result_count = len(metadata_rows)
            orbit_results = qpa_results[result_offset : result_offset + result_count]
            result_offset += result_count
            orbit_worker_seconds = sum(
                float(result.get("seconds", 0.0)) for result in orbit_results
            )
            orbit_relation_socle_seconds = sum(
                float(result.get("relation_socle_seconds", 0.0))
                for result in orbit_results
            )
            if batch_worker_seconds:
                qpa_wall_share = (
                    qpa_batch_seconds * orbit_worker_seconds / batch_worker_seconds
                )
            elif qpa_results:
                qpa_wall_share = qpa_batch_seconds * result_count / len(qpa_results)
            else:
                qpa_wall_share = 0.0

            total_flat_tails += int(prepared["flat_tail_count"])
            total_certified_recurrence_orbits += int(
                prepared.get("certified_recurrence_orbit_count", 0)
            )
            total_certified_recurrence_raw_tails += int(
                prepared.get("certified_recurrence_raw_tail_count", 0)
            )
            total_certified_recurrence_nonflat_tails += int(
                prepared.get("certified_recurrence_nonflat_tail_count", 0)
            )
            total_certified_recurrence_flat_tails += int(
                prepared.get("certified_recurrence_flat_tail_count", 0)
            )
            total_equal_classes += int(prepared["equal_class_count"])
            total_single_jump_gauge_orbits += int(
                prepared.get("single_jump_gauge_orbit_count", 0)
            )
            total_single_jump_gauge_flat_tails += int(
                prepared.get("single_jump_gauge_flat_tail_count", 0)
            )
            total_single_jump_gauge_nonflat_tails += int(
                prepared.get("single_jump_gauge_nonflat_tail_count", 0)
            )
            total_zeroth_hochschild_homology_universal_orbits += int(
                prepared.get("hh0_universal_orbit_count", 0)
            )
            total_zeroth_hochschild_homology_raw_tails += int(
                prepared.get("hh0_closed_raw_tail_count", 0)
            )
            total_zeroth_hochschild_homology_flat_tails += int(
                prepared.get("hh0_closed_flat_tail_count", 0)
            )
            total_filtered_family_relation_socle_orbits += int(
                prepared.get("filtered_family_relation_socle_orbit_count", 0)
            )
            total_filtered_family_relation_socle_raw_tails += int(
                prepared.get(
                    "filtered_family_relation_socle_raw_tail_count",
                    0,
                )
            )
            total_filtered_classes += int(prepared["filtered_class_count"])
            action_steps += int(prepared["action_steps"])
            orbit_index = int(prepared["orbit_index"])
            post_screen_rows: list[dict[str, object]] = []
            pre_qpa_screen_cover = prepared.get("pre_qpa_screen_cover")
            if pre_qpa_screen_cover is None:
                pre_qpa_screen_cover = _new_pre_qpa_screen_cover(
                    representative_count=0,
                    scheduler=None,
                )
                _finish_pre_qpa_screen_cover(
                    pre_qpa_screen_cover,
                    residual_representatives=0,
                    residual_equal_ideal_classes=0,
                    residual_flat_tail_assignments=0,
                    equal_ideal_classes=0,
                    flat_tail_assignments=0,
                )
            if not isinstance(pre_qpa_screen_cover, dict):
                raise RuntimeError("malformed compact pre-QPA screen cover")
            pre_qpa_closures = pre_qpa_screen_cover.get("closures")
            if not isinstance(pre_qpa_closures, dict):
                raise RuntimeError("malformed compact pre-QPA closure counters")
            total_positive_grading += int(
                pre_qpa_closures["positive-grading"]["representatives"]
            )
            total_quadratic_top_socle += int(
                pre_qpa_closures["quadratic-top-socle"]["representatives"]
            )
            total_minimal_relation_socle += int(
                pre_qpa_closures["minimal-relation-simple-summand"]["representatives"]
            )
            for metadata, result in zip(
                metadata_rows,
                orbit_results,
                strict=True,
            ):
                filtered_index = int(metadata["filtered_index"])
                error = result.get("error")
                if isinstance(error, str):
                    raise RuntimeError(
                        "QPA structure verification failed on homogeneous "
                        f"orbit {orbit_index}, filtered class "
                        f"{filtered_index}: {error}"
                    )
                relation_socle_certificate = result.get("relation_socle_certificate")
                if isinstance(relation_socle_certificate, dict):
                    theory_row = _minimal_relation_socle_theory_row(
                        homogeneous_orbit=orbit_index,
                        filtered_class=filtered_index,
                        representative_tail=metadata["representative_tail"],
                        covered_equal_ideal_classes=metadata["component"],
                        covered_flat_tail_assignments=metadata["covered_tail_count"],
                        relations=metadata["relations"],
                        certificate=relation_socle_certificate,
                    )
                    theory_row["outcome"] = theory_row["closure"]
                    theory_row["outcome_kind"] = "deferred-relation-socle"
                    theory_row["representative_equal_ideal_class"] = metadata[
                        "representative_equal_ideal_class"
                    ]
                    post_screen_rows.append(theory_row)
                    total_minimal_relation_socle += 1
                    continue
                theory_verification = result.get("theory_verification")
                if isinstance(theory_verification, dict):
                    qpa_seconds = float(result.get("seconds", 0.0))
                    theory_row = _qpa_theory_row(
                        homogeneous_orbit=orbit_index,
                        filtered_class=filtered_index,
                        representative_tail=metadata["representative_tail"],
                        covered_equal_ideal_classes=metadata["component"],
                        covered_flat_tail_assignments=metadata["covered_tail_count"],
                        verification=theory_verification,
                        seconds=qpa_seconds,
                    )
                    theory_row["outcome"] = theory_row["closure"]
                    outcome_kinds = {
                        "positive_grading": "qpa-positive-grading",
                        "saorin_guard": "qpa-saorin",
                        "syzygy_recurrence": "qpa-syzygy-recurrence",
                    }
                    decision = theory_verification.get("decision")
                    theory_row["outcome_kind"] = outcome_kinds.get(decision)
                    if not isinstance(theory_row["outcome_kind"], str):
                        raise RuntimeError("QPA returned an unknown theory closure")
                    theory_row["representative_equal_ideal_class"] = metadata[
                        "representative_equal_ideal_class"
                    ]
                    theory_row["relations"] = _serialized_relation_rows(
                        metadata["relations"]
                    )
                    post_screen_rows.append(theory_row)
                    if decision == "positive_grading":
                        total_positive_grading += 1
                    elif decision == "saorin_guard":
                        total_saorin_guard += 1
                    elif decision == "syzygy_recurrence":
                        total_syzygy_recurrence += 1
                    continue
                certificate = result.get("verification")
                if not isinstance(certificate, dict):
                    raise RuntimeError("a QPA worker returned a malformed certificate")
                qpa_seconds = float(result.get("seconds", 0.0))
                component = metadata["component"]
                representative_tail = int(metadata["representative_tail"])
                qpa_row = {
                    "homogeneous_orbit": orbit_index,
                    "filtered_class": filtered_index,
                    "representative_tail": representative_tail,
                    "representative_equal_ideal_class": metadata[
                        "representative_equal_ideal_class"
                    ],
                    "covered_equal_ideal_classes": list(component),
                    "covered_flat_tail_assignments": metadata["covered_tail_count"],
                    "outcome": "qpa-bounded-resolution",
                    "outcome_kind": (
                        "candidate"
                        if result.get("passes_candidate_checks") is True
                        else "qpa-over-bound"
                    ),
                    "relations": _serialized_relation_rows(metadata["relations"]),
                    "verification": certificate,
                    "seconds": qpa_seconds,
                }
                post_screen_rows.append(qpa_row)
                total_qpa += 1
                if result.get("passes_candidate_checks") is True:
                    if candidate is None:
                        candidate = qpa_row
                        if on_candidate is not None:
                            on_candidate(candidate)
                    if stop_on_candidate:
                        stopped = True
                        break

            row = dict(prepared["row"])
            row["pre_qpa_screen_cover"] = pre_qpa_screen_cover
            row["post_screen_rows"] = post_screen_rows
            row_timings = dict(prepared["timings"])
            initial_relation_socle_seconds = float(
                row_timings.get("minimal_relation_socle_screen", 0.0)
            )
            row_timings["minimal_relation_socle_defining_section_seconds"] = (
                initial_relation_socle_seconds
            )
            row_timings["minimal_relation_socle_deferred_seconds"] = (
                orbit_relation_socle_seconds
            )
            row_timings["minimal_relation_socle_screen"] = (
                initial_relation_socle_seconds + orbit_relation_socle_seconds
            )
            row_timings["qpa_verification"] = orbit_worker_seconds
            row_timings["qpa_batch_wall_share"] = qpa_wall_share
            row_timings["total"] = (
                float(prepared["preparation_seconds"])
                + orbit_relation_socle_seconds
                + qpa_wall_share
            )
            row["timings"] = row_timings
            orbit_rows.append(row)
            _emit_progress(
                on_progress,
                stage="presentation-orbits",
                current=orbit_index,
                total=len(parents),
                detail=(
                    f"{total_filtered_classes} quotient representatives "
                    "accumulated; "
                    f"{total_zeroth_hochschild_homology_flat_tails} "
                    "HH0-closed flat tails and "
                    f"{total_zeroth_hochschild_homology_raw_tails} "
                    "universally HH0-closed raw tails; "
                    f"{total_positive_grading + total_saorin_guard} "
                    "grading-closed; "
                    f"{total_quadratic_top_socle} quadratic-closed; "
                    f"{total_minimal_relation_socle} "
                    "relation-socle-closed; "
                    f"{total_syzygy_recurrence} "
                    "syzygy-recurrence-closed"
                ),
            )
            if stopped:
                break

        prepared_orbits.clear()
        prepared_qpa_count = 0
        return None

    for orbit_index, orbit in enumerate(parents, start=1):
        orbit_started = time.perf_counter()
        _emit_progress(
            on_progress,
            stage="presentation-orbits",
            current=orbit_index - 1,
            total=len(parents),
            detail=f"orbit {orbit_index}: relations and tails",
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            orbit.signature,
            arrows,
        )
        relation_counts = tuple((len(layer[0]), len(layer[1])) for layer in minimal)
        certified_relation_counts = relation_counts[:2]
        relation_capacity_seconds = 0.0
        relation_capacity = None
        if allow_relation_valuation_capacity_closure:
            relation_capacity_started = time.perf_counter()
            relation_capacity = (
                rank_two_partial_relation_valuation_capacity_certificate(
                    profile.layers,
                    certified_relation_counts,
                )
            )
            relation_capacity_seconds = time.perf_counter() - relation_capacity_started
        timings["relation_valuation_capacity_screen"] += relation_capacity_seconds
        if relation_capacity is not None and relation_capacity.closes_all_completions:
            tail_slot_count = gf2_same_parity_tail_slot_count(
                orbit.signature,
                minimal,
            )
            raw_tail_count = 1 << tail_slot_count
            total_relation_capacity_orbits += 1
            total_relation_capacity_raw_tails += raw_tail_count
            prepared_orbits.append(
                {
                    "orbit_index": orbit_index,
                    "row": {
                        "homogeneous_orbit": orbit_index,
                        "raw_weight": orbit.raw_weight,
                        "stabilizer_order": orbit.stabilizer_order,
                        "homogeneous_stabilizer_generators": (
                            _serialize_stabilizer_generators(orbit)
                        ),
                        "filtered_action_steps": 0,
                        "homogeneous_signature": serialize_bipartite_signature(
                            orbit.signature
                        ),
                        "minimal_relation_counts": [
                            list(row) for row in relation_counts
                        ],
                        "tail_slot_count": tail_slot_count,
                        "pre_tail_closure": {
                            "closure": ("relation-valuation-forced-simple-summand"),
                            "evidence": [
                                "cartan-determinant-counterexample:42",
                                "cartan-determinant-counterexample:43",
                            ],
                            "conclusion": (
                                "profile-mismatch-or-infinite-global-dimension"
                            ),
                            "homogeneous_signature": (
                                serialize_bipartite_signature(orbit.signature)
                            ),
                            "covered_raw_tail_assignments": (raw_tail_count),
                            "relation_count_scope": ("degree-two-minimal-section-only"),
                            "relation_valuation_capacity_certificate": (
                                relation_capacity.to_dict()
                            ),
                        },
                    },
                    "payloads": [],
                    "metadata": [],
                    "flat_tail_count": 0,
                    "equal_class_count": 0,
                    "filtered_class_count": 0,
                    "action_steps": 0,
                    "timings": {
                        "relation_valuation_capacity_screen": (
                            relation_capacity_seconds
                        ),
                    },
                    "preparation_seconds": (time.perf_counter() - orbit_started),
                }
            )
            continue
        slots = gf2_same_parity_tail_slots(
            orbit.signature,
            minimal,
            arrows,
        )
        raw_tail_count = 1 << len(slots)
        certified_orbit_closure = certified_presentation_orbit_closure(
            field="GF(2)",
            dimension=profile.dimension,
            cartan=profile.cartan,
            arrows=profile.arrows,
            layers=profile.layers,
            homogeneous_signature=orbit.signature,
            minimal_relation_counts=relation_counts,
            tail_slot_count=len(slots),
        )
        if certified_orbit_closure is not None:
            prepared_orbits.append(
                {
                    "orbit_index": orbit_index,
                    "row": {
                        "homogeneous_orbit": orbit_index,
                        "raw_weight": orbit.raw_weight,
                        "stabilizer_order": orbit.stabilizer_order,
                        "homogeneous_stabilizer_generators": (
                            _serialize_stabilizer_generators(orbit)
                        ),
                        "filtered_action_steps": 0,
                        "homogeneous_signature": serialize_bipartite_signature(
                            orbit.signature
                        ),
                        "minimal_relation_counts": [
                            list(row) for row in relation_counts
                        ],
                        "tail_slot_count": len(slots),
                        "flat_tail_assignments": 0,
                        "equal_ideal_classes": 0,
                        "filtered_isomorphism_classes": 0,
                        "pre_tail_closure": certified_orbit_closure,
                    },
                    "payloads": [],
                    "metadata": [],
                    "flat_tail_count": 0,
                    "equal_class_count": 0,
                    "filtered_class_count": 0,
                    "action_steps": 0,
                    "certified_recurrence_orbit_count": 1,
                    "certified_recurrence_raw_tail_count": raw_tail_count,
                    "certified_recurrence_nonflat_tail_count": (
                        certified_orbit_closure["rejected_nonflat_tail_assignments"]
                    ),
                    "certified_recurrence_flat_tail_count": (
                        certified_orbit_closure["closed_flat_tail_assignments"]
                    ),
                    "timings": {
                        "relation_valuation_capacity_screen": (
                            relation_capacity_seconds
                        ),
                    },
                    "preparation_seconds": (time.perf_counter() - orbit_started),
                }
            )
            continue
        ideal_row_templates = None
        hh0_universal_seconds = 0.0
        if (
            allow_zeroth_hochschild_homology_closure
            or allow_filtered_family_relation_socle_closure
        ):
            ideal_row_templates = filtered_ideal_row_templates(
                arrows,
                minimal,
                slots,
                len(profile.layers),
            )
        if (
            allow_zeroth_hochschild_homology_closure
            and allow_universal_zeroth_hochschild_homology_closure
        ):
            _emit_progress(
                on_progress,
                stage="zeroth-hochschild-homology-screen",
                current=0,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    f"starting universal screen for {raw_tail_count} "
                    "raw assignments"
                ),
            )
            hh0_universal_started = time.perf_counter()
            hh0_universal = gf2_bipartite_affine_ideal_hh0_universal_certificate(
                arrows,
                ideal_row_templates,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
            hh0_universal_seconds = time.perf_counter() - hh0_universal_started
            timings["zeroth_hochschild_homology_screen"] += hh0_universal_seconds
            _emit_progress(
                on_progress,
                stage="zeroth-hochschild-homology-screen",
                current=1,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; universal screen "
                    + (
                        f"closed all {raw_tail_count} raw assignments"
                        if hh0_universal.closes_prescribed_profile
                        else "left a residual tail family"
                    )
                ),
            )
            if hh0_universal.closes_prescribed_profile:
                hh0_closure = _universal_zeroth_hochschild_homology_closure(
                    homogeneous_orbit=orbit_index,
                    certificate=hh0_universal,
                )
                prepared_orbits.append(
                    {
                        "orbit_index": orbit_index,
                        "row": {
                            "homogeneous_orbit": orbit_index,
                            "raw_weight": orbit.raw_weight,
                            "stabilizer_order": orbit.stabilizer_order,
                            "homogeneous_stabilizer_generators": (
                                _serialize_stabilizer_generators(orbit)
                            ),
                            "filtered_action_steps": 0,
                            "homogeneous_signature": (
                                serialize_bipartite_signature(orbit.signature)
                            ),
                            "minimal_relation_counts": [
                                [len(layer[0]), len(layer[1])] for layer in minimal
                            ],
                            "tail_slot_count": len(slots),
                            "zeroth_hochschild_homology_closure": (hh0_closure),
                            "zeroth_hochschild_homology_closed_raw_tail_assignments": (
                                raw_tail_count
                            ),
                            "zeroth_hochschild_homology_closed_flat_tail_assignments": 0,
                            "equal_ideal_classes": 0,
                            "filtered_isomorphism_classes": 0,
                            "deduplication": (
                                "the affine coefficient-span HH0 bound "
                                "closes the full raw tail cube before its "
                                "flat-tail census"
                            ),
                        },
                        "payloads": [],
                        "metadata": [],
                        "flat_tail_count": 0,
                        "equal_class_count": 0,
                        "hh0_universal_orbit_count": 1,
                        "hh0_closed_raw_tail_count": raw_tail_count,
                        "hh0_closed_flat_tail_count": 0,
                        "filtered_class_count": 0,
                        "action_steps": 0,
                        "timings": {
                            "zeroth_hochschild_homology_screen": (
                                hh0_universal_seconds
                            ),
                        },
                        "preparation_seconds": (time.perf_counter() - orbit_started),
                    }
                )
                continue
        filtered_family_relation_socle_seconds = 0.0
        filtered_family_relation_socle = None
        if allow_filtered_family_relation_socle_closure:
            _emit_progress(
                on_progress,
                stage="filtered-family-relation-socle-screen",
                current=0,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    f"testing the symbolic {raw_tail_count}-tail family"
                ),
            )
            filtered_family_relation_socle_started = time.perf_counter()
            filtered_family_relation_socle = (
                gf2_complete_linear_family_relation_socle_certificate(
                    arrows,
                    (*profile.layers, (0, 0)),
                    minimal,
                    slots,
                    max_degree=len(profile.layers),
                    expected_quotient_dimension=profile.dimension,
                    ideal_row_templates=ideal_row_templates,
                )
            )
            if filtered_family_relation_socle is None:
                filtered_family_relation_socle = (
                    gf2_filtered_family_relation_socle_certificate(
                        arrows,
                        minimal,
                        slots,
                        max_degree=len(profile.layers),
                        expected_quotient_dimension=profile.dimension,
                        ideal_row_templates=ideal_row_templates,
                    )
                )
            filtered_family_relation_socle_seconds = (
                time.perf_counter() - filtered_family_relation_socle_started
            )
            timings["filtered_family_relation_socle_screen"] += (
                filtered_family_relation_socle_seconds
            )
            _emit_progress(
                on_progress,
                stage="filtered-family-relation-socle-screen",
                current=1,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    + (
                        f"closed all {raw_tail_count} raw assignments"
                        if filtered_family_relation_socle is not None
                        else "no symbolic relation-socle certificate"
                    )
                ),
            )
        if filtered_family_relation_socle is not None:
            closure = _filtered_family_relation_socle_closure(
                homogeneous_orbit=orbit_index,
                certificate=filtered_family_relation_socle,
            )
            pre_qpa_screen_cover = _new_pre_qpa_screen_cover(
                representative_count=0,
                scheduler=None,
            )
            _finish_pre_qpa_screen_cover(
                pre_qpa_screen_cover,
                residual_representatives=0,
                residual_equal_ideal_classes=0,
                residual_flat_tail_assignments=0,
                equal_ideal_classes=0,
                flat_tail_assignments=0,
            )
            prepared_orbits.append(
                {
                    "orbit_index": orbit_index,
                    "row": {
                        "homogeneous_orbit": orbit_index,
                        "raw_weight": orbit.raw_weight,
                        "stabilizer_order": orbit.stabilizer_order,
                        "homogeneous_stabilizer_generators": (
                            _serialize_stabilizer_generators(orbit)
                        ),
                        "filtered_action_steps": 0,
                        "homogeneous_signature": (
                            serialize_bipartite_signature(orbit.signature)
                        ),
                        "minimal_relation_counts": [
                            [len(layer[0]), len(layer[1])] for layer in minimal
                        ],
                        "tail_slot_count": len(slots),
                        "filtered_family_relation_socle_closure": closure,
                        "filtered_family_relation_socle_closed_raw_tail_assignments": (
                            raw_tail_count
                        ),
                        "equal_ideal_classes": 0,
                        "filtered_isomorphism_classes": 0,
                        "deduplication": (
                            "the Boolean unit-pivot relation-socle screen "
                            "closes every flat specialization before tail "
                            "enumeration"
                        ),
                    },
                    "payloads": [],
                    "metadata": [],
                    "pre_qpa_screen_cover": pre_qpa_screen_cover,
                    "flat_tail_count": 0,
                    "equal_class_count": 0,
                    "filtered_class_count": 0,
                    "filtered_family_relation_socle_orbit_count": 1,
                    "filtered_family_relation_socle_raw_tail_count": (raw_tail_count),
                    "action_steps": 0,
                    "timings": {
                        "zeroth_hochschild_homology_screen": (hh0_universal_seconds),
                        "filtered_family_relation_socle_screen": (
                            filtered_family_relation_socle_seconds
                        ),
                    },
                    "preparation_seconds": (time.perf_counter() - orbit_started),
                }
            )
            continue
        gauge_seconds = 0.0
        if allow_single_jump_gauge_transitivity_closure:
            gauge_started = time.perf_counter()
            gauge_certificate = gf2_single_jump_gauge_transitivity_certificate(
                orbit.signature,
                arrows,
                profile.layers,
                minimal,
                slots,
            )
            gauge_seconds = time.perf_counter() - gauge_started
            timings["single_jump_gauge_transitivity_screen"] += gauge_seconds
        else:
            gauge_certificate = None
        if gauge_certificate is not None:
            zero_relations = gf2_multi_filtered_relation_components(
                minimal,
                slots,
                0,
            )
            gauge_grading_started = time.perf_counter()
            zero_grading = gf2_component_positive_grading_certificate(
                zero_relations,
                arrows,
            )
            gauge_grading_seconds = time.perf_counter() - gauge_grading_started
            timings["positive_grading_screen"] += gauge_grading_seconds
            if zero_grading is not None:
                flat_tail_count = gauge_certificate.flat_tail_assignment_count
                nonflat_tail_count = gauge_certificate.nonflat_tail_assignment_count
                closure = {
                    "closure": ("single-jump-gauge-transitivity-positive-grading"),
                    "evidence": [
                        "cartan-determinant-counterexample:5",
                        "cartan-determinant-counterexample:50",
                    ],
                    "conclusion": ("profile-mismatch-or-infinite-global-dimension"),
                    "homogeneous_signature": (
                        serialize_bipartite_signature(orbit.signature)
                    ),
                    "covered_raw_tail_assignments": raw_tail_count,
                    "covered_flat_tail_assignments": flat_tail_count,
                    "rejected_nonflat_tail_assignments": (nonflat_tail_count),
                    "gauge_transitivity_certificate": (gauge_certificate.to_dict()),
                }
                pre_qpa_screen_cover = _new_pre_qpa_screen_cover(
                    representative_count=1,
                    scheduler={
                        "policy": "single-jump-gauge-transitivity-v1",
                        "order": "positive-grading-only",
                        "representative_count": 1,
                    },
                )
                _record_pre_qpa_screen_closure(
                    pre_qpa_screen_cover,
                    closure="positive-grading",
                    equal_ideal_classes=0,
                    flat_tail_assignments=flat_tail_count,
                )
                _finish_pre_qpa_screen_cover(
                    pre_qpa_screen_cover,
                    residual_representatives=0,
                    residual_equal_ideal_classes=0,
                    residual_flat_tail_assignments=0,
                    equal_ideal_classes=0,
                    flat_tail_assignments=flat_tail_count,
                )
                _emit_progress(
                    on_progress,
                    stage="single-jump-gauge-transitivity-screen",
                    detail=(
                        f"orbit {orbit_index}/{len(parents)}; "
                        f"{flat_tail_count} flat tails form one "
                        "positive-graded gauge orbit"
                    ),
                )
                prepared_orbits.append(
                    {
                        "orbit_index": orbit_index,
                        "row": {
                            "homogeneous_orbit": orbit_index,
                            "raw_weight": orbit.raw_weight,
                            "stabilizer_order": orbit.stabilizer_order,
                            "homogeneous_stabilizer_generators": (
                                _serialize_stabilizer_generators(orbit)
                            ),
                            "filtered_action_steps": 0,
                            "homogeneous_signature": (
                                serialize_bipartite_signature(orbit.signature)
                            ),
                            "minimal_relation_counts": [
                                [len(layer[0]), len(layer[1])] for layer in minimal
                            ],
                            "tail_slot_count": len(slots),
                            "single_jump_gauge_transitivity_closure": (closure),
                            "flat_tail_assignments": flat_tail_count,
                            "equal_ideal_classes": 0,
                            "filtered_isomorphism_classes": 1,
                            "deduplication": (
                                "the exact flat chart is one cubic-arrow "
                                "gauge orbit; tail enumeration, ideal "
                                "equality, and action traversal are skipped"
                            ),
                        },
                        "payloads": [],
                        "metadata": [],
                        "pre_qpa_screen_cover": pre_qpa_screen_cover,
                        "flat_tail_count": flat_tail_count,
                        "equal_class_count": 0,
                        "filtered_class_count": 1,
                        "single_jump_gauge_orbit_count": 1,
                        "single_jump_gauge_flat_tail_count": (flat_tail_count),
                        "single_jump_gauge_nonflat_tail_count": (nonflat_tail_count),
                        "action_steps": 0,
                        "timings": {
                            "single_jump_gauge_transitivity_screen": (gauge_seconds),
                            "positive_grading_screen": (gauge_grading_seconds),
                        },
                        "preparation_seconds": (time.perf_counter() - orbit_started),
                    }
                )
                continue
        if allow_automatic_line_recurrence_closure:
            _emit_progress(
                on_progress,
                stage="automatic-line-recurrence-screen",
                current=0,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; testing the complete "
                    f"{raw_tail_count}-tail family after cheaper screens"
                ),
            )
            recurrence_started = time.perf_counter()
            recurrence_attempt = automatic_gf2_line_omega2_recurrence(
                dimension=profile.dimension,
                arrows=profile.arrows,
                quotient_layers=(*profile.layers, (0, 0)),
                homogeneous_signature=orbit.signature,
                minimal_relations=minimal,
                slots=slots,
            )
            recurrence_seconds = time.perf_counter() - recurrence_started
            timings["automatic_line_recurrence_screen"] += recurrence_seconds
            _emit_progress(
                on_progress,
                stage="automatic-line-recurrence-screen",
                current=1,
                total=1,
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    + (
                        "closed the complete flat family"
                        if recurrence_attempt.closes_family
                        else f"safe miss ({recurrence_attempt.reason})"
                    )
                ),
            )
            certified_orbit_closure = recurrence_attempt.closure
            if certified_orbit_closure is not None:
                prepared_orbits.append(
                    {
                        "orbit_index": orbit_index,
                        "row": {
                            "homogeneous_orbit": orbit_index,
                            "raw_weight": orbit.raw_weight,
                            "stabilizer_order": orbit.stabilizer_order,
                            "homogeneous_stabilizer_generators": (
                                _serialize_stabilizer_generators(orbit)
                            ),
                            "filtered_action_steps": 0,
                            "homogeneous_signature": (
                                serialize_bipartite_signature(orbit.signature)
                            ),
                            "minimal_relation_counts": [
                                list(row) for row in relation_counts
                            ],
                            "tail_slot_count": len(slots),
                            "flat_tail_assignments": 0,
                            "equal_ideal_classes": 0,
                            "filtered_isomorphism_classes": 0,
                            "pre_tail_closure": certified_orbit_closure,
                        },
                        "payloads": [],
                        "metadata": [],
                        "flat_tail_count": 0,
                        "equal_class_count": 0,
                        "filtered_class_count": 0,
                        "action_steps": 0,
                        "certified_recurrence_orbit_count": 1,
                        "certified_recurrence_raw_tail_count": raw_tail_count,
                        "certified_recurrence_nonflat_tail_count": (
                            certified_orbit_closure[
                                "rejected_nonflat_tail_assignments"
                            ]
                        ),
                        "certified_recurrence_flat_tail_count": (
                            certified_orbit_closure[
                                "closed_flat_tail_assignments"
                            ]
                        ),
                        "timings": {
                            "automatic_line_recurrence_screen": (
                                recurrence_seconds
                            ),
                        },
                        "preparation_seconds": (
                            time.perf_counter() - orbit_started
                        ),
                    }
                )
                continue
        if (
            limits.tail_assignments_per_orbit is not None
            and raw_tail_count > limits.tail_assignments_per_orbit
        ):
            parked = flush_prepared_orbits()
            if parked is not None:
                return parked
            if stopped:
                break
            return _parked(
                profile,
                stage="filtered-tail-cover",
                reason=(
                    f"homogeneous orbit {orbit_index} has {raw_tail_count} "
                    f"tail assignments, above cap "
                    f"{limits.tail_assignments_per_orbit}"
                ),
                started=started,
                flag_stages=flag_stages,
                orbit_rows=orbit_rows,
                timings=timings,
                candidate=candidate,
                homogeneous_prefix_closures=(homogeneous_prefix_closures),
            )
        _emit_progress(
            on_progress,
            stage="filtered-tail-census",
            detail=(
                f"orbit {orbit_index}/{len(parents)}; {raw_tail_count} raw assignments"
            ),
        )
        tail_started = time.perf_counter()
        try:
            flat = stagewise_flat_tail_census(
                arrows,
                profile.layers,
                minimal,
                slots,
                max_explicit_evaluations=(
                    limits.census_tail_evaluations_per_orbit
                ),
            )
        except StagewiseFlatTailCensusWorkLimitExceeded as error:
            tail_seconds = time.perf_counter() - tail_started
            timings["filtered_tail_census"] += tail_seconds
            flag_stages.append(
                {
                    "kind": "filtered-tail-census-work-cap",
                    "degree": error.degree,
                    "homogeneous_orbit": orbit_index,
                    "raw_tail_assignments": raw_tail_count,
                    "work_limit_stop": error.to_dict(),
                    "seconds": tail_seconds,
                }
            )
            parked = flush_prepared_orbits()
            if parked is not None:
                return parked
            if stopped:
                break
            return _parked(
                profile,
                stage="filtered-tail-cover",
                reason=str(error),
                started=started,
                flag_stages=flag_stages,
                orbit_rows=orbit_rows,
                timings=timings,
                candidate=candidate,
                homogeneous_prefix_closures=(homogeneous_prefix_closures),
            )
        tail_seconds = time.perf_counter() - tail_started
        timings["filtered_tail_census"] += tail_seconds
        flat_tails = flat.terminal_flat_tails
        if not flat_tails:
            prepared_orbits.append(
                {
                    "orbit_index": orbit_index,
                    "row": {
                        "homogeneous_orbit": orbit_index,
                        "raw_weight": orbit.raw_weight,
                        "stabilizer_order": orbit.stabilizer_order,
                        "homogeneous_stabilizer_generators": (
                            _serialize_stabilizer_generators(orbit)
                        ),
                        "filtered_action_steps": 0,
                        "homogeneous_signature": serialize_bipartite_signature(
                            orbit.signature
                        ),
                        "minimal_relation_counts": [
                            [len(layer[0]), len(layer[1])] for layer in minimal
                        ],
                        "tail_slot_count": len(slots),
                        "tail_census": flat.to_dict(
                            include_terminal_flat_tails=False
                        ),
                        "equal_ideal_classes": 0,
                        "filtered_isomorphism_classes": 0,
                        "deduplication": "empty exact flat cover",
                    },
                    "payloads": [],
                    "metadata": [],
                    "flat_tail_count": 0,
                    "equal_class_count": 0,
                    "filtered_class_count": 0,
                    "action_steps": 0,
                    "timings": {
                        "filtered_tail_census": tail_seconds,
                        "zeroth_hochschild_homology_screen": (hh0_universal_seconds),
                    },
                    "preparation_seconds": time.perf_counter() - orbit_started,
                }
            )
            continue

        hh0_started = time.perf_counter()
        if allow_zeroth_hochschild_homology_closure:
            if ideal_row_templates is None:
                raise RuntimeError("the HH0 affine rows were not prepared")
            _emit_progress(
                on_progress,
                stage="zeroth-hochschild-homology-screen",
                current=0,
                total=len(flat_tails),
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; screening exact flat tails"
                ),
            )
            hh0_screen = gf2_bipartite_affine_ideal_hh0_screen(
                arrows,
                ideal_row_templates,
                flat_tails,
                max_degree=len(profile.layers),
                tail_coordinate_count=len(slots),
            )
            residual_flat_tails = hh0_screen.compatible_tails
        else:
            hh0_screen = None
            residual_flat_tails = flat_tails
        hh0_seconds = time.perf_counter() - hh0_started
        timings["zeroth_hochschild_homology_screen"] += hh0_seconds
        hh0_closed_flat_tails = (
            hh0_screen.closed_tail_count if hh0_screen is not None else 0
        )
        hh0_closure = (
            _zeroth_hochschild_homology_closure(
                homogeneous_orbit=orbit_index,
                screen=hh0_screen,
            )
            if hh0_screen is not None and hh0_screen.closed_tail_count
            else None
        )
        if allow_zeroth_hochschild_homology_closure:
            _emit_progress(
                on_progress,
                stage="zeroth-hochschild-homology-screen",
                current=len(flat_tails),
                total=len(flat_tails),
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    f"{hh0_closed_flat_tails} closed, "
                    f"{len(residual_flat_tails)} residual flat tails"
                ),
            )
        if not residual_flat_tails:
            prepared_orbits.append(
                {
                    "orbit_index": orbit_index,
                    "row": {
                        "homogeneous_orbit": orbit_index,
                        "raw_weight": orbit.raw_weight,
                        "stabilizer_order": orbit.stabilizer_order,
                        "homogeneous_stabilizer_generators": (
                            _serialize_stabilizer_generators(orbit)
                        ),
                        "filtered_action_steps": 0,
                        "homogeneous_signature": (
                            serialize_bipartite_signature(orbit.signature)
                        ),
                        "minimal_relation_counts": [
                            [len(layer[0]), len(layer[1])] for layer in minimal
                        ],
                        "tail_slots": [asdict(slot) for slot in slots],
                        "tail_census": flat.to_dict(
                            include_terminal_flat_tails=False
                        ),
                        "zeroth_hochschild_homology_closure": hh0_closure,
                        "zeroth_hochschild_homology_closed_flat_tail_assignments": (
                            hh0_closed_flat_tails
                        ),
                        "zeroth_hochschild_homology_compatible_flat_tail_assignments": 0,
                        "equal_ideal_classes": 0,
                        "filtered_isomorphism_classes": 0,
                        "deduplication": (
                            "every exact flat tail is closed by the zeroth "
                            "Hochschild-homology screen before ideal equality"
                        ),
                    },
                    "payloads": [],
                    "metadata": [],
                    "flat_tail_count": len(flat_tails),
                    "equal_class_count": 0,
                    "hh0_closed_flat_tail_count": hh0_closed_flat_tails,
                    "filtered_class_count": 0,
                    "action_steps": 0,
                    "timings": {
                        "filtered_tail_census": tail_seconds,
                        "zeroth_hochschild_homology_screen": (
                            hh0_universal_seconds + hh0_seconds
                        ),
                    },
                    "preparation_seconds": time.perf_counter() - orbit_started,
                }
            )
            continue

        _emit_progress(
            on_progress,
            stage="ideal-equality-deduplication",
            detail=(
                f"orbit {orbit_index}/{len(parents)}; "
                f"{len(residual_flat_tails)} HH0-compatible flat tails"
            ),
        )
        equality_started = time.perf_counter()
        space = filtered_ideal_class_space(
            arrows,
            minimal,
            slots,
            residual_flat_tails,
            max_degree=len(profile.layers),
            expected_quotient_dimension=profile.dimension,
        )
        equality_seconds = time.perf_counter() - equality_started
        timings["ideal_equality_deduplication"] += equality_seconds
        seen_equal_classes += space.class_count
        if (
            limits.flat_ideal_classes_per_profile is not None
            and seen_equal_classes > limits.flat_ideal_classes_per_profile
        ):
            parked = flush_prepared_orbits()
            if parked is not None:
                return parked
            if stopped:
                break
            return _parked(
                profile,
                stage="ideal-equality-deduplication",
                reason=(
                    f"cumulative ideal-class count {seen_equal_classes} "
                    f"exceeds cap {limits.flat_ideal_classes_per_profile}"
                ),
                started=started,
                flag_stages=flag_stages,
                orbit_rows=orbit_rows,
                timings=timings,
                candidate=candidate,
                homogeneous_prefix_closures=(homogeneous_prefix_closures),
            )

        _emit_progress(
            on_progress,
            stage="filtered-action-deduplication",
            detail=(
                f"orbit {orbit_index}/{len(parents)}; "
                f"{space.class_count} residual ideal classes"
            ),
        )
        action_started = time.perf_counter()
        if space.class_count:
            generators = gf2_filtered_arrow_action_generators(
                orbit,
                arrows,
                max_degree=len(profile.layers),
            )
            proposed_steps = space.class_count * len(generators)
            use_filtered_action = (
                seen_action_steps + proposed_steps
                <= limits.filtered_action_steps_per_profile
            )
            if use_filtered_action:
                residual_components = filtered_ideal_action_components(
                    space,
                    (generator.arrow_images for generator in generators),
                    on_progress=(
                        None
                        if on_progress is None
                        else lambda current, total: _emit_progress(
                            on_progress,
                            stage="filtered-action-deduplication",
                            current=current,
                            total=total,
                            detail=(
                                f"orbit {orbit_index}/{len(parents)}; "
                                f"{space.class_count} residual ideal classes"
                            ),
                        )
                    ),
                )
                seen_action_steps += proposed_steps
                orbit_action_steps = proposed_steps
                deduplication = (
                    "zeroth Hochschild-homology screen, exact residual "
                    "ideal equality, then complete vertex-fixing filtered "
                    "arrow-action orbits"
                )
            else:
                residual_components = tuple(
                    (index,) for index in range(space.class_count)
                )
                orbit_action_steps = 0
                deduplication = (
                    "zeroth Hochschild-homology screen and exact residual "
                    "ideal equality; filtered-isomorphism action skipped "
                    "at the operational step cap"
                )
        else:
            generators = ()
            residual_components = ()
            proposed_steps = 0
            use_filtered_action = False
            orbit_action_steps = 0
            deduplication = "the residual exact ideal-class space is empty"
        components = residual_components
        action_seconds = time.perf_counter() - action_started
        timings["filtered_action_deduplication"] += action_seconds

        seen_filtered_classes += len(components)
        if (
            limits.qpa_representatives_per_profile is not None
            and seen_filtered_classes > limits.qpa_representatives_per_profile
        ):
            parked = flush_prepared_orbits()
            if parked is not None:
                return parked
            if stopped:
                break
            return _parked(
                profile,
                stage="qpa-bounded-resolution",
                reason=(
                    f"cumulative QPA representative count "
                    f"{seen_filtered_classes} exceeds cap "
                    f"{limits.qpa_representatives_per_profile}"
                ),
                started=started,
                flag_stages=flag_stages,
                orbit_rows=orbit_rows,
                timings=timings,
                candidate=candidate,
                homogeneous_prefix_closures=(homogeneous_prefix_closures),
            )

        qpa_payloads = []
        qpa_metadata = []
        pre_qpa_screen_cover = _new_pre_qpa_screen_cover(
            representative_count=len(components),
            scheduler=None,
        )
        grading_seconds = 0.0
        quadratic_top_socle_seconds = 0.0
        relation_socle_seconds = 0.0
        grading_or_quadratic_attempts = 0
        relation_socle_attempts = 0
        relation_encoder = gf2_prepare_multi_filtered_relation_encoder(
            minimal,
            slots,
        )
        _emit_progress(
            on_progress,
            stage="quotient-representative-screens",
            current=0,
            total=len(components),
            detail=f"orbit {orbit_index}/{len(parents)}",
        )
        last_representative_progress = time.monotonic()
        tail_to_class = {
            tail: class_index
            for class_index, tails in enumerate(space.equality_classes)
            for tail in tails
        }
        screen_records: dict[int, dict[str, object]] = {}

        def representative_record(
            representative_index: int,
        ) -> dict[str, object]:
            cached = screen_records.get(representative_index)
            if cached is not None:
                return cached
            component = components[representative_index]
            covered_tails = tuple(
                tail
                for class_index in component
                for tail in space.equality_classes[class_index]
            )
            representative_tail = min(covered_tails)
            record: dict[str, object] = {
                "filtered_index": representative_index + 1,
                "component": component,
                "covered_tails": covered_tails,
                "representative_tail": representative_tail,
                "representative_class": tail_to_class[representative_tail],
                "relations": relation_encoder.relations_at(representative_tail),
                "metadata": {
                    "filtered_index": representative_index + 1,
                    "component": component,
                    "representative_tail": representative_tail,
                    "representative_equal_ideal_class": (
                        tail_to_class[representative_tail]
                    ),
                    "covered_tail_count": len(covered_tails),
                },
            }
            screen_records[representative_index] = record
            return record

        def run_grading_and_quadratic(
            record: dict[str, object],
        ) -> None:
            nonlocal grading_or_quadratic_attempts
            nonlocal grading_seconds, quadratic_top_socle_seconds
            if "grading" in record:
                return
            grading_or_quadratic_attempts += 1
            relations = record["relations"]
            grading_started = time.perf_counter()
            grading = gf2_component_positive_grading_certificate(
                relations,
                arrows,
            )
            grading_seconds += time.perf_counter() - grading_started
            record["grading"] = grading
            if grading is not None:
                record["quadratic_top_socle"] = None
                record["grading_or_quadratic_closes"] = True
                return
            quadratic_started = time.perf_counter()
            quadratic_top_socle = gf2_component_quadratic_top_socle_certificate(
                relations,
                arrows,
            )
            quadratic_top_socle_seconds += time.perf_counter() - quadratic_started
            record["quadratic_top_socle"] = quadratic_top_socle
            record["grading_or_quadratic_closes"] = quadratic_top_socle.has_recurrence

        def run_relation_socle(
            record: dict[str, object],
        ) -> None:
            nonlocal relation_socle_attempts, relation_socle_seconds
            if "relation_socle" in record:
                return
            relation_socle_attempts += 1
            representative_class = int(record["representative_class"])
            relation_socle_started = time.perf_counter()
            relation_socle = gf2_component_relation_socle_recurrence_from_exact_ideal(
                record["relations"],
                arrows,
                loewy_length=len(profile.layers) + 1,
                truncated_ideal_basis=space.ideal_signatures[representative_class],
                truncated_ideal_annihilator=space.annihilator_signatures[
                    representative_class
                ],
                search_phase="defining-relation-section",
            )
            relation_socle_seconds += time.perf_counter() - relation_socle_started
            record["relation_socle"] = relation_socle
            record["relation_socle_closes"] = relation_socle.closes_prescribed_profile

        pilot_indices = _representative_screen_pilot_indices(len(components))
        if pilot_indices:
            _emit_progress(
                on_progress,
                stage="quotient-representative-screen-pilot",
                current=0,
                total=len(pilot_indices),
                detail=f"orbit {orbit_index}/{len(parents)}",
            )
        last_pilot_progress = time.monotonic()
        for pilot_position, representative_index in enumerate(
            pilot_indices,
            start=1,
        ):
            pilot_record = representative_record(representative_index)
            run_grading_and_quadratic(pilot_record)
            run_relation_socle(pilot_record)
            progress_now = time.monotonic()
            if (
                pilot_position == len(pilot_indices)
                or progress_now - last_pilot_progress >= 0.5
            ):
                _emit_progress(
                    on_progress,
                    stage="quotient-representative-screen-pilot",
                    current=pilot_position,
                    total=len(pilot_indices),
                    detail=f"orbit {orbit_index}/{len(parents)}",
                )
                last_pilot_progress = progress_now
        pilot_grading_closures = sum(
            bool(screen_records[index]["grading_or_quadratic_closes"])
            for index in pilot_indices
        )
        pilot_relation_closures = sum(
            bool(screen_records[index]["relation_socle_closes"])
            for index in pilot_indices
        )
        relation_first = _pilot_prefers_relation_first(
            pilot_size=len(pilot_indices),
            grading_or_quadratic_closures=pilot_grading_closures,
            relation_socle_closures=pilot_relation_closures,
        )
        representative_screen_scheduler = {
            "policy": REPRESENTATIVE_SCREEN_PILOT_POLICY,
            "order": (
                "relation-socle-then-grading-quadratic"
                if relation_first
                else "grading-quadratic-then-relation-socle"
            ),
            "representative_count": len(components),
            "pilot_representative_ordinals": [index + 1 for index in pilot_indices],
            "pilot_grading_or_quadratic_closures": (pilot_grading_closures),
            "pilot_relation_socle_closures": pilot_relation_closures,
        }
        if pilot_indices:
            _emit_progress(
                on_progress,
                stage="quotient-representative-screens",
                current=0,
                total=len(components),
                detail=(
                    f"orbit {orbit_index}/{len(parents)}; "
                    f"{representative_screen_scheduler['order']} after "
                    f"{len(pilot_indices)} fixed pilot representatives"
                ),
            )

        for representative_index in range(len(components)):
            record = representative_record(representative_index)
            selected_screen = _run_ordered_representative_screens(
                record,
                relation_first=relation_first,
                run_grading_and_quadratic=run_grading_and_quadratic,
                run_relation_socle=run_relation_socle,
            )

            filtered_index = int(record["filtered_index"])
            component = record["component"]
            covered_tails = record["covered_tails"]
            representative_class = int(record["representative_class"])
            relations = record["relations"]
            metadata = record["metadata"]
            grading = record.get("grading")
            quadratic_top_socle = record.get("quadratic_top_socle")
            relation_socle = record.get("relation_socle")

            if selected_screen == "grading-quadratic" and grading is not None:
                _record_pre_qpa_screen_closure(
                    pre_qpa_screen_cover,
                    closure="positive-grading",
                    equal_ideal_classes=len(component),
                    flat_tail_assignments=len(covered_tails),
                )
            elif selected_screen == "grading-quadratic":
                if quadratic_top_socle is None:
                    raise RuntimeError("the quadratic representative screen is missing")
                _record_pre_qpa_screen_closure(
                    pre_qpa_screen_cover,
                    closure="quadratic-top-socle",
                    equal_ideal_classes=len(component),
                    flat_tail_assignments=len(covered_tails),
                )
            elif selected_screen == "relation-socle":
                if relation_socle is None:
                    raise RuntimeError(
                        "the relation-socle representative screen is missing"
                    )
                _record_pre_qpa_screen_closure(
                    pre_qpa_screen_cover,
                    closure="minimal-relation-simple-summand",
                    equal_ideal_classes=len(component),
                    flat_tail_assignments=len(covered_tails),
                )
            else:
                truncated_ideal_annihilator = space.annihilator_signatures[
                    representative_class
                ]
                metadata["relations"] = relations
                metadata["relation_socle_context"] = {
                    "loewy_length": len(profile.layers) + 1,
                    "relations": relations,
                    "arrows": arrows,
                    "truncated_ideal_basis": space.ideal_signatures[
                        representative_class
                    ],
                    "truncated_ideal_annihilator": (truncated_ideal_annihilator),
                }
                qpa_payloads.append(
                    {
                        "arrows": arrows,
                        "relations": relations,
                        "cartan": profile.cartan,
                        "bound": global_dimension_bound,
                        "template_group": orbit_index,
                        "template_key": {
                            "homogeneous_orbit": orbit_index,
                            "filtered_class": filtered_index,
                        },
                    }
                )
                qpa_metadata.append(metadata)
            screen_records.pop(representative_index, None)
            progress_now = time.monotonic()
            if (
                filtered_index == len(components)
                or progress_now - last_representative_progress >= 0.5
            ):
                _emit_progress(
                    on_progress,
                    stage="quotient-representative-screens",
                    current=filtered_index,
                    total=len(components),
                    detail=(
                        f"orbit {orbit_index}/{len(parents)}; "
                        f"{pre_qpa_screen_cover['closed_representatives']} "
                        "theory-closed, "
                        f"{len(qpa_payloads)} residual"
                    ),
                )
                last_representative_progress = progress_now
        representative_screen_scheduler.update(
            {
                "grading_or_quadratic_attempts": (grading_or_quadratic_attempts),
                "relation_socle_attempts": relation_socle_attempts,
            }
        )
        pre_qpa_screen_cover["scheduler"] = representative_screen_scheduler
        _finish_pre_qpa_screen_cover(
            pre_qpa_screen_cover,
            residual_representatives=len(qpa_metadata),
            residual_equal_ideal_classes=sum(
                len(metadata["component"]) for metadata in qpa_metadata
            ),
            residual_flat_tail_assignments=sum(
                int(metadata["covered_tail_count"]) for metadata in qpa_metadata
            ),
            equal_ideal_classes=space.class_count,
            flat_tail_assignments=len(residual_flat_tails),
        )
        timings["positive_grading_screen"] += grading_seconds
        timings["quadratic_top_socle_screen"] += quadratic_top_socle_seconds
        timings["minimal_relation_socle_screen"] += relation_socle_seconds
        prepared_orbits.append(
            {
                "orbit_index": orbit_index,
                "row": {
                    "homogeneous_orbit": orbit_index,
                    "raw_weight": orbit.raw_weight,
                    "stabilizer_order": orbit.stabilizer_order,
                    "homogeneous_stabilizer_generators": (
                        _serialize_stabilizer_generators(orbit)
                    ),
                    "filtered_action_steps": orbit_action_steps,
                    "homogeneous_signature": serialize_bipartite_signature(
                        orbit.signature
                    ),
                    "minimal_relation_counts": [
                        [len(layer[0]), len(layer[1])] for layer in minimal
                    ],
                    "tail_slots": [asdict(slot) for slot in slots],
                    "tail_census": flat.to_dict(
                        include_terminal_flat_tails=False
                    ),
                    "equal_ideal_classes": space.class_count,
                    "zeroth_hochschild_homology_closed_flat_tail_assignments": (
                        hh0_closed_flat_tails
                    ),
                    "zeroth_hochschild_homology_compatible_flat_tail_assignments": (
                        len(residual_flat_tails)
                    ),
                    "filtered_isomorphism_classes": len(components),
                    "filtered_action_generator_count": len(generators),
                    "filtered_action_used": use_filtered_action,
                    "deduplication": deduplication,
                    **(
                        {"zeroth_hochschild_homology_closure": hh0_closure}
                        if hh0_closure is not None
                        else {}
                    ),
                },
                "payloads": qpa_payloads,
                "metadata": qpa_metadata,
                "pre_qpa_screen_cover": pre_qpa_screen_cover,
                "flat_tail_count": len(flat_tails),
                "equal_class_count": space.class_count,
                "hh0_closed_flat_tail_count": hh0_closed_flat_tails,
                "filtered_class_count": len(components),
                "action_steps": orbit_action_steps,
                "timings": {
                    "filtered_tail_census": tail_seconds,
                    "ideal_equality_deduplication": equality_seconds,
                    "zeroth_hochschild_homology_screen": (
                        hh0_universal_seconds + hh0_seconds
                    ),
                    "filtered_action_deduplication": action_seconds,
                    "positive_grading_screen": grading_seconds,
                    "quadratic_top_socle_screen": (quadratic_top_socle_seconds),
                    "minimal_relation_socle_screen": (relation_socle_seconds),
                },
                "preparation_seconds": time.perf_counter() - orbit_started,
            }
        )
        prepared_qpa_count += len(qpa_payloads)
        if prepared_qpa_count >= qpa_batch_target:
            parked = flush_prepared_orbits()
            if parked is not None:
                return parked
            if stopped:
                break

    if not stopped:
        parked = flush_prepared_orbits()
        if parked is not None:
            return parked

    decision = "candidate" if candidate is not None else "closed"
    complete = candidate is None or not stop_on_candidate
    elapsed = time.perf_counter() - started
    timings["qpa_template_harvest_worker_seconds"] = float(
        template_diagnostics["harvest_worker_seconds"]
    )
    timings["qpa_template_replay_worker_seconds"] = float(
        template_diagnostics["replay_worker_seconds"]
    )
    timings["qpa_template_fallback_wall_seconds"] = float(
        template_diagnostics["fallback_wall_seconds"]
    )
    timings["qpa_template_fallback_worker_seconds"] = float(
        template_diagnostics["fallback_worker_seconds"]
    )
    timings["minimal_relation_socle_deferred_seconds"] = float(
        template_diagnostics["deferred_relation_socle_seconds"]
    )
    timings["minimal_relation_socle_defining_section_seconds"] = float(
        timings["minimal_relation_socle_screen"]
    ) - float(template_diagnostics["deferred_relation_socle_seconds"])
    timings["total"] = elapsed
    return {
        "schema": PRESENTATION_SCHEMA,
        "profile": profile.id,
        "decision": decision,
        "complete": complete,
        "closure": (
            None
            if candidate is not None
            else (
                "every concrete quotient is theory-closed or has global "
                f"dimension > {global_dimension_bound}"
            )
        ),
        "candidate": candidate,
        "residual_outcome": (
            "stopped-after-candidate"
            if candidate is not None and not complete
            else None
        ),
        "cover_scope": (
            (
                "every GF(2) quotient with this associated radical-layer "
                "profile, modulo homogeneous arrow changes"
                if (homogeneous_orbits is None and homogeneous_prefix_orbits is None)
                else (
                    (
                        "every GF(2) quotient arising from the "
                        "caller-supplied precomputed homogeneous-orbit "
                        "prefix cover"
                    )
                    if homogeneous_prefix_orbits is not None
                    else (
                        "every GF(2) quotient arising from the "
                        "caller-supplied precomputed homogeneous-orbit cover"
                    )
                )
            )
            + "; each branch is either closed by a completion-safe "
            "homogeneous-prefix certificate, its terminal homogeneous "
            "orbit is universally theory-closed, or every complete "
            "same-parity filtered tail chart is retained"
        ),
        "flag_stages": flag_stages,
        "homogeneous_prefix_closures": homogeneous_prefix_closures,
        "orbits": orbit_rows,
        "zeroth_hochschild_homology_closures": [
            closure
            for orbit in orbit_rows
            if isinstance(
                closure := orbit.get("zeroth_hochschild_homology_closure"),
                dict,
            )
        ],
        "single_jump_gauge_transitivity_closures": [
            closure
            for orbit in orbit_rows
            if isinstance(
                closure := orbit.get("single_jump_gauge_transitivity_closure"),
                dict,
            )
        ],
        "filtered_family_relation_socle_closures": [
            closure
            for orbit in orbit_rows
            if isinstance(
                closure := orbit.get("filtered_family_relation_socle_closure"),
                dict,
            )
        ],
        "counts": {
            "homogeneous_orbits": len(parents),
            "homogeneous_orbits_processed": len(orbit_rows),
            **_homogeneous_prefix_closure_counts(homogeneous_prefix_closures),
            **_quadratic_transverse_stage_counts(flag_stages),
            "relation_valuation_capacity_closed_homogeneous_orbits": (
                total_relation_capacity_orbits
            ),
            "relation_valuation_capacity_closed_raw_tail_assignments": (
                total_relation_capacity_raw_tails
            ),
            "certified_syzygy_recurrence_closed_homogeneous_orbits": (
                total_certified_recurrence_orbits
            ),
            "certified_syzygy_recurrence_covered_raw_tail_assignments": (
                total_certified_recurrence_raw_tails
            ),
            "certified_syzygy_recurrence_rejected_nonflat_tail_assignments": (
                total_certified_recurrence_nonflat_tails
            ),
            "certified_syzygy_recurrence_closed_flat_tail_assignments": (
                total_certified_recurrence_flat_tails
            ),
            "single_jump_gauge_transitivity_closed_homogeneous_orbits": (
                total_single_jump_gauge_orbits
            ),
            "single_jump_gauge_transitivity_closed_flat_tail_assignments": (
                total_single_jump_gauge_flat_tails
            ),
            "single_jump_gauge_transitivity_rejected_nonflat_tail_assignments": (
                total_single_jump_gauge_nonflat_tails
            ),
            "flat_tail_assignments": total_flat_tails,
            "equal_ideal_classes": total_equal_classes,
            "filtered_isomorphism_classes": total_filtered_classes,
            "filtered_action_steps": action_steps,
            "zeroth_hochschild_homology_closed_homogeneous_orbits": (
                total_zeroth_hochschild_homology_universal_orbits
            ),
            "zeroth_hochschild_homology_closed_raw_tail_assignments": (
                total_zeroth_hochschild_homology_raw_tails
            ),
            "zeroth_hochschild_homology_closed_flat_tail_assignments": (
                total_zeroth_hochschild_homology_flat_tails
            ),
            "filtered_family_relation_socle_closed_homogeneous_orbits": (
                total_filtered_family_relation_socle_orbits
            ),
            "filtered_family_relation_socle_closed_raw_tail_assignments": (
                total_filtered_family_relation_socle_raw_tails
            ),
            "positive_grading_representatives": total_positive_grading,
            "quadratic_top_socle_representatives": (total_quadratic_top_socle),
            "minimal_relation_socle_representatives": (total_minimal_relation_socle),
            "saorin_guard_representatives": total_saorin_guard,
            "syzygy_recurrence_representatives": (total_syzygy_recurrence),
            "qpa_representatives": total_qpa,
            "qpa_template_harvest_tasks": int(template_diagnostics["harvest_tasks"]),
            "qpa_templates_learned": int(template_diagnostics["templates_learned"]),
            "qpa_template_replay_tasks": int(template_diagnostics["replay_tasks"]),
            "qpa_template_replay_attempts": int(
                template_diagnostics["replay_attempts"]
            ),
            "qpa_template_replay_statuses": dict(
                sorted(template_diagnostics["replay_statuses"].items())
            ),
            "qpa_template_closure_representatives": int(
                template_diagnostics["template_closures"]
            ),
            "qpa_profile_template_closure_representatives": int(
                template_diagnostics["profile_template_closures"]
            ),
            "qpa_template_harvest_source_closure_representatives": int(
                template_diagnostics["harvest_source_closures"]
            ),
            "qpa_local_template_transfer_closure_representatives": int(
                template_diagnostics["local_template_transfer_closures"]
            ),
            "qpa_template_harvests_with_target_transfers": int(
                template_diagnostics["harvests_with_target_transfers"]
            ),
            "qpa_template_harvests_without_target_transfers": int(
                template_diagnostics["harvests_without_target_transfers"]
            ),
            "qpa_template_harvest_policy": QPA_TEMPLATE_HARVEST_POLICY,
            "qpa_template_harvest_minimum_residual_representatives": (
                QPA_TEMPLATE_HARVEST_MINIMUM_RESIDUALS
            ),
            "qpa_template_harvest_gate_initial_group_size_histogram": dict(
                sorted(
                    template_diagnostics[
                        "harvest_gate_initial_group_size_histogram"
                    ].items(),
                    key=lambda item: int(item[0]),
                )
            ),
            "qpa_template_harvest_gate_groups_considered": int(
                template_diagnostics["harvest_gate_groups_considered"]
            ),
            "qpa_template_harvest_gate_representatives_considered": int(
                template_diagnostics["harvest_gate_representatives_considered"]
            ),
            "qpa_template_harvest_gate_groups_harvested": int(
                template_diagnostics["harvest_gate_groups_harvested"]
            ),
            "qpa_template_harvest_gate_stop_groups": dict(
                sorted(template_diagnostics["harvest_gate_stop_groups"].items())
            ),
            "qpa_template_harvest_gate_stop_representatives": dict(
                sorted(
                    template_diagnostics["harvest_gate_stop_representatives"].items()
                )
            ),
            "qpa_template_residual_representatives": int(
                template_diagnostics["template_residual_representatives"]
            ),
            "deferred_relation_socle_representatives": int(
                template_diagnostics["deferred_relation_socle_representatives"]
            ),
            "deferred_relation_socle_closure_representatives": int(
                template_diagnostics["deferred_relation_socle_closures"]
            ),
            "qpa_template_fallback_representatives": int(
                template_diagnostics["fallback_representatives"]
            ),
            "qpa_profile_template_bank_size": len(profile_template_bank),
        },
        "timings": timings,
        "seconds": elapsed,
    }
