# A multiplicative Mayer–Vietoris calculation on the same resolution for all three Hom complexes

Date: 2026-12-13T23:46:29+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent, not independently audited or owner-checked.

This refines the [cartesian gluing calculation](2026-12-12-210148-direct-cartesian-mayer-vietoris-proof-for-both-arc-gluing-steps.md), [triangular descent](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md) and [mapping torus calculation](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md). The point is to have strict multiplication as well as the connecting maps. This gives a model by vertex and edge cochains for the dg localization arrow. In graded examples a single cycle gives an exterior tensor factor already on the entire dg diagram. We work with finite-dimensional algebras and finite right modules over k. All shifts are cohomological.

## A triangular calculation before taking cohomology

Let G be a finite bipartite directed multigraph with all arrows from sources to sinks. Put a k-algebra Aᵢ at each vertex and an (Aᵢ,Aⱼ)-bimodule Wₐ on every arrow a:i→j. Let T be the upper triangular algebra on these blocks, so its diagonal is the product of the vertex algebras and its off-diagonal the sum of all Wₐ. A right module Z consists of modules Uᵢ and maps αₐ:Uᵢ⊗_{Aᵢ} Wₐ→Uⱼ.

Use E(P,Q) for the product Hom complex of two bounded-above complexes of finite projectives, I for the finite-support subcomplex and S=E/I. On resolutions with bounded cohomology these give ordinary maps, finite-support maps and singular maps respectively. We use primes for the target module. Choose:

* vertex projective resolutions Pᵢ→Uᵢ,
* resolutions Kₐ→Wₐ in bimodules by terms projective as right Aⱼ-modules, bounded above in nonpositive degrees and finite in each degree,
* cochain maps bₐ:Rₐ=Pᵢ⊗_{Aᵢ} Kₐ→Pⱼ lifting the action into Uⱼ.

The last lift exists since Rₐ is bounded above and termwise projective on the right. Use the same Kₐ at each occurrence of the arrow. For Wₐ projective on the right take Kₐ=Wₐ. When Wₐ is perfect on the right take Kₐ bounded, by truncating a right bar resolution at a projective syzygy.

**Theorem.** The following vertex and edge description for F=E gives a dg category quasi-isomorphic on morphism complexes to the dg category on the resolutions of the Z. If every Wₐ is perfect on the right, use bounded Kₐ. Then the description simultaneously gives models of I, E and S with both comparison arrows and compositions. No condition on the left sides is needed. Without left perfection Rₐ may have unbounded cohomology, in which case the entries involving it mean the literal Hom totalizations on these complexes.

The elements of degree n from Z to Z′ are

    (fᵢ ∈ Fⁿ(Pᵢ,Pᵢ′),  hₐ ∈ Fⁿ⁻¹(Rₐ,Pⱼ′)).

The vertex differential is the ordinary Hom differential. The edge differential and the composition with a second element (g,l) on the left are

    (d(f,h))ₐ = d hₐ + (−1)ⁿ ( fⱼ bₐ − bₐ′(fᵢ⊗1) ),
    ((g,l)(f,h))ₐ = gⱼ hₐ + (−1)ⁿ lₐ (fᵢ⊗1).

The vertex composition is pointwise. In particular two elements supported purely on edges compose to zero. For F=I one has a dg ideal, not in general a unital category.

**Proof.** Write iᵥP=P⊗_{Aᵥ}eᵥT. Use the projective resolution

    Q = cone(H:C=⊕ₐ iⱼRₐ → D=⊕ᵥ iᵥPᵥ),

where H on an edge maps by the augmentation on Kₐ into the arrow part of iᵢPᵢ and by −bₐ into iⱼPⱼ. The evident map Q→Z is a quasi-isomorphism. At a source this is the chosen vertex resolution. At a sink j the inclusion Pⱼ→Qeⱼ has quotient

    ⊕_{a:i→j} cone(Pᵢ⊗Kₐ → Pᵢ⊗Wₐ),

which is acyclic by K-flatness of Pᵢ. All terms of Q are finite projectives since the graph is finite and every tensor diagonal is finite.

Embed the displayed model in Hom(Q,Q′), ordered as D⊕C[1]. A vertex map acts by iᵥfᵥ on the vertex summands and by (−1)ⁿ iⱼ(fᵢ⊗1) on the shifted edge summands. An edge map goes only from iⱼRₐ[1] to iⱼPⱼ′. The displayed rules now follow by upper triangular matrix multiplication. In the differential the two terms going into the source induction cancel by naturality of the augmentation Kₐ→Wₐ. Bounded Kₐ ensures that finite-support vertex maps give finite-support maps on the shifted edges.

To prove the quasi-isomorphism filter both complexes by whether the map vanishes on the vertex summands of the source. On this subcomplex the comparison reduces by adjunction to maps of Hom complexes induced by Pⱼ′→Q′eⱼ with test source Rₐ[1]. On the quotient it reduces to Pᵥ′→Q′eᵥ with test source Pᵥ. These are quasi-isomorphisms for product totalization by projectivity and the upper bound on the test complexes. For finite support at a sink one needs acyclicity of the sum-total Hom from a test source M into the displayed cone quotient. Its summands totalize

    Hom_{Aⱼ}(Mᵖ, (Pᵢ′)ᵘ ⊗_{Aᵢ} cone(Kₐ→Wₐ)ᵛ).

For fixed p,u this is exact in v by the two projectivities. Filter by u−p. As v lies in a fixed finite interval, this filtration is finite in each total degree and the associated graded is acyclic. This proves the assertion for I. It follows for S by passing to quotients. All comparison maps respect the inclusion and projection. ∎

In particular the extra complex over the commutativity defect in Mayer–Vietoris has an actual square-zero multiplication. The kernel on cohomology of restriction to all vertices is a square-zero ideal, since a class trivial at the vertices can be represented by a pure edge element by subtracting a boundary. For the ordinary endomorphism algebra this last conclusion needs no projectivity assumptions on Wₐ.

## Graded monodromy, including composition

Take the two-arrow algebra on A with edges A and A_σ, or the four-edge square defining the three-block torus. In the square three edges are identities and one is A_σ. Here the twist has right action x·a=xσ(a), σ(a)=qʷa in internal degree w. For any graded right A-module M take the same module at each vertex and use identity maps except on the twisted edge where the map is ψ_M:M_σ→M, m↦q⁻ʷm. Call the result Z(M). On graded resolutions make the same strict choices. Set F^{inv}(M,N) to be the cochains preserving weights modulo the multiplicative order of q, or preserving weights exactly for q of infinite order. For S use the quotient of these invariant cochains.

**Corollary.** In both finite torus models there is a simultaneous quasi-isomorphism, respecting composition and the comparison arrows, from

    F_A^{inv}(M,N) ⊗ Λ_k(τ),                 |τ|=1,  τ²=0,

to the three Hom complexes of Z(M),Z(N). The whole collection of pairs is allowed, with one choice of projective resolution per object. The τ-class of the identity is represented by scaling the twisted edge.

Indeed use equal vertex maps on all vertices, zero on the edges, for f⊗1. For f⊗τ put zero at the vertices and fψ_M at the twisted edge, with zero on all other edges. The multiplication above is precisely the graded tensor sign. The edge differential of a constant invariant vertex map vanishes. After identifying the twisted source by ψ_M the defect on the last edge is fⱼ−θ(fᵢ), where θ(f)=ψ_N f_σ ψ_M⁻¹. All other edge differentials are differences. The tree consisting of the untwisted edges can be eliminated by elementary row operations, leaving the two-term calculation with difference 1−θ. Explicitly, choose the root value and along-tree differences as vertex coordinates. The latter project isomorphically to the tree edges. Subtract their contribution from the last edge. Constants and the last edge itself are unchanged by this simplification.

On homogeneous components of degree shift Δ, θ acts by q^{−Δ}. The projection onto the indicated invariant components and the inverse of 1−θ on the complementary components are defined **term by term**, even on the full product. They preserve finite support and commute with the internal Hom differential. They descend to the quotient. This proves the quasi-isomorphisms without assuming a direct sum decomposition of the entire product into weights. Scaling one edge is the derivation which is identity on that arrow block and zero elsewhere. Its self-extension on Z(M) is represented by the off-diagonal arrow ψ_M on the doubled module, exactly the edge representative, up to the choice of sign of the boundary.

## An application to all modules of an arbitrary algebra

Suppose A is nonnegatively graded, B=A₀, and M,N are B-modules concentrated in degree zero via the projection A→B. Take q of infinite order. Use resolutions generated in nonnegative degrees, for example right module bar resolutions. Their degree-zero parts are projective B-resolutions. Restriction to degree zero is a composition-compatible quasi-isomorphism

    E_A^{inv}(M,N) → E_B(M,N).

Indeed augment the target on both sides. These are quasi-isomorphisms, using graded projectivity on the left. With target N the map is an isomorphism. A map out of a summand generated in positive degree must vanish, and a map on a degree-zero generator is determined over B. Equivalently the strictly positive degrees of the source form a submodule whose quotient is its degree-zero part.

If Ext_A^{>0}(M,A)=0 then also

    I_A^{inv}(M,N) ≃ N ⊗ᴸ_B Hom_B(M,H),     H={b∈B : b A_{>0}=0}.

Indeed the dual is quasi-isomorphic to Hom_A(M,A) in cohomological degree zero, by graded truncation. This left module has only nonnegative internal degrees, with degree-zero piece Hom_B(M,H). A nonnegatively generated resolution of N tensored with this module has degree-zero part the degree-zero tensor over B. This proves the formula.

In particular take A=B⋉DB, with DB in degree one. The pairing evaluating the dual part at 1 in a product makes A symmetric, so the regular Ext vanishes. H=0 since B acts faithfully on DB. Thus **for every pair** the finite-support complex on the torus is acyclic and ordinary and singular Hom are modeled compatibly with composition by

    E_B(M,N) ⊗ Λ_k(τ).

The same formula holds for bounded complexes of finite B-modules. For E use nonnegatively generated projective resolutions of the bounded complexes and the same degree-zero comparison. For I use exactness in both variables and truncate the bounded complexes into finitely many modules. This is an assertion about the indicated Hom complexes with the exterior factor retained. The module functor alone need not be fully faithful after deriving.

## Canonical implications

The result promotes the ordinary and singular Mayer–Vietoris calculations to one multiplicative model, including the comparison map. The graded mapping torus retains precisely an exterior extension of the invariant dg maps, with the whole bounded derived Hom of B as a special case before tensoring with the exterior factor.
