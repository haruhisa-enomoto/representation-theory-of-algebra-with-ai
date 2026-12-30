#!/bin/bash
# Seventh batch: identifications of monomial covers of dimension 15, their twists, monomial algebras of
# dimension 15 with a three-loop vertex, and the certificates.  Run from this directory:
#   bash run_batch7.sh ident NPROC ; bash run_batch7.sh loops NPROC ; bash run_batch7.sh after NPROC
set -e
STEP=$1
NP=${2:-14}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
case $STEP in
  ident) t "ident covers 15" $PY scan_ident.py 15 15 $NP > $D/ident_15.jsonl ;;
  loops) HUNT_LMAX=3 HUNT_ONLY_TOP=1 t "three loops 15" $PY scan_mono.py 15 15 $NP > $D/mono3loops_15.jsonl ;;
  after)
    t "twist 15"            $PY scan_twist.py $D/ident_15.jsonl $NP > $D/twist_15.jsonl
    t "certify ident 15"    $PY certify.py $NP $D/ident_15.jsonl $D/twist_15.jsonl ;;
  after-loops)
    t "certify three loops 15" $PY certify.py $NP $D/mono3loops_15.jsonl
    t "hook law three loops 15" $PY check_hook_law.py $D/mono3loops_15.jsonl ;;
esac
