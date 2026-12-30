#!/bin/bash
# Third batch of the multiplicative-basis hunt.  Run from this directory:  bash run_batch3.sh NPROC
set -e
NP=${1:-14}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
t "ident covers 14"      $PY scan_ident.py 14 14 $NP > $D/ident_14.jsonl
t "twist ident 14"       $PY scan_twist.py $D/ident_14.jsonl $NP > $D/twist_14.jsonl
t "minimal 14"           $PY minimal.py $NP $D/mono_14.jsonl > $D/minimal_14.jsonl
t "minimal 15"           $PY minimal.py $NP $D/mono_15.jsonl > $D/minimal_15.jsonl
cat $D/minimal_14.jsonl $D/minimal_15.jsonl > $D/minimal_14_15.jsonl
t "deform minimal 14,15" $PY deform.py $D/minimal_14_15.jsonl $NP 60 > $D/deform_minimal_14_15.jsonl
wc -l $D/ident_14.jsonl $D/twist_14.jsonl $D/minimal_14.jsonl $D/minimal_15.jsonl $D/deform_minimal_14_15.jsonl
