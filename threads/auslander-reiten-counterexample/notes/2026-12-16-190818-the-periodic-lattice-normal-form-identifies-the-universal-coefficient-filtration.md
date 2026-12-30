# Periodic lattice actions and their entire change-of-coefficients spectral sequence

Date: 2026-12-16T19:08:18+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In [the polynomial lattice calculation](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md) the modules over k[u] carried trivial lattice action on their cohomology line. Here we start with a **periodic** object given only over k[u,u⁻¹]. There is no need for a lift to k[u] as input. More importantly the normal form controls the change-of-coefficients filtration, not just its abutment.

Let L be a free abelian group of rank d, S=k[L] for any commutative ring k and R=k[u,u⁻¹], |u|=−2 cohomologically. Put E=Λ Hom(L,k). Use the coordinates gᵢ of a lattice basis, dual eᵢ, and θᵢ of degree −1 on the Koszul resolution. A periodic complex here is a dg S⊗R-module. Suppose the cohomology of C is R, with trivial L-action. We can make a uniform shift first if this holds up to shift.

## 1. The Laurent normal form

There is a **unique** F=Σ_{j≥1} uʲ F_{2j+1} with F_{2j+1}∈E^{2j+1} such that C is derived isomorphic to

    P_F = ( S⊗R⊗Λ(θ),      Σ_i (gᵢ−1) ιᵢ + F(ι) ),                          (1)

where ιᵢ is contraction in θᵢ. In particular all objects in question come by periodicizing the polynomial model. Their tensor product over R with diagonal action and their restriction along lattice homomorphisms obey exactly the same laws as in the polynomial case. Thus for the tree change of coordinates A from that calculation the parameter a=A⁻¹F transforms by ordinary pullback of alternating forms and adds under tensor products.

**Proof of existence.** Construct a map ψ:P_F→C first on the basis vector 1, by a cycle generating cohomology in degree zero. Proceed by increasing θ-degree m. With the still undetermined higher F components set to zero, the required image of the differential of each word of length m is a cycle, since all previous identities hold and the tentative differential squares to zero. Its class lies in H^{1−m}(C). For m=1 it vanishes by the trivial action of L, and for even m it vanishes by parity. For m=2j+1≥3 it is a multiple of uʲ times the chosen generator. On precisely these words the term uʲ F_{2j+1}(ι) can correct all those classes independently, since the contraction pairing in degree m sends the corresponding dual monomials to ±1. This leaves all shorter words unchanged. Choose the correction canceling the classes and fill the resulting boundaries to extend ψ. This finite induction handles every word. The map is a quasi-isomorphism since the class of 1 generates the cohomology R of (1), as proved by first forming its polynomial version.

**Uniqueness.** The comparison on maps between normal forms in [§2 of the polynomial proof](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md#2-normal-forms-and-maps) localizes, since the source has finitely many cells. Thus an isomorphism is represented by an exterior expression acting by contractions, killed on multiplying by the difference of the two F's. Its degree-zero scalar term must be a unit, since evaluation on 1 gives the map of cohomology lines. Nilpotence of the positive exterior degrees proves the difference zero. Tensor and restriction commute with inverting u. There is no need to complete by powers of an invertible element.

These comparisons are also compatible with changing k when C is termwise k-free and the given quasi-isomorphism survives base change. In particular this holds from ℤ to any k for the termwise free C used below. The acyclic cone is termwise free over ℤ and split exact there, since every subgroup of a free abelian group is free.

## 2. The filtration

Consider the universal coefficient spectral sequence

    Tor^S_i( k,H^*(C) )     ⇒     H^*( k ⊗ᴸ_S C ).

Use the Koszul resolution P of k as a right S-module in the derived tensor, filtered by length i. It is bounded, so all calculations in a given total degree have finite filtration, even when C is unbounded. This is the usual universal coefficient sequence: any projective resolution gives the same spectral sequence from the Tor page by filtered comparison. When each term of C is S-flat the augmentation P⊗_S C→k⊗_S C is a quasi-isomorphism by the bounded length of the resolution.

The **whole** spectral sequence from its Tor page is that of

    ( R⊗Λ(θ),               F(ι) ),                                          (2)

filtered by θ-degree ≤i. In particular if F=A(u a₃), the spectral sequence is the exterior filtration of the extended cup complex for a₃, up to the harmless sign conventions described below.

To prove this, replace C with (1) by ψ in P⊗_S C. The resulting comparison is an isomorphism after taking cohomology of the individual length terms because the terms of P are free. Write η for the exterior letters of P, θ for those of (1). Order them so the total differential on the common exterior algebra is

    Σ_i (gᵢ−1)(ι_{θᵢ}+ι_{ηᵢ}) + F(ι_θ).

Map (2) into this tensor product by substituting θᵢ−ηᵢ for θᵢ. The linear contractions cancel on every substituted expression. Each remaining contraction acts there as the original one. This is a filtered chain map, since the η-length is at most the original length. On the terms of exact filtration degree i it gives (−1)^i times the corresponding η word times 1 in (1), a generator on cohomology. Consequently this comparison too is an isomorphism from the first cohomology page. In particular the filtration preserved is the **original** one used in the derived change of coefficients. Existence of an abstract isomorphism of the abutments would not give this conclusion.

We use cohomological degrees so θ-length is negative cohomological degree on basis elements. In homological indexing θ has degree 1 and multiplication by u has degree 2. For a degree 2j+1 exterior functional the product of contractions in the displayed order differs from applying the first contraction first by (−1)^j. The latter is the usual cap operation dual to left multiplication. Thus the difference for all terms can be absorbed by changing the sign of u. Replacing a cubic a₃ by −a₃ also multiplies its j-th insertion power by (−1)^j. Neither operation changes whether a page differential vanishes or the ranks, or the Laurent module isomorphism types up to grading shift: an invertible degree-two variable identifies each parity with the Laurent extension of a single group. The comparisons here retain the filtration as well.
