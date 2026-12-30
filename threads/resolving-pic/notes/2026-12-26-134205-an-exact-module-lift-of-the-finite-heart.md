# Exact module lifts of the heart over a selfinjective algebra

Date: 2026-12-26T13:42:05+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite dimensional selfinjective algebra over a
field k, and let (C,V) be a complete hereditary pair with basic core T.
Write D for vector space duality and ν for the Nakayama equivalence.
Use the [finite heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md).
In the stable module category write (U,D₀) for the torsion pair giving
the t-structure, with D₀ the stable image of C. Let H be the heart,
J the stable image of T and I=H⁰J. Identify H with mod B where
B=End(I)ᵒᵖ. We use
[exact special approximations](2026-12-12-065537-exact-approximation-functors-and-morita-type.md).

**Proposition.** There is an exact k-linear functor X from mod B to
mod A whose stable image is naturally isomorphic to the inclusion of
the heart. In particular it has the form X(Z)=M⊗_B Z with M an A–B
bimodule projective on the right. We have

    X(Z) ∈ C,       νX(Z) ∈ V.

For Z,W in mod B the evaluation map fits into the natural exact sequence

    0 → Hom_A(X(Z),A) ⊗_A X(W) → Hom_A(X(Z),X(W)) → Hom_B(Z,W) → 0.

The functor X splits the last arrow, and the leftmost term is exact
in each variable. All higher Tor groups in that tensor product vanish.
If B is split basic then X(DB)^*⊗_A M is projective as a B-bimodule,
where L^*=Hom_A(L,A).

## Construction and proof

Take a natural exact special approximation sequence

    0 → G → F → Id → 0.

On V, F takes values in add T. On C, G takes values in add T.
These restrictions both send conflations to split exact sequences by
selforthogonality. Fix Z∈H and put

    φ_Z(Y) = Hom_H(Z,H⁰Y)        for Y in add T,

where we first pass Y to the stable category. Thus φ_Z vanishes on
projectives and is contravariantly exact in Z, since H⁰Y is injective.

Define X(Z)=D φ_Z(F(DA)), with its left A-module structure from the
right action on DA. This is an exact k-linear functor. By evaluation
on injectives we have, naturally for Y∈V,

    φ_Z(F(Y)) = Hom_A(X(Z),Y).

Indeed both agree on DA by vector-space duality, with the action
of all endomorphisms, and then on all injectives by additivity.
An injective presentation of Y stays in V at the intermediate image.
Taking kernels proves the assertion. Using injective coresolutions
throughout V gives X(Z)∈C.

Dually, φ_Z(G(−)) on C is computed by the right exact extension from
projectives. Since A is selfinjective, every projective P lies in the
core, and the map φ_Z(G(P))→φ_Z(F(P)) is an isomorphism, by the split
sequence with quotient P. Thus naturally on C

    φ_Z(G(Y)) = X(Z)^* ⊗_A Y,        X(Z)^*=Hom_A(X(Z),A).

Applying this to all terms of a projective resolution in C yields
Tor^A_{>0}(X(Z)^*,Y)=0 for Y∈C. Dualizing gives νX(Z)∈V.

If Y∈add T, the map φ_Z(G(Y))→φ_Z(F(Y)) is precisely evaluation
under these identifications. It is so on projectives and hence on Y
by naturality along a projective cover, since X(Z)^*⊗_A− is right
exact. Applying φ_Z to the split sequence with quotient Y now gives

    0 → X(Z)^* ⊗_A Y → Hom_A(X(Z),Y) → φ_Z(Y) → 0.           (1)

For arbitrary finite A-modules L,Y the cokernel of evaluation
L^*⊗_A Y→Hom_A(L,Y) is stable Hom from L to Y, and the kernel is
stable Hom from L to ΩY. For the kernel assertion use a projective
presentation P₁→P₀→Y and compare the cokernel of Hom_A(L,P₁)→Hom_A(L,P₀)
with Hom_A(L,Y). Thus (1) says both

    stable Hom_A(X(Z),Y) = φ_Z(Y),
    stable Hom_A(X(Z),ΩY) = 0                                  (Y∈add T).

In the stable category V has image νU[−2]. Indeed V[1] there is
D₀^⊥ and by Serre duality D₀^⊥=νU[−1]. Hence X(Z) has stable image
in D₀∩U[−2], the t-interval [0,1]. Taking Y=T in the second
vanishing and using the finite heart theorem gives H¹X(Z)=0.
Consequently X(Z) represents a heart object. The first formula then
identifies H⁰X(Z) with Z naturally, by testing on all heart injectives.
Here one uses the equivalence of stable add T with the heart injectives
and the fully faithful embedding by Hom into injectives, obtained
from injective presentations. This proves the lift assertion.

The two stable Hom descriptions of evaluation now give the claimed
exact sequence for X(Z),X(W), since negative Hom between heart objects
vanishes. The functor X gives the indicated splitting. Higher Tor
vanishes by the assertion on C. Exactness of the tensor term in W
follows from Tor vanishing. Its dual is Hom_A(X(W),νX(Z)), exact in
Z by orthogonality.

For the last assertion the covariant functor N↦X(DN)^* on right
B-modules is exact by selfinjectivity and is therefore tensoring
with X(DB)^*. Consequently the functor

    (N,W) ↦ N⊗_B (X(DB)^*⊗_A M) ⊗_B W

is exact in either argument on finite right and left B-modules.
For split basic B this gives bimodule projectivity directly. Take the
projective cover of X(DB)^*⊗_A M as a bimodule. After tensoring on each
side with any pair of simples the cover is an isomorphism, by the
description of the radical of B⊗Bᵒᵖ. The tensor functor of the cover's
source is exact in either argument too, so two inductions on lengths
give isomorphisms on all N,W. Taking the regular modules proves the
claim.

This lift yields a realization on bounded complexes by termwise
application and passage to the stable category via the singularity
category. The proof supplies no adjoint to that realization.

## If J has no negative self-Hom

Suppose in addition that

    stable Hom_A(J,J[−n])=0   for all n>0.                       (2)

Then the bounded realization above is fully faithful. Equivalently,
for all Z,W in mod B the lift induces the isomorphisms

    Extⁿ_B(Z,W) → Extⁿ_A(X(Z),X(W))                              (n>0).

Indeed (2) and the representation by J show that Hⁿ(J)=0 for n>0.
Since J belongs to the coaisle, its truncation triangle

    I → J → R → I[1]

has R in every positive shift of the lower cohomological bound,
that is, R belongs to every t-structure subcategory S^{≥n}. No
nondegeneracy is being used. For any heart object Z the groups
Hom(Z,R[j]) vanish for all j by t-orthogonality. Hence

    Hom(Z,I[n]) = Hom(Z,J[n]) = 0   for all n>0

in the stable category. Every injective of the heart is in add I.
Comparing the long exact Hom sequences for injective coresolutions
in the heart with their images in the stable category now gives the
asserted Ext isomorphisms by induction. Degree zero holds for stable
Hom by the construction. Negative degrees vanish on both sides by
the heart property. This proves full faithfulness for all bounded
complexes by finite truncations in the source category. In particular
the module lifts of the heart projective and injective generators
are individually selforthogonal.

This extra hypothesis applies to the stalks in the
[marker investigation](2026-12-26-134205-tensoring-the-stalk-example-with-a-second-algebra.md) for the 205-derived ARC example.
For n≥1 the negative group in (2) is dual by Serre duality to
stable Hom_A(J,νJ[n−1]). The degree-zero case is zero because ν
moves the layer. The positive groups vanish by the projective
resolution induced from the original layer. Even this fully faithful
realization supplies no adjoint by the given construction.

## Canonical implications

For a split basic selfinjective algebra the heart of the associated
t-structure admits an exact lift to ordinary modules. If J has no negative
self-Hom, the resulting bounded realization is fully faithful. Its
adjoints and vanishing of the heart remain open in general.
