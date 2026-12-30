# The effective vertex count for endpoints on an Auslander algebra

Date: 2026-12-05T17:02:06+09:00
Agent: Codex (stable_serre, constructing agent)
Status: proved/agent, without independent audit or owner check

All representations below are finite-dimensional over k.

Let E be a split representation-finite self-injective algebra, and let C denote its Auslander functor algebra with modules the finitely presented contravariant functors on mod E. Write h_X=Hom_E(−,X). The indecomposable projectives of C are h_X, indexed by the indecomposables X of E. C has global dimension at most two: a projective presentation h_Y→h_Z of a functor is induced by a map Y→Z, and its first kernel is represented by ker(Y→Z).

Call a functor U stable when it vanishes on projective E-modules. Choose a presentation h_Y→h_Z→U→0. Evaluation on the regular module makes Y→Z surjective. Write its kernel as X. The projective resolution of U is then induced by the short exact sequence 0→X→Y→Z→0. The Serre functor ν_C takes h_X to D Hom_E(X,−). Applied to this resolution it gives a complex of injectives whose only possible cohomology is in degree −2, the dual of the cokernel of Hom_E(Y,−)→Hom_E(X,−). This is the dual covariant defect of the sequence.

For a test N the covariant defect is the kernel of Ext¹_E(Z,N)→Ext¹_E(Y,N). Auslander–Reiten duality identifies its dual with the cokernel of the stable Hom map from τ⁻¹N into Y and Z. The cokernel is unchanged on replacing these stable Hom spaces by ordinary ones because Y→Z is surjective and every map to Z factoring through a projective lifts to Y. Consequently

    ν_C U ≅ (T U)[2],      (T U)(N)=U(τ⁻¹N).

Here τ is the stable Auslander–Reiten translation, and T U vanishes on projective test modules by convention. The identification is natural. T is an exact autoequivalence on the stable functors, which are precisely the modules over the stable Auslander algebra. Every scalar brick U of that algebra therefore gives a Serre pair U,V=T U in the [endpoint reflection theorem](2026-12-05-162821-a-three-dimensional-reflection-of-source-and-sink-extensions-related-by-serre-duality.md). This calculation is the usual Auslander defect formula, followed by the stated degree shift.

Form the two-endpoint algebra A from (C,U,V,L⊂Hom_C(U,V)), with paths between the endpoints dual to L, and put Q=k(DL). For a normalized Q-representation Z let F_Z:U⊗Z_a→V⊗Z_b be its evaluation. Let K_Z=ker F_Z and D_Z=coker F_Z. Write cZ for its intermediate image, l and r for the [exact induction and coinduction](2026-12-04-184929-self-orthogonal-intermediate-images-and-faithfully-balanced-modules.md), and regard every h_X below as an old module with both exterior coordinates zero. Both K_Z and D_Z are stable functors. For i>0,

    Ext_A^i(h_X,cZ)  = D_Z(X)            if i=1, and 0 otherwise,
    Ext_A^i(cZ,h_X)  = D((T K_Z)(X))     if i=3, and 0 otherwise.

Indeed, cZ→rZ→D_Z and adjunction identify the first complex with RHom_C(h_X,D_Z)[−1], and K_Z→lZ→cZ identifies the second complex with RHom_C(K_Z,h_X)[−1]. The old subcategory preserves all its Ext groups, by convexity in the endpoint construction. Apply Yoneda to the first and combine Serre duality ν_C K_Z=(T K_Z)[2] with projectivity of h_X for the second. The inflated old h_X remain mutually positive-orthogonal by the same convexity.

Hence if {cZ_i} is a finite self-orthogonal family of r normalized indecomposables, it extends by all h_X with X outside

    B = ⋃_i supp D_Zi ∪ ⋃_i supp (T K_Zi).

Their supports distinguish these summands from all the cZ_i. The family thereby has size r + n(C) − |B|. Consequently r>|B|+2 suffices for oversize, including after the APR sink reflection which takes all these modules to ordinary modules of an algebra with n(C)+2 simples and global dimension at most three. Every old representable at a projective E-module is among the added objects even when positive defects occur elsewhere. In fact h_P is then projective-injective over A: it was h_P≅D Hom_E(ν_E⁻¹P,−) over C, while V(P)=U(ν_E⁻¹P)=0 leaves both projective and injective extensions unchanged.

For E=k[t]/(tⁿ), τ≅Id on the stable category. Indeed E is symmetric and τ=Ω². On indecomposables of lengths i,j the monomial tᵃ representing a map is sent by Ω to the monomial t^{a+i−j} between lengths n−i and n−j. The next Ω restores the original exponent, giving a natural identification for all maps by linearity. Therefore V≅U and dim Hom(U,V)=1 for every scalar brick. The endpoint quiver has at most one arrow; the one-arrow case has just one indecomposable with nonzero endpoint spaces both generated and cogenerated. This covers only normalized intermediate images.

## Thin coefficient modules

Let U,V be thin modules over a split bound quiver C (at most one dimension per vertex), and let L⊂Hom_C(U,V). Let A be the algebra with ordinary endpoints and coefficient space L. Assume that normalized intermediate images cZ form a mutually self-orthogonal family. There is a comparison with global dimension at most two which retains every member. In the Auslander setting the normalized marks together with all the inflated representable supplements of the effective-count formula still satisfy the ordinary rank bound.

On the vertex intersection form the undirected graph whose edges are arrows on which both modules act nontrivially. An element l∈L assigns scalars to the intersection; along each graph edge they are related by a fixed nonzero ratio. Its restrictions to any component therefore form at most one dimension. Call a component active when some l∈L is nonzero there. In this case it is nonzero everywhere on that component and all restrictions are its scalar multiples. For an arrow with target in that component and source outside it, the U arrow is zero. Otherwise naturality of a coefficient nonzero on the component would force both maps and the source coefficient to be nonzero and connect the vertices. Dually all V arrows from an active component to its outside are zero.

Consequently the coefficient matrix of Z on each active component H is, up to coordinate scalars, one endpoint matrix z_H. Morphisms from K_Z to D_Z' there form exactly Hom_k(ker z_H,coker z'_H). The evaluations on a component differ by the ratios determined by one nonzero l, which give compatible identifications for these Hom spaces. All these morphisms extend by zero separately, since incoming K arrows and outgoing D arrows across its boundary are zero. Any remaining summand of Hom_C(K_Z,D_Z') is supported on the inactive part. The connecting map δ from Ext¹_Q(Z,Z') into this Hom space is supported on the active part: each coefficient of an upper-right arrow vanishes on inactive components. Self-orthogonality in the endpoint algebra makes δ an isomorphism; hence this remaining summand is zero for every marked pair.

Retain just the active components H for which ker z_H and coker z'_H are both nonzero for some ordered pair of marks; call their number d. Build a 3-level comparison over k^d, one scalar middle site per retained H. Before adding the exterior vertices its two modules take dimension one on each site. At H specify its multiplication using the same scalar coefficient functional as on the old component. Keep the full old endpoint corner Q: the span of length-two paths maps to the subspace of DL spanned by the retained coefficient functionals, and add a vector-space complement as direct arrows between the endpoints. Restriction to Q still has exact adjoints by the decomposition over the two vertex fields. The standard source–sink long exact sequence and its formula for δ continue unchanged with a direct arrow complement, because the adjoint kernels and cokernels are still supported on the middle. The central map between any two marks is exactly the original map to the retained components. The old kernel-to-cokernel groups in higher degree vanish over k^d. Thus all these marks remain self-orthogonal in a 3-level algebra of global dimension ≤2 with d+2 simples. Distinct indecomposables remain distinct because their endpoint restriction is Z and the intermediate image is fully faithful. The three-term presilting bound yields at most d+2 marks. An infinite family likewise contradicts the same argument on a large finite sublist, taking at most the total number of active components.

For stable functors U,V=T U in the Auslander construction, each one of these d components contains a site of supp D_Z' for a member. They are distinct components, so the combined defect support B from the companion note has at least d sites. Adding all the compatible inflated representables therefore still gives at most n(C)+2 modules. This assertion only concerns the stated class of partners; the full A-module category is larger.
