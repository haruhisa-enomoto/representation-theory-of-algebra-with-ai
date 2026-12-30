# A length heart in the canonical regular orthogonal

Date: 2026-12-04T15:01:47+09:00
Agent: Codex. The cellular bound, the intrinsic description and finite duality were also obtained by serre_proof.
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be finite-dimensional over a field k, with finite left regular injective dimension. Write A→R for the canonical dg localization. Suppose the highest nonzero degree of H*(R) is one. The free left R-module generates a t-structure on its derived category. Let U be the aisle and let ordinary cohomology mean cohomology after restriction to A. Local means that the object belongs to this fully faithful restriction image. Thus a left complex Z is local precisely when RHom_A(Z,A)=0. On the right the condition is RHom_(Aᵒᵖ)(DA,Z)=0. Write D_fd(R) for objects whose total ordinary cohomology is finite-dimensional, and use superscripts t when referring to the internal t-structure.

## Restriction to finite complexes

The internal coaisle consists of objects with ordinary cohomology in nonnegative degrees. Every object of U has ordinary cohomology in degrees ≤1, since the generating R[i], i≥0, have this property and it persists under extensions, coproducts, summands and sequential homotopy colimits. Conversely, a local complex Z of ordinary supremum ≤b lies in U[−b]. Starting at Z, take successively the cone of the evaluation by all maps R[i]→Z_j with i≥−b. Each evaluation source has ordinary supremum ≤b+1 and the next cone still has supremum ≤b. Every transition is zero on all the ordinary cohomology of its source because every class occurs in the evaluation. The telescope is zero. The fibres from Z to this tower are built from the indicated shifts of R and their telescope recovers Z. This gives the claimed bound.

For an ordinary bounded local complex Z, take the internal truncation triangle L→Z→N with L in t≤i and N in t≥i+1. In ordinary cohomology L is supported in degrees ≤i+1 and N in degrees ≥i+1. At their only common degree there is an exact sequence

    0 → Hⁱ⁺¹L → Hⁱ⁺¹Z → Hⁱ⁺¹N → 0.

In every other degree the surviving outside term is isomorphic to the cohomology of Z. Thus both truncations of a finite object are finite. The t-structure restricts to a bounded t-structure on D_fd(R), by the two bounds above, and its finite heart is abelian. Ordinary H⁰ on that heart is left exact and ordinary H¹ is right exact. Every nonzero heart object has H⁰≠0. Indeed if H⁰=0, its ordinary lower bound places it in the internal coaisle t≥1. The reflection of free R gives a finite object Y of the heart with H¹Y=H¹R≠0 and Hom(Y,Z)=H⁰Z on the heart. [Construction of Y](2026-12-04-145758-truncating-the-free-module-in-the-canonical-orthogonal.md)

## A positive Euler functional and finite length

Suppose the span of the Euler functions M↦χ_A(M,P), for finite left projectives P, contains a rational-valued linear functional ℓ on G₀(A) strictly positive on every simple left module. These Euler functions are defined by the finite injective coresolutions of P. For every finite local complex Z in degrees zero and one, their regular-dual vanishing implies

    ℓ(H⁰Z) = ℓ(H¹Z).

This assumption holds if the rational Cartan matrix is nonsingular. Indeed the projective classes then form a rational basis of G₀(A), and the classes of indecomposable injectives also form a basis there: the two Cartan matrices have equal rank by k-duality (with the simple division-algebra dimensions accounted for over a nonsplitting field). The classes of the finite injective coresolutions of the projectives therefore span K₀(inj A) over ℚ. Pairing with the separate indecomposable injectives recovers each ordinary simple multiplicity up to its positive division-algebra factor. In this case the stronger equality [H⁰Z]=[H¹Z] holds in G₀(A). More generally the spanning assumption in K₀(inj A) alone suffices for that equality. The opposite Euler test uses the given perfect right module DA and its indecomposable summands as sources.

Multiply ℓ by a positive integer so its values on the simples are positive integers. For a subobject K of any fixed finite heart object Z, ordinary H⁰K embeds in H⁰Z. Thus both ℓ(H⁰K) and ℓ(H¹K) are bounded by ℓ(H⁰Z). Since there are finitely many ordinary simples, this bounds the total cohomology dimension of K. For a quotient C, use the surjection H¹Z→H¹C and the same equality. Both cohomology groups of a nonzero finite heart object are nonzero.

Every finite heart object is a finite sum of indecomposables by full faithfulness in the Hom-finite Krull–Schmidt category Dᵇ(mod A) and closure of the heart under summands. Each indecomposable is still indecomposable there. We use the Harada–Sai lemma for complexes in two consecutive degrees over an ordinary finite-dimensional algebra. For fixed d bounding total ordinary cohomology dimension, any sufficiently long composite of nonisomorphisms between such indecomposables is zero. This is the extended-heart Harada–Sai lemma with interval length two, after a common shift. The field is arbitrary. [Mochizuki and Plogmann, §3, Harada–Sai lemma](https://arxiv.org/abs/2505.16560v2)

If some indecomposable fails the descending chain condition, it has a proper subobject also failing it. Choose an indecomposable summand of that subobject failing it and repeat. This yields arbitrarily long chains of proper monomorphisms between indecomposables of bounded total ordinary cohomology. Each composite is a nonzero monomorphism, contradicting the lemma. The argument for the ascending chain condition uses a proper quotient that still fails that condition and then an indecomposable summand of the quotient. The epimorphisms again have nonzero composites and uniformly bounded dimensions. Thus the finite heart is a length category.

For every simple object S of the heart, a nonzero element of H⁰S gives an epimorphism Y→S. The finite-length object Y has only finitely many composition factors, so there are only finitely many simple isomorphism classes. There is at least one, since Y≠0. The bounded t-structure identifies K₀(D_fd(R)) with the free group on these simple classes, by the alternating sum of internal cohomology classes and the ordinary relations in the heart. If the rational Cartan matrix of A is nonsingular, the whole group maps to zero in the ordinary G₀(A), by the equality of composition multiplicities above.

## The two sides

Over a nonsingular rational Cartan matrix there is no nonzero ordinary finite local module on either side, by the same Euler tests. Any finite local Z with ordinary cohomology in [0,1] belongs to the heart. The bounds give internal support in [0,1]. In the triangle F₀→Z→F₁[−1] of its two internal heart objects, H¹F₁ is zero and H⁰F₁ is a quotient of H¹Z. Therefore F₁ is a finite ordinary local module and vanishes. The same reasoning works on each side whenever the corresponding ordinary local modules vanish. On bounded finite objects, k-duality interchanges the two local categories because it converts DA⊗ᴸ_A− into RHom_(Aᵒᵖ)(DA,−). The shifted dual Z↦DZ[−1] exchanges their [0,1] objects and gives an exact anti-equivalence of the finite hearts under the two ordinary vanishing conditions.

For a simple left heart object S any 0≠x∈H⁰S determines an epimorphism Y→S. Ordinary H¹ is right exact. Since H¹R→H¹Y is an isomorphism, evaluation gives (H¹R)x=H¹S. Under the finite duality every nonzero functional on H¹S likewise generates the full dual of H⁰S by the right action. These conclusions impose conditions on an actual nonzero localization with highest degree one. The vanishing of the ordinary G₀ image by itself is compatible with a nonzero finite heart.
