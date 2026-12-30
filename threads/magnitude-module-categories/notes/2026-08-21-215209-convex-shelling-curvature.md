# Convex shellings and magnitude curvature

Date: 2026-08-21T21:52:09+09:00
Agent: Codex (GPT-5)

## Outcome

Quotient-closed subcategories give the correct search space for a magnitude
decomposition.  There is no extra class of admissible "right-rejective
orders": a maximal chain of quotient-closed subcategories is exactly a
successive deletion of splitting projectives, hence exactly a Fac-shelling of
the quotient-closure convex geometry.  Right rejectivity is the categorical
description of each closed set, not an additional filter on these chains.

For every one-object deletion in such a shelling, block inversion gives an
exact product formula for the magnitude increment.  When two objects are
simultaneously extreme, exchanging their deletion order transfers one explicit
cross-term between the two local increments.  This is the precise local
exchange mechanism now available for constructing a curvature-coherent
shelling.

An exact diagnostic on the existing 75-algebra QPA corpus found a full legal
Fac-shelling with nonnegative local magnitude increments in every case.  This
includes the two examples for which the formerly used greedy matrix order had
negative increments.  However, the stronger and initially attractive route of
shelling monotonically from `mod A` down to the subcategory of all simples is
false in both hard examples.  Thus the rank contribution cannot be kept as a
fixed semisimple endpoint; simple labels must be transported through the full
shelling.

## 1. Exact convex-geometric input

The versioned source of Haruhisa Enomoto, *An equidistribution conjecture for
quotient-closed and submodule-closed subcategories*, is already filed as

```text
references/items/arxiv/2608.18024v1/source/
```

The source proves that quotient closure is a finitary convex geometry
(`main.tex`, lines 684--842), that its extreme points are precisely the
splitting projectives (`main.tex`, lines 845--883), and that every finite
interval of quotient-closed subcategories can be traversed by deleting one
splitting projective at a time (`main.tex`, lines 885--905).  Its factor-ladder
theorem gives an exact AR-quiver test for every prospective closed suffix
(`factor-ladders.tex`, lines 199--256).

Iyama's pointwise equivalence says that a finite additive subcategory of a
module category is quotient-closed exactly when it is right rejective; see
`references/items/arxiv/math-0311281v1/source/arxiv-source.tex`, lines
519--540.  For a one-object deletion, cosemisimplicity is automatic: every
radical endomorphism of the deleted indecomposable factors through its proper
image, whose indecomposable summands belong to the remaining quotient-closed
subcategory.  Consequently the following objects are the same data:

```text
maximal chains in the quotient-closure convex geometry
= Fac-shellings
= complete saturated total right-rejective chains.
```

The first description is the useful one for the current search, because it
makes all possible extreme-point choices and exchanges visible.

## 2. One-point Schur curvature

Let `C` be a finite quotient-closed additive subcategory and let `X` be a
splitting projective of `C`.  Put `R=C\{X}` and order the Hom matrix as

```text
        [ h_XX   h_XR ]
H_C  = [               ].
        [ h_RX    H_R  ]
```

The factor category `C/[R]` has one nonzero indecomposable.  Every radical
endomorphism of `X` factors through its proper image in `R`; over the fixed
algebraically closed field its endomorphism division algebra is the ground
field.  Therefore the Schur pivot is

```text
s_X=h_XX-h_XR H_R^(-1) h_RX=1.                       (2.1)
```

Define the two residual boundary scalars

```text
q_X=1-1_R^T H_R^(-1)h_RX,
p_X=1-h_XR H_R^(-1)1_R.                              (2.2)
```

The ordinary block-inverse formula gives

```text
chi(C)-chi(R)=q_X p_X.                                (2.3)
```

Thus magnitude supplies an intrinsic integer-valued curvature on every cover
of the quotient-closed lattice.  For a Fac-shelling

```text
C_0=mod A > C_1 > ... > C_N=0,
C_i=C_(i-1)\{X_i},
```

equation (2.3) telescopes to

```text
chi(A-mod)=sum_i q_(X_i) p_(X_i).                     (2.4)
```

Equivalently, the shelling makes the Auslander algebra right-strongly
quasi-hereditary.  Its Cartan/Hom matrix has a nonnegative unitriangular
standard--costandard factorization `H=UL`, and, in shelling order,

```text
q=L^(-T)1,                 p=U^(-1)1,
chi(A-mod)=q^T p.                                      (2.5)
```

Formula (2.3), rather than an arbitrary positive factorization of `H`, is the
criterion used below.

## 3. The two-extreme exchange formula

Let `R` be quotient-closed and suppose

```text
C=R union {X,Y}
```

is quotient-closed with both `X` and `Y` extreme in `C`.  Then `C\{X,Y}` is
closed because it is the intersection of the two one-point complements, so
both deletion orders are legal.  Take the Schur complement of `H_R` in
`H_C`.  Its diagonal entries are one by (2.1), and its determinant is one by
either saturated chain.  Its two off-diagonal entries are nonnegative Hom
dimensions in `C/[R]`, so at most one is nonzero.  After possibly exchanging
`X,Y`, it has the form

```text
S = [1  a],             a>=0.                          (3.1)
    [0  1]
```

Put

```text
u^T=1_{X,Y}^T-1_R^T H_R^(-1)H_(R,{X,Y}),
v  =1_{X,Y}-H_({X,Y},R)H_R^(-1)1_R.                   (3.2)
```

Since `S^(-1)=[[1,-a],[0,1]]`, the local increments in the two orders are

```text
X then Y:  u_X(v_X-a v_Y),       u_Y v_Y,
Y then X:  (u_Y-a u_X)v_Y,       u_X v_X.              (3.3)
```

Their sums agree, and the swap moves precisely the cross-term

```text
a u_X v_Y                                                     (3.4)
```

from one endpoint to the other.  This is the exact exchange calculation
which a sign-coherent shelling proof must globalize.  Convex-geometric
anti-exchange supplies the legal diamonds; (3.3) supplies their arithmetic.

## 4. Corrected finite diagnostic

The current ignored probe is

```text
.research-scratch/magnitude-module-categories/factor-curvature-pairing.py
```

and the full legal-shelling run is

```text
uv run python \
  .research-scratch/magnitude-module-categories/factor-curvature-pairing.py \
  --fac-census
```

For every candidate suffix, legality was tested only by the exact omitted-set
factor ladders of Enomoto's Theorem `factor-ladder`; no extra `UL` or greedy
matrix condition was imposed.  Exact rational Schur complements were computed
with SymPy 1.14.0.  The actual module categories were obtained over `GF(2)` by
the repository's uncapped AR-knitting API and the source-faithful QPA Python
binding.  The QPA preflight passed at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; Python was 3.12.11.  QPA uses
right modules for the displayed quiver presentations.  The 75 presentation
configurations came from

```text
../subcat-research/experiments/op-invariance/
  iyama_shell_realizable_hostile_sweep.py
```

at sibling commit `cf6ae43ea67a9d23dcb4826b1f95a57bc22a3da5`.

All 75 knitted queues exhausted, and every case admitted a legal full
Fac-shelling for which every product in (2.3) was nonnegative.  The 63
special-biserial controls had only products zero and one, with exactly
`rank(A)` products equal to one.  Each of the twelve `beta=3` controls had
one product equal to two and all other products zero or one.  In particular,
the two former greedy failures have legal profiles

```text
onepoint_D4_S1:           0 x 14, 1 x 5, 2 x 1,
reject_insert_three_arm:  0 x 16, 1 x 5, 2 x 1.
```

Their sums are seven and their ranks are five.  Hence the negative terms in
the former greedy factorization were artifacts of a bad choice of splitting
projective, not obstructions to sign coherence.

This 75-case run is discriminating finite evidence, not an unrestricted
claim.  The implementation remains scratch while the exact interface and the
needed theorem are still being discovered; it must be promoted before the
census is used as formal computational evidence outside this campaign.

## 5. The fixed semisimple endpoint is not monotone

Let `Simp(A)` be the additive subcategory of all simple modules.  It is
quotient-closed and its Hom matrix is the identity, so

```text
chi(Simp(A))=rank(A).                                  (5.1)
```

It was therefore natural to try to prove the conjecture by finding a chain in
the convex interval `[Simp(A),mod A]` with nonnegative increments (2.3).  A
memoized exhaustive search over legal factor-ladder suffixes refutes this
stronger route in both hard controls:

```text
onepoint_D4_S1:          no nonnegative interval shelling;
                         40 states visited, 64 suffixes tested.
reject_insert_three_arm: no nonnegative interval shelling;
                         638 states visited, 409 suffixes tested.
```

The invocation is the corresponding `--fac-shell CASE --to-simples` command.
The recursion tests every removable extreme point having nonnegative Schur
increment and memoizes every failed closed suffix, so the failure is exhaustive
for these two computed module categories.  A successful full shelling must
delete some simples before all nonsimples and recover their rank contribution
at later nonsimple vertices.  Any proof which treats the complete semisimple
subcategory as a monotone fixed endpoint is therefore blocked.

## 6. A compact identity for the primitive-deletion route

There is also a useful simplification of Claim 17.  Retain its notation and
put

```text
u=1_D-rho,                      v=1_D-lambda.
```

Since `ell=d-u`, `r=d-v`, `K_DD d=i`, `K_DD^T d=p`, and
`u_(I(S))=v_(P(S))=1`, expansion gives

```text
ell^T K_DD r=m-2+u^T K_DD v.
```

Combining this with Claim 16 yields the exact identity

```text
S(A)-S(A/AeA)+1=(1-rho)^T K_DD(1-lambda).              (6.1)
```

The vectors in (6.1) have entries at most one but can be negative.  This is
the primitive-deletion analogue of the shelling curvature product: right and
left quotient-closure defects must be made sign-coherent globally.

## Present frontier

The finite evidence now supports the following proof shape, but does not prove
it:

1. choose a full Fac-shelling by convex-geometric extreme-point exchanges;
2. use (3.3) to make every local product in (2.4) nonnegative;
3. transport the `rank(A)` simple labels through the shelling and inject them,
   with multiplicity, into the nonnegative local products; and
4. show that a non-special-biserial three-middle mesh forces at least one
   additional unit of curvature.

Step 2 already goes beyond ordinary existence of a right-rejective chain, and
Step 3 is essential because Section 5 rules out retaining the simple objects
as a fixed endpoint.  The two-sided unit equations and Iyama's Nakayama pairs
are the natural label-transport data: after `H=UL`, each simple `S` gives
nonnegative vectors

```text
s^S=U^T e_(P(S)),                 t^S=L e_(I(S)),
U t^S=L^T s^S=[-:S],
```

while

```text
(s^S)^T U^(-1)1=1,               (L^(-T)1)^T t^S=1.
```

The missing theorem is a simultaneous exchange/transport statement for these
`rank(A)` Nakayama-labelled flows.

## Canonical implications

- Add the one-point curvature and two-extreme exchange formulas as a reusable
  claim.
- Add (6.1) to the rejective factor-category claim.
- Make convex-geometric Fac-shellings a live route and record that abstract
  right-rejective matrix orders are not a narrower search space.
- Record the semisimple-interval failure so that the monotone-endpoint route is
  not rediscovered.
