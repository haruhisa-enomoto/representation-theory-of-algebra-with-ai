# A one-mark socle change preserves finite representation type

Date: 2026-08-26T07:25:11+09:00
Agent: codex
Status: proved/agent

## Proposition 174

Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra over an algebraically closed field of
characteristic two.  If `Y,Z⊆R(P)` differ at one completed fold, then

```text
kP_Y is representation-finite    iff    kP_Z is representation-finite.
                                                               (174.1)
```

More precisely, the two algebras have a dimension-vector-preserving
bijection between the isomorphism classes of their indecomposable modules.
Consequently every `kP_Y`, `Y⊆R(P)`, is representation-finite.

The proof is a local socle comparison.  It does not use the BGRS theorem
that standardization preserves representation type, the penny-farthing
interface classification, or the exceptional-projective/injective theorem.

## 1. The maximal-path extension lemma

We first record the elementary module-theoretic comparison used below.

Let `C=kQ/I` and `C'=kQ/I'` be basic finite-dimensional algebras.  Suppose
that `S=kω` and `S'=kω'` are one-dimensional two-sided ideals such that

```text
S rad C=rad C S=0,             S' rad C'=rad C' S'=0,          (174.2)
S,S'⊆rad².
```

Assume that an isomorphism `C/S≅C'/S'`, fixing the vertices, has the
following projective-row property: under this isomorphism, the maps

```text
μ_x:rad(e_xC) → e_xC/e_xS,
μ'_x:rad(e_xC') → e_xC'/e_xS'                         (174.3)
```

factor through one another for every vertex `x`.  Then `C` and `C'` have a
dimension-vector-preserving bijection on indecomposable modules.

Here is a proof, included so that no representation-type preservation
theorem is hidden in the lemma.  Put `C_bar=C/S≅C'/S'`.  For every
semisimple module `T`, the Auslander--Reiten transpose formula and `(174.2)`
give

```text
Ext¹_C(-,T)
  ≅ D Hom_C_bar(Tr_C_bar(DT),-)/P_C,
                                                               (174.4)
```

on `mod C_bar`.  The subfunctor `P_C` consists exactly of the maps which
factor through one of the maps `μ_x` in `(174.3)`.  Indeed,
`Tr_C(DT)/S Tr_C(DT)≅Tr_C_bar(DT)` because `S⊆rad²`, while
`S rad C=0` makes every `rad(e_xC)` a `C_bar`-module.  The same argument
applies to `C'`.  Mutual factorization in `(174.3)` therefore identifies the
two subfunctors and yields natural isomorphisms

```text
Ext¹_C(-,T) ≅ Ext¹_C'(-,T)                              (174.5)
```

on the common quotient category.

For completeness, `(174.5)` already gives the required module
correspondence.  If `L` is the simple module spanned by `ω`, every
`C`-module `M` has a canonical extension

```text
0 → L⊗V → M → X → 0,                              (174.6)
```

where `L⊗V` is the trace of `L` in `M` and `X` is a `C_bar`-module.
Isomorphism classes with fixed `X,V` are the appropriate
`Aut(X)×GL(V)`-orbits in `Ext¹_C(X,L⊗V)`.  The condition that the
left term of `(174.6)` is the full trace says that pullback along every
nonzero map `L→X` is nonsplit; naturality of `(174.5)` preserves this
condition and the orbit action.  Thus `(174.5)` gives a bijection on module
isomorphism classes and preserves dimension vectors.

It also preserves indecomposability.  Naturality constructs an equivalence
after quotienting each module category by the ideal of maps which kill the
`L`-trace and have image in the `L`-trace.  On an endomorphism ring every
element of this ideal squares to zero.  Quotienting by it therefore preserves
and reflects locality of the endomorphism ring, hence indecomposability.
This proves the maximal-path extension lemma.

The projective-row property has a useful elementary presentation test.  If
`S` and `S'` are supported only at a vertex `b`, then away from the
`(b,b)` path-space component the quotient maps in `(174.3)` provide the
required lifts, because the corresponding component of `S` is zero.  On
the remaining component, equality of the two presentation kernels supplies
a common path basis and hence the lift.  A row-by-row basis extension makes
the resulting squares commute; reversing the construction gives mutual
factorization.  This is exactly the projective-row property in `(174.3)`.

Historically, this extension-orbit argument is the general mechanism of
Bautista--Salmerón, *On non-standard algebras and their representations*,
Arch. Math. 56 (1991), Theorem 1.1 and Proposition 1.3/Lemma 3.13.  The
specialization needed here has just been proved rather than invoking their
standardization theorem.

## 2. The private socle of one fold

It is enough to remove one mark.  Write the selected completed carrier as

```text
U=βu'δ=r²,             δβ=0 in P,
s=δrβ≠0,              r³≠0,              r⁴=0,       (174.7)
```

with all products written from left to right.  Let `B_0` be the form in
which the site is unmarked and `B_1` the form in which it is marked; all
other marks are held fixed.  Thus their only changed product is

```text
B_0: δβ=0,                    B_1: δβ=δrβ.          (174.8)
```

Put

```text
ω=r³,                    S_i=kω⊆B_i.                     (174.9)
```

The line `S_i` is a two-sided ideal killed on both sides by the radical.
Inside the carrier this follows from `r⁴=0`, `δr²=0`, and
`r²β=0`.  If a radical morphism enters or leaves the carrier from
outside, claims 66 and 69 give respectively

```text
P(z,b)r=0,                    rP(b,z)=0.                 (174.10)
```

Thus every external product with `r³` also vanishes.  In particular
`(174.2)` holds, and `S_i` is the same simple module at the base vertex `b`
on both sides.

## 3. The common quotient

Modulo `S_i`, the two forms are isomorphic by one triangular arrow change.
In `B_1/S_1`, replace the final cycle-arrow lift by

```text
δ*=δ+δr.                                                (174.11)
```

Characteristic two and `(174.7)` give

```text
δ*β=(δβ)+(δrβ)=s+s=0,
U*=U+Ur=r²+r³=r² mod S_1.                              (174.12)
```

The local zero relations are preserved: for example
`δ*r²=δr²+δr³=0`.  A path which follows `δ` by a morphism
leaving the carrier acquires the correction `δr(-)`, which is zero by
`(174.10)`.  A path staying on the carrier is covered by `(174.7)` and
`(174.12)`.  Distinct carriers are vertex-disjoint, so every other marked
seam is untouched.  Hence `(174.11)` sends the complete terminating
presentation of claim 72 for the unmarked form to that for the marked form,
modulo `r³`.  Its inverse is the same triangular change, since
`δr²=0`.  Therefore

```text
B_0/S_0 ≅ B_1/S_1.                                      (174.13)
```

## 4. The only projective row that matters

Use the common quiver and write `I_0,I_1` for the two presentation kernels.
Claim 72 says that they differ only by replacing all contexts of

```text
q_0=δβ                    with                    q_1=δβ-δrβ.  (174.14)
```

We claim that their base-to-base components are equal:

```text
I_0(b,b)=I_1(b,b).                                      (174.15)
```

Indeed, a nonzero path from `b` to the source of `δ` cannot leave the
folded carrier and return: the dual lateral-isolation law in claim 69 would
simultaneously give `P(b,z)≠0` and `P(z,x)≠0` for an outside vertex
`z` and a nonbase carrier vertex `x`.  The same argument confines a nonzero
path from the target of `β` back to `b`.  Consequently every base-to-base
context of either side of `(174.14)` contains two complete cycle returns.
The uninserted context is a multiple of

```text
U²=r⁴=0,
```

and the inserted context is a multiple of `UrU`, hence is zero as well.
Thus both paths already vanish separately in both forms.  All other
relations are common, proving `(174.15)`.

The simple ideals in `(174.9)` have no component away from `(b,b)`.  Hence
`(174.13)` and `(174.15)` satisfy the presentation test at the end of
Section 1: away from `b` the quotient itself supplies the projective-row
lifts, while at `b` the common kernel supplies them.  The maximal-path
extension lemma now gives the dimension-preserving indecomposable
correspondence and proves `(174.1)`.

## 5. Every subset is representation-finite

By Proposition 173, the original representation-finite algebra with ray
category `P` is isomorphic to `kP_{Y_0}` for one subset `Y_0⊆R(P)`.  Given
any `Y⊆R(P)`, toggle the finitely many sites of the symmetric difference
`Y_0ΔY`, one at a time.  Proposition 174 preserves representation-finiteness
at every step.  Therefore `kP_Y` is representation-finite for every `Y`.

## Canonical implications

- The last representation-type gate in Aim IIb is closed.
- Every subset of the intrinsic critical-fold set is realized by a
  representation-finite marked form.
- Combining this proposition with claims 72--73 classifies marked forms by
  the full power set of `R(P)` and unmarked forms by the
  `Aut(P)`-orbits on that power set.
- The proof avoids the classical eleven-case external-interface
  classification; all external control is concentrated in the two isolation
  laws `(174.10)`.
