# Critical folds are isolated orthogonal deformations

Date: 2026-08-26T14:49:16+09:00
Agent: codex
Status: proved/agent; fresh clean-boundary import and computation audit

## Result

Let `k` be algebraically closed of characteristic two, let `A` be a basic
connected finite-dimensional representation-finite `k`-algebra, and put
`P=ray(A)`.  Let `R(P)` be the intrinsic finite set of completed order-two
folds

```text
U=βu′δ=r²,              δβ=0,              r³≠0, r⁴=0              (F.1)
```

for which the inserted seam ray is nonzero:

```text
δrβ≠0.                                                         (F.2)
```

Then the following statements hold.

1. The given algebra is a scalar twist of one marked category `P_Y`, for a
   subset `Y⊆R(P)`, where the only new rule at a marked fold is

   ```text
   δβ=δrβ.                                                     (F.3)
   ```

2. Every completed fold is externally isolated.  If `b` is its base,
   `x` is a nonbase carrier object, and `z` is outside the carrier, then

   ```text
   P(z,b)r=0,                    rP(b,z)=0,                      (F.4)
   P(z,b)≠0  ⇒  P(x,z)=0,        P(b,z)≠0  ⇒  P(z,x)=0.          (F.5)
   ```

3. For each `R∈R(P)`, the stem correction `(F.3)` is a normalized radial
   Hochschild `2`-cocycle `η_R` on `kP`.  The family `(η_R)` is strongly
   orthogonal.  Hence Claim 1 gives, for **every** subset `Y⊆R(P)`, an
   associative category

   ```text
   kP_Y=(kP, m+Σ_(R∈Y)η_R)                                  (F.6)
   ```

   with normed ray basis, radical-layer compatibility, and ray category
   exactly `P`.
4. Every scalar twist of a `P_Y` arising from a representation-finite form
   is trivial.  Consequently the original `A` is isomorphic to `kP_Y` and
   has a normed multiplicative basis compatible with every radical power.

Statement 3 is the conceptual arbitrary-subset associativity proof missing
from the failed first assembly.  It does not infer associativity from an AR
mesh calculation or from the existence of one original algebra.

All path products below are written from left to right.

## 1. Normalize the given algebra to one marked rewrite system

Start with the zero-detecting lift of Claim 3 and the characteristic-free
carrier selector of Claim 27.  Claim 12 gives on a completed fold the exact
coordinates

```text
U=r²+b r³,             δβ=0,
(b,z)↦(b+d−2c,z+εd),                                (1.1)
```

where `ε=1` precisely at `(F.2)`.

At a noncritical fold take `d=−b` in `(1.1)`.  The cubic return clears and
the seam remains zero.  The changed first cycle arrow can meet at most one
singular pair.  Indeed, the singular pairs of a representation-finite ray
category form an arrow-disjoint matching, and distinct folds have disjoint
vertex supports by Claim 27.  If a changed arrow has a singular partner,
multiply that partner by the inverse middle endpoint unit.  The pair remains
literally zero.  This is the elementary unit-cancellation theorem

```text
CriticalSingularFigure16Pairs.exists_zeroSecond_for_first
```

and its opposite form.  The matching makes all compensations simultaneous.
Every zero ray path still contains a zero singular pair, so zero detection is
preserved.

At a critical fold the cycle-arrow correction is forbidden by the seam row.
The loop correction has derivative two and is zero in the present
characteristic.  Diagonal ray rescaling therefore leaves exactly

```text
r²                         or                         r²+r³.       (1.2)
```

Now perform the diamond corrections of Claim 27 on the already compensated
lift.  A selected private diamond arrow belongs to a bidirected pair.  It
cannot lie on a folded cycle: the reverse arrow would force a two-cycle, and
then the fold base loop would be a forbidden loop in the complete six-arrow
diamond.  Thus diamonds correct the new lift without changing `(1.2)`.
Propagate the endpoint loops along each directed bridge path, holding its
unique possible fold anchor fixed.  No diamond vertex has a loop, so this
last stage changes neither folds nor diamonds.

Let `Y` be the critical sites with the second value in `(1.2)`.  At each
member of `Y`, replace the first cycle-arrow representative by

```text
β*=β+rβ.                                                     (1.3)
```

The critical seam `δβ` is the unique singular pair containing `β`, by the
arrow-disjoint matching theorem.  Thus `(1.3)` intentionally changes that
one seam and cannot silently reopen a second external singular product.

Using `r⁴=0`, `δr²β=0`, and characteristic two gives exactly

```text
U*=r²,                     δβ*=δrβ*=δrβ.                    (1.4)
```

Every unmarked singular pair is still zero.  Reapply the private diamond
corrections if `(1.3)` changed a plain diamond arm, and then repropagate the
bridge loops.  Triangularity proved above prevents feedback.

A marked seam rewrite inserts one loop:

```text
…δβ…  →  …δrβ….                                              (1.5)
```

It increases radical degree strictly.  Nilpotence of `rad A` therefore
terminates every rewrite in zero or in a stable path of `P`.  All rewrite
steps preserve their actual value in the associative algebra `A`; terminal
stable paths in one ray fibre are scalar by the carrier selector and the
deep-socle argument.  One terminal value for each nonzero ray is consequently
a triangular semi-normed basis.  Thus

```text
A≅k_cP_Y                                                     (1.6)
```

for a normalized scalar cocycle `c`.  This section uses associativity only
for the one form extracted from `A`; arbitrary subsets are handled
independently in Section 4.

The formal singular-pair modules and the bitransit-stability module were
freshly rebuilt in `3,451` jobs.  Their axiom audit contains only `propext`,
`Classical.choice`, and `Quot.sound`.

## 2. Full fold isolation

Fix a completed fold with base `b` and a nonbase object `x`.  Cut its cycle
into full segments

```text
e:b→x,                       l:x→b.
```

The local relations imply

```text
el=r²,  le=0,  r³≠0,  r⁴=0,  lr²=r²e=0,  re,lr≠0.        (2.1)
```

The proof of `(F.4)`--`(F.5)` has one human reduction and three finite local
obstructions.

### 2.1 No external morphism crosses the base loop

Assume that a morphism from an outside object `z` has nonzero product with
`r`.  A direct full arrow `z→b`, together with two occurrences of `r` and
the last cycle arm, is a cleaving affine `D̃₄` source.  Hence the full
entrance has the forced terminal form

```text
h=dl,                    d:z→x,                    dlr≠0.       (2.2)
```

Two four-edge alternating ray chains show, respectively, that
`rad End(x)l=0` and that the deep ray `dlr` cannot be represented through a
lower `z→x` factor.  Therefore the following twelve rays are factor-closed:

```text
1_b,r,r²;  1_x;  1_z;  d;  dl,dlr;  l,lr;  e,re.           (2.3)
```

The span of every other element of the semi-normed basis from Section 1 is
a two-sided ideal.  The quotient has the exact presentation

```text
el=r²,
le=lre=lr²=r²e=r³=dlr²=0.                                (2.4)
```

It is representation-infinite in every characteristic.  Its 12-element
normal basis and an integral indecomposable module of dimension vector
`(14,11,5)` are certified exactly: the commutant system has shape
`483×342`, 288 unit pivots, and a 54-vector integral kernel basis; every
endomorphism is one common scalar plus a strictly triangular matrix.  The
module has length 30, contradicting Bongartz's independently sourced
finite-type missing-length criterion for a 12-dimensional algebra.

An idempotent corner of a representation-finite algebra is
representation-finite: coinduction followed by restriction contains every
indecomposable corner module as a summand of the restriction of an
indecomposable ambient module.  Its quotients are representation-finite as
well.  Thus `(2.4)` is impossible, proving the incoming law in `(F.4)`; the
outgoing law is dual.

### 2.2 Direct and lateral entrances

Suppose a direct arrow `g:z→b` exists and a morphism from `x` to `z` is
nonzero.  The separated graph forces one relative arrow `a:x→z` and no
further arrow.  According as `ea` is nonzero or zero, factor closure gives
one of two 11-dimensional quotients.  Seven- and nine-occurrence bound
categories have integral Hom-bifunctor retractions into them; at their
positive null vectors the representation varieties have dimensions at least
16 and 53, while orbit dimensions are at most 15 and 52.  Both quotients are
representation-infinite.  Hence a direct entrance forbids a lateral exit.

If there is no direct entrance, the full entrance is `dl`.  A putative
lateral exit again forces one arrow `a:x→z`; the exact relative quiver has
separated graph `A₆`.  The twelve factor-closed rays are

```text
1_b,r,r²; 1_x;1_z; e,re; l,lr; d,dl; a,                (2.5)
```

with quotient relations

```text
el=r²,
le=lre=lr²=r²e=r³=dlr=ad=da=ea=0.                     (2.6)
```

A nine-occurrence source has a positive vector for which representation-
variety dimension is at least 73 and every orbit has dimension at most 72.
The exact Hom retraction satisfies all 237 naturality equations.  Thus
`(2.6)` is representation-infinite, proving the first implication in
`(F.5)`; the second is dual.

The factor-closure arguments are valid for the scalar-twisted marked basis
of Section 1.  The only extra marked seam on this carrier lands outside
`(2.3)` and `(2.5)`, and disjointness prevents a different fold mark from
landing inside.  No multiplicative-basis conclusion is used before the
isolation theorem.

## 3. A fold loop is not an essential scalar coordinate

For a nondeep contour, the selector of Claim 27 is exhaustive.  A clean
diamond has no loop.  An unramified bridge incident with a fold base gives
the affine `D̃₄` source already used above.  An equal-endpoint essential
power contour is the given order-two fold, where `r` occurs twice.  Hence
`r` never occurs exactly once on one side of a nondeep essential contour.

For a deep contour containing one displayed occurrence of `r`, `(F.4)`
confines that side to the fold support and `(F.5)` confines the parallel
side.  A base-to-base outside detour would give the separated affine
`D̃₅` graph, so it too is impossible.

Inside the completed support, every quiver word has the following normal
shape: a directed cycle segment, possibly crossing the base with a block
`r^i`, with every complete cycle replaced by `r²`.  The seam with `i=0` is
zero, a second inserted loop gives `δr²β=0`, and `r⁴=0`.  Two distinct
nonzero normal words in one ray can therefore differ primitively only by

```text
U  ↔  r²;                                                   (3.1)
```

all other comparisons are its proper whiskers.  The shallow and one-loop
crossing words lie in distinct corner-radical layers, so they cannot create
another contour.  Thus the only essential support contour is `(3.1)`, where
`r` occurs twice.  This closes the support-normal-form step which was only
asserted in the exploratory note.

Consequently every arrow correction in the residue induction proving Claim
8 may be chosen away from the marked loops.  More explicitly, that induction
uses selector arrows from essential hook or cohook contours; the preceding
paragraph shows that no marked `r` is a selector.  This is the protected-loop
form of contour exactness needed below.

## 4. The stem corrections are orthogonal cocycles

Work now in the ordinary normed category `C=kP`.  For a critical fold `R`
with base loop `r`, define on composable ray-basis elements

```text
η_R(a,b)=arb  if ab=0 and arb≠0 across the seam of R,
η_R(a,b)=0    otherwise.                                  (4.1)
```

Here `a` ends and `b` begins at the fold base; `(4.1)` includes every
nonzero left and right context of the primitive seam.  It is normalized,
endpoint-trivial, and radial.  For endpoint-triviality, if `a` were a base
endomorphism then `ab=0` would imply `arb=0`, because the endomorphism corner
is the chain `k[r]/(r⁴)` and multiplication by the extra `r` only moves
deeper; the same argument applies if `b` is a base endomorphism.  At any
other object the pair cannot cross the base seam.  Thus a nonzero value of
`η_R` always has two genuinely off-diagonal inputs.

First mark only `R`.  On its support, the rewrite `ab→arb` inserts one loop;
a second insertion is zero by `δr²β=0`.  The normal shapes in Section 3 make
the one-rule system terminating and locally confluent.  Hence the local
stem multiplication `m_R=m+η_R` is associative.  If a third morphism has an
outside endpoint, the four possible mixed parenthesizations are exactly
`(F.4)` and `(F.5)`: both sides are the same ordinary ray product or both
are zero.  Thus `m_R` is associative globally.

Every nested self-insertion vanishes:

```text
η_R(η_R(a,b),c)=0=η_R(a,η_R(b,c)).                       (4.2)
```

Expanding associativity of `m+η_R`, using associativity of `m` and `(4.2)`,
gives `dη_R=0`.  Thus `η_R` is a Hochschild `2`-cocycle, rather than merely
a locally suggested multiplication rule.

If `R≠S`, their carriers are vertex-disjoint.  For an output of `η_R` to be
an input of `η_S`, a nonzero morphism must cross from one carrier to the
other; `(F.4)`--`(F.5)` kills the required external context.  Therefore all
four cross-nestings vanish.  The family is strongly orthogonal, and its
zero supports are disjoint.

Claim 1 now applies verbatim.  Every sum in `(F.6)` is associative.  The ray
basis remains normed, its intersections with radical powers are bases, and
rayification recovers `P`.  This proves arbitrary-subset compatibility from
one abstract deformation theorem, without an arbitrary-subset associator
census.

## 5. Scalar exactness and the normed basis of the given algebra

Return to the scalar twist in `(1.6)`.  Its nonzero structure constants give
a contour function on `P_Y`.  First choose the weight of each marked private
loop so that the coboundary kills the discrepancy on `(F.3)`.  Restrict the
remaining contour function to the old comparisons of `P`.

Claim 8's residue induction makes this restriction an arrow coboundary, and
Section 3 lets its correcting weight be supported away from all marked
loops.  It therefore does not recreate the seam discrepancies: the two
sides of `(F.3)` differ only by the one protected loop.  Ordinary
comparisons together with the terminating seam rewrites generate every path
comparison in `P_Y`; hence the corrected contour function is trivial
everywhere.

Rescaling the semi-normed basis gives

```text
A≅kP_Y.                                                    (5.1)
```

The ray basis is normed and its intersection with every radical power is a
basis, as in Claim 28.  This proves normed multiplicative-basis existence for
basic algebras also in characteristic two.

## 6. Exact audit and clean boundary

The following deterministic certificates were freshly rerun successfully:

```text
fold_loop_nondeep_essentiality.py
deep_fold_external_obstruction.py
deep_fold_direct_obstructions.py
deep_fold_lateral_minimal_obstruction.py
```

Their exact outputs include:

```text
external:  dim 12, module (14,11,5), 483×342 commutant,
           288 unit pivots, kernel dimension 54;
direct:    dimensions (11,11), 154 and 225 naturality equations;
lateral:   dim 12, 237 naturality equations, dimension gap 73>72.
```

All load-bearing normal-form, module, commutant, Cartan, and Hom-retraction
calculations are integral and characteristic-free.  The `GF(5)` QPA calls
only cross-check the quotient dimensions.  Human last-entrance and factor-
closure arguments in Section 2 prove that every external configuration
lands in one of these exact local algebras; no computation is extrapolated
beyond its certified scope.

The local obstruction scripts and manifests are under
`experiments/normalization-form-theory/` and
`results/normalization-form-theory/`.  Bongartz's missing-length input is
*Indecomposables live in all smaller lengths*, arXiv:0904.4609v2, source
lines 76--83 and 1963--1965.

The exploratory notes for old Claims 60--72 were used only as proof texts
and were freshly audited.  No BGRS normalization, penny-farthing isolation,
arbitrary-subset associativity, multiplicative-basis, or form theorem is an
input.  The orthogonal-cocycle argument in Section 4 is new to this refactor
and replaces the failed first assembly's unsupported detector-to-associator
step.

## Canonical implications

- Aim I is proved for basic algebras in every characteristic, subject to the
  final campaign-wide independent audit.
- Every subset of `R(P)` is an associative marked category with ray category
  `P`; representation-finiteness of every subset remains a separate theorem.
- Full isolation supplies the simple private socle needed for one-toggle
  representation-type transport.
