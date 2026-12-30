# Rigid families in quiver diagrams and finite bounds for three-dimensional grids

Date: 2026-12-04T08:19:40+09:00
Agent: Codex
Status: proved/agent

Let Q be a finite acyclic quiver. Put a finite-dimensional algebra Bᵥ at each vertex and an additive tensor functor Fₐ from finite right Bᵥ-modules to finite right B𝓌-modules at each arrow a from v to w. A diagram consists of vertex modules Xᵥ and maps FₐXᵥ → X𝓌. There are no relations between paths of Q in addition to those imposed by the coefficient bimodules. These are the modules over the corresponding finite-dimensional tensor algebra. In particular a single arrow allows an arbitrary triangular matrix algebra with two diagonal blocks.

**Theorem.** Suppose the Bᵥ are representation-finite, with bᵥ indecomposable module types. Every family of pairwise Ext¹-orthogonal indecomposable diagrams, including Ext¹ from each member to itself, has at most Σᵥ bᵥ isomorphism classes. The result holds over every field, in arbitrary global dimension.

More locally, choose finite modules Gᵥ at the vertices. The bound Σᵥ |Gᵥ| applies to any such family in which Xᵥ belongs to add Gᵥ for every member and FₐXᵥ belongs to add G𝓌 for every arrow. Thus an infinite rigid family must use infinitely many indecomposable types among its vertex restrictions. Indeed, finitely many types among the restrictions also have only finitely many indecomposable types among their images under the finitely many arrow functors.

## The relative projective presentation

Write LᵥU for the induced diagram at v. Its entry at w is the direct sum of FₚU over paths p from v to w, including the identity path. The arrow maps are the inclusions of the appropriate path summands. Evaluation at v is right adjoint to Lᵥ. Give diagrams the exact structure of short exact sequences split at each vertex. Every LᵥU is projective in this exact structure by adjunction. Every diagram X has the presentation

    0 → ⊕_{a:v→w} L𝓌(FₐXᵥ) → ⊕ᵥ LᵥXᵥ → X → 0.

The last map applies the structure map along each path. In the first map the summand indexed by a followed by a path p contributes the identity in the summand indexed by their concatenation and minus the map induced by Xₐ in the summand indexed by p. At any fixed output vertex, the nonempty paths index both the source and the nonidentity-path summands of the middle term. The identity contributions there have coefficient one and the other contributions shorten the path. Ordering by length proves split injectivity at that vertex, and the remaining identity-path term maps identically to the output entry of X. This argument also covers nonflat coefficient bimodules.

Write Pₓ for the resulting two-term complex and G for ⊕ᵥ LᵥGᵥ. Both terms of Pₓ belong to add G under the local hypotheses. The relative projective presentation gives

    Hom_K(Pₓ,Pᵧ)    ≅ Hom(X,Y),
    Hom_K(Pₓ,Pᵧ[1]) ≅ Ext¹_vertex-split(X,Y).

Here K is the homotopy category of complexes of diagrams. For the first isomorphism, a diagram map lifts along the two presentations by relative projectivity, and two lifts of the same map differ by a homotopy. For the second, maps from the degree −1 term of Pₓ to Y compute relative extensions by pushout, modulo maps extending to degree zero. Relative projectivity lifts these maps to the degree-zero term of Pᵧ, and any two lifts differ by a map through its kernel. These are precisely the two homotopy terms. The relative Ext¹ injects into ordinary Ext¹, since any ordinary splitting of a diagram extension also splits it in the vertexwise split exact structure.

For a finite sum X from the family, Pₓ is therefore a two-term presilting object in the bounded homotopy category of add G. Full faithfulness preserves its number of indecomposable types. The equivalence of add G with the projectives of End(G) and the two-term presilting summand bound give |X| ≤ |G| ≤ Σᵥ |Gᵥ|. The latter inequality holds because induction at a vertex is fully faithful by acyclicity and the adjunction. Applying the finite bound to finite subsets proves the assertion for arbitrary families. [Presilting summand bound over every field](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms)

## Derived equivalence classes of grids

Write Hₛ for the path algebra of the equioriented line with s vertices. For l,m,t ≥ 2 put h=lm and d=m+1. The three-dimensional grid Hₗ⊗Hₘ⊗Hₜ has a derived-equivalent representative C = (Hₕ/radᵈ Hₕ)⊗Hₜ. Indeed, Ladkani proves the equivalence on the first two factors over any field. Tensor a tilting complex inducing it with the regular Hₜ-module. Its Hom complex is the original Hom complex tensored with Hₜ, and it generates all elementary tensor projectives. Both grid and representative have finite global dimension since their basic quivers are acyclic. [Ladkani, *On derived equivalences of lines, rectangles and triangles*, arXiv:0911.5137v3, local `tensor.tex` lines 405–407, 438–444 and 1497–1563](https://arxiv.org/abs/0911.5137v3)

The indecomposables of Hₕ/radᵈ Hₕ are the intervals of lengths 1 through d. This follows from the interval decomposition of line representations: a direct sum is annihilated by radᵈ exactly when each interval has length at most d. There are hd−d(d−1)/2 intervals, since d≤h. Applying the theorem to the line with t vertices gives

    lmt ≤ so(C) ≤ t [hd − d(d−1)/2].

The regular module gives the lower bound. Hence *every* such derived class has a module category in which the sizes of rigid families are uniformly bounded. If another representative has an infinite self-orthogonal family, the existence of that family changes under derived equivalence in finite global dimension. If C itself has an oversized self-orthogonal module, its finite supremum is attained by a maximal oversized module, giving both a finite intermediate value and a finite maximal family. These implications do not assume either witness exists.

## Special biserial algebras

Over an algebraically closed field Erdmann, Holm, Iyama and Schröer prove that every special biserial algebra has representation dimension at most three, including every string algebra. Choose a finite generator-cogenerator V with gl.dim End(V)≤3. For any finite module X, Hom(V,X) has projective dimension at most one over End(V), by applying Hom(V,−) to an injective copresentation. Its first self-Ext injects into the first self-Ext of X, and the functor preserves indecomposables and isomorphism classes. Consequently |V| bounds every pairwise Ext¹-orthogonal family of distinct indecomposables. The general generator theorem and its proof belong to the Auslander questions thread. [Erdmann–Holm–Iyama–Schröer, *Radical embeddings and representation dimension*, arXiv:math/0210362v1, local `arxiv-source.tex` lines 219–223, 898–919 and 958–975](https://arxiv.org/abs/math/0210362v1) · [Generator bound for rigid families](../../auslander-questions/notes/2026-09-12-021219-representation-dimension-three-bounds-rigid-families.md)

Thus the infinite-family part of SOP-008 has a negative existence answer for all special biserial and string algebras. Their sharp bound by the number of simples and the two questions for arbitrary tame algebras remain open.
