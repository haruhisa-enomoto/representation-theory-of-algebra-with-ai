#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  bash experiments/op-invariance/run_string_loewy_rank_census.sh --max-loewy L [options]

Runs the connected representation-finite Loewy-bounded string OP census one
vertex rank at a time, with separate data/result/cache files and a wrapper log.

Options:
  --max-loewy L          Required. Loewy bound rad^L A = 0.
  --start N              First vertex rank to run (default: 1)
  --end N                Last vertex rank to run (default: 4)
  --run-id ID            Output suffix. Reuse the same ID to resume a run.
                         Default: current timestamp.
  --qpa-cap N            Base QPA emergency cap (default: 512)
  --qpa-margin N         Extra margin above Python string count (default: 20)
  --profile-algo NAME    Rust profile algorithm (default: delete-layer-par)
  --profile-threads N    Rust profile worker threads (default: 16)
  --profile-max-subspace-dim N
                         Optional hard guard for Horn/Rust subspace masks.
                         Default: no dimension cutoff.
  --horn-workers N       Horn generator worker processes (default: 8)
  --timeout VALUE        Per subprocess timeout; use none for unlimited
                         (default: none)
  --allow-disconnected   Enumerate disconnected presentations too. Default is
                         connected only.
  --max-generated-cases N
                         Stop generation if more than N canonical cases appear.
                         Useful for exploratory debugging.
  --skip-self-opposite   Record self-opposite cases as verified by duality
                         without computing their quotient profiles.
  --no-profile-stats     Suppress detailed GAP/Horn/Rust progress logs.
  -h, --help             Show this help.
USAGE
}

START_RANK=1
END_RANK=4
MAX_LOEWY=""
RUN_ID="$(date '+%Y-%m-%d-%H%M%S')"
QPA_CAP=512
QPA_MARGIN=20
PROFILE_ALGO="delete-layer-par"
PROFILE_THREADS=16
PROFILE_MAX_SUBSPACE_DIM=""
HORN_WORKERS=8
TIMEOUT_VALUE="none"
ALLOW_DISCONNECTED=0
PROFILE_STATS=1
MAX_GENERATED_CASES=""
SKIP_SELF_OPPOSITE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --max-loewy)
      MAX_LOEWY="$2"
      shift 2
      ;;
    --start)
      START_RANK="$2"
      shift 2
      ;;
    --end)
      END_RANK="$2"
      shift 2
      ;;
    --run-id)
      RUN_ID="$2"
      shift 2
      ;;
    --qpa-cap)
      QPA_CAP="$2"
      shift 2
      ;;
    --qpa-margin)
      QPA_MARGIN="$2"
      shift 2
      ;;
    --profile-algo)
      PROFILE_ALGO="$2"
      shift 2
      ;;
    --profile-threads)
      PROFILE_THREADS="$2"
      shift 2
      ;;
    --profile-max-subspace-dim)
      PROFILE_MAX_SUBSPACE_DIM="$2"
      shift 2
      ;;
    --horn-workers)
      HORN_WORKERS="$2"
      shift 2
      ;;
    --timeout)
      TIMEOUT_VALUE="$2"
      shift 2
      ;;
    --allow-disconnected)
      ALLOW_DISCONNECTED=1
      shift
      ;;
    --max-generated-cases)
      MAX_GENERATED_CASES="$2"
      shift 2
      ;;
    --skip-self-opposite)
      SKIP_SELF_OPPOSITE=1
      shift
      ;;
    --no-profile-stats)
      PROFILE_STATS=0
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$MAX_LOEWY" ]]; then
  echo "--max-loewy is required" >&2
  usage >&2
  exit 2
fi
if ! [[ "$START_RANK" =~ ^[0-9]+$ && "$END_RANK" =~ ^[0-9]+$ && "$MAX_LOEWY" =~ ^[0-9]+$ ]]; then
  echo "--start, --end, and --max-loewy must be nonnegative integers" >&2
  exit 2
fi
if (( START_RANK < 1 || END_RANK < START_RANK )); then
  echo "expected 1 <= --start <= --end" >&2
  exit 2
fi
if (( MAX_LOEWY < 2 )); then
  echo "expected --max-loewy >= 2" >&2
  exit 2
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

mkdir -p data results

SCOPE_LABEL="connected"
if (( ALLOW_DISCONNECTED )); then
  SCOPE_LABEL="all-presentations"
fi

WRAPPER_LOG="results/string_loewy_L${MAX_LOEWY}_rank_census_${SCOPE_LABEL}_${RUN_ID}.log"

log() {
  printf '%s | %s\n' "$(date '+%Y-%m-%d %H:%M:%S %Z')" "$*" | tee -a "$WRAPPER_LOG"
}

log "BEGIN string Loewy census L=${MAX_LOEWY} ranks ${START_RANK}..${END_RANK}; scope=${SCOPE_LABEL}; run_id=${RUN_ID}"
log "Wrapper log: ${WRAPPER_LOG}"

for rank in $(seq "$START_RANK" "$END_RANK"); do
  DATA_OUT="data/systematic_loewy_string_L${MAX_LOEWY}_rank_v${rank}_${SCOPE_LABEL}_${RUN_ID}.json"
  RESULT_OUT="results/systematic_loewy_string_L${MAX_LOEWY}_rank_v${rank}_${SCOPE_LABEL}_${RUN_ID}.md"
  PROFILE_CACHE="data/profile_cache_loewy_string_L${MAX_LOEWY}_rank_v${rank}_${SCOPE_LABEL}_${RUN_ID}.json"
  RANK_LOG="results/string_loewy_L${MAX_LOEWY}_rank_v${rank}_${SCOPE_LABEL}_${RUN_ID}.log"

  cmd=(
    uv run python experiments/op-invariance/systematic_loewy_string_op_census.py
    --min-vertices "$rank"
    --max-vertices "$rank"
    --allow-loops
    --max-loewy "$MAX_LOEWY"
    --qpa-cap "$QPA_CAP"
    --qpa-margin "$QPA_MARGIN"
    --profile-cache "$PROFILE_CACHE"
    --profile-algo "$PROFILE_ALGO"
    --profile-threads "$PROFILE_THREADS"
    --horn-workers "$HORN_WORKERS"
    --timeout "$TIMEOUT_VALUE"
    --resume
    --out "$DATA_OUT"
    --result-out "$RESULT_OUT"
  )

  if (( ALLOW_DISCONNECTED )); then
    cmd+=(--allow-disconnected)
  fi
  if (( PROFILE_STATS )); then
    cmd+=(--profile-stats)
  fi
  if [[ -n "$PROFILE_MAX_SUBSPACE_DIM" ]]; then
    cmd+=(--profile-max-subspace-dim "$PROFILE_MAX_SUBSPACE_DIM")
  fi
  if [[ -n "$MAX_GENERATED_CASES" ]]; then
    cmd+=(--max-generated-cases "$MAX_GENERATED_CASES")
  fi
  if (( SKIP_SELF_OPPOSITE )); then
    cmd+=(--skip-self-opposite)
  fi

  log "RANK ${rank} START"
  log "RANK ${rank} data=${DATA_OUT}"
  log "RANK ${rank} result=${RESULT_OUT}"
  log "RANK ${rank} profile_cache=${PROFILE_CACHE}"
  log "RANK ${rank} child_log=${RANK_LOG}"
  {
    printf 'COMMAND'
    printf ' %q' "${cmd[@]}"
    printf '\n'
  } | tee -a "$WRAPPER_LOG" "$RANK_LOG"

  set +e
  "${cmd[@]}" 2>&1 | tee -a "$WRAPPER_LOG" "$RANK_LOG"
  status=${PIPESTATUS[0]}
  set -e

  if (( status != 0 )); then
    log "RANK ${rank} FAILED status=${status}; stopping"
    exit "$status"
  fi

  log "RANK ${rank} FINISHED OK"
done

log "ALL REQUESTED RANKS FINISHED OK"
