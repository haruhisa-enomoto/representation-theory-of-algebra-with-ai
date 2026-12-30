# Minimal one-simple shell separation: hereditary A2

Date: 2026-07-14

## Result

For the hereditary `A2` AR sequence

```text
0 -> S -> P -> T -> 0
```

kill the simple projective `S` and put

```text
E = (mod A)/[add S].
```

The old exact-projective wall of `E` is `P`, while the new shell is
`T=tau^-S`.  Thus every object of `E` is exact-projective and the relative
exact structure is split.  The subcategory `D=add P` is therefore
deflation-closed.  It is also right rejective: the surviving arrow
`pi(P)->pi(T)` is a categorical monomorphism and a right `D`-approximation.

Its ambient lift `add(S,P)` is not quotient-closed, because the original
epimorphism `P->>T` has target outside the lift.  Hence

```text
Qamb is strictly contained in Dfl=RR.
```

The four factor subcategories have profiles

```text
Qamb:  [1,1,1]
Dfl:   [1,2,1]
RR:    [1,2,1]
```

so the new-shell correction is `q`.  The opposite construction kills `T`
and gives the dual strict inclusion `Samb < Infl=LR`, again with correction
`q`.

This is minimal by number of ambient indecomposables: with at most one
factor indecomposable, only the empty and full subcategories occur, and both
ambient lifts are closed.

## Re-verification

Script:
`experiments/op-invariance/one_simple_factor_separation_a2.py`

Command from repository root:

```bash
uv run python experiments/op-invariance/one_simple_factor_separation_a2.py
```

Certificate:
`data/op-invariance/one_simple_factor_separation_a2.json`

The script recomputes the four families, the marked old/new walls, the
monic/epic Hom-rank checks for the factor arrow, all three profiles, the dual
statement, and the minimality certificate, then compares the result exactly
with the stored JSON.
