#!/bin/bash
# Exact certificates for every uncovered weight of the large-prime scans.  bash run_certify.sh NPROC
set -e
NP=${1:-5}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
$PY certify.py selftest
$PY certify.py $NP $D/mono_05_11.jsonl $D/mono_12.jsonl $D/mono_13.jsonl $D/mono_14.jsonl $D/mono_15.jsonl \
    $D/mono3loops_08_14.jsonl $D/mono_q71_16_17.jsonl \
    $D/ident_05_12.jsonl $D/ident_13.jsonl $D/ident_14.jsonl \
    $D/twist_05_12.jsonl $D/twist_13.jsonl $D/twist_14.jsonl
$PY certify.py $NP --bases $D/minimal_05_15.jsonl $D/deform_minimal_05_15.jsonl
