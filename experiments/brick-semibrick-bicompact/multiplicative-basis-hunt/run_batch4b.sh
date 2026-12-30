#!/bin/bash
# Fourth batch, part b: all monomial algebras of dimension 16.  bash run_batch4b.sh NPROC
set -e
NP=${1:-15}
R=.
D=$R/data/brick-semibrick-bicompact/multiplicative-basis-hunt
/usr/bin/time -f "mono 16: %es elapsed" uv run --project $R python scan_mono.py 16 16 $NP > $D/mono_16.jsonl
wc -l $D/mono_16.jsonl
