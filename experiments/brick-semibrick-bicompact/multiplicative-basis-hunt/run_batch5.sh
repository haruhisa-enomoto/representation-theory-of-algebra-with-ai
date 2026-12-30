#!/bin/bash
# Fifth batch: reruns of the twist and deformation scans with the overflow-safe engine and the
# admissibility test.  Run from this directory:  bash run_batch5.sh NPROC
set -e
NP=${1:-15}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
t "twist 5..12" $PY scan_twist.py $D/ident_05_12.jsonl $NP > $D/twist_05_12.jsonl
t "twist 13"    $PY scan_twist.py $D/ident_13.jsonl $NP > $D/twist_13.jsonl
t "twist 14"    $PY scan_twist.py $D/ident_14.jsonl $NP > $D/twist_14.jsonl
cat $D/minimal_05_13.jsonl $D/minimal_14.jsonl $D/minimal_15.jsonl > $D/minimal_05_15.jsonl
t "deform minimal 5..15" $PY deform.py $D/minimal_05_15.jsonl $NP 60 > $D/deform_minimal_05_15.jsonl
rm -f $D/deform_minimal_05_13.jsonl $D/deform_minimal_14_15.jsonl $D/minimal_14_15.jsonl
wc -l $D/twist_05_12.jsonl $D/twist_13.jsonl $D/twist_14.jsonl $D/deform_minimal_05_15.jsonl
