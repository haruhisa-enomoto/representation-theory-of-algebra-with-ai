# The trefoil Alexander polynomial detects stable maps between ordinary ARC modules

Date: 2026-12-16T17:04:37+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [word comparison](2026-12-16-165756-from-word-substitutions-to-orthogonal-copies-of-a-space-of-local-systems.md) and [trefoil example](2026-12-16-170320-the-trefoil-exterior-and-punctured-dehn-fillings-in-the-arc-comparison.md) give more than the cohomology of a knot space along the way. The local systems go through the whole construction.

For example take one finite free ordinary ℤ-algebra Λ using surgery coefficient −6 in the convention of the trefoil note. Over a field k of characteristic prime to 6, including characteristic zero, take a module M_s for each s∈k with s⁶=1. They are pairwise nonisomorphic indecomposable ARC witnesses, with quadratic Betti growth and scalar stable self-maps. For s≠t set e=1 if (t/s)²−t/s+1=0 and e=0 otherwise. Then

    dim stable Hom(M_s,M_t) = e,
    dim Ext¹(M_s,M_t) = 1+2e,          dim Ext²(M_s,M_t) = 1+e,

with all higher positive groups zero. Thus over a splitting field the undirected graph of nonzero stable maps between distinct modules is a **hexagon**, given by the primitive sixth roots. We give the general formula and the mechanism.

## 1. A version of the signed square retaining all local systems of a pinned space

Use any word comparison of the cited construction and its pinned presentation complex Y. There is a single finite free ordinary algebra Λ over ℤ associated to it. For each field and each nonzero finite dimensional local system U on Y there is a projective-free left Λ-module M(U) over that field. It has infinite projective dimension, quadratic Betti growth and Ext^{>0}(M(U),Λ)=0. For two systems use L=Homₖ(U,V), with the conjugation action in cohomology and its underlying vector space elsewhere. As graded vector spaces

    Hom_sg(M(U),M(V)[*]) ≅ ( H*(Y;L) ⊕ L⟨−1⟩ ) ⊗ Λₖ(ν),       |ν|=−1.        (1)

Here Λₖ(ν) means an exterior algebra, ⟨−1⟩ places a vector space in degree −1, and sg means the singularity category. In degree zero this gives stable Hom and in positive degrees ordinary Ext. After removing projectives, direct sums in U give direct sums of the modules. In degree zero the maps of local systems form their usual linear category as a summand, with the H¹(Y;L)ν terms a square-zero ideal.

In particular, M(U) is indecomposable exactly for indecomposable U. It is an ARC witness precisely when U has scalar action by a single character and H¹(Y;k)=0. Thus the indecomposable witnesses in this family are exactly the lines when the exponent determinant is a unit in k, with none if it vanishes. This classification concerns the family, without classifying the entire module category.

## 2. Proof of (1)

Take two coordinates in [the signed square](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md). Horizontally use the original single-letter degree two construction with its constant line P_n at weight n. Vertically take the word construction and any pinned U at the **same** weight n. Use the finite directed dg models. The proof of [word insertion and transport](2026-12-16-170050-inserting-one-delay-in-a-whole-word-and-the-integral-homology-criterion-for-arc.md) applies separately in each coordinate with all commuting outside actions. We do not impose a determinant test on the vertical space. Here is the mapping calculation that replaces the diagonal part of that proof.

Write A,A₀ for the horizontal pinned and common models, B,B₀ for the vertical ones, and

    C=(A⊗B₀) ∐_{A₀⊗B₀} (A₀⊗B).

Use the two individual pins and omit the relation w interchanging them. The homotopy pushout and the free cell θ killing w in [§1 of the signed square](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#1-a-product-without-the-last-relation) use only the free pin cells from first to last root layers, so the two factors can differ. Mark the restriction of the full product P_n ⊠ M_n(U) to C. For maps of two marks write H,H₀ for the two horizontal complexes and V,V₀ for the two vertical ones, temporarily using V for a complex. The mapping complex in C is

    (H⊗V₀) ×ʰ_(H₀⊗V₀) (H₀⊗V).

At unequal weights this is zero since both common complexes vanish. At equality H→H₀ is the inclusion k→k⊕k⟨1⟩ up to equivalence of complexes. The pullback thus gives

    V ⊕ fib(V→V₀)⟨1⟩  ≃  V ⊕ L⟨3⟩,

using the single pin slot in the vertical factor. The first summand is the restriction of the full product, as is seen by projecting to the horizontal unit component of the second face. Restricting the two orders of the pins to w detects the degree-three group by an isomorphism to L. Indeed the free cell θ adds L in degree four and the full product has cohomology V, supported only in degrees 0,1,2. This proves the required isomorphism by its exact triangle, without assuming any formality of the local coefficient cochains.

Use exactly the [alternating attachment along the horizontal slices](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#3-changing-the-sign-of-the-surviving-degree). The two vertical endpoints are both the fibre of the local system and the link composite there is the identity. Consequently the test called T₁ in that calculation is its horizontal test tensored with L. This includes the dual terms since the transpose of the reversed fibre Hom is identified by trace. At unequal weights it is acyclic. At equality it has the two groups L⟨3⟩ and L⟨−2⟩. The action variation factors through the first of these by w and is an isomorphism in degree three. The fibre therefore leaves

    H*(V) ⊕ L⟨−1⟩.

The full-product classes map in by restriction since there is a dg map from the attachment to A⊗B killing its extra generators, where w=0. This gives the ordinary composition on degree zero. The attached actions are zero on the marks. Their compatibility with transport follows from preservation of the two pin symbols and w under [the word substitution](2026-12-16-170050-inserting-one-delay-in-a-whole-word-and-the-integral-homology-criterion-for-arc.md#1-insertion-before-taking-any-solutions), or from the filtration by the pin slot in [the signed square](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#4-why-the-signed-attachment-transports). The potential difference of chosen nullhomotopies at equality is in H⁰(T₁)=0.

Apply the [integral two-arrow lift](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#5-a-finite-ambient-adjunction). It tensors the answer with Λₖ(ν) and supplies one ambient successor with a returning left adjoint on all the marks. The localized equivalence and the two-arrow kernel are taken on the diagrams, independently of U and of the field. Their identifications on the marks therefore specialize over every field, also for local systems first defined there. More explicitly the inverse graph on localized modules is given by the insertion equivalence and its inverse. Its identifications are bimodule identities, and extension of scalars preserves them. Localization at the finite tests commutes with this extension by the universal property of adjoining contractions of the test cones. The formulas on the localized objects use the actual given matrices of U.

The family has uniformly bounded cohomological degrees at the vertices and total vertex dimension comparable with (n+1)² dim U at weight n, since both coordinate systems use all their state vertices. Use the [ordinary syzygy construction](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) at weight zero, with one choice of sufficiently large shift for the whole family. Its orbit sum contains only the term of word length zero because the unequal weights are orthogonal in the attached diagram. This proves (1), with the product in degree zero given by the original maps and the exterior tensor rule. In particular the H¹ terms multiplied by ν have square zero. The same theorem gives nonperfection, the regular Ext vanishing and the Betti bounds. All the finite algebras and the kernel can be chosen over ℤ as in the cited integral lift. The representatives and their projective-free parts in the field statement can be taken after passing to the field.

## 3. The character criterion

The degree-zero ring is local exactly when End(U) is local since the extra ideal is square-zero. Locality implies indecomposability after removing projectives. Conversely a decomposition of U gives a decomposition of M(U) by the additive constructions, or by stable isomorphism and projective-free cancellation. Both summands are nonzero by (1).

Positive self-Ext vanishes exactly when H¹ and H² on Y with coefficients Endₖ(U) vanish. Since Y has Euler characteristic one, these vanishings imply

    dim End_{π₁Y}(U) = (dim U)².

Thus every matrix commutes with the action and the action is scalar. In that case the coefficient system is constant. The Euler characteristic then reduces the criterion to H¹(Y;k)=0, as asserted. This criterion also handles nonsplit fields.

## 4. Trefoil surgery and the six characters

Take [Y_p in the trefoil construction](2026-12-16-170320-the-trefoil-exterior-and-punctured-dehn-fillings-in-the-arc-comparison.md#2-the-alexander-polynomial-inside-the-comparison). If p−6 is nonzero in k the one-dimensional marks are indexed by s^{p−6}=1. For two distinct such parameters s,t the table there gives H⁰=0, dim H¹=e and dim H²=1+e. Inserting this in (1) gives the three dimensions in the introduction. The stable maps between distinct characters are in the square-zero ideal, so different parameters cannot give isomorphic modules. For p=12 and characteristic prime to 6, the equation Δ(t/s)=0 selects precisely the two primitive sixth roots. This proves the hexagon statement.

For p=5,7 the regular vanishing and the positive self-Ext vanishing hold for the integral constant line model after every nonzero commutative base change, by the same finite free bar and residue field argument as in [the ordinary conclusion](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#6-ordinary-conclusion). The all-field choice of a homology sphere and the resonance among several characters of a rational homology sphere are two uses of the same comparison.
