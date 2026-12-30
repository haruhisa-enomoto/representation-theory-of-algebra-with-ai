Date: 2026-07-14T22:37:00+09:00
Agent: codex
Type: proof
Strand: marked ideal-factor tau theory
Campaign: naked-projective envelope subcampaign
Related strands: one-sided closed factors; exact versus extriangulated envelopes

# Naked-projective exactness criterion

## Mandate and outcome

For an indecomposable projective module `P`, consider `mod A` with the
`add P`-relative exact structure and its ideal factor

```text
U_P = (mod A, add(P)-conflations) / [add P].
```

The relative conflations are the ordinary short exact sequences exact under
both `Hom(P,-)` and `Hom(-,P)`. The factor always has the canonical induced
extriangulated structure. The exactness question has a complete answer:

> **Theorem (proved/agent).** Let `A` be a finite-dimensional algebra and `P`
> an indecomposable projective `A`-module. The canonical induced
> extriangulated structure on `U_P` is exact if and only if `P` is simple.

Consequently, simple-projective deletion stays inside the exact-category
envelope, while deletion of any nonsimple indecomposable projective leaves it
immediately. The latter step is still canonical in the extriangulated
envelope.

## Background facts checked in source

Enomoto defines the three relative exact structures, including the
`C`-conflations exact under both Hom directions, and proves that they are exact
structures in
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex`, lines
1651--1697. His Proposition `di` states the exact-factor criterion: if the
killed objects are projective-injective, the essential images of conflations
give an exact structure on the factor exactly when all image inflations are
monic and all image deflations are epic (lines 1699--1710).

Nakaoka--Palu, Proposition `PropReduction`, constructs the induced
extriangulated structure on a factor by projective-injective objects, with
unchanged extension groups, in
`references/items/arxiv/1605.05607v3/source/arxiv-source.tex`, lines
2419--2508. Their Corollary `CorExTraExact` says that an extriangulated
category whose inflations are monic and deflations are epic is exact (lines
1964--1969).

In the `add P`-relative structure, every object of `add P` is both projective
and injective by construction. Thus these results apply for every `P`; no
closure assumption is needed to obtain the canonical extriangulated factor.

## Proof: simple case

Suppose `P` is simple. Then `add P` is closed under submodules and quotients:
every submodule or quotient of a finite direct sum of copies of the simple
module `P` is again a finite direct sum of copies of `P`. It is also
functorially finite.

Enomoto's ideal-factor construction for a submodule-closed functorially finite
subcategory therefore applies to `C = add P`; its proof verifies that images
of all relative inflations are monic and images of all relative deflations are
epic. Hence the induced factor structure is exact.

## Proof: nonsimple case

Suppose `P` is nonsimple. Choose a simple submodule `L` of `P`, and write
`i:L -> P` for the inclusion. Choose finitely many maps

```text
f_1=i, f_2, ..., f_m : L -> P
```

which generate `Hom_A(L,P)` under postcomposition by `End_A(P)`. Define

```text
a = (f_1,...,f_m) : L -> P^m.
```

This has two crucial properties.

1. It is monic, because its first component is the inclusion `i`.
2. It is a left `add P`-approximation: every map from `L` to a finite direct
   sum of copies of `P` factors through `a`, component by component.

Let `N = coker(a)`. Then

```text
0 -> L --a--> P^m -> N -> 0                                  (1)
```

is an `add P`-conflation. Indeed, `Hom(P,-)` exactness is automatic because
`P` is projective. Applying `Hom(-,P)`, the only extra condition is the
surjectivity of

```text
Hom(P^m,P) -> Hom(L,P),
```

which is precisely the left-approximation property of `a`.

In the ideal factor, the middle object of (1) is zero, so its induced
extriangle is

```text
pi(L) -> 0 -> pi(N).                                          (2)
```

Both end objects are nonzero:

- `pi(L)` is nonzero. Otherwise `id_L` would factor through `add P`, making
  `L` a direct summand of a finite sum of copies of the indecomposable `P`.
  Krull--Schmidt and `length(L)=1<length(P)` rule this out.
- `pi(N)` is nonzero. From (1),
  `length(N)=m length(P)-1`, which is not divisible by `length(P)`. An object
  in `add P` has length divisible by `length(P)`.

Therefore the zero map `pi(L) -> 0` is not monic and the zero map
`0 -> pi(N)` is not epic. By the exact-factor criterion, the induced
extriangulated structure is not exact. This proves the converse.

## Minimal failure and finite battery

For the hereditary algebra of type A2 with orientation `1 -> 2`, take the
nonsimple indecomposable projective `[1,2]`. Its ordinary short exact sequence

```text
0 -> [2,2] -> [1,2] -> [1,1] -> 0
```

is an `add([1,2])`-conflation and becomes

```text
pi([2,2]) -> 0 -> pi([1,1]).
```

Thus A2 is already a counterexample to the hope that arbitrary naked
projective deletion remains exact. It is minimal by number of simple modules:
A1 has only a simple indecomposable projective.

The permanent verifier recomputes every projective choice in the two A2 and
four A3 orientations. It reports 7 simple-projective exact cases and 9
nonsimple-projective nonexact cases. It also records the radical-square-zero
A3 control table. The unrestricted theorem is structural; the battery is an
example audit, not the basis of the proof.

- verifier: `experiments/op-invariance/naked_projective_exactness.py`
- certificate: `data/op-invariance/naked_projective_exactness.json`
- run summary: `results/op-invariance/naked_projective_exactness.md`
- command: `uv run python experiments/op-invariance/naked_projective_exactness.py`

The verifier passes.

## Projective and injective walls

The same relative-AR argument used in Enomoto's proof gives, before taking the
factor,

```text
Proj(mod A with add(P)-conflations) = add(A, tau^- P),
Inj(mod A with add(P)-conflations)  = add(DA, P).
```

Here `P` is already a summand of `A`, and `tau P=0` because `P` is
projective. Nakaoka--Palu's construction keeps the extension bifunctor on
representatives. Hence in the canonical extriangulated factor the walls are

```text
Proj(U_P) = add pi(A, tau^- P),
Inj(U_P)  = add pi(DA).
```

These formulas remain meaningful in the nonsimple, nonexact case and give a
concrete starting point for developing the required extriangulated induction.

## Program consequence and scope caveat

The theorem separates two possible induction programs sharply.

- An induction required to remain in exact categories may delete only simple
  projectives at a naked step.
- An induction deleting an arbitrary indecomposable projective needs the
  extriangulated `tau`-category envelope from the first nonsimple step.

The nonexactness statement concerns the canonical induced extriangulated
structure, equivalently the essential images of the relative conflations. It
does not assert that the underlying additive quotient admits no unrelated
exact structure.

## Proposed ledger changes

1. Add a `proved/agent` row: for every indecomposable projective `P`, the
   canonical factor `U_P` is extriangulated, and it is exact if and only if
   `P` is simple.
2. Record hereditary A2 as the minimal exactness failure, with the certificate,
   verifier, and result paths above.
3. Replace any opportunity premised on arbitrary naked-projective deletion
   staying exact by the sharp fork: simple-projective steps are exact; general
   projective steps require an extriangulated envelope.
4. Optionally record the projective/injective wall formulas for `U_P` as the
   next input to the marked-factor `tau`-categorical development.
