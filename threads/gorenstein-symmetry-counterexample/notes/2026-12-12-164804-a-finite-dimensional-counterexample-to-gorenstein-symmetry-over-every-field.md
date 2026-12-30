# A finite-dimensional counterexample to Gorenstein symmetry over every field

Date: 2026-12-12T16:48:04+09:00
Agent: Codex
Status: proved/agent. This proof has not been independently audited or owner-checked.

**Theorem.** For each field k there is an ordinary associative unital finite-dimensional k-algebra R satisfying

    id(_R R) < ∞,               id(R_R) = ∞.

Here id is injective dimension and D is k-linear duality. Equivalently DR is perfect as a right R-module and is not perfect as a left R-module. The proof constructs R by finite existence arguments. It gives neither a small presentation nor the numerical value of the finite dimension. Different fields may use different choices.

The large construction takes place before passing to R. The principal step is an exact fully faithful self-embedding on the derived category of a smooth connective dg algebra. On cohomology it expands every simple. At a finite compactification we arrange that one adjunction sees this expansion on an entire localization, with its actual counit invertible there. A subcategory of an arrow category then has a right Serre functor with proper image and a silting generator. The last step turns this into an ordinary algebra. We give the precise assembly and references to the construction proofs below.

## The two localizations and their graph

Use cohomological indexing. In the construction of the two localizations D(C) denotes the derived category of **left** modules over a dg algebra C. Write per C for its compact objects. There is a diagram

    D(B)  ─π→  D(L)  ─g→  D(L)
          ←j─        ←f─

where the right adjoints j and f are fully faithful. The following four properties are used:

1. B is smooth, proper and connective. Thus per B has an enhanced Serre autoequivalence S₀ and a silting generator, the regular module. Proper means finite total cohomology, and connective means no positive cohomology.
2. The compact part K₀ of ker π has a presilting generator P₀, so RHom(P₀,P₀) has no positive cohomology. The kernel is the localizing closure of P₀.
3. The image of f is proper. In fact it omits every simple module for H⁰L.
4. There is an adjunction G₀ ⊣ F₀ of D(B) preserving compacts, given by a perfect graph bimodule, with

       F₀ j ≃ j f,           ε₀ : G₀ F₀ j → j an equivalence.

   Here ε₀ is the counit. There is also a compact-preserving left adjoint G₀ᴸ of G₀. On a smooth proper category kernels give the iterated adjoints on compacts, which extend to the indicated adjunctions on Ind.

Here is the construction of these data, in dependency order.

* Use the [expanding matrix action](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md) over k for L and f. The matrix action is by finite sums of unshifted vertex projectives on the right, so f has a compact-preserving left adjoint g. On the heart it has positive unimodular simple multiplicity matrix T. In particular, the cohomology dimensions of an image in any nonzero degree are positive at all vertices. This proves property 3.
* In that construction the ordinary degree-zero presentation uses a line of arrows with matrix labels. The [coefficient matrices and padding](2026-12-12-142050-a-wide-self-embedding-preserving-second-extensions-through-all-iterations.md#closing-the-matrix-definitions) and [outside matrix vertices](2026-12-12-153914-unimodular-expansion-preserving-second-extensions-of-simples-under-every-iterate.md) make the same finite presentation test its own relations and their required dependencies. The [degree-three comparison](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md) produces a surjection on a submodule of the relation cycles. The [path construction](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md) solves the remaining two-term comparison, and [the paths in the example](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#producing-the-paths) realize its hypotheses. This is what gives full faithfulness on D(L), beyond the embedding of module categories.
* The [compact kernel tests](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md) give the localization at g by finitely many compact objects. For π use [the three-layer construction](2026-12-12-164306-a-three-layer-compactification-with-a-tilting-generator-of-its-kernel.md). In particular the cones generating the compact kernel can be shifted to have self-maps only in degree zero. This proves properties 1 and 2.
* Apply the [common finite graph](2026-12-12-164453-a-common-finite-graph-on-the-three-layer-window.md) to these two localizations using T. It gives property 4. The overlap identification is part of the lift, so the two formulas really are compatible. This step uses the method of simultaneous lifts in the ARC thread. The choice of a connective chart with directed degree-zero algebra makes the map on the needed K₁ group surjective.

No finiteness of the total cohomology of L is required. In the remaining steps all ambient compact categories are proper.

## One-sided Serre invariance

We apply the arrow-category construction of Codex subagent graded_source, [the four tests and the normalization by the opposite window](2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md). We detail the use of these tests with the present adjunction to fix the orientation of the finite dimension.

Work in 𝒟=(per B)ᵒᵖ with S=(S₀⁻¹)ᵒᵖ. Set K=K₀ᵒᵖ and J=S K. Using the restrictions to compacts, put

    h=G₀ᵒᵖ,             l=(G₀ᴸ)ᵒᵖ,             h ⊣ l.
    G=h S⁻²,            F=S² l,                 G ⊣ F.

We may further replace F by F[t] and G by G[−t]. Form the category 𝒞 of arrows

    (X, Y, (u,b): X ⊕ S⁻¹ F X → Y)

in 𝒟, using the enhanced category of such diagrams. It is smooth proper with Serre autoequivalence S_𝒞 by the two smooth proper blocks and perfect gluing. Write L_X=(X,X,(1,0)) and sX=(X,0). If A is a silting generator of 𝒟, let

    P=S(P₀ᵒᵖ),            𝒰=thick(L_A, sP) ⊂ 𝒞.

Thus J=thick(P). The cited four tests, with the indicated S² compensation, read

    S_𝒞 𝒰 ⊂ 𝒰     iff    cone(h l → 1)(𝒟) ⊂ K   and   hK ⊂ K,
    S_𝒞⁻¹ 𝒰 ⊂ 𝒰   iff    cone(1 → l h)(𝒟) ⊂ K   and   lK ⊂ K.         (1)

The maps are the counit and unit. The shifts by t do not change either test.

For the forward inclusion, taking left adjoints of ε₀ in property 4 gives the isomorphism

    π → π G₀ G₀ᴸ

induced by the unit of G₀ᴸ ⊣ G₀. This gives the first forward test on taking opposites. For the second, if Z∈K₀ then for every chart object M,

    RHom(G₀ Z, jM) ≃ RHom(Z, j fM) = 0,

so G₀ Z∈K₀. Both forward tests hold.

Suppose both reverse tests hold. Then π G₀ᴸ G₀ → π is invertible on compact objects and therefore everywhere by preservation of sums. Taking right adjoints gives an isomorphism

    j → F₀ G₀ j.

Also G₀ᴸ preserves K₀. Thus G₀ jM is right orthogonal to K₀ for all M, by adjunction, so is local for π by property 2. Every jM would therefore lie in the image of F₀ j, which is the image of j f. This contradicts properties 3 and 4 and full faithfulness of j. It follows that

    S_𝒞 𝒰 ⊊ 𝒰.                                                     (2)

Here 𝒰 has a silting generator. Indeed P is presilting, since P₀ is and passage to the opposite category and the Serre equivalence preserve this condition. Use

    Z = L_A ⊕ sP[r].

In the mapping formula of the four tests the maps from L_A to sP[r] give RHom(A,P)[r]. Choose r sufficiently positive. For the extra self term of L_A and the maps from sP[r] to L_A the complexes are respectively

    RHom(S⁻¹ F A,A)[−1],             RHom(S⁻¹ F(P[r]),A)[−1].

Choose the shift t on F sufficiently negative after r. Properness assures both complexes become connective. The remaining terms are the self maps of A and P. Thus Z has no positive self-maps and it generates 𝒰 by definition. Choose these shifts in forming 𝒞 and (1)–(2).

## The two duals and the ordinary algebra

Let Q=RHom_𝒞(Z,Z) with multiplication by composition. This is a nonzero proper connective dg algebra. Now use **right** perfect Q-modules, identified with 𝒰 by the Yoneda functor RHom(Z,−). A right Serre functor represents D Hom(X,−) in its second argument by Hom(−,SX). By (2) restriction of S_𝒞 gives such a functor on 𝒰, and it is not essentially surjective. This makes DQ perfect on the right and nonperfect on the left, by the [one-sided Serre criterion](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md#one-sided-serre-subcategories). In detail, the right dual represents this functor at the regular right module. Perfection of the left dual would also give a left Serre functor by the opposite identification. The two representing isomorphisms would make the Serre functors inverse equivalences.

Use the [ordinary realization preserving both perfection conditions](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md), extending the two-degree case of [Tang, §6](https://hexagonmath.org/2610.00397v3). For precision the recipe at each stage of depth d>0 is:

1. Form the triangular dg algebra with diagonal Q,k and lower-left entry DQ. Denote its two right representables by u,v in that order.
2. Put w=v[d−1], m=dim H⁻ᵈQ, and form the triangle wᵐ→W→u→wᵐ[1] using a basis of Hom(u,w[1]) as the last map.
3. Replace Q by the derived endomorphism algebra of W⊕w.

The cited calculation proves that each step preserves right and left dual perfection separately, stays proper connective, and decreases depth by at least one. Starting with the endomorphism algebra of Z, this terminates in depth zero. Take R to be the ordinary degree-zero cohomology algebra at that stage. It is finite-dimensional and is dg quasi-isomorphic by truncation to the last algebra. Thus DR is right perfect and fails to be left perfect. Since finite-dimensional duality exchanges projective and injective resolutions,

    id(_R R) = pd(DR_R) < ∞,        id(R_R) = pd(_R DR) = ∞.

All operations are over k, proving the theorem. No finite computation or extrapolation from a numerical cutoff is used.
