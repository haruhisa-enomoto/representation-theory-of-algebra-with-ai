# Audit and scope correction for the covering reduction

Date: 2026-08-21T23:13:28+09:00
Agent: Codex (GPT-5), parallel audit of Claude's covering strand

## Verdict

The covering strategy can reduce the full conjecture to the proved directed
primitive-deletion inequality, but one statement in the first draft is too
strong.  In characteristic two a representation-finite algebra `A` need not
be isomorphic to its standard form `Abar`.  The universal mesh cover used in
the argument has quotient `Abar`, so deleting the orbit of a lifted object
covers

```text
Abar/Abar e Abar,
```

not necessarily `A/AeA`.  Thus the construction does **not** prove primitive
deletion monotonicity for every nonstandard presentation of `A`.

This does not obstruct Conjecture A.  The standard form has the same
Auslander--Reiten translation quiver as `A`, so it has the same surplus,
rank, and `beta`.  One first replaces `A` by `Abar`, proves primitive-deletion
monotonicity for this standard algebra by the covering argument, and applies
induction to the lower-rank quotient.  Equality is likewise tested on
`Abar`; the final condition `beta<=2` transfers back to `A`.

After this scope correction, I found no contradiction in the covering
argument.  Claims 3 and 8 pass the audit below.  Claim 9's most delicate
one-point-extension step also passes after reading the book's triple
convention carefully.  The remaining expository task is to replace the
draft's asserted numerical radius by a finite-neighbourhood lemma; local
representation-finiteness gives exactly the finiteness needed and avoids an
unnecessary explicit radius.

## 1. Correct induction through the standard form

It is enough to treat connected algebras, since surplus and rank add over
connected components.  Let `P(n)` be the inequality for all
representation-finite algebras of rank at most `n`.

Given a connected rank-`n` algebra `A`, let `Abar` be its standard form.
Bretscher--Gabriel state that `Abar` is locally representation-finite and has
the same Auslander--Reiten quiver as `A`; see
`references/derived/text/bretscher-gabriel-standard-form-representation-finite.txt`,
lines 892--899.  Hence

```text
S(A)=S(Abar),       rank(A)=rank(Abar),       beta(A)=beta(Abar).     (1.1)
```

Write `Abar=Atilde/G`, choose an object `x` of `Atilde`, and put

```text
B=Abar/Abar e_x Abar=(Atilde/(Gx))/G.                           (1.2)
```

The finite-cover argument, once localized as in Section 2, proves

```text
S(Abar)>=S(B).                                                  (1.3)
```

The quotient `B` is representation-finite and has rank `n-1`, so `P(n-1)`
gives `S(B)>=0`.  Equations (1.1)--(1.3) prove `P(n)`.  No assertion about
`S(A)-S(A/AeA)` is required.

If `S(A)=0`, then `S(Abar)=0`.  For every primitive `e_x`, (1.3) and the
already proved lower-rank inequality force

```text
S(Abar)=S(B)=0.                                                (1.4)
```

This is exactly what the universal-cover thinness argument needs.  Thus the
characteristic-two nonstandard case is retained without identifying `A` and
`Abar` or their primitive quotients.

## 2. A finite-neighbourhood localization lemma

Let `C` be a locally bounded, locally representation-finite category whose
module category is directed, and let `x` be an object.  Put

```text
F_x={M in ind C : M(x)=0},
H_x=ind C-F_x.
```

The following data are finite.

1. `H_x` is finite: this is part of local representation-finiteness.
2. The indecomposables admitting a nonzero map to or from a member of `H_x`
   are finite.  A nonzero module map is nonzero at an object in the finite
   union of the supports of `H_x`, and only finitely many indecomposables are
   nonzero at each fixed object.
3. The indecomposable summands of maximal `F_x`-quotients and
   `F_x`-submodules of the modules in this finite set are finite and have
   support inside the same finite union.

The relative source/sink theorem used in Claim 8 now shows that killing `x`
changes only this finite module neighbourhood: old almost-split sequences
whose end terms and translates avoid `H_x` stay almost split, while every
new source or sink map is obtained by applying the maximal quotient or
submodule functor to one of the finitely many boundary maps and
minimalizing.  New projectives are summands of the quotients of the finitely
many projectives containing `x`.  Consequently the change of

```text
S=2*(number of nonprojectives)-(number of AR arrows)
```

is determined by a finite full subcategory `W_x` of `ind C`.  Enlarging
`W_x` by one finite Hom-neighbourhood makes it independent of morphisms from
outside.

If a group `N` acts freely and the translates `nW_x` are pairwise disjoint
with no morphisms between their enlarged neighbourhoods, killing the whole
orbit `Nx` changes the quotient surplus by the single local change at `x`.
For the universal cover, choose a finite object/module neighbourhood `W`
large enough for every intermediate orbit-deletion pattern.  There are only
finitely many local patterns because all intermediate module categories are
full subcategories of `Atilde-mod`.  The set

```text
F_W={g in G-{1} : gW meets W or its Hom-neighbourhood}
```

is finite.  Residual finiteness of the free group `G` supplies a finite-index
normal `N` disjoint from `F_W`, so the required translate separation holds.

Finally choose a finite convex full object subcategory `D` containing the
supports of `W_x` and all terms of the relevant almost-split sequences.
The universal-cover quiver is directed, locally finite, and interval-finite;
Bretscher--Gabriel Lemma 2.7 states that every finite convex set lies in an
exhaustion by finite convex sets (same derivative, lines 711--739).  Extension
by zero identifies `D-mod` with the modules supported in `D`.  Since all
terms of every relevant source/sink map lie in `D`, those maps and their
projectivity flags agree with the ambient ones.  Therefore

```text
S(C/N)-S((C/(Nx))/N)=S(D)-S(D/(x)).                         (2.1)
```

The right side is a primitive-deletion difference for a finite
representation-directed algebra.  This proves the local step needed in the
sequential finite-cover sum without fixing a fragile explicit radius.

The same finite `W` works after earlier coset orbits have been killed:
intermediate indecomposables are a subset of `ind Atilde`, supports only
shrink under maximal quotients/submodules, and the deletion pattern is
`N`-invariant.  Nearby *different* coset orbits may interact, but that
interaction is retained inside `D`; only the mutually distant translates of
the current `N`-orbit must be independent.

## 3. Covering-theorem audit

Gabriel's Theorem 3.6 says that if a group acts freely on the isoclasses of
indecomposable finite-dimensional modules, push-down preserves almost-split
sequences, induces the AR-quiver quotient, and the quotient is locally
representation-finite when the covering category is; see
`references/derived/text/gabriel-universal-cover-representation-finite-pages14-28.ocr.txt`,
lines 902--1110.  Corollary 3.7 removes a separate freeness check on
indecomposables when the group has no elements of order two or three, lines
1170--1275.  Every subgroup of the free fundamental group is torsion-free,
so this applies to the finite-index normal subgroup `N` in every
characteristic.

The universal cover is directed: Bretscher--Gabriel explicitly use "simply
connected (hence directed and schurian)" in their proof around lines
262--299, and their Theorem 2.5 again states that a simply connected locally
representation-finite category is directed around lines 563--581.  The more
explicit translation-quiver height function is Bongartz--Gabriel Proposition
1.6, as located in the parallel covering note.

It follows that, with `m=[G:N]`, all translation-quiver counts scale:

```text
S(Atilde/N)=m*S(Abar),
S((Atilde/(Gx))/N)=m*S(B).                                (3.1)
```

Enumerating the `m` cosets of `N` in `G`, applying (2.1) to each successive
simple deletion, and using Claim 9 gives (1.3).

## 4. Directed-claim audit

### Claim 3

The deletion identity is a direct count.  Ringel--Vossieck identify the
simple composition support with a finite hammock.  Translation matches the
arrows entering nonprojective vertices at level `d+1` with arrows leaving
noninjective vertices at level `d-1`; the unmatched projective/injective
boundary gives

```text
a_d=v_d+v_(d+1)-1,
A_H=2N_H-||H||-2,
e(H)=||H||-(p_H-1)>=0.
```

The exact surplus difference

```text
S(D)-S(D/DeD)=e(H_E)+c_E-r_E                         (4.1)
```

then follows by counting removed vertices, old/new arrows, and old/new
meshes.  I found no unsupported sign in this step.

### Claim 8

For `J=DeD`, the modules annihilated by `J` form the torsion-free class of
the idempotent torsion pair.  Ringel--Vossieck's relative source theorem says
that applying the maximal torsion-free quotient to an ambient source map
already gives the minimal relative source map.  Hence no cancellation object
is missing, and the sourcewise identities for new arrows and new meshes are
valid.  The dual argument gives the sinkwise identities.

### Claim 9

The main apparent risk is the plus-side one-point-extension sequence.  In
Simson--Skowronski III, XV.1.2--1.6, a triple is written in the adjoint form

```text
(V_0,V_1,phi),          phi:V_0 -> Hom_D(X,V_1).
```

The middle term of the lifted sequence has

```text
phi=Hom_D(X,f):Hom_D(X,M)->Hom_D(X,U).
```

Since the first map `f:M->U` of the relative almost-split sequence is monic,
this `phi` really is injective.  Thus an indecomposable middle summand with
nonzero `V_0` has nonzero `V_1` and a nonzero map `X->V_1`, exactly as Claim
9 requires.  This would be false if one confused `phi` with its tensor-
evaluation adjoint, but the book's convention makes the written argument
correct; see the local derivative lines 670--1010 and Theorem 1.6 around
1059--1109.

Scheuer's successor-closed support then turns `(0,V_1,0)` into a nonzero
submodule in the quotient side, and Claim 8's relative sink map makes one of
its indecomposable summands a new arrow.  The canonical plus/minus boundary
decomposition separates the selected arrows: plus meshes have distinct
targets, minus meshes have distinct sources, and the unique source marker of
a selected arrow lies in disjoint `S+` or `S-`.  This gives the required
injection from new meshes to new arrows and hence `c_E>=r_E`.

I found no remaining direction reversal after comparing Scheuer
Propositions 2.2, 3.4, 4.3 and Theorem 5.1 with the rendered extraction.

## 5. Equality

Under `S(Abar)=0`, equations (1.3)--(1.4) make every directed local deletion
in the finite-cover sum an equality.  Formula (4.1), with both summands
nonnegative, forces `e(H_x)=0` for every lifted object `x`.  The finite
convex window contains every indecomposable universal-cover module having
`x` as a composition factor, so Ringel--Vossieck's equality case says that
all these multiplicities are one.  Varying `x`, every indecomposable
`Atilde`-module is multiplicity-free.

Every finite convex subcategory of `Atilde` therefore has only
multiplicity-free indecomposables.  Pogorzaly--Skowronski Proposition 1 makes
it representation-finite biserial, hence special biserial.  Every mesh of
the universal AR quiver is contained in such a finite convex window, so it
has at most two nonprojective middle terms.  Therefore

```text
beta(A)=beta(Abar)<=2.
```

The source paper's Proposition `lem:WW` then makes `A` special biserial.  Its
Theorem `thm:SpecialBiserial` proves the converse equality.

## Reconciliation required

- Replace the draft claim of primitive-deletion monotonicity for every
  original algebra by monotonicity for the standard form, which is sufficient
  for induction.
- Replace the explicit-radius paragraph by the finite-neighbourhood lemma in
  Section 2, or prove the stated radius separately.
- Once the parallel audits of Claims 3, 8, and 9 agree, the corrected covering
  reduction proves both parts of Conjecture A at evidence level
  `proved/agent`.
