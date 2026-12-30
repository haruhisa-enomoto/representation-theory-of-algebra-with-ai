#!/bin/bash
# Sixth batch, after the dimension-16 scan: certificates, minimal algebras of dimension 16 and their
# deformations, the Hook-law test, characteristic 3 on the finite algebras of dimension 14.
# Run from this directory:  bash run_batch6.sh NPROC
set -e
NP=${1:-15}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
PY="uv run --project $R python"
t() { /usr/bin/time -f "$1: %es elapsed" "${@:2}"; }
t "certify 16"   $PY certify.py $NP $D/mono_16.jsonl
t "minimal 16"   $PY minimal_lookup.py $D/mono_15.jsonl $D/mono_16.jsonl $NP > $D/minimal_16.jsonl
wc -l $D/minimal_16.jsonl
if [ -s $D/minimal_16.jsonl ]; then
  t "deform minimal 16" $PY deform.py $D/minimal_16.jsonl $NP 60 > $D/deform_minimal_16.jsonl
  t "certify deform 16" $PY certify.py $NP --bases $D/minimal_16.jsonl $D/deform_minimal_16.jsonl
fi
t "hook law 16"  $PY check_hook_law.py $D/mono_16.jsonl
t "gf3 finite 14" $PY scan_ff_finite.py $D/mono_14.jsonl 3 10 $NP > $D/mono_14_gf3_finite.jsonl
wc -l $D/mono_16.jsonl $D/cert_mono_16.jsonl $D/mono_14_gf3_finite.jsonl
