# Minimal local curvature package for directed deletion

Date: 2026-08-26T11:10:29+09:00
Agent: Codex (GPT-5.6)

## Result

The global magnitude proof needs only the following local theorem.

Let `C` be a locally bounded, locally representation-finite directed category
and let `x` be an object.  For `B=C/(x)`, define

```text
rho_C(X)=2-indeg_C(X)  if X is nonprojective,
rho_C(X)=  -indeg_C(X) if X is projective
```

and extend `rho_B` by zero on the indecomposables nonzero at `x`.  Then

```text
Delta_x(C)=sum_X(rho_C(X)-rho_B(X))>=0,                 (1)
Delta_x(C)=0  implies  dim_k X(x)=1                    (2)
```

for every indecomposable `X` nonzero at `x`.

The proof can be maintained with exactly three pieces:

```text
Delta_x(C)=epsilon_x+c_x-r_x,                           (3)
epsilon_x>=0,       epsilon_x=0 implies thinness at x,  (4)
c_x>=r_x.                                               (5)
```

Here `epsilon_x` is the intrinsic excess of the finite strict tau-factor,
and `c_x,r_x` count new arrows and new meshes.  No converse equality
criterion is used globally.

## 1. Direct count

The direct vertex--arrow--mesh partition gives (3).  The zero-end lemma
matches each crossing-arrow occurrence with the unique ambient mesh having
opposite-side endpoints, with multiplicity.  If `p` is the number of
tau-projectives in the factor, this says

```text
r_x=(number of crossing arrows)-(p-1),
```

and substitution gives (3).

Thus (3) has no dependency on an inverse Hom matrix, block inversion, a
Schur complement, or the stronger mesh-matrix correction theorem.

## 2. Only the forward equality implication for the intrinsic term

Iyama's minimal realization and the unit tau-boundary identify the factor
with the category of subspace representations of a finite poset `T`, where
`|T|=p-1`.  Local standardness supplies levels `0,...,L`.  Translation and
the unit boundary make every adjacent slice a tree, and the Euler count is

```text
epsilon_x=L-|T|.                                        (6)
```

A linear extension of `T` gives a nonzero radical chain of length `|T|`, so
`L>=|T|` and `epsilon_x>=0`.

For the global equality proof, only `epsilon_x=0 => thinness` is needed.  A
three-element antichain gives, using the standard three-line object in
`k^2`, a radical chain of length `|T|+1`.  Hence `epsilon_x=0` forces
`width(T)<=2`.  Cover `T` by two chains and choose a basis simultaneously
adapted to the two induced filtrations.  Each basis line has upward-closed
support, so it is a genuine one-dimensional `T`-space even across relations
between the two chains.  Every `T`-space splits into these lines, proving
(4).

The reverse statement “all indecomposables are thin implies
`epsilon_x=0`” is true and remains recorded in Claim 3, but its separate
support-growth argument is not part of the shortest proof of Conjecture A.

## 3. The irreducible boundary mechanism

For a new `B`-mesh, Iyama's rejection pair has complementary endpoint
evaluations.  Label the mesh plus or minus using those evaluations.

For a plus mesh, Hoshino's torsion-radical minimality identifies the maximal
`B`-submodule of the ambient sink sequence with the relative sink sequence.
For the unique ambient middle summand `Y` containing `S_x`, put

```text
R=the maximal B-submodule of Y,       T_Y=Y/R.
```

The complementary endpoint vanishing yields the injective connecting map

```text
0 != Hom(S_x,T_Y) -> Ext^1(S_x,R).                      (7)
```

An indecomposable summand detected by (7) supplies a new incoming arrow, and
Auslander--Reiten duality shows that its source marker is again plus.  The
dual construction assigns a new outgoing minus arrow to every minus mesh.
Targets distinguish plus choices, sources distinguish minus choices, and
the labels make the two sets disjoint.  This proves (5).

The two apparently technical parts of this step are both necessary for this
mechanism.  Without Hoshino minimality, (7) does not show that the detected
summand survives minimalization.  Without preservation of the plus label,
the incoming and outgoing choices need not be disjoint.

## 4. Why the remaining core is not replaced by a quadratic sign

The shorter-looking alternatives have already been ruled out at the exact
strength they would need here:

- the symmetric mesh form is indefinite in small Dynkin examples;
- level, tau-orbit, and composition-superlevel charges can be negative;
- abstract Coxeter support data with unit defects do not force the thin
  tau-boundary; and
- outside the directed setting, primitive deletion is an indefinite Euler
  pairing, while termwise and one-module shelling strengthenings fail on
  recorded examples.

Accordingly, (3)--(7) are the shortest currently justified directed package:
the poset step supplies intrinsic curvature, and the connecting map supplies
boundary compensation.  They cannot presently be fused by a valid common
positivity statement.

## Canonical implications

- Claim 9 should be stated as the compact local theorem (1)--(2), with
  (3)--(5) in its evidence rather than reproduced in the claim catalog.
- The shortest complete magnitude proof may omit the reverse intrinsic
  equality implication.
- The Schur-complement correction remains an optional stronger theorem, not
  part of this local package.
