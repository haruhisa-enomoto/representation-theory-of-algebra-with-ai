# Every opposite eventual unit of the differential selector fails

Date: 2026-10-10T08:24:16+09:00
Agent: /root.
Status: proved/agent; not independently audited or owner-checked.
No computation. The selected-iteration construction of claim72 is an
inherited agent input, not independently rechecked here.

Let A=A25, V=jrE, W=DV⊗_A^L V, and let K be the finite kernel of
claim72 over Λ=B⊗A. Write F=K⊗_Λ^L− on Perf(Λ) and G=F^R.
The conclusion is that G^a η_F fails to be an isomorphism for every
a≥0. The same holds for every external shift F[s]. This establishes
the infinite-side intrinsic obstruction while leaving the actual counit
F^a ε_F open.

## 1. The necessary unit condition

If G^a η_F is invertible and Z belongs to ker F, its value at Z is an
isomorphism

    G^a Z → G^(a+1) FZ = 0.

Thus G^a kills ker F. More generally the usual iterated-unit argument
makes it kill every F-mortal object, but the first kernel suffices here.

## 2. A nonzero adjoint image in every degree of iteration

Fix a≥0. Choose a finite source module Y of exact H-lifetime a+1,
available in the source of claim72. Define

    T=M(Y)⊗V,       Z=M(H^aY)⊗V.

Both are nonzero. Since H^(a+1)Y=0, the actual selected formula gives
FZ=0, while its a-fold version gives

    F^a T ≅ Z⊗_k W^⊗a.

For a=0 the last tensor is k. For a>0, W is a perfect k-complex in
nonpositive degrees with H^0(W)=k. Its ordinary truncation gives an
actual morphism p:W→k inducing the identity on H^0. Over the field,
p^⊗a induces an isomorphism on the degree-zero cohomology of W^⊗a.
Therefore

    Id_Z⊗p^⊗a : F^a T → Z

is nonzero. Indeed Künneth identifies its cohomology map with the
identity on H^*(Z) tensored with the nonzero scalar projection; Z≠0.
No natural transformation of K^a as a bimodule is asserted or needed:
this is a map between actual objects in Perf(Λ).

Adjunction now gives

    Hom(T,G^aZ) ≅ Hom(F^aT,Z) ≠ 0.

Thus G^aZ≠0 for an object Z in ker F. Section1 excludes G^aη_F.
This proves failure at every exponent.

## 3. The projector coefficient has the same unit obstruction

The companion projector construction replaces V⊗DV by Π=jr. For any
nonzero Z0 in the phantom its exact selected formula is

    F_Π^a(M(Y)⊗jZ0)=M(H^aY)⊗jZ0.

Choosing Y of exact lifetime a+1 makes the right side a nonzero object
killed by F_Π. The identity on this selected value replaces the scalar
projection in Section2. Adjunction again gives a nonzero a-fold right
adjoint image of an object in ker F_Π. Thus every opposite eventual
unit fails. This also applies to the intrinsic compressed functor on
Perf(B)⊗P, using its exact selected formula and its actual right adjoint.

In the normalized presentation of the companion actual-adjoint note,
one can use a single fixed killed object M(Y1)⊗Z0 for every exponent:
that note proves all its adjoint iterates nonzero by the dummy-relation
Ext² summand. This sharper witness is specific to that presentation;
the argument above needs no normalization.

## 4. External shifts and ordinary realization scope

For F_s=F[s], its right adjoint is G_s=G[−s]. The same object Z[as]
belongs to ker F_s, and shifting the displayed nonzero map gives

    Hom(F_s^aT,Z[as]) ≠ 0.

Hence G_s^a(Z[as])≠0, and every opposite eventual unit of F_s fails.

The identical shift argument applies to the projector construction and
its intrinsic compression. In the universal shifted line realization
of claim61 over an ordinary base, finiteness of
the left regular injective dimension forces precisely this intrinsic
eventual unit, with its complete corrected opposite seed retained.
Consequently that left regular dimension is infinite for every such
realization of either finite ordinary-base kernel above. The
split-inclusion realization also has finite
right regular dimension only for a nilpotent K; claim72 supplies a
surviving periodic-source orbit, so its right regular dimension is
infinite as well. Thus these split-inclusion ordinary realizations are
closed as GSC candidates.

This does not exclude the nonsplit ordinary constructions of claim63,
whose complete right seeds differ. A successful construction using K
would need a finite right regular side and must retain the actual
counit and every additional ordinary seed. Neither is supplied here.

Inputs: claim72 and its note
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-075641-undoubled-differential-coefficient-through-the-group-selector.md`;
claim61 and Sections5–6 of
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-055129-shifted-kernel-realization-and-complete-seed-obstructions.md`.
The new projector and normalized-adjoint inputs are the constructing
agent's companion notes [projector-coefficient-selector-and-the-adjoint-remainder](2026-10-10-082416-projector-coefficient-selector-and-the-adjoint-remainder.md)
and [compressed-projector-selector-actual-adjoint-and-denominator-terms](2026-10-10-082416-compressed-projector-selector-actual-adjoint-and-denominator-terms.md).

## Canonical implications

Both undoubled selector coefficients have no opposite eventual unit at any exponent, including after suspension. Their split-inclusion ordinary realizations have two infinite sides. The actual counit of general two-action lifts and the nonsplit complete seeds remain open.
