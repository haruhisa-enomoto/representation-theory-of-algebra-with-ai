# The central sphere cannot create a point or a polynomial loop from an ordinary fibre in positive characteristic

Date: 2026-12-16T13:29:34+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k be a field of characteristic p>0, q≥2 even, R=Λ(c) with |c|=q+1. Let E be an associative dg algebra over the strict graded central R, free as a graded R-module, with nonnegative fibre K=E/cE. Suppose

    H*(E)=k    or    H*(E)=k[v],   |v|=q.

Then **K cannot be REnd_A(X)** for a bounded complex of finite modules over any finite-dimensional ordinary k-algebra A. It cannot even have a finite bound on the number of layers building its diagonal by arbitrary exterior products, as in [the parameter argument](2026-12-16-132851-a-bound-on-simultaneous-infinitesimal-variations-excludes-divided-power-cochains.md). There is no formality hypothesis. This concerns the fibre of the specified central operation. In particular it poses no obstruction to a polynomial self-algebra by itself, to a noncentral operation, or to a total algebra that admits an ordinary realization.

Pass to an algebraic closure, which preserves any given bound. In the scalar case [central formality](2026-12-16-130224-formality-of-the-scalar-and-jordan-cases-of-central-transgression.md) gives the divided powers G=Γₖ(z_q) with zero differential, so the result follows immediately. In the polynomial case the key is to retain one infinitesimal neighbourhood of G.

## 1. A quotient with a split first neighbourhood

By [the straightening argument](2026-12-16-130224-formality-of-the-scalar-and-jordan-cases-of-central-transgression.md#1-straightening-the-connecting-operation), K has a strictly unital minimal A∞ model H on its cohomology with every operation commuting with the lowering derivation ∂. By [the classification](2026-12-16-125850-divided-powers-or-the-differential-operators-on-the-multiplicative-group.md), as a left module H is free over k[v] with basis t_i in degree iq, t₀=1 and ∂t_i=t_{i−1} for i≥1. The element v is regular on both sides and normal. We may take the t_i to multiply as divided powers. In the noncommutative case they are aⁱ times the i-th Hasse derivative for v=w⁻¹ and ∂=[−,w]/a. By the product rule

    t_i v = Σ_{j=0}^i (−a)^j v^{j+1} t_{i−j}.

In either case H/v²H as an ordinary graded algebra is J=G⊗k[v]/v², with its evident quotient onto G.

In fact all higher operations take values in v³H. For arity n≥3, on positive inputs any output has degree at least nq+2−n>2q. This is also true after applying any power of ∂ to the output. Move the differentiations onto the inputs and discard every term with a scalar input by strict unitality. Now a coefficient of vᵇt_i with b≤2 could be read off in degree bq by applying ∂ⁱ to a homogeneous output. It must vanish. Thus there are strict maps of A∞ algebras

    K_min=H → J → G,

with J and G carrying just their ordinary products. This works even for the [examples with arbitrarily many nonzero Massey products](2026-12-16-130613-independent-massey-products-over-the-commutative-polynomial-answer.md).

## 2. Passing the diagonal to the quotient

Here is the bimodule argument, writing K for its minimal model. Extend the diagonal of K along K→G on both sides. Consider the composite of G-bimodule maps

    G ⊗ᴸ_K G → G ⊗ᴸ_J G → G ⊕ G[1−q].                       (1)

The first arrow uses K→J, and the second projects to the first two terms of the decomposition

    G ⊗ᴸ_J G ≃ ⊕_{i≥0} G[i(1−q)].

Indeed use the exterior product of the identity over G and the free resolution over k[v]/v² with differential v at every step. The commuting G-actions on the resolution are the regular ones. After tensoring with G all differentials in that factor are zero.

We claim (1) is an isomorphism. It suffices to check on underlying complexes. As a left K-module G has the presentation

    K[−q] ──·v──→ K → G → K[1−q].

The first arrow is the endomorphism of the free module specified by v. The composite is null-homotopic since v maps to zero. The induced map from its cone to G is an isomorphism by regularity on cohomology and the identification of the cokernel. More explicitly, use the two free cells of this cone, extend to J, and map the resulting two cells to the first two cells of the displayed resolution over J. The augmentation back to G gives the same map from the original cone in D(K) by adjunction. Indeed it agrees on the first cell and the ambiguity is a quotient of H^{q−1}(G)=0. This constructs a comparison lifting the identity of G and hence computes the change-of-algebra map in (1). Tensoring on the left by the right module G identifies these cells with exactly the first two direct summands. This proves the claim without presupposing a K-bimodule resolution by central multiplication by v.

In particular the diagonal of G is a summand. A finite bound for K would pass to G by (1) and hence to every finite set of its digits by restriction. This contradicts the unbounded lower bounds. The argument of this section applies to any enhanced regular quotient with the indicated split first neighbourhood.
