"""Human-facing CLI for the autonomous binary two-simple Cartan hunt."""

from __future__ import annotations

import argparse
import json
import math
import sys
from contextlib import nullcontext
from pathlib import Path

from .cache import (
    CACHE_SCHEMA,
    PROFILE_RESULT_ADMISSION,
    PROFILE_RESULT_KIND_SCOPES,
    PROFILE_RESULT_LAYOUT,
)
from .logging import DEFAULT_LOG_RELATIVE_PATH, campaign_file_logger
from .models import CampaignLimits, CampaignRequest


DEFAULT_WORKERS = 5


def _limit_slug(seconds_per_state: float) -> str:
    return format(seconds_per_state, ".12g").replace(".", "p")


def _default_run_dir(
    request: CampaignRequest,
    limits: CampaignLimits,
    *,
    reuse_certified_frontier: bool,
) -> Path:
    dimension_slug = (
        f"d{request.min_dimension}"
        if request.min_dimension == request.max_dimension
        else f"d{request.min_dimension}-{request.max_dimension}"
    )
    policy = "frontier" if reuse_certified_frontier else "replay"
    state_policy = (
        "exact"
        if limits.seconds_per_state is None
        else f"state-t{_limit_slug(limits.seconds_per_state)}s"
    )
    return Path(
        ".research-scratch/cartan-determinant-counterexample/"
        f"hunt-v2-gf2-r2-{dimension_slug}-"
        f"g{request.global_dimension_bound}-{policy}-"
        f"{state_policy}"
    )


def _default_shared_cache_dir() -> Path:
    return Path(
        ".research-scratch/cartan-determinant-counterexample/"
        "shared-cache-v4-gf2-r2"
    )


def _qpa_engine_smoke() -> None:
    """Exercise the exact GSZ boundary before a long campaign starts."""

    import qpa

    from lib.qpa_provenance import verify_qpa_engine

    verify_qpa_engine(qpa)
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(["v"], [("v", "v", "x")])
    algebra = qpa.QuotientAlgebra.truncated(field, quiver, 2)
    simple = algebra.simple_modules()[0]
    resolution = simple.projective_resolution_of_path_algebra_module(2)
    homology = resolution.semisimple_homology()
    if (
        str(algebra.dimension()) != "2"
        or not bool(algebra.is_admissible)
        or homology.homology_vertex_dimensions != [[1], [1]]
    ):
        raise RuntimeError(
            "the GF(2) truncated-algebra GSZ homology smoke check disagreed"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="tools/hunt_cartan.sh",
        description=__doc__,
    )
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument(
        "--dimension",
        type=int,
        help="search one exact algebra dimension",
    )
    scope.add_argument(
        "--max-algebra-dimension",
        type=int,
        help="search every dimension through this inclusive bound",
    )
    parser.add_argument(
        "--min-algebra-dimension",
        type=int,
        default=2,
        help="lower endpoint when --max-algebra-dimension is used (default: 2)",
    )
    parser.add_argument(
        "--max-global-dimension",
        type=int,
        help="inclusive global-dimension bound",
    )
    parser.add_argument(
        "--run-dir",
        type=Path,
        help="checkpoint directory (a deterministic scratch path is the default)",
    )
    parser.add_argument(
        "--status",
        type=Path,
        metavar="RUN_DIR",
        help="show a prior run without starting work",
    )
    parser.add_argument(
        "--plan",
        action="store_true",
        help="print the normalized scope without starting work",
    )
    parser.add_argument(
        "--recompute-known",
        action="store_true",
        help="rerun boxes already closed by canonical certified results",
    )
    parser.add_argument(
        "--continue-after-candidate",
        action="store_true",
        help="continue the finite box after finding a QPA candidate",
    )
    parser.add_argument(
        "--verify-checkpoints",
        action="store_true",
        help=(
            "deeply audit every saved profile artifact before resuming "
            "(normal resumes trust completed closure checkpoints)"
        ),
    )
    parser.add_argument(
        "--no-shared-cache",
        action="store_true",
        help=(
            "disable cross-request reuse (useful for an intentional fresh "
            "benchmark)"
        ),
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=(
            "spawned QPA verification processes "
            f"(default: {DEFAULT_WORKERS})"
        ),
    )
    parser.add_argument(
        "--progress",
        choices=("auto", "tqdm", "plain", "off"),
        default="auto",
        help=(
            "progress rendering: auto uses tqdm in a terminal and plain "
            "heartbeats in redirected logs (default: auto)"
        ),
    )
    parser.add_argument(
        "--progress-interval",
        type=float,
        default=30.0,
        help="seconds between plain-log heartbeats (default: 30)",
    )
    parser.add_argument(
        "--state-time-limit",
        type=float,
        default=None,
        help=(
            "optional soft seconds guard for one numerical arrow-state "
            "census, checked between generated profiles "
            "(default: unbounded exact census)"
        ),
    )
    parser.add_argument(
        "--homogeneous-extensions-per-stage",
        type=int,
        default=None,
        help=(
            "optional cap on homogeneous flag extensions; a profile whose "
            "stage estimate or single-parent subspace tier exceeds it is "
            "parked as incomplete instead of enumerated "
            "(default: unbounded exact enumeration)"
        ),
    )
    parser.add_argument(
        "--homogeneous-orbits-per-profile",
        type=int,
        default=None,
        help=(
            "optional cap on the homogeneous quotient-flag cover size; a "
            "profile whose cover exceeds this many orbits at any degree is "
            "parked as incomplete instead of enumerated "
            "(default: unbounded exact enumeration)"
        ),
    )
    parser.add_argument(
        "--census-tail-evaluations-per-orbit",
        type=int,
        default=None,
        help=(
            "optional cap on explicit tail evaluations in one orbit's "
            "filtered-tail census; a profile whose census would enumerate "
            "more explicit tails than this on any stage is parked as "
            "incomplete instead of enumerated "
            "(default: unbounded exact enumeration)"
        ),
    )
    parser.add_argument(
        "--qpa-representatives-per-profile",
        type=int,
        default=None,
        help=(
            "optional cap on cumulative post-deduplication representative "
            "classes per profile; a profile that accumulates more "
            "representatives than this across its orbits is parked as "
            "incomplete before the per-representative screens "
            "(default: unbounded exact enumeration)"
        ),
    )
    log_options = parser.add_mutually_exclusive_group()
    log_options.add_argument(
        "--log-file",
        type=Path,
        help=(
            "append Loguru output here "
            "(default: RUN_DIR/logs/hunt.log)"
        ),
    )
    log_options.add_argument(
        "--no-file-log",
        action="store_true",
        help="disable the default rotating Loguru file",
    )
    args = parser.parse_args()

    if args.status is not None:
        from .runner import campaign_status

        try:
            status = campaign_status(args.status)
        except (OSError, ValueError) as error:
            parser.error(f"cannot read campaign status: {error}")
        print(
            json.dumps(
                status,
                indent=2,
                allow_nan=False,
            )
        )
        return
    if args.max_global_dimension is None:
        parser.error("--max-global-dimension is required")
    if args.dimension is None and args.max_algebra_dimension is None:
        parser.error("use --dimension or --max-algebra-dimension")
    if args.dimension is not None and args.min_algebra_dimension != 2:
        parser.error(
            "--min-algebra-dimension applies only with --max-algebra-dimension"
        )
    try:
        if args.dimension is not None:
            request = CampaignRequest.exact_dimension(
                args.dimension,
                args.max_global_dimension,
            )
        else:
            request = CampaignRequest(
                min_dimension=args.min_algebra_dimension,
                max_dimension=args.max_algebra_dimension,
                global_dimension_bound=args.max_global_dimension,
            )
        limits = CampaignLimits(
            seconds_per_state=args.state_time_limit,
            homogeneous_extensions_per_stage=(
                args.homogeneous_extensions_per_stage
            ),
            homogeneous_orbits_per_profile=(
                args.homogeneous_orbits_per_profile
            ),
            census_tail_evaluations_per_orbit=(
                args.census_tail_evaluations_per_orbit
            ),
            qpa_representatives_per_profile=(
                args.qpa_representatives_per_profile
            ),
        )
        if args.workers <= 0:
            raise ValueError("workers must be a positive integer")
        if (
            not math.isfinite(args.progress_interval)
            or args.progress_interval <= 0
        ):
            raise ValueError("progress interval must be positive and finite")
    except ValueError as error:
        parser.error(str(error))
    reuse_certified_frontier = not args.recompute_known
    run_dir = (
        args.run_dir
        or _default_run_dir(
            request,
            limits,
            reuse_certified_frontier=reuse_certified_frontier,
        )
    ).resolve()
    shared_cache_dir = (
        None if args.no_shared_cache else _default_shared_cache_dir().resolve()
    )
    log_path = (
        args.log_file.resolve()
        if args.log_file is not None
        else (run_dir / DEFAULT_LOG_RELATIVE_PATH).resolve()
    )
    if args.plan:
        print(
            json.dumps(
                {
                    "schema": "cartan-campaign-plan-v1",
                    "request": request.to_dict(),
                    "limits": limits.to_dict(),
                    "reuse_certified_frontier": reuse_certified_frontier,
                    "execution": {
                        "qpa_workers": args.workers,
                        "qpa_parallelism": (
                            "sequential"
                            if args.workers == 1
                            else "spawned-process-pool"
                        ),
                        "progress": args.progress,
                        "progress_interval": args.progress_interval,
                        "checkpoint_validation": (
                            "deep-audit"
                            if args.verify_checkpoints
                            else "trust-completed-checkpoints"
                        ),
                    },
                    "logging": (
                        {"enabled": False}
                        if args.no_file_log
                        else {
                            "enabled": True,
                            "path": str(log_path),
                            "append": True,
                            "rotation": "50 MB",
                            "retention": "30 days",
                        }
                    ),
                    "shared_cache": (
                        {"enabled": False}
                        if shared_cache_dir is None
                        else {
                            "enabled": True,
                            "schema": CACHE_SCHEMA,
                            "root": str(shared_cache_dir),
                            "profile_result_admission": (
                                PROFILE_RESULT_ADMISSION
                            ),
                            "profile_result_layout": (
                                PROFILE_RESULT_LAYOUT
                            ),
                            "profile_result_kinds": dict(
                                PROFILE_RESULT_KIND_SCOPES
                            ),
                        }
                    ),
                    "run_dir": str(run_dir),
                    "note": "planning validates only; it starts no computation",
                },
                indent=2,
                allow_nan=False,
            )
        )
        return
    from lib.cartan_runner.state import RunLockError

    from .progress import CampaignProgress
    from .runner import (
        CampaignOperationalError,
        CampaignRunDirectoryError,
        run_campaign,
    )

    log_context = (
        nullcontext(None)
        if args.no_file_log
        else campaign_file_logger(log_path)
    )
    with log_context as run_log:
        if run_log is not None:
            print(f"Log: {log_path}", file=sys.stderr, flush=True)
            run_log.info("campaign invocation started")
            run_log.info(
                "scope={} run_dir={} workers={} checkpoint_validation={}",
                request.to_dict(),
                run_dir,
                args.workers,
                (
                    "deep-audit"
                    if args.verify_checkpoints
                    else "trust-completed-checkpoints"
                ),
            )
        try:
            if run_log is not None:
                run_log.info("QPA engine smoke check started")
            _qpa_engine_smoke()
            if run_log is not None:
                run_log.info("QPA engine smoke check passed")
        except KeyboardInterrupt:
            if run_log is not None:
                run_log.warning(
                    "campaign interrupted during the QPA smoke check"
                )
            print(
                "Interrupted; run the same command to resume.",
                file=sys.stderr,
                flush=True,
            )
            raise SystemExit(130) from None
        except Exception as error:
            if run_log is not None:
                run_log.error(
                    "QPA engine smoke check failed: {}: {}",
                    type(error).__name__,
                    error,
                )
            parser.error(f"QPA engine smoke check failed: {error}")
        try:
            with CampaignProgress(
                mode=args.progress,
                interval=args.progress_interval,
                log=(None if run_log is None else run_log.info),
            ) as progress:
                summary = run_campaign(
                    request,
                    run_dir=run_dir,
                    limits=limits,
                    reuse_certified_frontier=reuse_certified_frontier,
                    stop_on_candidate=not args.continue_after_candidate,
                    verify_checkpoints=args.verify_checkpoints,
                    shared_cache_dir=shared_cache_dir,
                    workers=args.workers,
                    progress=progress,
                )
            if run_log is not None:
                run_log.info(
                    "campaign invocation finished: outcome={}",
                    summary.get("outcome"),
                )
        except KeyboardInterrupt:
            if run_log is not None:
                run_log.warning(
                    "campaign interrupted; the same command will resume "
                    "from completed profile checkpoints"
                )
            print(
                "Interrupted; run the same command to resume.",
                file=sys.stderr,
                flush=True,
            )
            raise SystemExit(130) from None
        except (
            CampaignOperationalError,
            CampaignRunDirectoryError,
            RunLockError,
            OSError,
        ) as error:
            if run_log is not None:
                run_log.error(
                    "campaign failed: {}: {}",
                    type(error).__name__,
                    error,
                )
            parser.error(str(error))
        except Exception as error:
            if run_log is not None:
                run_log.exception(
                    "unexpected campaign failure: {}: {}",
                    type(error).__name__,
                    error,
                )
            raise
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
