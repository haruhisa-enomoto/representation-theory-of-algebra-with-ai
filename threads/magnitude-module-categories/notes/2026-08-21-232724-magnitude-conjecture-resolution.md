# Resolution of the magnitude conjecture for representation-finite algebras

Date: 2026-08-21T23:27:24+09:00
Agent: Codex (GPT-5), integrating Claude's parallel covering reduction

## Theorem

Let `k` be an algebraically closed field and let `A=kQ/I` be a basic
representation-finite bound path algebra of rank `n`.  Then

```text
chi(A-mod) >= n.
```

Moreover,

```text
chi(A-mod)=n  if and only if  A is special biserial.
```

This proves both parts of Børve--Horiatakis--Kalck Conjecture A at evidence
level `proved/agent`.  The proof is produced in this campaign.  The cited
literature supplies covering, hammock, and biseriality ingredients rather
than an existing resolution of the conjecture.

Write

```text
S(A)=chi(A-mod)-rank(A)=2E(A)-A(A),
```

where the final expression uses the numbers of meshes and arrows in the
Auslander--Reiten quiver.

## 1. Directed primitive deletion

Let `D` be representation-directed, let `e` be primitive, and put
`D'=D/DeD`.  Claims 3 and 5 give the exact deletion formula

```text
S(D)-S(D')=epsilon(H_e)+c_e-r_e.                         (1.1)
```

Here `H_e` is the simple composition hammock, `epsilon(H_e)` is its
Ringel--Vossieck excess, and `c_e` and `r_e` count respectively the new
arrows and new meshes created in the quotient AR quiver.  Hammock theory
gives

```text
epsilon(H_e)>=0,
```

with equality exactly when `H_e` is of type `A`, equivalently when its
hammock function is identically one.

Claim 9 proves `c_e>=r_e`.  Scheuer's canonical hammock decomposition types
the projective boundary marker `p` of a new quotient mesh as plus or minus.
If `p` is minus, the direct side-transfer calculation in the concurrent
closing note proves that its injective marker `q` is minus: writing
`N=L(p)`, a nonzero map `p->I(e)/E` factors through `N` and gives
`Ext^1_A(N,E)!=0`, hence `Hom_A(E,tau_A N)!=0` by the Auslander--Reiten
formula.  This avoids the formerly implicit identification of Iyama's
Nakayama pairing with Scheuer's boundary pairing.

For a plus marker, the one-point-extension almost-split formula produces a
new arrow ending at the mesh target.  For a minus marker, the dual argument
produces a new arrow starting at the mesh source.  Distinct plus meshes have
distinct targets, distinct minus meshes have distinct sources, and the
plus/minus source markers are disjoint.  This is an injection from new
meshes to new arrows.

The delicate map in the plus-side argument is

```text
Hom(X,f):Hom(X,M) -> Hom(X,U),
```

where `f:M->U` is the monomorphism in the relative almost-split sequence.
It is injective in the adjoint-triple convention of
Simson--Skowronski XV.1.6, so an indecomposable lifted middle summand with a
nonzero new-vertex part also has a nonzero old part.  This is precisely the
submodule needed by the relative sink theorem.  The independent audit found
no cancellation or arrow-direction defect in this construction.

It follows from (1.1) that

```text
S(D)>=S(D/DeD)                                           (1.2)
```

for every primitive deletion of a representation-directed algebra.

## 2. Covering-average identity

Let `Abar` be the standard form of a connected representation-finite
algebra `A`.  Bretscher--Gabriel give an isomorphism of AR translation
quivers, so

```text
S(A)=S(Abar),   rank(A)=rank(Abar),   beta(A)=beta(Abar). (2.1)
```

Write `Abar=Atilde/G`, where `Atilde` is the universal mesh cover.  The group
`G` is free, hence residually finite, and the simply connected locally
representation-finite category `Atilde` is directed.  Fix an object `x` of
`Atilde`, let `e` be its image in `Abar`, and put

```text
B=Abar/Abar e Abar=(Atilde/(Gx))/G.
```

Only finitely many indecomposable modules and relative source or sink maps
can affect deletion of `x`.  Indeed, the composition hammock at `x` is
finite; only finitely many indecomposables map to or from it; and maximal
quotients and submodules of this finite set have only finitely many
indecomposable summands.  Enlarge this to one finite Hom-neighbourhood.
Residual finiteness supplies a finite-index normal subgroup `N<=G` whose
nontrivial translates do not meet or map into that neighbourhood.

Let `m=[G:N]`, choose coset representatives `g_1,...,g_m`, and delete the
orbits `Ng_jx` successively upstairs.  At the `j`-th step the complete local
change is contained in a finite convex full subcategory `D_j` of the
corresponding intermediate directed locally bounded quotient.  Local
representation-finiteness and interval-finiteness make `D_j` a finite
representation-directed algebra and preserve all AR data changed by the
deletion.  Gabriel's push-down theorem and the local surplus density
`2[nonprojective]-indegree` then give

```text
S(Abar)-S(B)
 = (1/m) sum_(j=1)^m (S(D_j)-S(D_j/D_j(g_jx)D_j)).       (2.2)
```

This is Claim 20.  Every summand is nonnegative by (1.2), hence

```text
S(Abar)>=S(Abar/Abar e Abar).                            (2.3)
```

The standard-form qualification is essential in characteristic two.  The
cover does not assert that `Atilde/(Gx)` covers `A/AeA` when the original
algebra is nonstandard.  Formula (2.3), followed by standardization at the
next induction step, is all that is needed.

## 3. Induction for the inequality

The surplus is additive over connected components.  Induct on rank, with
the zero algebra as base.  For a connected rank-`n` algebra `A`, replace it
by `Abar`, choose any primitive `e`, and set

```text
B=Abar/Abar e Abar.
```

The quotient is representation-finite of rank `n-1`.  By (2.1), (2.3), and
the induction hypothesis,

```text
S(A)=S(Abar)>=S(B)>=0.
```

This proves `chi(A-mod)>=rank(A)` for every algebra in the stated scope.

## 4. Equality

Suppose `S(A)=0`.  Then `S(Abar)=0`.  For every primitive `e` of `Abar`, the
inequality already proved at lower rank and (2.3) force

```text
S(Abar/Abar e Abar)=0.
```

Consequently every nonnegative summand in (2.2) is zero.  Formula (1.1)
then forces `epsilon(H_x)=0` in the finite directed window for every lifted
object `x`.  The window was chosen to contain the entire simple composition
hammock at `x`, so the Ringel--Vossieck equality criterion gives

```text
dim_k M(x) in {0,1}
```

for every indecomposable `Atilde`-module `M`.  Varying `x`, every
indecomposable module over the universal cover is composition-
multiplicity-free.

Every finite convex full subcategory `C` of `Atilde` is representation-finite
and all of its indecomposable modules are multiplicity-free.  By
Pogorzały--Skowroński Proposition 1, `C` is biserial; a representation-finite
biserial algebra is special biserial.  Every AR mesh of `Atilde` is contained
in such a finite convex subcategory, hence it has at most two nonprojective
middle summands.  Therefore

```text
beta(A)=beta(Abar)<=2.
```

The Skowroński--Waschbüsch criterion quoted as Proposition `lem:WW(i)` in
the source paper now makes `A` special biserial.  Conversely, the source
paper's Theorem `thm:SpecialBiserial` proves that every representation-finite
special biserial algebra has `chi(A-mod)=rank(A)`.

## 5. Provenance and audit boundary

- The target is `references/items/arxiv/2607.07555v1/source/magnitude.tex`,
  lines 201--207; the special-biserial converse and `beta` criterion are at
  lines 770--801.
- The directed injection is proved in
  [`2026-08-21-110128-representation-directed-inequality.md`](2026-08-21-110128-representation-directed-inequality.md)
  from Ringel--Vossieck, Scheuer, and Simson--Skowronski.  Claude's
  concurrent audit removes its one implicit pairing identification by the
  direct `Ext^1` side-transfer lemma in
  [`2026-08-21-232549-claim9-side-consistency-without-nakayama-pairs.md`](2026-08-21-232549-claim9-side-consistency-without-nakayama-pairs.md).
- Claude developed the covering-average reduction in
  [`2026-08-21-225821-covering-reduction-to-directed-case.md`](2026-08-21-225821-covering-reduction-to-directed-case.md).
- Codex independently checked the directed dependencies, replaced the
  draft's unsupported explicit-radius assertion by the finite
  Hom-neighbourhood argument, and corrected the nonstandard characteristic-
  two scope in
  [`2026-08-21-231328-covering-reduction-audit.md`](2026-08-21-231328-covering-reduction-audit.md).
- The 22 finite cyclic-cover controls and 76 sequential deletions agree with
  (2.2), but computation is only a sanity check and is not used in the proof.

The theorem is therefore `proved/agent`, not `proved/literature` and not yet
`proved/owner-checked`.  The highest-value owner audit points are the direct
`Ext^1` side-transfer and plus-side construction in Claim 9 and the finite-
neighbourhood localization in Claim 20.

## Canonical implications

- Record Børve--Horiatakis--Kalck Conjecture A as proved/agent over an
  algebraically closed field.
- The full-resolution campaign has reached its return condition.  The
  shelling, factor-Euler, stable-core, and port-section routes are optional
  theory development rather than remaining gaps in the conjecture.
- Do not record primitive-deletion monotonicity for an arbitrary nonstandard
  presentation; the proved statement is for its standard form.
