# Period ratios and Fitting decompositions in singular endomorphism rings

Date: 2026-12-06T18:53:23+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

Let S(A)=Dᵇ(mod A)/per(A), with its dg enhancement, for a finite-dimensional k-algebra A. Tensor products of stable categories below include the triangulated and idempotent-complete envelope. For split finite algebras A₁,…,Aₘ put A=⊗ᵢAᵢ. The relative quotient studied here is

    Q = Dᵇ(A) / thick{X₁⊠⋯⊠Xₘ : some Xᵢ is in per(Aᵢ)}.

Up to idempotent completion it is ⊗ᵢS(Aᵢ). Indeed exterior products satisfy derived Künneth and the external products of simple modules generate Dᵇ(A) since the factors are split. Tensoring the individual Verdier quotient functors then has the stated kernel by the universal property. “One perfect factor” here refers to the external generators. An example below distinguishes an alternative interpretation using restriction of arbitrary modules.

## A restriction on every finite ordinary target

For every object Y of S(B), with B any finite-dimensional algebra over any field, its degree-zero endomorphism algebra is a directed union of finite-dimensional subalgebras. More explicitly, choose a finite module M and an integer a with Y≅qM[a]. The stabilization theorem gives, compatibly with composition and the identity,

    End_{S(B)}(Y) ≅ colim_n stable End_B(Ωⁿ M).

The images of the stages are finite dimensional even when the transition maps have kernels. In particular every finite collection of endomorphisms, together with every composition of them, lies in one such image. This statement also holds for the endomorphism algebra of any finite direct sum of objects. [Keller–Vossieck's stabilization formula, as stated by Chen, §2, TeX lines 229–281](https://arxiv.org/abs/1104.4006v1)

It follows, independently of the choice of scalar field, that every element f of such an endomorphism ring satisfies fⁿ=fⁿ⁺¹g=gfⁿ⁺¹ for some n≥1 and g. Indeed in the unital finite-dimensional subalgebra containing f, use its minimal polynomial and the Chinese remainder theorem to obtain a polynomial g in f acting as the inverse of f on its invertible summand and as zero on its nilpotent summand. This ring property is called strong π-regularity. In particular an element that is a nonzerodivisor on both sides must be invertible. The stabilization theorem thus restricts multiplication even when the singular morphism spaces are infinite dimensional.

**Theorem.** Suppose an object in one factor S(Aᵢ) has a positive-degree homogeneous endomorphism whose every power is nonzero, and an object in another factor has such an endomorphism of negative degree. Suppose the remaining factors are nonzero. Then Q admits no additive fully faithful embedding in S(B) for any finite-dimensional ordinary algebra B, even over a different field. There is also no faithful k-linear functor to S(B) over k.

**Proof.** Let f,g have degrees p>0 and −q<0. Exterior tensor their respective q-th and p-th powers with identity maps on the other nonzero objects. This gives a degree-zero endomorphism t of a single exterior product, of nonzero factorwise multidegree u. Its powers lie in distinct multidegrees nu and remain nonzero by Künneth, with at most Koszul signs. Hence k[t] embeds in this object's degree-zero algebra. This alone excludes a faithful k-linear functor.

For the assertion about additive full faithfulness, all elements of the source endomorphism ring have finite multidegree support, since the tensor product of complexes uses direct sums. Both left and right multiplication by 1−t are injective. Indeed in each orbit of the degree lattice under translation by u, a nonzero finite string has a first nonzero component; multiplication by 1−t preserves that component. Further, (1−t)g=1 has no solution. In the orbit containing the identity, the components below degree zero must vanish successively, the degree-zero component must equal 1, and the ones at u,2u,… must equal t,t²,…. This contradicts finite support. Thus 1−t is a regular nonunit, contrary to the ring property above. Full faithfulness would identify the two endomorphism rings. ∎

Two nonzero periodic objects immediately satisfy the hypotheses. An isomorphism to a positive shift supplies positive and negative homogeneous units. For periodic objects in m factors one can take an even common multiple D of their periods and use m−1 independent ratios between their degree-D units. They commute because D is even, and their distinct monomials have distinct multidegrees. The external product therefore has a copy of the entire Laurent polynomial ring on m−1 variables in degree zero.

A weaker sufficient condition on each of two factors is a nonzero object X occurring as a direct summand of X[p] for some p≠0. The split injection and split projection in opposite degrees have nonzero powers by composing their shifts. Consequently any product of at least two nonzero singular categories of split radical-square-zero algebras has the same obstruction. Indeed, for such an algebra with nonzero singularity category the quiver has an oriented cycle. The syzygy of a simple is the sum of the simples at the endpoints of its outgoing arrows, with multiplicity. A simple on a length-p cycle is therefore a summand of its p-th syzygy, and is nonperfect because the same summand recurs indefinitely. This sufficient condition includes syzygies that grow and are never periodic.

## The fixed projective direction of the cyclic Frobenius algebra

For the rank-4h algebra A_h of the integral translation construction, number the vertices cyclically and let yᵢ=(0,1) in its arrow space Vᵢ. At every vertex the product of a following arrow u with yᵢ equals −u₀wᵢ. Hence A_h yᵢ has basis yᵢ,wᵢ, and the kernel of right multiplication by yᵢ from A_h eᵢ₊₁ to A_h eᵢ is exactly A_h yᵢ₊₁. The rank-two module Eᵢ=A_heᵢ/A_hyᵢ satisfies ΩEᵢ≅Eᵢ₊₁. This is a minimal resolution with a nonzero syzygy at every step. Consequently E₀ is nonzero and h-periodic in S(A_h) over every field. It is the fixed point at infinity of the projective unipotent return. The argument needs no infinite-order scalar and no restriction on characteristic. [Integral multiplication and the moving resolutions](2026-12-06-181747-an-integral-frobenius-algebra-whose-extensions-count-polynomial-solutions.md#translation-in-an-integral-frobenius-algebra)

Thus the entire relative product of two or more A_h factors has no full ordinary singular-category realization, even in characteristic zero. Over positive characteristic the moving-point modules are individually periodic too, so a tensor containing two such individual moving modules already encounters the same obstruction.

## What can be realized in characteristic zero

For an arbitrary finite A and enhanced subcategories Wⱼ having fully faithful embeddings in per(Eⱼ) for homologically smooth finite ordinary algebras Eⱼ, there is a fully faithful enhanced functor

    S(A)⊗W₁⊗⋯⊗Wₛ → S(A⊗E₁⊗⋯⊗Eₛ).

Full faithfulness of the tensor of the embeddings follows on exterior generators from the mapping tensor product over a field, and hence on cones and summands. The smooth-factor equivalence is S(A⊗E)≃S(A)⊗per(E). A finite projective bimodule resolution of the diagonal of E shows that Dᵇ(A⊗E) is generated by Dᵇ(A)⊠per(E), and the perfect part is generated by per(A)⊠per(E). The exact quotient gives the equivalence. [Smooth-factor tensor theorem](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md#why-every-enhanced-diagram-has-such-a-kernel)

In characteristic zero let W_h=thick{N_s:s∈k} in S(A_h), using the finite-slope modules of the translation resolution. There is an enhanced fully faithful embedding

    W_h → Dᵇ(coh ℙ¹) ≃ Dᵇ(mod K),

where K is the ordinary Kronecker algebra. Choose one representative s for each coset of ℤ⊂k. The other modules on that orbit are shifts, since ΩʰN_s≅N_{s+1}. Distinct representatives have acyclic mutual singular Homs by the complete resolution. Each singular endomorphism dg algebra is formal on a degree-one generator with square zero, as proved in the translation note. The skyscraper k(s) at the rational point s has exactly the same formal dg endomorphism algebra and vanishing mutual Homs between distinct points. Formality on each object follows from a strictly unital minimal model with cohomology only in degrees zero and one, one-dimensional in each: an operation on positive-degree inputs would land in degree two. To assemble all representatives, compare each full dg subcategory with the disjoint union of its individual endomorphism dg algebras. The maps from the latter into the former are quasi-equivalences, because the omitted cross-morphism complexes are acyclic. Passing to their idempotent-complete triangulated envelopes gives the claimed embedding. The choice of orbit representatives is part of this construction. [Formal co-point Homs and syzygy orbits](2026-12-06-181747-an-integral-frobenius-algebra-whose-extensions-count-polynomial-solutions.md#translation-in-an-integral-frobenius-algebra)

It follows that one entire S(A), including one entire cyclic Frobenius singularity category, may be tensored with any number of moving-point subcategories and embedded into the usual S(A⊗K^{⊗s}). With two whole cyclic Frobenius factors the fixed-slope modules obstruct an embedding.

If every coordinate is restricted to W_h, there is a further realization inside the usual S(⊗A_h) itself. On a pair N_s,N_t of chosen orbit representatives, the ordinary-to-singular comparison is an equivalence in every degree: on the diagonal by the complete calculation, and between different orbits because both complexes are acyclic. Hence the perfect-factorization complex RHom_{A_h}(N_s,A_h)⊗ᴸ_{A_h}N_t is acyclic for every such pair. Over the Frobenius product, the corresponding perfect-factorization complex is their external tensor, by Künneth and the concentration of the regular duals in degree zero. It too is acyclic. On exterior products of these orbit representatives both the usual singular quotient and the relative tensor quotient therefore preserve their ordinary mapping complexes. The same holds on the thick subcategory they generate. This realizes the entire all-moving subcategory in the two quotients through their common ordinary lifts. It does not require a comparison functor from the whole relative quotient to the whole usual one. [The factorization argument on the Frobenius product](2026-12-06-181747-arithmetic-regular-extensions-of-one-dimensional-self-orthogonal-modules.md#the-translation-example)

## Distinguishing external generators from restriction-perfect modules

In characteristic two let A=k[x,y]/(x²,y²), the tensor product of two dual-number algebras. The module M=A/(x+y) is free upon restriction to either coordinate algebra. Nevertheless its image in the tensor of the two stable categories is nonzero. The sequence k→M→k gives the degree-one extension class ξ+η, since both x and y take a top generator to the same bottom generator. In the tensor stable category the exterior simple k⊠k has graded endomorphism ring k[ξ^{±1},η^{±1}]. Each factor follows from its one-periodic resolution and one-dimensional stable endomorphism space, and the tensor signs are trivial in characteristic two. The element ξ+η is not invertible: it is ξ times 1+η/ξ in the degree-zero Laurent ring. Thus the cone of the corresponding map is nonzero. A quotient killing every module perfect after restriction would also kill M and therefore differs from the external-generator quotient used in the theorem.
