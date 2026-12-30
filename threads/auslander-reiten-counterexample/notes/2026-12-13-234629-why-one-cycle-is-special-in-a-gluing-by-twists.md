# Why one cycle is special in a gluing by twists

Date: 2026-12-13T23:46:29+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. Neither independent audit nor owner check. No priority claim.

In a connected bipartite graph of automorphism twists the cartesian objects are modules over a skew free group algebra. One can change from the finite triangular algebra to this algebra on all three Hom complexes at once, respecting composition. This gives subdivision invariance of the comparison arrow. It also explains the role of one cycle in obtaining empty interior from a module whose interior is nonzero.

The ring localization for two parallel edges is classical. Compare Schofield's HNN construction as presented in Ranicki, [Noncommutative localization in topology](https://arxiv.org/abs/math/0303046v2), subsection “HNN extensions”, source toploc.tex 2016–2033 and 2102–2114 (take α=σ, β=id, and transpose the projective-map convention). For the matrix construction by adjoining arrow inverses compare Neeman–Ranicki–Schofield, [Representations of algebras as universal localizations](https://arxiv.org/abs/math/0205034v2), §1. We give a direct proof here, including compatibility with the finite-support ideal.

## The rings and the modules

Let G be a finite connected bipartite multigraph, with all edges directed from sources to sinks. Mark each vertex by the same finite-dimensional algebra A over a field k. An edge a:i→j carries the bimodule A_{σₐ} with x·b=x σₐ(b) for an automorphism σₐ. Write T for the resulting upper triangular algebra on G and xₐ=eᵢ xₐ eⱼ for the generator 1 of that bimodule. A right T-module is cartesian if every action map (Uᵢ)_{σₐ}→Uⱼ is invertible.

Choose a root o and a spanning tree. Define automorphisms τᵢ of A by τₒ=id and τⱼ=τᵢ σₐ on the tree. Put ρₐ=τᵢ σₐ τⱼ⁻¹. Let F be the free group on the r=|edges|−|vertices|+1 edges off the tree. Write cₐ for the corresponding generator or 1 on the tree. The ρₐ give an action ρ of F on A, since the tree values are identities. Put

    B=A⋊_ρ F=⊕_{g∈F} A t_g,        t_g b=ρ_g(b)t_g,     t_g t_h=t_{gh}.

The algebra B may be infinite-dimensional. With v=|vertices| there is a map

    λ:T→M_v(B),     b at i ↦ Eᵢᵢ τᵢ(b),     xₐ↦Eᵢⱼ t_{cₐ}.         (1)

The edge relation is exactly the identity defining ρₐ. Let C be the column of v copies of B, a (T,B)-bimodule by λ. Write RY=Hom_B(C,Y) for restriction of rows. On every vertex RY has underlying space Y with the A-action transported by τᵢ. Crossing an edge acts by t_{cₐ} on the right. Every cartesian module is of this form up to isomorphism. Transport it to the root along the tree. The remaining edges give precisely the invertible operators satisfying the skew relations. Maps commuting with the tree have the same root map on each vertex after transport, and the other edge equations mean B-linearity. This proves the equivalence, both on all modules and on k-finite modules.

In fact (1) is the universal localization at the maps eⱼT→eᵢT given by left multiplication by xₐ. Indeed in any algebra S under T inverting these maps, the images of xₐ acquire two-sided inverses between their idempotents. The tree gives elements pᵢ from the root to i and qᵢ from i to the root with pᵢ qᵢ=eₒ, qᵢ pᵢ=eᵢ. The matrix units must map to qᵢ pⱼ. Conjugating the action of b at i by pᵢ and qᵢ gives τᵢ(b) at the root by the edge relations. Each free generator t_{cₐ} at the root must map to pᵢ xₐ qⱼ. These invertible elements satisfy the skew relations in eₒ S eₒ, giving the required unique factorization.

## Extension of scalars, including the finite-support ideal

**Theorem.** For every right B-module X, the counit

    (RX)⊗ᴸ_T C → X

is invertible. Thus (1) is homological. For k-finite X,Y take bounded-above finite projective resolutions P,Q of RX,RY over T. The extensions P⊗_T C,Q⊗_T C are resolutions of X,Y by finitely generated B-projectives. For F=I,E,S, tensoring cochains with C gives quasi-isomorphisms

    F_T(P,Q) → F_B(P⊗_T C,Q⊗_T C).

Here E is the product Hom complex, I the subcomplex of finite support and S their quotient. This statement uses exactly those Hom complexes, with no assumption about noetherianness of B. It identifies the entire dg arrow E→S on these objects.

**Proof.** Let iᵥU=U⊗_A eᵥT. For a T-module Z use the exact sequence

    0 → ⊕_{a:i→j} iⱼ((Uᵢ)_{σₐ}) → ⊕ᵥ iᵥ Uᵥ → Z → 0.              (2)

The map on an edge includes the arrow summand at the source induction and subtracts the given action at the sink induction. Exactness is seen separately at each vertex. The two sums are acyclic for tensoring with C in positive homological degrees, since eᵥT and eᵥ C are free on the left over the corresponding A and induction takes projectives to projectives.

Take Z=RX. After tensoring with C each vertex summand is a sum of copies of X indexed by g∈F. Use the coordinates sending y⊗t_g to y t_g in copy g. Similarly use y t_{cₐ} t_g in edge copy (a,g). These are k-linear coordinates since each τᵢ is an automorphism and the t_g act invertibly. Then the edge map places a vector with signs +,− in

    (i,cₐ g),     (j,g).

The counit adds the vertex values. This is the augmented incidence complex of a tree with coefficients in X. Indeed the tree edges give one copy of the spanning tree for each g. Contracting those copies gives the Cayley tree of the free group for left multiplication. Connectedness follows from generation, and a reduced cycle would give a nonempty reduced word equal to 1. The incidence map of a tree is injective by removing leaves from any finite support. Its image is the kernel of summation by carrying each vector along the unique path to one chosen vertex. This proves the counit. Taking rows of the regular matrix algebra and then undoing the column Morita equivalence proves the homological epimorphism assertion.

For E, use ordinary adjunction and the counit. We verify all three assertions together as follows. At each vertex the natural map

    Qeᵥ → Hom_B(eᵥC,Q⊗_T C)

is a homotopy equivalence of bounded-above complexes of projective right A-modules. Indeed both augment to (RY)eᵥ and the augmentations commute. Projectivity follows from freeness of Teᵥ on the right over A and freeness of B on the right over each transported A. Thus on a test source iᵥPᵥ, with Pᵥ a vertex projective resolution, Hom into this map is a homotopy equivalence on product and direct-sum totalizations alike. Postcomposition by a homotopy preserves finite support. Adjunction identifies these comparisons with the assertion for induced test sources, component by component. Resolve the two sums of (2) by these induced resolutions and form the cone of a lift of the edge map. This gives a resolution of RX. Comparing Hom out of the cone proves both assertions and hence the quotient assertion. Any other resolution is homotopy equivalent, with homotopies preserving finite-support cochains and remaining homotopies after extension of scalars. The comparison is a strict map respecting composition and quotients. ∎

Consequently both the two-arrow mapping torus and its four-edge subdivision compute the same dg localization arrow for the indicated finite-dimensional modules over the skew Laurent algebra. Comparisons between two choices of projective resolution here mean equivalence through the dg category containing both, where corresponding objects are homotopy equivalent also after passage to S.

## One return versus several returns

For a cartesian module Z=RX over T and another Z′=RY, trivialize the tree as above. Write θₐ for transport around the resulting cycle on the three Hom complexes over A, with source and target operators given by right multiplication by t_{cₐ}. Up to quasi-isomorphism the three Hom calculations are

    fib( F_A(X,Y) → F_A(X,Y)^r ),     f ↦ ((1−θₐ)f)ₐ.            (3)

This follows from the [vertex and edge formula](2026-12-13-234629-a-multiplicative-mayer-vietoris-calculation-for-all-three-hom-complexes.md), after taking the root value and tree differences as coordinates. One can choose ordinary module bar resolutions over A, on which all semilinear operators lift strictly by acting on the module and applying the corresponding automorphism to the A-letters. Equivalently take one root resolution and chain isomorphisms on minimal resolutions. Then θₐ(f)=ψ_{Y,a} f_{ρₐ} ψ_{X,a}⁻¹ where ψ_{X,a}:X_{ρₐ}→X is right multiplication by t_{cₐ}. Formula (3) needs no finiteness of the regular dual.

For a nonzero k-finite module X and r≥1 the height satisfies

    sup H•RHom_T(Z,T) = 1 + sup H•RHom_A(X,A),

including ±∞. For an upper bound apply Hom into T to (2). Each term uses only the regular A-target and its finite free copies after twisting. For the lower bound some sink j is incident with at least two edges, because there is a cycle. Hom into eⱼT is the fibre of the diagonal from one copy of the regular dual of Uⱼ to deg(j) copies, by the invertible structure maps. Its cohomology is deg(j)−1 copies of the same dual shifted by −1.

If r≥2 the following hold.

* dim Ext¹_T(Z,Z)≥(r−1) dim End_A(X)+dim End_T(Z)≥r. Indeed the cokernel at degree zero in (3) injects into Ext¹.
* For bounded-dual k-finite X, I_T(Z,Z) vanishes iff I_A(X,X) vanishes. In each degree a linear map from a nonzero finite-dimensional space to r copies is not surjective. Here the cohomology of I_A is degreewise finite by boundedness of the regular dual.

For r=0 (3) leaves the original three complexes. Thus only r=1 can make a nonzero finite-support term vanish while retaining an ordinary circle. The graded calculation of the companion note proves that one cycle really can do this.

## Canonical implications

This explains the invariance of the two versions of the mapping torus by localization on the comparison arrow and the restriction to one cycle in finite bipartite gluings by automorphism twists. It makes no assertion about more general gluing bimodules or noncartesian modules.
