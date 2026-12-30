# Every critical fold cubic is a global socle line

Date: 2026-08-26T13:44:36+09:00
Agent: codex
Status: open; the exact certificates have narrower scope than the statement

## Audit correction

The two computations certify their displayed finite algebras, but the human
reduction from every possible external fold context to those algebras is not
complete.  In particular, direct entrances, survivor cases, divisor closure,
and all contextual effects of the triangular change are not proved.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Let `P` be the ray category of a basic representation-finite algebra and let
`x∈R(P)`.  In the intrinsic fold coordinates

```text
u=r²,             seam=0,             r³≠0,             r⁴=0,       (1.1)
```

the line

```text
S_x=k r³⊂kP(x,x)                                             (1.2)
```

is a two-sided socle ideal.  It remains the same two-sided socle ideal in
every partial-stem form `P_Y` of Claim 21.  If the site is marked, one global
triangular change of the selected return arrow removes all contextual seam
products and replaces only the closed return by `u=r²+r³`.  Forms differing
at one site therefore have a common quotient by `S_x`.

The AR necklace of Claim 17 identifies `r³` as the correct socle candidate.
The additional filtered assertion—that no external radical product can land
strictly below that graded shadow—is proved here by one bounded local
obstruction.  This is the only finite carrier calculation used in the
one-toggle theorem; no full lateral-interface classification is needed.

## 1. A support-minimal fold has a completed local cut

Choose a support-minimal carrier for the fold class.  Its other return side
may be written as a closed path `u`, while the repeated side is `r²`.

The endpoint reduction of Claim 4 and port localization of Claim 13 give the
following three facts.

1. The path `u` is simple.  If it repeated an internal object, endpoint
   migration would replace the enclosed subpath by a positive local power.
   The resulting proper interlacement either shortens the carrier or is a
   repeated-port subcarrier.  The first contradicts support minimality and the
   second is the same square by Claim 11, again with smaller support.
2. Every nonempty proper segment of `u` is the full generator of its endpoint
   Hom-space.  Otherwise endpoint-chain control replaces it by a full
   generator with a positive endpoint power.  This is a proper
   interlacement, and the preceding argument again produces a smaller
   carrier.
3. There is no chord between two distinct vertices of `u` and no loop at a
   nonbase vertex.  A chord would factor an irreducible ray through the full
   segment from item 2.  A nonbase loop, together with the two full segments
   from the base to that vertex, gives the periodic four-step alternating ray
   chain used in Claim 6.

Thus the full relative support of `u` is an oriented simple cycle, possibly
without an actual loop representing the base port `r`.  We now exclude that
last possibility.

Assume that a path for `r` leaves the base.  Choose one internal object `z`
and write its two full factors as

```text
r=βμ.                                                     (2.1)
```

Choose a nonbase cycle object `y` and cut

```text
u=λα.                                                     (2.2)
```

After all comparable transport has been contracted, the four displayed
factors are relative arrows in the corner on `{x,y,z}`.  A factorization of a
cycle arm through `z` would rotate one binary cut into the parameter path and
produce a smaller support-minimal carrier; Claim 18 leaves only the original
square, but the proposed factorization contains the proper object `z`.
A parameter arm cannot factor through `y`, because every return through `y`
has base valuation at least two whereas `r` has valuation one.

Pass to the radical-square-zero quotient.  Once the four-arm is fixed, the
only optional arrows are loops at `y,z` and arrows `y→z,z→y`.  The exact
sixteen-case separated-Cartan census leaves only:

```text
the bare four-arm;
one loop at one leaf;
one cross-arrow between the leaves, in either direction.       (2.3)
```

Each survivor is impossible.

- A loop at the cycle leaf contradicts item 3.  A loop at the parameter leaf
  creates a second square fold whose seam is the nonzero product `βμ=r`,
  contradicting the zero-seam part of Claim 11.
- In the crossed shape, quotient by the nonbase corner radical.  The exact
  two-simple list of Bongartz--Gabriel, published page 373, says that this
  ideal has zero base-to-base component in the surviving fold rows.  If `d`
  is the radical generator at the crossed leaf and `h` the surviving lower
  arm, endpoint chains give `h=d^nγ` and `βγ=r^pλ`, with `n,p≥1`.  Hence

  ```text
  h=d^(n+p−1)h,
  ```

  and nilpotence forces `h=0`, contrary to `βhα=r³≠0`.
- In the bare shape, quotient by the base return and the harmless nonbase
  radical.  The factor-closed monomial core has

  ```text
  0=(βμ)²=λα=αλ=αβμλ.
  ```

  A seven-occurrence affine `D̃₆` functor has a two-sided Hom retraction, so
  this quotient is representation-infinite.

The exact census, affine Cartan matrices, surviving words, and Hom retraction
were freshly rerun by

```text
uv run python \
  experiments/normalization-form-theory/three_point_base_loop_shapes.py
```

All calculations are integral or exact rational calculations.  The only
literature input in the reduction is the displayed two-simple list just
cited, not a fold or standardness theorem.  We conclude that `r` is the
unique actual base loop.

For later use, choose any nonbase point on the cycle and write its two full
segments as

```text
e:x→y,             l:y→x,
el=r²,             le=0,             re,lr≠0.             (2.4)
```

## 2. No external morphism crosses the base loop

We prove

```text
P(z,x)r=0,             rP(x,z)=0                         (3.1)
```

for every object `z` outside the folded cycle.  It is enough to prove the
first equality; the second is its opposite-category dual.

Suppose that a full ray `h:z→x` satisfies `hr≠0`.  In the three-object corner
on `{x,y,z}`, a direct relative arrow `z→x`, together with the loop `r`, the
last cycle arm `l`, and the two occurrences of `r`, gives the affine
`D̃₄` sink; its required products survive by `r²≠0`, `lr≠0`, and `hr≠0`.
Thus there is no direct entrance.

The same four-edge alternating-chain argument as in Section 1 gives

```text
rad P(y,y)·l=0.                                          (3.2)
```

Take a stable relative path for the full ray `h` and inspect its last
entrance into `x`.  It cannot revisit `z` or `x` by fullness and cannot
revisit `y` by (3.2).  Its last arrow is therefore `l`, and the preceding
part is one relative arrow `d:z→y`:

```text
h=dl,                    dlr≠0.                          (3.3)
```

A second four-edge alternating chain protects `dlr`: a lower factorization
`θl=dlr` would alternately compare the port `r`, the full arm `e`, the lower
ray `θ`, and the full entrance `dl`, giving the forbidden periodic chain of
Claim 6.

Use the normed basis of Claim 19 and retain the twelve rays

```text
P(x,x): 1,r,r²                  P(y,y):1
P(z,z): 1                       P(z,y):d
P(z,x): dl,dlr                  P(y,x):l,lr
P(x,y): e,re.                                             (3.4)
```

The arrow/fullness statements above and the protection of `dlr` make this
set factor-closed.  The span of every omitted basis ray is consequently a
two-sided ideal.  The resulting quotient is the algebra `Λ` with

```text
le=lre=lr²=r²e=r³=dlr²=0,             el=r².             (3.5)
```

It has dimension `12`.  A sparse integral right `Λ`-module has dimension
vector `(14,11,5)` and total dimension `30`.  Exact commutant elimination has
`288` unit pivots and a `54`-element integral kernel basis; every endomorphism
has one common diagonal scalar and acyclic off-diagonal support.  Hence its
endomorphism ring is local over every field and the module is indecomposable.
Bongartz's finite-type missing-length criterion excludes an indecomposable of
length `max(2 dim Λ,30)=30` for a representation-finite algebra.  Therefore
`Λ` is representation-infinite, contradicting representation-finiteness of
idempotent corners and their quotients.

The complete deterministic certificate was freshly rerun by

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_external_obstruction.py
```

It verifies the normal basis, module relations, integral kernel completeness,
common diagonal, and acyclic support.  The numerical criterion is in
Bongartz, *Indecomposables live in all smaller lengths*, arXiv:0904.4609v2,
TeX lines 76--83 and 1963--1965.

This contradiction proves (3.1).

## 3. The cubic is a global socle line

Inside the completed fold, (2.4), `r⁴=0`, `lr²=0`, and `r²e=0` annihilate
`r³` by every radical morphism entering or leaving the base.  Every other
such morphism factors through a full internal arm or comes from an outside
object; (3.1) handles the latter.  Thus

```text
rad·r³=0=r³·rad.                                         (4.1)
```

The line `S_x=kr³` is one-dimensional, supported at the primitive idempotent
`x`, and contained in `rad²`.  It is therefore a simple two-sided socle ideal.

The partial-stem multiplication of Claim 21 leaves all corner algebras and
endpoint actions unchanged.  Products with `r³` are endpoint actions at
`x`, so (4.1) remains true in every form `P_Y`.

## 4. Moving a seam mark to the cubic coordinate globally

Suppose `x∈Y`.  In the ray-basis table of `P_Y`, change the selected first
return-arrow representative by

```text
β* = β+rβ.                                                (5.1)
```

For a marked zero pair crossing the base, the partial-stem rule gives

```text
p⋆βq=p rβq,              p⋆(rβq)=p rβq.                 (5.2)
```

Their sum is zero in characteristic two.  Hence (5.1) removes the seam rule
in every left and right context, not merely at the distinguished pair.  On
the closed return it gives

```text
u* = u+r u = r²+r³.                                      (5.3)
```

Products which do not cross this base are transported identically by the
triangular basis change.  Therefore `P_Y` is isomorphic to a cubic-coordinate
form in which the site `x` has zero seam and differs from the unmarked form
only by the socle-valued relation (5.3).

Modulo `S_x`, equation (5.3) is the ordinary relation `u=r²`.  Thus forms
which differ only at `x` have a common quotient by `S_x` after the triangular
change (5.1).

## Canonical implications

- One-toggle comparison is a global simple-socle comparison.
- All contextual seam changes are removed simultaneously by one triangular
  arrow change; the full classical lateral-interface census is unnecessary.
- Representation-finiteness now reduces to a general common-socle/projective-
  row module lemma.
