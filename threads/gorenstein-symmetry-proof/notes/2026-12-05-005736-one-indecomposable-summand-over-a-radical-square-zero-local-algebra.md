# Gorenstein symmetry with one indecomposable summand over a radical-square-zero local algebra

Date: 2026-12-05T00:57:36+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0, over any field, and N any finite indecomposable B-module. Then A=End_B(B⊕N)ᵒᵖ satisfies Gorenstein symmetry in every regular injective dimension. Multiplicities of B and N do not affect the conclusion. Consequently a generator giving a counterexample over the [fixed three-loop base](2026-12-05-004647-gorenstein-symmetry-over-one-fixed-four-dimensional-local-base.md) must have at least two **distinct** nonprojective indecomposable summands.

## A bound from the two regular evaluation maps

Let Λ be any finite-dimensional algebra and e an idempotent with eΛe=k. Put U=eΛ, P=DU, take a nonzero finite right Λ-module Q, and let A=Λ⋉J with J=P⊗ₖ Q. The ideal has ordinary square zero. Suppose the little finitistic dimensions of Λ are at most one on both sides. If either regular dimension of A is finite, then at least one of the following conclusions holds:

1. Λ is Iwanaga–Gorenstein.
2. The given regular dimension of A is at most two.

When Λ is Iwanaga–Gorenstein the two regular dimensions of this A are finite together or infinite together. This follows from the [exterior-product comparison](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md), whose proof for Q, P and e uses only eΛe=k and their displayed module structures. In particular an A with nonsingular graded Cartan determinant has symmetry in all regular dimensions under the present finitistic bounds. At finite dimensions zero and one the general theorem gives symmetry, and at two the [graded Cartan criterion](2026-12-04-181943-dimension-two-symmetry-from-a-graded-cartan-matrix.md) applies on the appropriate side.

Here are details of the dichotomy. For a perfect complex over a finite-dimensional algebra of little finitistic dimension at most one on the relevant side, cohomological support in [−1,0] implies projective dimension at most two. In a minimal bounded projective representative, the exact tail terminating in the cokernel of the differential entering degree −1 is a finite projective resolution of that cokernel. Its length is at most one. A minimal representative has no nonzero term above the top cohomology degree. This proves the bound, including complexes with just one of the two cohomologies.

For right perfection of DA, the degree-zero term in the two-layer formula is DJ, a sum of copies of U. Write K_r for the cone of the first evaluation. Its source is DQ⊗ₖ Q since U⊗ᴸ_Λ P≅k, and its target is DΛ. Thus K_r has cohomology in [−1,0]. Finite pd of the right DA implies that K_r and its translates K_r⊗ᴸ_Λ J^a are perfect, with the latter vanishing for all large a. Here J^a denotes the derived power. If K_r⊗ᴸ J=0, all further translates vanish and the two-layer formula gives pd_right-A DA≤2. Otherwise K_r⊗ᴸ J is the tensor of a nonzero complex over k with Q on the right. Splitting the scalar complex makes a shift of Q a summand, so Q is right-perfect. The evaluation triangle gives right perfection of DΛ. Thus the left regular dimension of Λ is at most one by its finitistic bound, and the known dimension-one symmetry for Λ makes it Iwanaga–Gorenstein.

For finite left pd of DA, the degree-zero term DJ first gives left perfection of DQ, of pd at most one. The source of the left evaluation K_l is

    P⊗ₖ (Q⊗ᴸ_Λ DQ)⊗ₖ U → DΛ.

Here K_l denotes the cone of this arrow. The scalar complex in the middle has cohomology in [−1,0]. If its degree −1 cohomology is nonzero then the source has a summand P[1] on the left. The restriction of the evaluation to that summand is zero, by the negative Ext degree into the ordinary DΛ. Hence P[2] is a summand of the perfect cone and P is left-perfect. Likewise if J⊗ᴸ K_l≠0, it is P tensored with a nonzero scalar complex, so perfection of this translate forces P left-perfect. Whenever P is left-perfect, the scalar complex is bounded and the left evaluation triangle gives left perfection of DΛ. The right regular dimension of Λ is then at most one and Λ is Iwanaga–Gorenstein. In the remaining case K_l has cohomology in [−1,0] and J⊗ᴸ K_l=0. Its pd on the left is at most two. The two-layer formula gives pd_left-A DA≤2 as well.

## Endomorphisms with a single marked module

We may assume V≠0 and N is nonprojective. The other cases give the local commutative algebra itself up to Morita equivalence. Grade B and N with their tops in degree zero and radicals in degree one. Set H=End_B⁰(N)ᵒᵖ. This finite algebra is local since it is the quotient of the local End_B(N)ᵒᵖ by its square-zero ideal of degree-one maps. There are no negative-degree maps: all summands are generated in degree zero. A degree-zero N→B would meet the head of B and split off a copy of B. Thus the degree-zero part of A has the triangular shape

    Λ = [[k,T],[0,H]],    T=top N with its right H-action.

The degree-one part is P⊗ₖ Q as above, because each degree-one map is an arbitrary linear map from a source top into a target radical. The top functor is represented by B, giving U=eΛ for the scalar idempotent; Q is the covariant radical functor. The ideal of degree one has square zero. This argument includes a simple N with radical zero.

Over any finite-dimensional local H, both little finitistic dimensions are zero. A nonzero left-socle element of H gives a nonzero kernel in any purported injective radical map from a nonzero finite free right module to a finite free module. No positive finite minimal projective resolution is possible. Use the right socle on the other side.

Now both little finitistic dimensions of Λ are at most one, regardless of the right H-module T. On the right the minimal projective cover of (X,Y;X⊗T→Y) induces an isomorphism at the scalar vertex. Its first syzygy therefore has the form (0,K). This module has exactly the right H-projective dimension of K: a minimal resolution over H remains minimal and projective under induction through the bottom row. If the original module has finite pd, K is projective over the local H. On the left, restriction at the H vertex takes Λ-projectives to H-projectives. Finite pd therefore forces the H-component Y to be projective. Take the induced left projective Λf⊗_H Y, for f the H vertex, and add scalar projectives to surject onto the original module. This cover is an isomorphism at f, so its kernel is supported at the left scalar projective vertex. This proves the other bound.

Finally the degree-zero Cartan matrix of Λ in the two labels is triangular with diagonal entries 1 and dimₖ H. The graded Cartan determinant of A is nonzero already in its constant term, independently of the ordinary Cartan rank. Its radical is graded since the radical is the preimage of the radical of Λ under quotient by the positive nilpotent ideal. Hence either alternative of the evaluation dichotomy gives symmetry in both orientations.

The same proof applies to several marked modules when their degree-zero endomorphism algebra H has both little finitistic dimensions zero and nonsingular rational Cartan matrix, and no marked summand is projective. The two triangular bounds use only the two zero finitistic dimensions of H, and the constant Cartan term then has the determinant of H. The universal construction allows H outside these hypotheses.
