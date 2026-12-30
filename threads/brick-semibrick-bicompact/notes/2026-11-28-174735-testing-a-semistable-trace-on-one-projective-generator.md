# Testing a semistable trace on one projective generator

Date: 2026-11-28T17:47:35+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional basic algebra over an algebraically closed field k. Take an integral weight θ whose category of semistable left modules W is equivalent, by an exact functor F, to the finite modules over a basic finite-dimensional algebra Λ. Assume the classes of the images Bᵢ of the ordinary Λ-simples are linearly independent in K₀(mod A). These hypotheses hold for a weight in the relative interior of a two-term silting face, with its usual reduction. Write P=FΛ for the basic projective generator of W, viewed as an A-module. There is a right adjoint G=Hom_A(P,−) to F on all finite A-modules. The trace of P in M is the sum of the images of the maps P→M. [Silting-face semistability and the exact functor](2026-11-28-110118-characters-at-growing-multiplicities-and-king-moduli-on-the-silting-fan.md), [Jasso, reduction of τ-tilting modules and torsion pairs](https://arxiv.org/abs/1302.2709v4).

**Theorem.** Suppose A is E-finite. For any finite A-module M the following conditions are equivalent.

1. The ordinary kernel of every morphism P→M belongs to W.
2. The ordinary kernel of every morphism X→M from any X in W belongs to W.
3. Evaluation FGM→M is a monomorphism.
4. The trace of P in M belongs to W.

When these conditions hold the trace is the largest W-submodule of M. In particular the single source P tests even maps out of direct sums of arbitrarily many copies of P. Vector-space duality gives the corresponding test with the basic injective cogenerator and cokernels.

## Submodule varieties under the adjunction

Give P its right Λ-action by right multiplication on the regular module before applying F. Presenting a module by projectives identifies F with P⊗_Λ−. Exactness makes P projective on the right. As a right module it is a sum of the indecomposable projectives eᵢΛ with multiplicities dᵢ=dimₖ Bᵢ, by tensoring with the corresponding simple. Put V=GM. For a Λ-submodule N of V let a_N:FN→M be its map by adjunction.

Fix a Λ-vector v and let Y=Gr^Λ_v(V) be its submodule Grassmannian. Write F_*v=Σvᵢ[Bᵢ]. In Y the condition that a_N is monic is open. This open subscheme is isomorphic to the θ-semistable submodule locus in Gr^A_{F_*v}(M). Under this identification the total A-Plücker polarization is the product of the vertex Plücker bundles on Y to the respective powers dᵢ. Indeed F applied to the tautological family has underlying vector bundle ⊕ᵢ(eᵢN)^{dᵢ}, by the right projective decomposition of P.

For the isomorphism, the map from the monic locus sends N to the image of a_N. It is a bijection on geometric points by the equivalence and adjunction. Independence of the [Bᵢ] makes v the unique possible internal vector. Here is a verification on a possibly nonreduced base at a closed point. For a local Artin k-algebra R with residue k, an R-free submodule family in the target with semistable closed fibre belongs to W as a finite A-module. Its filtration by powers of the maximal ideal has layers that are sums of the closed fibre. The equivalence carries its R-action and reduction to G of the family, since it is exact on W. Coordinatewise this is free of rank vᵢ over R. Indeed it needs vᵢ generators by reduction, and its length is vᵢ length(R), by a composition filtration of R and flatness of the original family. Its map into V⊗R is injective also on the residue field, hence is a subbundle at each vertex. Conversely F takes such a subbundle on the monic locus back to the original family. The two constructions are inverse on these Artin points. Thus the natural morphism is étale at the closed points and bijective there; over the algebraically closed field an étale morphism of these finite type schemes bijective on geometric points is an isomorphism. Equivalently, one can use the same argument at geometric points after scalar extension. The semistable condition is open by the proper incidence varieties of submodules of a destabilizing vector.

In particular, if every submodule of V of vector v evaluates monically, its whole projective Grassmannian maps onto an open and closed subscheme of the A-Grassmannian. If the former is nonempty and A is E-finite, connectedness gives the whole latter scheme. This assertion also applies with several simple objects of different ordinary dimensions. [Connectedness and shortest rational chains](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md).

## The head of a smallest failure

Suppose evaluation on V fails. Choose a Λ-submodule N of V of smallest internal length for which a_N fails to be injective. If its head contains an ordinary simple Sⱼ twice, choose two linearly independent epimorphisms N→Sⱼ with kernels N₁,N₂. Their sum is N and their intersection has codimension two at j. The module FNᵢ embeds in M by minimality; denote its image by Xᵢ. The images are distinct, since G of an inclusion of either one in M recovers Nᵢ in V.

Every submodule of V of vector [N₁]=[N₂] evaluates monically. The preceding isomorphism therefore applies to the entire A-Grassmannian containing X₁ and X₂. Every rational chain between these points has total A-Plücker degree at least dⱼ. In the jth ordinary Grassmannian the subspaces eⱼN₁ and eⱼN₂ differ, so the projection of at least one curve has positive degree there. All other degrees are nonnegative.

On the other hand X₁+X₂ is the image of FN and X₁,X₂ have dimension dim FN−dⱼ. The shortest-chain theorem gives a chain of degree

    dim X₁ − dim(X₁∩X₂) = dim(X₁+X₂) − dim X₂ = dⱼ − dim ker a_N < dⱼ.

This contradiction proves that the head of N is multiplicity-free. Since Λ is basic, N is cyclic. It follows that evaluation on V is injective if and only if it is injective on every cyclic submodule of V.

For v∈V, the cyclic map Λ→Λv gives an epimorphism P→F(Λv). Its composite with a_{Λv} is the original map v:P→M. If a_{Λv} is injective, the kernel of v is in W by exactness of F. Conversely if ker v belongs to W, the image of v also belongs to W by taking its cokernel inside the wide category. Applying G to P→im v inside W identifies G(im v) with Λv inside V, so a_{Λv} identifies F(Λv) with im v. This proves (1)⇔(3).

Every map FY→M is evaluation after F of its adjoint Y→V. Thus (3) gives (2), and (2) includes (1). The image of evaluation is the P-trace, as is seen by taking a surjection Λᵐ→V. If this image belongs to W, its inclusion induces an isomorphism under G, since all maps from P land in it. On W the counit is invertible, so (4) gives (3). All maps from W-objects factor through evaluation. This proves the maximality as well.

## The lower end of the torsion interval

Let S=End_Λ(P_Λ) and λ:A→S be the action. Since every dᵢ is positive, P is a right projective generator. Morita equivalence over S identifies F with restriction along λ and its counit with evaluation at 1 on Hom_A(S,M). Before any E-finiteness assumption its kernel as a vector space is Hom_A(D₀,M), where D₀=S/λ(A) is a left A-module. In particular the class in (3) is the right Hom-perpendicular D₀^⊥.

In fact the lower end of the canonical torsion interval of W has the following generator over every A under the face hypotheses:

    tors(W) ∩ {}^⊥W = tors(D₀),             tors(W) ∩ D₀^⊥ = W.

For the second equality, if Z belongs to the intersection then its P-trace E is in W by (3)⇔(4), whose proof is independent of E-finiteness. We have Ext¹_A(P,E)=0 since W is extension-closed and P is projective in W. Therefore Z/E admits no nonzero map from P: every such map would lift to Z, where its image lies in E. This quotient is still in tors(P), and so is zero. Conversely W satisfies both tests. For the first equality, D₀ is a quotient of S in tors(W), and W⊂D₀^⊥. From any object of the left-hand side take its largest quotient in D₀^⊥ using the torsion radical of tors(D₀). The second equality puts the quotient in W, so it is zero as well.

In E-finite type this lower torsion class is generated by its brick subquotients of P of dimension strictly less than dim P. To prove the bound, given M outside D₀^⊥, take a map P→M with noninternal kernel K. Inside P there is a smallest W-submodule K′ containing K, since intersections of W-submodules in P are internal and P has finite length. Then 0≠Z=K′/K embeds in M, and dim Z<dim P since K≠0. It has no nonzero map to W. Indeed a map K′→W that kills K has an internal kernel containing K. Also K′ belongs to W, hence Z is in tors(W) and belongs to the lower torsion class. A nonzero submodule of Z of least length among those in that class is a brick, since any nonzero singular endomorphism has a smaller image which is again a torsion submodule. This gives a brick subquotient of P of the asserted size mapping into M. Conversely all these bricks vanish on D₀^⊥. Equality of the right perpendiculars proves the generating assertion, and fixed-vector brick finiteness makes the list finite.

When W=add U with U a rigid wall brick, S=Endₖ(U), P=U, and the lower cover of tors(U) is exactly the torsion class generated by all proper quotients of U. Indeed (1) says that every nonzero U→M is monic. Equivalently, all maps from proper quotients of U to M vanish. The interval has just two elements: any subclass strictly above the lower end and contained in tors(U) contains a nonzero torsion-free quotient for the lower class, hence a sum of U's by the displayed equalities, and so contains U. This also identifies the lower cover with the torsion class of Endₖ(U)/ρ_U(A).

## The scheme of copies of one brick

Take W=Filt(U) for a wall brick U, so Λ is local. Write C=Λ/⟨xy−yx⟩ for its algebra abelianization, and put L=(DV)⊗_Λ C, where D is vector-space duality. In every finite ambient M the open locus of submodules isomorphic to U, with its ambient scheme structure, is the monomorphism locus in

    ℙ_C(L) = Proj Sym_C(L),

using the convention of one-dimensional quotients. This description only needs the wall hypothesis. The Λ-Grassmannian of lines in V classifies invertible quotients of DV stable under the right Λ-action. The action on such a line bundle is a character of C. The universal property of projectivization now gives the formula, including nilpotents. On closed points taking the monomorphism locus retains the lines of injective maps in Hom(U,M). When A is E-finite and all nonzero maps U→M are monic, the displayed scheme is the entire Grassmannian of submodules of class [U] in M, by the preceding isomorphism and connectedness if Hom(U,M)≠0. If Hom(U,M)=0 the equal-class criterion makes both sides empty.

For example, when dim Ext¹_A(U,U)=1, the local algebra is k[t]/(tᵇ), b≥2. Indeed its radical has one generator modulo its square and its powers span the algebra by Nakayama's lemma. Write L as a direct sum of cyclic modules of lengths b₁,…,bₕ. Then ℙ_C(L) has homogeneous coordinates zᵢ with equations t^{bᵢ}zᵢ=0 over C. For 0≤q<b the sheaf t^q O/t^{q+1}O is the structure sheaf of the linear subspace spanned by the coordinates of length at least q+1, pushed forward from that subspace. This follows by reducing homogeneous monomials at t-degree q, or by the standard affine charts of Proj. Intrinsically its closed points are the lines of maps U→M that extend across U→F(Λ/(t^{q+1})), the inclusion of its socle. In V this asks that a socle vector belong to t^qV, as the Jordan blocks show. The equations and flags restrict to the monomorphism locus in arbitrary M. For C=k[t]/(t²) the nilpotent sheaf on the brick locus is thus supported on a single linear subspace of the projective space of maps. [The universal deformation ring and the abelianization](2026-11-28-014029-finite-truncated-polynomial-embeddings-and-deformations-of-bricks.md), [ordinary traces on the brick locus](2026-11-28-104138-tautological-traces-and-reduced-submodule-grassmannians.md).

The criterion explains the role of self-extensions in the [intersection test](2026-11-28-174649-intersections-of-copies-of-a-brick.md). For rigid U the intrinsic generator is U itself. Otherwise a smallest failure of trace injectivity is still generated by one element over Λ, but the ordinary A-module to test can be a nonsplit iterated extension of U. Its length over Λ is at most dimₖ Λ. There is no bound here on the ordinary dimension of U as the silting face varies.
