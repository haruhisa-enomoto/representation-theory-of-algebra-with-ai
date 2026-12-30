# Two-sided unit length equations and projective--injective reduction

Date: 2026-08-21T02:14:44+09:00
Agent: Codex (GPT-5)

## Scope

Work over an algebraically closed field and let `Lambda=kQ/I` be a basic
representation-finite bound path algebra.  Index the indecomposable modules and
write `K` for the Auslander--Reiten mesh matrix, in the convention in which the
column for a nonprojective `X` is

```text
[X] - [middle of the AR sequence ending at X] + [tau X],
```

while the column for an indecomposable projective `P` is `[P]-[rad P]`.
Let `d` be the column of composition lengths, and let `p` and `i` be the
indicator columns of the indecomposable projectives and injectives.

## Two-sided unit equations

The composition-length function satisfies

```text
K^T d = p,                    K d = i.                 (1)
```

For a nonprojective column, the corresponding entry of `K^T d` vanishes by
additivity on its almost-split sequence.  For a projective `P`, the exact
sequence

```text
0 -> rad P -> P -> top P -> 0
```

gives defect one because `top P` is simple.  This proves the first equation.
The second is its left-right dual, using the simple socle of an indecomposable
injective.

These equations are the unit-boundary specialization of Iyama's left and
right additive functions.  If `N`, `A`, and `E=N-n` count the vertices,
arrows, and meshes, then

```text
chi(Lambda-mod)-n = 2E-A = 1^T K 1 - n.               (2)
```

Thus any purely combinatorial proof may assume not merely a positive additive
function, but the same positive integral function with unit defects on both
boundaries.  This extra condition eliminates many raw finite translation
quivers with negative surplus.

As a bounded diagnostic only, an exact Z3 enumeration of all translation maps
whose orbits are disjoint paths and cycles, through nine vertices and rank at
most six, found neither `A>2E` nor `A=2E` with more than two nonprojective
middle terms.  The model imposed (1), translation incidence, positivity, and
no artificial bound on the number of middle terms.  It checked 624 canonical
orbit decompositions for each forbidden target.  This is not a realizability
theorem and is not evidence beyond the stated finite scope.

## Projective--injective rejection

Let `U` be a nonsimple indecomposable projective--injective module.  The
Drozd--Kirichenko rejection lemma says that passing to
`Lambda/soc(U)` removes exactly `U`, the two arrows

```text
rad U -> U -> U/soc U,
```

and the one almost-split sequence

```text
0 -> rad U -> U + X -> U/soc U -> 0.
```

It preserves both rank and magnitude, hence preserves the surplus `2E-A`.
Iterating therefore reduces the inequality to a representation-finite quotient
with no nonsimple projective--injective indecomposables.

Krause's four-terms theorem supplies the corresponding local structure.  In an
Auslander--Reiten quiver with its ordinary length function, a four-summand
middle forces one predecessor to be projective--injective; that predecessor
occurs with valuation one, and the remaining three predecessors are neither
projective nor injective.  This statement was checked visually against the
published scan, not merely accepted from OCR.  Consequently the terminal
rejection quotient has no four-middle meshes.  In the source notation the
remaining inequality is exactly

```text
|E_1| >= ell + |E_3|.                                  (3)
```

Equation (3) is still open here.  Moreover, rejection does not by itself prove
the equality characterization: the unique removed mesh can have a
projective--injective summand together with three nonprojective summands.  Such
a `beta=3` obstruction disappears in the quotient although the numerical
surplus is unchanged.  A valid induction must therefore track the rejected
mesh or prove that special biseriality lifts precisely in the zero-surplus
case.

## Source locators

- Børve--Horiatakis--Kalck, *Magnitude of module categories*,
  arXiv:2607.07555v1, `magnitude.tex` lines 201--213, 500--522, and 526--587.
- Osamu Iyama, *Auslander correspondence*, fourth tau-category paper,
  arXiv:math/0307392v1, `TAU4new.tex` lines 403--407 and 898--960.
- Henning Krause, *On the Four Terms in the Middle Theorem for Almost Split
  Sequences*, Archiv der Mathematik 62 (1994), 501--505, printed pages 502 and
  504.  Local scan:
  `references/items/papers/krause-four-terms/original/krause-four-terms.pdf`;
  page-delimited OCR and provenance:
  `references/derived/text/krause-four-terms.ocr.txt` and
  `references/derived/text/krause-four-terms.ocr.metadata.json`.

## Canonical implications

- Equation (1) is Claim 2.
- The inequality can be attacked after eliminating nonsimple
  projective--injectives, where every mesh has at most three middle terms.
- Equality requires an additional lifting argument and must not be inferred
  solely from the terminal quotient.
