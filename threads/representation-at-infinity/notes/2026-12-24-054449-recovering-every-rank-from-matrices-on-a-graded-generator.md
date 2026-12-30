# Reading all ranks from matrices between shifts of one generator

Date: 2026-12-24T05:44:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let T be a k-linear triangulated category with a dg enhancement 𝒯
and a thick generator G. Use the graded k-algebra

    Λ^j = Hom_T(G,G[j]),     ab = a[q] ∘ b      for b of degree q.

Let 𝒱 be the category of finite projective right R-modules, where R
is any [matrix rank ultraproduct](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md#2-the-coefficients).
It has a faithful additive size |−|, and every short exact sequence
splits. In particular images and kernels stay in 𝒱. Use pointwise
topology on functions on arrows, with matrix sizes and shifts
unrestricted.

## 1. Statement

Suppose that

* finitely presented graded right Λ-modules form an abelian
  subcategory and have projective dimension ≤1,
* the diagonal Λ has projective dimension ≤2 as a graded bimodule.

The following three descriptions give linearly homeomorphic cones,
allowing all the coefficient categories 𝒱 above.

1. Ranks |im H⁰ F(f)| for dg modules F on 𝒯 with values in
   complexes of right R-modules and all cohomologies in 𝒱.
2. Ranks |im H(f)| for covariant k-linear homological functors
   H:T→𝒱.
3. Ranks of finite matrices between shifts of G acting on a
   graded left Λ-module M commuting with R, with each M_n in 𝒱.
   The entry a[n]:G[n]→G[m] acts by a∈Λ^{m−n} from M_n to M_m.

The maps to 3 are restriction. Translating an arrow by [1] translates
the list (M_n) to (M_{n+1}) with the same action convention. In
particular for a Verdier quotient T=Dᵇ(A-mod)/B with A finite
dimensional, the [face vanishing on B](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md)
is determined by T as an ordinary k-linear triangulated category.
Any k-linear triangle equivalence transports the entire cone, even
when no lift of the equivalence to enhancements is given.

The first hypothesis alone gives injectivity of restriction on 2
with continuous linear inverse on its image. Neither hypothesis
uses finite-dimensionality of the spaces of morphisms.

## 2. Recovering a rank

We give the details for direct summands. Work if necessary in the
idempotent completion of T. In the derived category of right dg
modules on 𝒯, the representables give a fully faithful triangulated
embedding. The subcategory of retracts is closed under cones.
Indeed, extend an arrow of retracts by zero on complements and take
the cone of this extended map. Its triangle is the direct sum of
the desired triangle and a triangle for the zero map. Thus every
triangle here is a summand of one from T, and H extends by images
of idempotents to a homological functor. Ranks on arrows of summands
are ranks on their extensions by zero.

For clarity, the splitting used here and below works in a derived
category of dg modules by taking the cone of 1−shift·e on a
countable coproduct of the object X, for an idempotent e of X.
On cohomology at each evaluation the map is injective with cokernel
im e. The initial inclusion gives j:X→cone. Repeated e on the
coproduct factors through the cone to give r:cone→X with rj=e.
The relations give je=j and jr an isomorphism on every cohomology.
As jr is idempotent it is the identity.

Write 𝒫 for direct summands of finite sums of shifts of G. The
graded right module

    Γ X = ⨁_n Hom(G,X[n])

is finitely presented for every X. This follows from the long
exact sequences, since kernels, cokernels and extensions of finitely
presented modules stay finitely presented, and G generates. On 𝒫
the functor Γ identifies the objects with finitely generated graded
projectives. For P in 𝒫 and arbitrary X we have

    Hom(P,X) ≅ Hom^0_Λ(Γ P,Γ X)

by evaluation for shifts of G and passage to summands. Choose
a finite graded free surjection onto Γ X, lift it to i, and form

    P₁ ─a→ P₀ ─i→ X ─p→ P₁[1].                                        (1)

Here Γ P₁ is its kernel by surjectivity in every degree. It is
finitely generated projective by the first hypothesis. Lift an
isomorphism onto Γ P₁ from a graded projective represented in 𝒫.
Its cone has zero Γ, hence is zero by generation. Thus P₁∈𝒫.

Write ρ for the rank function of H. If b:P→X with P in 𝒫,
then b=ic by graded evaluation and projectivity. Exactness gives

    ρ(b) = ρ([a,c]) − ρ(a).

This computes ranks of all arrows from 𝒫. For any arrow Y→P,
complete it to a triangle with next arrow P→Z. Its rank is
|H(P)|−ρ(P→Z). Finally for any f:Y→X form a triangle

    W → Y⊕P₀ ─[f,−i]→ X → W[1]

and let v:W→P₀ be the projection of the first arrow. Then

    ρ(f) = ρ(pf) + ρ(v) − ρ(a).                                        (2)

Indeed the image of H(v) is the preimage of im H(f) under H(i).
Its image under H(i) is im H(f) ∩ ker H(p), and its kernel
there is im H(a). Both pf and v end in 𝒫. This proves the
continuous linear reconstruction by a finite calculation for
each arrow.

## 3. Realizing the graded data

Every dg module in 1 gives a homological functor in 2 by H⁰, and
every such functor gives the module in 3 by M_n=H(G[n]) with
a acting by H(a[n]). To close the circle take any M in 3.

Let E be the dg endomorphism algebra of G. Its cohomology algebra
is Λ with the indicated product. With the usual cochain convention
a degree j cycle is read as a map G→G[j], and shifting this map
by n acts between cohomologies in degrees n and n+j. Equivalently
one can do this in the formal shift category and transport the
identifications of shifts. The cohomology action of a covariant dg
module at G is precisely the action just described.

Tensor a length two graded projective bimodule resolution of Λ on
the right with M over Λ. It is split exact as a resolution of graded
right Λ-modules. The result is a projective resolution

    0 → U₂ → U₁ → U₀ → M → 0

over Λ⊗ₖRᵒᵖ. Indeed a free bimodule gives Λ⊗ₖM, graded projective
because the graded right R-module M is a sum of shifts of projectives.
This argument allows arbitrary ranks of the free bimodules.

In the derived category of left dg modules over E⊗ₖRᵒᵖ realize each
U_i by a retract V_i of a sum of shifts of the regular module.
For such a sum the maps out to any object are exactly the graded
degree-zero maps out of its cohomology to the target cohomology,
by free evaluation. Thus we can split the idempotents realizing
the U_i by Section 2, and the evaluation assertion persists
for V_i. Lift U₂→U₁→U₀ to V₂→V₁→V₀. The composite vanishes by
evaluation, so the second map extends to C=cone(V₂→V₁). The map
C→V₀ is injective on cohomology since it induces U₁/U₂→U₀.
Its cone has cohomology M as a graded module.

Extend this E-module with its commuting R-action to a dg module F
on 𝒯. Concretely replace by a successive free attachment resolution
as in [the dg module calculation](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#1-two-facts-about-dg-modules)
and tensor over E on the left by Hom_𝒯(G,−). Evaluation at G
recovers the resolution. Cohomologies are in 𝒱 on G and then on
every object by generation, using kernels, cokernels, extensions
and retracts. Thus F has precisely the requested restriction to
matrices. The reconstruction of Section 2 proves equality of the
ranks on all arrows. We do not need an isomorphism of the two
homological functors on T.

These sets of functions are cones. One can implement a finite
sum by passing to the product index with an iterated ultrafilter
and using product denominators. Amplify each family of spaces
by the product of the other denominators, then take direct sums.
To scale by α≥0 amplify by ⌊mα⌋ and multiply the denominator by m
along a further index m→∞. These operations give additive exact
functors on the coefficient categories and work simultaneously
on the full list of graded spaces and arrows. In the Verdier case
closedness also follows from the face description.


## 4. Examples with a periodic generator

Take a unital k-algebra L with projective dimension ≤1 over
L⊗ₖLᵒᵖ, and any automorphism φ of L. Suppose

    Λ=L[u,u⁻¹;φ],       u b=φ(b)u,       |u|=d>0,       |L|=0.

Such a Λ has both properties in Section 1. Tensoring the resolution
of L on either side shows that L is hereditary on both sides. A
finitely generated submodule of a finite projective is then finite
projective, giving coherence. Graded right Λ-modules are equivalent
to d copies of ordinary right L-modules by looking in degrees
0,…,d−1 and transporting by u. This preserves finite presentation
and gives the first property. For the second use the exact sequence
of graded bimodules

    0 → Λ⊗_L Lu⊗_L Λ → Λ⊗_L Λ → Λ → 0,

with maps b⊗v⊗c ↦ bv⊗c−b⊗vc and multiplication. In total degree
jd identify each summand by multiplication with Lu^j. The first
map is adjacent difference on the line of integer indices of the
first power of u, and the last is summation on finite support.
Both induced terms have projective dimension ≤1 by freeness over L
on both sides and twisting the diagonal resolution by φ for Lu.

The rank data are d arbitrary L-actions in 𝒱 measured on all
finite matrices, one per residue, with independent sizes. Indeed
u identifies the spaces d steps apart while the L-action changes
by precomposition with φ⁻¹. For a matrix, different residues
separate and within each residue one transports all entries to
one degree by powers of u. This also proves continuity in both
directions. Translation by d acts on each rank by φ⁻¹ on entries.
In particular every nonzero eigenrank of translation has rate 1,
even when translation acts with infinite order on the cone.

One supply of L is the path algebra of any finite quiver, with
any set of matrices between sums of vertex projectives universally
inverted. To see the bimodule bound it suffices that k-derivations
from L lift along epimorphisms of bimodules. Indeed ker(L⊗ₖL→L)
represents derivations by b↦1⊗b−b⊗1, the associated map on the
kernel sending Σx⊗y to Σxδ(y). On the original path algebra the
derivation on vertex idempotents e_i agrees with the commutator
by Σδ(e_i)e_i, by orthogonality. Lift this element, then lift
the remaining values on arrows in their respective corners.
The path algebra is free on these arrows over the vertex algebra.
The resulting map to the square-zero extension of L by the source
bimodule still inverts the specified matrices since it does so
modulo a square-zero ideal. Indeed any lift of the inverse on the
appropriate summands gives invertible composites by the geometric
sum. Thus the lift extends by universality to L, reducing to the
original derivation by the same uniqueness. This proves the bound.

In particular the [path algebra quotients](2026-12-24-042917-a-path-algebra-its-matrix-ranks-and-the-two-cones-selected-by-approximation.md)
have d=1, L=kQ and φ the identity. The sum of the vertex stalks
is a generator by the differential description, with the identity
as periodicity isomorphism. This gives the ordinary triangulated
description for them from Section 1, independently of which
enhancement is presented.
