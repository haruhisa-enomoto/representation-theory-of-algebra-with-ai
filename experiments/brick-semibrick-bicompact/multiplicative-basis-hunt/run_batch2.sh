#!/bin/bash
# Second batch of the multiplicative-basis hunt.  Run from this directory:  bash run_batch2.sh NPROC
set -e
NP=${1:-14}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
t "ident covers 13"      $PY scan_ident.py 13 13 $NP > $D/ident_13.jsonl
t "twist ident 13"       $PY scan_twist.py $D/ident_13.jsonl $NP > $D/twist_13.jsonl
t "gf2 mono 12"          $PY scan_ff.py mono 2 16 12 12 $NP > $D/mono_12_gf2.jsonl
t "gf2 ident 5..12"      $PY scan_ff.py ident 2 16 5 12 $NP > $D/ident_05_12_gf2.jsonl
t "gf3 mono 5..12"       $PY scan_ff.py mono 3 10 5 12 $NP > $D/mono_05_12_gf3.jsonl
t "gf3 ident 5..12"      $PY scan_ff.py ident 3 10 5 12 $NP > $D/ident_05_12_gf3.jsonl
wc -l $D/*.jsonl
