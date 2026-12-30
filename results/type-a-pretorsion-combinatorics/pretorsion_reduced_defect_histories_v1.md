# Reduced defect histories for the Newton triangle

Date: 2026-08-12T02:21:25+09:00
Agent: codex
Type: closed deterministic verification

The stable Newton coefficient `a_(k,j)` is modeled by reduced reversed
q-Gandhi histories on a `j`-element free label set, subject to the condition
that every free label occurs.  Inflating such a history by choosing its used
labels inside an `L`-element set gives

```text
c_(k-1+L,k)=sum_(j=0)^k a_(k,j) binom(L,j).
```

The verifier enumerates every positive-state suffix skeleton of total defect
at most `k`, counts its surjective free-label decorations, and agrees with the
stored Newton triangle through `k<=12`.  It also checks the all-rank edge
formulas

```text
a_(k,k)=2^k,
a_(k,k-1)=7(k-1)2^(k-2)  for k>=2.
```

It additionally checks, within `k<=12`, the candidate next-codiagonal
formulas recorded in the proof note.  Those two formulas remain conjectural
in all rank.

The counting algorithm uses inclusion-exclusion on the free label set for
efficiency; the reduced-history class itself is positive.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories.py --max-k 12
```

Machine-readable output:
`data/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories_v1.json`.
