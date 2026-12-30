# Periodic complexes in the pro-category and a geometric lift criterion

Date: 2026-12-16T18:22:21+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Retain the notation of [the periodic pro-objects](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md),
with A split basic directed and F=C⊗_A− exact fully faithful with
positive multiplicities. Let G=Q⊗ᴸ_A− be its derived left adjoint
and R the Morita translation 𝒟₁⊗_E− on left E-modules, where
E=𝒟₀. Use homological indices for complexes, so [1] moves
homology up one index. A return below means a specified isomorphism
in the indicated derived category. Morphisms with returns are
ordinary intertwining morphisms in that category.

**Theorem.** The following three categories with returns are
equivalent.

1. Bounded complexes Z in D(Pro 𝓗) with Z≃Φ Z such that for
   every coherent U the sum over all j of the dimensions of
   Hom(Z,U[j]) is finite.
2. X in per A with G X≃X.
3. P in per E with P≃R P.

These equivalences also identify all graded maps after forgetting
the return between the corresponding objects of 1 and 3. They
match their individual homology objects by the correspondence
of [the preceding theorem](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md). One has

    RHom_{Pro 𝓗}(Z,π₀ T) ≃ RHom_A(X,T)                                 (1)

for all T in Dᵇ(A-mod). In particular no hypothesis on the length
or presentation of the homology objects in 1 is needed. Every one
has finite length and embeds into a coherent object.

## 1. From a finite complex to the two limits

For g:G X→X invertible use a bounded complex of finite projectives
and let α:X→F X be the chain map adjoint to g. This is possible
since G is computed on projectives by ordinary tensor, taking
values in projectives. Form

    Z_X = lim_m π_m X,              P_X=J₀ X=E⊗ᴸ_A X,                  (2)

using π_{m+1}α in the tower of complexes. For J_i use Morita
transport to A_i followed by induction to E. The identity
J₀ X≃J₁ G X and J₁ g give the return P_X≃J₁ X≃R P_X.
For Z_X remove the first term of the inverse system.

The pro-complex represents the homotopy limit in D(Pro 𝓗).
Indeed products are exact by passing to the opposite ind-category.
The difference of the identity and the tower shift on the product
is onto, by the dual of the standard direct-sum presentation of a
sequential colimit. Its kernel is the limit term by term. This
also shows independence of the chosen chain representatives
up to isomorphism. The homology of the tower is computed levelwise.
On the E side the sequence

    J₀ X → J₁ X → J₂ X → ⋯

with arrows given by g via J_s X≃J_{s+1} G X consists of
isomorphisms. Its colimit on restriction to A is the colimit of
the F^m X with steps F^m α by [the double filtration in §4](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md#4-projective-finiteness).
The same filtration at every A_i gives the indicated E-action.
Thus the homology objects on the two sides correspond.

The calculation (2) in that same note extends to bounded complexes
with α a chain map. Namely

    RHom_{Pro 𝓗}(Z_X,π₀ T) ≃ colim_m RHom_A(X,F^m T).

One can use the natural maps on derived Hom from the projections
of the tower, with the compatible projections to the constant
target. They give the isomorphism on cohomology first for single
modules by that calculation, then for bounded complexes by
truncations of X with their induced maps and truncations of T.
The tower construction respects the truncations by exactness.
The transition on the right is precomposition by G^m g by
adjunction. Every transition is invertible, proving (1). The map
from the term m=0 is induced by the projection Z_X→π₀ X.

## 2. Recovering X from finite maps into coherent objects

Take Z as in 1 and write ζ:Z→Φ Z for its return. The functor
T↦RHom(Z,π₀ T) on per A is represented by X∈per A. Indeed its
value U on A carries a right A-action and has finite total
cohomology. One can use a projective resolution of Z in the
pro-category, which has enough projectives by ind-duality.
The natural expression U⊗ᴸ_A T is correct on A and hence on all
perfect T. The right module U is perfect by finite global dimension.
Take X=RHom_{Aᵒᵖ}(U,A). Let p:Z→π₀ X be the universal map.

The isomorphism

    RHom(Z,π₀ T) → RHom(Z,π₀ F T),            f ↦ Φ(f) ζ

corresponds under representation and adjunction to precomposition
by an isomorphism g:G X→X. The adjoint α:X→F X is characterized by

    π₀(α) p = Φ(p) ζ.

Taking inverse translates gives compatible maps p_m:Z→π_m X
with p₀=p and Φ(p_{m+1}) ζ=p_m. They lift uniquely to a map
Z→Z_X. Indeed applying Hom from Z to the homotopy limit has only
the possible ambiguity lim¹ Hom(Z,π_m X[−1]), and this vanishes
by finite dimension at every m. Equivalently the images in each
fixed space stabilize, and the difference map on their product
is onto, first on stable images and then on the quotients by a
locally finite geometric sum. The same uniqueness gives compatibility
with the return.

This map is an isomorphism. It induces an isomorphism on maps to
all π₀ T[j] by (1) and universality, hence to all coherent objects
in all degrees by translation. Such targets detect a bounded
object. If its bottom nonzero homology is H_b, project to H_b[b]
and use a nonzero arrow from H_b to a constant object, which
exists by the pro-description. Apply this to the cone.

## 3. Comparing the morphisms and descending the return over E

For g_X,g_Y as in 2 put

    V_j=Hom_A(X,Y[j]),          t(f)=g_Y[j] (G f) g_X⁻¹.

Use the stable image of this endomorphism of a finite-dimensional
space. On that image t is invertible. The maps Z_X→Z_Y[j] are
the inverse limit over t on V_j, by (1), translation and the
homotopy limit of §1. In detail a compatible family is represented
by f_m:X→Y[j] with α_Y[j] f_{m+1}=(F f_m)α_X, i.e.
f_m=t(f_{m+1}). The possible lim¹ vanishes as in §2.

On the E side the maps P_X→P_Y[j] are the direct limit over t.
Indeed by adjunction and descent of finite projectives,

    Hom_E(J₀ X,J₀ Y[j]) = colim_m Hom_A(G^m X,G^m Y[j]).

Identifying by the iterated g's gives precisely t. Both limits
therefore identify with the stable image, respecting composition.
For the inverse limit take its zeroth coordinate. For the direct
limit project to the stable image along the eventually zero
summand and undo the relevant power of t. Conjugation by the
returns acts by t⁻¹ on this image in both cases. For instance
in the inverse limit the new zeroth coordinate is f₁, while
advancing the representative one stage on the E side without
applying t also acts by t⁻¹. Thus maps commuting with returns
correspond to the fixed elements of t, precisely the maps in 2.

Finally a finite projective complex over E descends to J_s Y at
some stage, by descending its finite matrices and their identities.
Write its return in the reverse direction R P→P. At stage s+1
it has the form J_{s+1} Y→J_{s+1} G Y. Descend this isomorphism
and inverse after some more stages as above, giving
G^m Y≃G^{m+1} Y. With X=G^m Y take the reverse isomorphism as g.
Then J_{s+m} X with its return recovers the original P and return.
The return identifies this translate with J₀ X as an object with
return. This proves the theorem. It uses morphisms in the specified
categories, with no assertion identifying strict fixed points of
dg categories with homotopy fixed points.

## 4. The diagonal as a geometric criterion for a lift

Assume now F also preserves Ext¹. Let 𝓗₂ be the coherent union
for Aᵉ and the functor

    F₂ M=C⊗_A M⊗_A Q,                 G₂ M=Q⊗ᴸ_A M⊗ᴸ_A C.

The same hypotheses hold. Indeed use A→A₁ on one side and the
opposite on the other. The ring epimorphism and Tor₁ vanishing
give the corresponding facts for their tensor product over k by
Künneth, hence full faithfulness and preservation of Ext¹.
Alternatively on the pair diagonal the two counits have fibre
in degrees ≥2, and so does their exterior tensor comparison.

Here 𝓗₂ is intrinsic to 𝓗 as the Deligne tensor product
𝓗 ⊠ 𝓗ᵒᵖ. Indeed on objects of a common stage use
(V,U)↦V⊗ₖ D U. At that stage Aᵉ-mod represents bilinear
right-exact functors out of A-mod and mod-A. One sees this by
specifying the functor on the regular pair with both endomorphism
actions, then taking cokernels of finite free presentations.
Under F the right side uses D F U≃D U⊗_A Q, giving exactly the
transition above. The stage functors therefore assemble, since
finite diagrams and exactness in the union are tested in common
stages. The twist of 𝓗₂ is the simultaneous twist Ψ of the
two factors.

Write Δ for the pro-object of the diagonal A with its usual map
A→C⊗_A Q by left action. It has finite length and Δ≃ΨΔ, and

    Ext^j_{Pro 𝓗₂}(Δ,V⊠Uᵒᵖ) ≃ Ext^j_𝓗(U,V).                         (3)

Use (2) of [the pro-object calculation](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md), identifying
RHom_{Aᵉ}(A,V⊗ₖ D U) with RHom_A(U,V) at every stage. The
transition is application of F by adjunction. More generally
Hom(Δ,π₀ T)≃Hom_{Aᵉ}(A,T), and the same holds for Ext¹. Indeed the transition precomposes
with the counit G₂ A→A, whose fibre lies in degrees ≥2 by
full faithfulness and preservation of Ext¹ for F, testing on
A,DA. This makes Δ intrinsic even just by
its maps to coherent objects. In degree zero the bifunctor Hom
on exterior pairs determines the left exact functor on the pair
category by finite injective copresentations at each stage.
Pro-objects are determined by their Hom into the constant objects.

**Criterion.** A fully faithful lift through degree three for
some positive period l exists exactly when there is a bounded
complex Z in D(Pro 𝓗₂) with an isomorphism Z≃Ψ^l Z such that

* H₀Z=Δ, H₁Z=0 and the other homology is confined to degrees
  2 and 3,
* for every coherent T in the pair category the groups
  Hom(Z,T[j]) are finite-dimensional and vanish outside 0≤j≤3.

This says that one can correct the diagonal by two finite-length
homology objects so that it has only finite maps into coherent
objects, in a range of four degrees. The length assertion follows
automatically from the two conditions.

In fact apply the theorem to F₂^l, which has the same union
and the same Eᵉ at infinity. A lift gives a periodic partial
diagonal X over A by [the finite criterion](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md).
Normalize g to the usual counit on degree zero. Then (2)
gives the required Z by (1) and §1. Conversely recover X from Z.
The degree condition on all π₀ T implies a minimal projective
complex for X has terms only in 0,…,3, by testing on the
Aᵉ-simples. The degree-zero maps identify H₀ X with A, and
the degree-one maps agree in dimension with Ext¹_{Aᵉ}(A,T).
Indeed Z→Δ is an isomorphism on maps in these degrees since
its fibre is in degrees ≥2. Taking T an injective cogenerator
now gives H₁ X=0. This is the periodic partial diagonal required
in the finite criterion. With the recognition and unimodularity
hypotheses there, existence already gives the ordinary asymmetric
algebra. Those hypotheses are separate from the criterion for
the enhanced lift.
