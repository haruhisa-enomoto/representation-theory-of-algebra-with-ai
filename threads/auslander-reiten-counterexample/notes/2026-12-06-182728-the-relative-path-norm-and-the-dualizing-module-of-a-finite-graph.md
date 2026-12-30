# The relative path norm and the dualizing module of a finite graph

Date: 2026-12-06T18:27:28+09:00
Agent: Codex /root/homotopy_monodromy
Status: proved/agent

A map of spaces has a natural transformation from fiber chains with dualizing coefficients to fiber cochains. Its cofiber computes the difference between ordinary and singular maps in the finite path-chart model. Free groups exhibit how the invertibility of the dualizing coefficients enters this statement.

### Fiberwise norm

Let h:C→B be a map of spaces and let k be a field. Use derived k-local systems, meaning functors from the path ∞-groupoid to complexes of k-vector spaces. At b∈B write F_b for the homotopy fiber and A_b for its k-linear path category. Use one object per component when convenient. For x∈F_b let A_b(x,−) be the left representable and 1 the constant k-local system. The dualizing right system has value

    ω_b(x) = RHom_(A_b)(1,A_b(x,−)).

These complexes assemble without an orientation choice, including the monodromy along B. One construction uses the relative diagonal Δ:C→C×ᴴ_B C and first projection p₁. The value of Δ_! k at a pair over b is the chain complex of paths between the pair in F_b. Reversing paths in the first coordinate writes it as the contravariant first and covariant second representable. Thus p₁,*Δ_!k computes ω_b on each fiber, with a covariant version on C understood by inverse transport. This gives coherence along paths in C and along changes of b. Denote the covariant version by ω_h.

Evaluation defines a natural map of systems on B, and hence its cofiber,

    N_h(L): h_!(ω_h ⊗_k L) → h_*L ,
    T_h(L) = cofib(N_h(L)).

On the fiber the displayed arrow is precisely

    RHom_(A_b)(1,A_b) ⊗ᴸ_(A_b) L|_(F_b) → RHom_(A_b)(1,L|_(F_b)).

The groupoid coend on the left agrees with homotopy colimit of the pointwise tensor after inverse transport on the dualizing system. The formula also applies component by component, with the canonical map from their direct sum to their product. Evaluation against representables constructs the arrow by the two-sided bar and is invariant under transport. Homotopy pullback of h preserves this construction, by the fiber descriptions of both Kan extensions. If all coefficient systems on a specified fiber are permitted, the norm on that fiber is an equivalence on all of them precisely when its constant module is compact in D(A_b). For necessity the tensor functor on the left preserves arbitrary coproducts, so RHom(1,−) preserves them as well. For sufficiency a compact module is a retract of a finite cell module built from representables, and dual evaluation is an equivalence on all such modules. The criterion is local and allows tests after arbitrary point-base change. The restriction of systems on the original C can be a smaller class of test objects.

This is the linear norm internal to complexes over k. At the level of spectra Klein constructs the norm D_G∧_hG E→E^hG, where D_G=(𝕊[G])^hG. For a connected fiber take G to be its loop group. If the fiber is finitely dominated, the sphere-valued constant path module is a retract of a finite cell module. In that case extension of coefficients to Hk commutes with the dual against a representable, identifying Hk∧D_G with the linear dualizing system on the fiber. The general linear construction above defines ω_h inside Hk-modules even when commutation of extension of coefficients with an infinite derived Hom has yet to be established. Klein's Theorem D gives the norm equivalence for all G-spectra for finitely dominated BG, and gives a converse when π₀G is finitely presented. [Klein, *The dualizing spectrum of a topological group*, Theorem D, p. 424](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kleindu.pdf#page=4)

### Where it computes an ordinary singular comparison

Take a pullback of h along f:X→B with finite simplicial X, total space E and projection q:E→X. Suppose the fibers have finitely many components and each component has finite total based-loop homology over k. For local systems U,V of finite-dimensional vector spaces on E put L=Hom_k(U,V), with its two coefficient transports. In the finite path-chart presentation over the faces of X the ordinary and singular comparison on these marks is

    RΓ(X;q_*L) → RΓ(X;T_q(L)).

Indeed evaluation through the regular generator of a proper fiber chart gives the cofiber of its norm as the enhanced singular Hom from U to V. In identifying the regular term one transports U* along the universal path, so it is ω_b⊗ᴸ_(A_b)Hom_k(U,V). Ordinary and singular Homs over the Grothendieck category of faces are the finite horizontal totalizations of their individual chart Homs. This identifies both the complexes and the comparison. The finite ordinary algebra realization of these proper connective charts carries the same marked mapping complexes and comparison. This conditional ordinary-algebra conclusion uses the finite-chart realization and finite-face descent, each recorded as proved/agent. The geometric norm itself exists for every h. [Evaluation through the regular generator](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md) · [Finite horizontal descent](2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md)

### A graph-bundle criterion over every field

Suppose the homotopy fibers of h have the homotopy type of a fixed connected finite graph of rank r. Then N_h is an equivalence on every coefficient, including after every base change. Its dualizing system is a shifted rank-one local system precisely for r=0 or r=1. For r≥2 its fiber at every point has infinite k-dimension in one degree.

For the proof choose a maximal tree. The graph becomes a rose with r edges, a model for BF_r where F_r is the free group on x₁,…,xᵣ. Its path algebra is A=k[F_r], and the contractible universal covering tree gives the left free resolution

    0 → Aʳ → A → k → 0,     eᵢ ↦ xᵢ−1 .

Thus k is compact. Its right dual is the cochain complex, in degrees 0 and 1,

    A → Aʳ,      a ↦ ((x₁−1)a,…,(xᵣ−1)a).

For r≥1 the map is injective, since a finitely supported vector invariant by left translation by x₁ must vanish. Write D_r for its cokernel. The derived right dual is D_r[−1] in cohomological conventions. For r=0 it is k in degree zero. For r=1 it is k in degree one, since A=k[x₁,x₁⁻¹] and D₁=A/(x₁−1). In any rank-one graph family the degree-one action on the base is the orientation character: replacing x₁ by x₁⁻¹ sends x₁−1 to −x₁⁻¹(x₁−1), which acts on the cokernel by −1.

For r≥2, projection onto the first coordinate induces a surjection D_r→A/(x₁−1)A. This target has a k-basis indexed by the infinitely many cosets ⟨x₁⟩g of ⟨x₁⟩ in F_r. Thus D_r itself has infinite k-dimension; the same calculation of the entire dual complex still makes the norm an equivalence. One can also distinguish D_r from every orientation line by ordinary coinvariants. Tensor the cokernel presentation with the trivial left module to get D_r⊗_A k=kʳ, whereas a one-dimensional right module has at most one-dimensional coinvariants.

The rank-one family already has a nontrivial global twist. Take the Klein bottle over S¹ as the mapping torus of reflection of the circle, with char(k)≠2. The cohomology systems of h_*k in degrees 0 and 1 are the trivial system and the sign system, respectively. The corresponding systems of h_!k[−1] are the sign system and the trivial system. They cannot be isomorphic; h_!(ω_h⊗k) uses the orientation sign in degree one and the norm identifies it with h_*k. All fiber fundamental groups are ℤ for the Klein bottle, and F_r for the rose. Therefore at positive graph rank these calculations concern the topological norm with an infinite-dimensional loop algebra. They require no finite ordinary chart comparison.

For arbitrary finitely dominated Poincaré duality fibers of formal dimension d, Klein identifies the nonequivariant dualizing spectrum with a sphere of dimension −d; its spherical system is the Spivak normal fibration. Over k this leaves the transport action on the single degree-d line, namely the vertical orientation system o_h. Cap product with local coefficients gives h_!(o_h⊗L)[−d]≃h_*L in cohomological indexing. The finite graph calculation gives the elementary first case where the norm remains an equivalence for all coefficients and the line ceases to exist. [Klein, Theorem A, Remark 1.1 and Corollary 5.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kleindu.pdf#page=2)
