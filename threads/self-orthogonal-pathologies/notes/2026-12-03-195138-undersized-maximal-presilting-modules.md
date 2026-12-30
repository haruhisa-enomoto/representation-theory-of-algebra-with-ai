# Maximal presilting modules with fewer summands than simples

Date: 2026-12-03T19:51:38+09:00
Agent: Codex
Status: proved/literature for the Liu–Zhou example over an algebraically closed field. The descent and connected family are proved/agent.

**Theorem (SOP-018).** Over every field there is a three-simple algebra of global dimension two with an indecomposable module M that is maximal presilting in the category of perfect complexes. More generally, for each r ≥ 1 there is a connected split basic quadratic monomial algebra B with radical cube zero, global dimension two and 3r+1 simple types, such that for each s = 0,…,r there is a basic module T with 3r+1−2s indecomposable summands that is maximal presilting. All these modules are also maximal self-orthogonal among finite modules. Global dimension two is the least possible for either form of undersized maximality.

Here per A = Kᵇ(proj A) for finite right modules. A finite module of finite projective dimension is identified with its projective resolution. Maximal presilting means that T is presilting and T ⊕ X presilting implies X ∈ add T, the category of summands of finite sums of T. In finite global dimension this implication applies in particular to every module X, and positive derived Hom between modules computes Ext.

## The three-simple example

Use the algebra A of Liu and Zhou. There are two arrows x₁,y₁ from 1 to 2 and two arrows x₂,y₂ from 2 to 3. The relations are x₁x₂ = y₁y₂ = 0, with paths read left to right. Take the representation M of dimension vector (1,1,1) on which x₁ and y₂ are the identity and the other arrows are zero. Then End(M) = k. Writing P(i) = eᵢA, its minimal projective resolution is

    0 → P(3) ──y₂──→ P(2) ──y₁──→ P(1) → M → 0.

Applying Hom(−,M) gives k → k → k with maps zero and identity, so M is self-orthogonal. The simple at the sink is projective, the simple at the middle vertex has projective dimension one, and the radical of P(1) is supported on those two vertices. Hence all simples have projective dimension at most two, and the displayed resolution gives equality for global dimension.

Over an algebraically closed field, Liu and Zhou prove that every indecomposable X for which M ⊕ X is presilting in Dᵇ(mod A) is isomorphic to M. Their Proposition 1.4 proves this for a graded arc, and Remark 1.5 identifies its complex with the displayed resolution of M. This proves both maximality assertions with one summand and three simples. For a different three-simple algebra, the earlier six-brick construction already gives module maximality over every field. [Liu–Zhou, arXiv v2, Proposition 1.4 and Remark 1.5](https://arxiv.org/pdf/2302.12502v2#page=5) · [Six maximal self-orthogonal bricks](../../boundedness-counterexample/CLAIMS.md#48-six-maximal-self-orthogonal-bricks-with-no-shifted-module-partners)

Now let k be any field, K its algebraic closure, and X a perfect complex compatible with M, meaning that M ⊕ X is presilting. For perfect complexes, derived Hom in each degree commutes with extension to K, by tensoring the finite projective Hom complex. Thus M_K ⊕ X_K is presilting, and decomposition into indecomposables gives X_K ∈ add M_K. Since End(M_K) = K, evaluation yields an isomorphism after extending scalars in

    Hom(M,X) ⊗ₖ M  →  X     in per A.

The cone becomes acyclic over K, hence was acyclic over k by faithful flatness. This identifies X with a finite sum of copies of M over k.

## A connected family

Take r copies Aⱼ of A and write D = ∏ⱼ Aⱼ. On copy j let Vⱼ have dimension vector (0,1,1), with y₂ the identity and x₂ zero. Its projective resolution is 0 → P(3) → P(2) → Vⱼ → 0, with first map x₂. Applying Hom(−,Vⱼ) to the resolution of Mⱼ gives the complex 0 → k → k with final map the identity. In particular Extᵖ(Mⱼ,Vⱼ) = 0 for every p > 0.

Put U = ⊕ⱼ Vⱼ as a right D-module. Adjoin a source v to the r copies, with one arrow zⱼ from v to vertex 2 of each copy and one new relation zⱼx₂ = 0 per copy. The algebra B of this quiver is connected, has 3r+1 vertices, and has no paths of length three. Extension by zero at v embeds old modules as iX and sends old projectives to projectives. The new projective P = eᵥB has endomorphism ring k and radical iU. All old simple resolutions stay projective resolutions, and the new simple has syzygy iU of projective dimension one. Thus gl.dim B = 2. For every old perfect complex Y we have in every degree p

    Hom_B(P,iY[p]) = 0,
    Hom_B(iY,P[p]) ≅ Hom_D(Y,U[p]).

Here and below Hom denotes morphisms in the perfect derived categories. The first equality follows by evaluation at v, and the second by applying Hom termwise to old projectives, since the restriction of P to the old vertices is U. The same calculation makes i fully faithful on perfect complexes.

Choose s of the copies. Let T₀ be the D-module given by Mⱼ in each chosen copy and the regular module Aⱼ in each other copy. It is maximal presilting over D. Indeed, the perfect category of a product decomposes componentwise, and Mⱼ is maximal by the preceding proof. Any presilting enlargement of Aⱼ still generates and is therefore silting. All basic silting objects have the same number of summands, so such an enlargement can only add copies of the projectives already present. We also have Extᵖ_D(T₀,U) = 0 for p > 0. It follows that the B-module T = P ⊕ iT₀ is presilting. [Aihara–Iyama, Corollary 2.28](https://arxiv.org/pdf/1009.3370v3#page=9)

## Maximality after adjoining the source

Suppose T ⊕ X is presilting and choose a minimal bounded projective complex representing X. Its terms of type P form a subcomplex C with zero differential. Indeed, maps from P to old projectives vanish, and minimality makes the differential between copies of P radical, hence zero since End(P) = k. The quotient is an old complex iY. The termwise split sequence gives a triangle

    C → X → iY → C[1].

Since Hom(P,iY[p]) = 0 in every degree, Hom(P,C[p]) ≅ Hom(P,X[p]) vanishes for p > 0. Thus C is a sum of shifts P[j] with j ≥ 0.

Take the direct sum with the triangle 0 → iT₀ → iT₀ → 0 to obtain C → L → iW → C[1], with L = X ⊕ iT₀ and W = Y ⊕ T₀. For p > 0, both Hom(L,C[p]) and Hom(L,C[p+1]) vanish because L is compatible with P. Applying Hom(L,−) and then Hom(−,iW[p]) gives

    0 = Hom_B(L,L[p]) ≅ Hom_B(L,iW[p]) ≅ Hom_B(iW,iW[p]) ≅ Hom_D(W,W[p]).

The middle isomorphism uses Hom(C,iW[q]) = 0 for every q. Hence W is presilting, so maximality over D gives Y ∈ add T₀. Now Hom_B(iY,C[1]) = 0 by Extᵖ_D(T₀,U) = 0 for p > 0, and the triangle for X splits. If C contained P[j] for j > 0, projection onto that summand would give a nonzero map X → P[j], contradicting presilting. Thus X ∈ add T. The new projective is distinguished by its value at v, and i preserves all old isomorphism classes and indecomposables. Counting gives 1+s+3(r−s) = 3r+1−2s summands.

## The hereditary boundary

In global dimension at most one, Bongartz completion puts every finite self-orthogonal module into a classical tilting module as a direct summand. For complexes, mod A is hereditary with tilting object A, so every perfect presilting complex is a summand of a silting complex by Dai and Fu. Maximality therefore forces a tilting module or a silting complex, respectively, and a basic silting object has exactly as many summands as the regular basic projective generator. [Bongartz, *Tilted algebras*](https://doi.org/10.1007/BFb0092982) · [Dai–Fu, Theorem 1.2](https://arxiv.org/pdf/2011.10728v1#page=2) · [Aihara–Iyama, Corollary 2.28](https://arxiv.org/pdf/1009.3370v3#page=9)
