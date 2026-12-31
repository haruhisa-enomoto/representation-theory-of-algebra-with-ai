# Resolving subcategories of level-two corners

Date: 2026-12-31T19:42:50+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Let R=eBe be an idempotent corner over **any field** with gl.dim B≤2. Let C be a full, summand-closed resolving subcategory of finite right R-modules with the inherited exact structure.

1. Its exact Grothendieck group is free of rank n(R), whether or not it has enough injectives.
2. If it has enough relative injectives, it is functorially finite and has exactly n(R) indecomposable relative injective types. Its second relative cosyzygies have finite type as well.

This settles CGD-024 without any splitness assumption. The argument uses the corner for the group computation, and only finite syzygy type for the approximation step.

## The exact group

Let G be a sum of representatives of the indecomposable projective B-modules U with Ue in C, allowing multiplicities so that eB occurs as a distinguished summand. Write Γ=End_B(G) and still write e for the idempotent at this summand. The corner eΓe identifies with R. The equivalence Hom_B(G,−) from add G onto proj Γ identifies restriction at e with U↦Ue. Write p=n(R) and q=n(Γ)−p.

**Every finite Γ-module Z with Ze in C has projective dimension at most two.** Indeed take a projective presentation corresponding to v:U₁→U₀ in add G. Its B-kernel K is projective by the global dimension assumption. In

    0 → Ke → U₁e → U₀e → Ze → 0

the last three terms are in C, so Ke belongs to C by two applications of resolvingness. Thus K belongs to add G and represents the projective kernel of the presentation. This is the [projective-kernel argument](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md) with an arbitrary resolving C.

In particular all q simples L_j killed at e are perfect, as is every finite module supported on them. Their resolution classes in K₀(proj Γ) span a split free subgroup with that basis. The homomorphism given by taking the ordinary composition multiplicities at these q vertices, with alternating signs on complexes, sends the q classes to the standard basis. Put

    H = K₀(proj Γ) / Σ_j ℤ[L_j].

Restriction defines H→K₀(C). It kills the indicated classes because their restricted resolutions are exact with terms and cycles in C. It is onto since X in C is the restriction of Z=X⊗_R eΓ and the same argument gives [X] as the restriction of a resolution class.

In the reverse direction take X to the class of X⊗_R eΓ in H. For a conflation, the three induced modules form a complex exact after restriction. All its homology modules are therefore supported on the L_j and perfect with classes zero in H. The alternating sum is zero by the truncation triangles, giving a homomorphism on K₀(C). Similarly the natural map (Pe)⊗_R eΓ→P for any projective P over Γ has kernel and cokernel supported on the L_j. This proves both inverse identities. In particular K₀(C)≅H≅ℤᵖ. The argument extends the [torsionless finite-type computation](../../resolving-pic/notes/2026-11-18-094652-torsionless-finite-resolving-categories.md) without requiring the torsionless part of C to have finite type.

## Enough injectives give approximations

Here one can work over any Artin algebra. Assume that C has enough injectives and the m-th syzygies of its members lie in add W for a finite W in C. Use projective covers to define syzygies. Given a finite module Z, first take a right add W-approximation Y_m→ΩᵐZ, for instance by evaluation on a finite system of generators. The only property needed of a map Y_j→ΩʲZ with Y_j in C is that every map ΩʲX→ΩʲZ for X in C factors through it.

The [pushout approximation lemma](../../resolving-pic/notes/2026-10-08-211549-enough-injectives-and-weak-kernels.md#the-approximation-lemma) descends this weaker property from j to j−1. Indeed, put D=Ωʲ⁻¹Z, write a:Y_j→ΩD for the chosen map and u:ΩD→P_D for the kernel inclusion. Take a conflation Y_j→I→Y' in C with I relatively injective and first map i. Use

    Y_{j−1} = (P_D ⊕ I) / im(ua,−i)   →   D

induced by the projective cover. This object is an extension of Y' by P_D. Given T=Ωʲ⁻¹X and f:T→D, lift f between projective covers. The induced map ΩT→ΩD factors as ac. The map ic extends along ΩT→P_T by relative injectivity, since T belongs to C. Taking the lift to P_D together with the negative of this extension gives a map T→Y_{j−1} over f. No approximation against other source objects was needed in this step. At j=0 the result is a right C-approximation.

For the stated corners m=2 works, by lifting projective presentations to B and taking projective kernels. We may discard from a finite list any summands not occurring for C. Thus C is contravariantly finite. For a resolving C this implies functorial finiteness and supplies a complete hereditary cotorsion pair (C,C^⊥) with core the relative injectives, of finite type. See the [approximation and cogenerator results](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md) and [resolving-pic:1–2](../../resolving-pic/CLAIMS.md). Writing i for their indecomposable type count, the [exact rank identity](../../resolving-pic/notes/2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md#rational-nondegeneracy-and-the-rank-formula) gives

    (p+i)/2 = rank K₀(C) = p.

This proves the count. The argument does not assume that the relative injectives have finite projective dimension.

## Relative cosyzygies

For clarity, the symmetry of finite syzygy type here needs neither a field extension nor a supply of almost split sequences. Let E be a Hom-finite Krull–Schmidt exact category over a field with enough projectives and injectives. For h≥0, uniformly bounded rational rank of matrices of dimensions of Ext^{h+1} on E is equivalent to finite type of the nonprojective summands of h-th syzygies. By duality this is also equivalent to finite type of the noninjective summands of h-th cosyzygies.

One direction is dimension shifting. For the other, consider the rows of the extension dimension matrix as functions on all objects. The rank bound says they span a finite-dimensional space, since finitely many independent functions already separate on a finite list of evaluations. Choose a finite list of objects whose rows span. Let U be an indecomposable nonprojective summand of ΩʰX for an arbitrary X. For the chosen objects and X list all indecomposables in their h-th and (h+1)-st syzygies. Take a map E₀→U using a basis of radical maps from each listed type and append a projective deflation. This is a radical deflation. Write L for its kernel. On the listed types the cokernel of Hom(−,E₀)→Hom(−,U) counts copies of U with weight dim End(U)/rad, meaning the dimension of the residue division algebra.

As in the [extension-rank test](2026-12-05-002828-extension-ranks-and-the-sharp-bound-in-the-gorenstein-case.md), evaluating a row for Z at L, E₀, U with signs +,−,+ gives the sum of the two connecting ranks. They count the multiplicities of U in ΩʰZ and Ω^{h+1}Z with that same weight. This follows by dimension shifting and pullback of the chosen conflation. Maps factoring through the preceding projective already factor through E₀. The value for X is positive. Some spanning row must therefore give a nonzero value, placing U among the finite list of syzygies of the spanning objects. This proves the assertion and its dual. In the corner application the injective types themselves are already finite by the count, so the entire second cosyzygy list has finite type.
