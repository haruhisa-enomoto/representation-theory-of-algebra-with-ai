#!/bin/bash
# Fourth batch, part a of the multiplicative-basis hunt.  Run from this directory:  bash run_batch4.sh NPROC
set -e
NP=${1:-15}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
HUNT_LMAX=3 HUNT_ONLY_TOP=1 t "three loops 8..14" $PY scan_mono.py 8 14 $NP > $D/mono3loops_08_14.jsonl
t "gf2 mono 13"          $PY scan_ff.py mono 2 16 13 13 $NP > $D/mono_13_gf2.jsonl
t "gf3 mono 13"          $PY scan_ff.py mono 3 10 13 13 $NP > $D/mono_13_gf3.jsonl
t "gf2 ident 13"         $PY scan_ff.py ident 2 16 13 13 $NP > $D/ident_13_gf2.jsonl
t "gf3 ident 13"         $PY scan_ff.py ident 3 10 13 13 $NP > $D/ident_13_gf3.jsonl
wc -l $D/mono3loops_08_14.jsonl $D/mono_13_gf2.jsonl $D/mono_13_gf3.jsonl $D/ident_13_gf2.jsonl $D/ident_13_gf3.jsonl
