# Naked-projective exactness certificate

Date: 2026-07-14

## Result

Let `A` be an artin algebra, let `P` be an indecomposable projective
`A`-module, and give `mod A` the relative exact structure whose conflations
are the short exact sequences exact under both `Hom(P,-)` and `Hom(-,P)`.
The ideal factor by `add P` always has the canonical induced extriangulated
structure. This induced structure is exact if and only if `P` is simple.

For nonsimple `P`, choose a simple submodule `L` of `P` and a finite left
`add P`-approximation `a:L -> P^m` which includes the inclusion `L -> P` as
one component. Then `a` is monic and

```text
0 -> L -> P^m -> N -> 0
```

is a relative conflation. Its factor image is

```text
pi(L) -> 0 -> pi(N).
```

Both end objects are nonzero in the factor: `L` is not in `add P`, while
`length(N) = m length(P) - 1` is not divisible by `length(P)`. Therefore its
first map is not monic and its second map is not epic.

The absolute one-simple failure is `A=k[x]/(x^2)`, where

```text
0 -> S -> A -> S -> 0
```

becomes `pi(S) -> 0 -> pi(S)`.  The minimal hereditary failure is type A2:

```text
0 -> [2,2] -> [1,2] -> [1,1] -> 0
```

becomes `pi([2,2]) -> 0 -> pi([1,1])`.

## Verified scope

The certificate recomputes all indecomposable projective choices in both A2
orientations and all four A3 orientations using the interval-representation
engine. It finds 7 simple-projective exact cases and 9 nonsimple-projective
nonexact cases. It also records the structurally certified radical-square-zero
A3 control table.

The computation verifies the examples; the unrestricted criterion is proved
structurally and is not inferred from the finite battery.

## Reproduction

Script:
`experiments/op-invariance/naked_projective_exactness.py`

Certificate:
`data/op-invariance/naked_projective_exactness.json`

Run from the repository root:

```bash
uv run python experiments/op-invariance/naked_projective_exactness.py
```

Conventions: finite-dimensional representations are used in the hereditary
tables; arrows are printed in the interval engine convention. The factor is
the ideal quotient by all morphisms factoring through `add P`.

## Interpretation

The conclusion concerns the canonical induced extriangulated structure, not
the existence of some unrelated exact structure on the same underlying
additive quotient. Thus an exact-category induction can remove a naked
indecomposable projective precisely at a simple-projective step; arbitrary
projective removal naturally forces an extriangulated envelope.
