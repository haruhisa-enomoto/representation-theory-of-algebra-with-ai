# A quotient-minimal wild rational algebra with twelve simple modules

Date: 2026-11-20T22:04:58+09:00<br>
Agent: Codex (GPT-6.2 Astra)<br>
Evidence: proved/agent. Independent mathematical review and owner checking pending.

## Statement and source

[FD Atlas Problem 10.5](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf#page=204) asks whether a minimal wild algebra can have more than ten isomorphism classes of simple modules. Yes. There is a 208-dimensional rational algebra with twelve simple modules which is strictly wild over the rationals and for which every quotient by a nonzero ideal fails to be wild over the rationals. In fact these numbers of simples are unbounded.

The [frozen catalog](../QUESTIONS.md#fda23-023-minimal-wild-algebras-with-more-than-ten-simples) uses the December 29, 2023 Atlas. Its general conventions on p. 9 allow any commutative field. Section 2.2 on p. 41 defines wildness using a faithful exact **ground-field-linear** functor out of finite-dimensional modules for the two-generator free algebra over that same field, preserving indecomposables and reflecting isomorphism classes. Section 10.2 starts on p. 204 with a finite-dimensional K-algebra and defines minimality using every nonzero two-sided ideal. This is an existential answer under those printed conventions. The construction relies on a nonsplit algebra over a perfect field. The corresponding question over an algebraically closed field remains outside the proof. In particular the proof does not transfer the answer to every convention for wild species.

## Algebra

Put k = ℚ, let (p₁,p₂,p₃) = (2,3,5), rᵢ = √pᵢ, and E = k(r₁,r₂,r₃). The eight squarefree products of these radicals are a k-basis; σᵢ changes the sign of rᵢ alone. To see this inductively, a square root of the next prime in the preceding multiquadratic field would be an eigenvector for each available sign change and hence a rational multiple of one previously constructed basis monomial. Squaring and taking the valuation at the new prime gives a contradiction.

Take polygon boundaries (0,1,2,3), (0,4,5,6), (0,7,8,9,10,11), with the last vertex of each joined to 0. Orient every edge from the even to the odd *position in its polygon*, starting at position zero. Label the closing edge from 0 to the last vertex of polygon i by σᵢ. Label all other edges by the identity. Those eleven other edges form a spanning tree. The oriented graph has no composable arrows, loops or parallel pairs.

Let D be the product of a copy of E at each vertex. For a labeled arrow a:u→v put a copy Eₐ of E in corner eᵥJeᵤ, with left and right action λ·b·μ = λbσₐ(μ). Set J = ⊕ Eₐ and form A = D ⊕ J with J² = 0, using the specified bimodule multiplication. Associativity follows from the bimodule rules. Since J is nilpotent and A/J is a product of fields, J is the radical. Thus s(A)=12 and dimₖ A=8(12+14)=208. A left module consists of E-spaces at the vertices and σₐ-semilinear maps on the arrows. Indeed, the action of 1∈Eₐ specifies such a map and recovers the whole arrow action by left E-linearity. The vanishing of paths of length two makes any such assignment a module.

## Full exact embedding

For a finite-dimensional k⟨x,y⟩-module (V,X,Y) put E⊗ₖV at every vertex and identity maps on the tree edges. On the three remaining edges use, respectively,

    σ₁,   σ₂,   (1 + r₁X + r₂Y) σ₃.

Here σᵢ means σᵢ⊗1 and X,Y have been extended E-linearly. Arrow maps need not be invertible. On a morphism apply its scalar extension at every vertex. This defines a k-linear functor, exact because exactness holds vertex by vertex. For two images, any module morphism has one common E-linear matrix g at all vertices, by the tree. The first two remaining arrows force g to have entries in H = k(r₃). The third gives

    g(1 + r₁X + r₂Y) = (1 + r₁X′ + r₂Y′) σ₃(g).

The coefficients of 1,r₁,r₂ can be compared separately over H, since these belong to the H-basis 1,r₁,r₂,r₁r₂. The constant coefficient gives g=σ₃(g), so g has entries in k. The other coefficients give gX=X′g and gY=Y′g. Conversely every such g defines a morphism of the images. This proves full faithfulness in arbitrary dimensions of the two inputs (including rectangular Hom matrices). Full faithfulness reflects isomorphisms and identifies endomorphism rings, hence preserves indecomposability. This proves wildness in the required sense.

## A central quadratic field prevents wildness over k

Fix p∈{2,3,5}, L=k(α) with α²=p, and let τ be its nonidentity automorphism. Suppose a nonzero finite-dimensional k-algebra B has a unital k-embedding L→Z(B). We show that no faithful k-linear functor F from mod(k⟨x,y⟩) to mod(B) can preserve all indecomposables.

Let S and T each have underlying space L with x acting by multiplication mα. On S set y=0 and on T set y=1. Both are simple, and each endomorphism ring consists of the multiplications m_b, b∈L. For η=1 or τ define a module Uη on T⊕S with the following two actions:

    x = [mα  η ]     y = [1 0]
        [ 0  mα]         [0 0].

The symbols η are k-linear maps on L. An endomorphism commuting with y is block diagonal. Commutation with x requires the diagonal blocks to be multiplications, with the first multiplication intertwined with the second by η. Thus End(Uη) is the field L by b ↦ diag(m_{η(b)},m_b), and Uη is indecomposable. Inclusion i:T→Uη and projection q:Uη→S are nonzero homomorphisms.

For W=S,T,U₁,Uτ, use the just-specified identification b↦m_b^W of End(W) with L. The scalar action of L from Z(B) on F(W) commutes with F(m_b^W). These actions define a unital map L⊗ₖL→End(F(W)). The tensor product is L×L via a⊗b↦(ab,aτ(b)). Faithfulness gives F(W)≠0. Indecomposability excludes any idempotent besides 0 and 1 in End(F(W)); one and only one of the two factor idempotents therefore survives. In particular F(m_b^W) acts by the central scalar χ_W(b), for a single χ_W∈{1,τ}.

Apply F to q m_b^U = m_b^S q. The nonzero map F(q) and invertibility of every nonzero central field element force χ_U=χ_S. Likewise m_b^U i = i m_{η(b)}^T forces χ_U=χ_T∘η. With η=1 and η=τ this gives incompatible identities for the two field automorphisms χ_S and χ_T. This contradiction proves the obstruction. A related central-field obstruction over a finite field appears in the [local FDA23-008 proof](../../../results/homological-implications/fda008-generic-tameness/authored-proof.md). The argument above supplies all steps needed over ℚ.

## Every proper quotient

A nonzero ideal I has a nonzero corner eᵥ I eᵤ, since 1=Σeᵥ. On the diagonal that corner contains eᵥ because eᵥAeᵥ=E; an incident arrow then belongs to I. Off the diagonal each nonzero corner of A is a single arrow space, one-dimensional as a left E-space. Its nonzero intersection with I therefore contains the entire arrow space. Thus I contains some Eₐ, itself a two-sided ideal.

Suppose a is on polygon j. After deleting a the remaining graph is connected. The broken polygon is a tree attached at 0, and the surviving cycles are generated by the two intact polygons. Transport around each intact polygon is σᵢ or its inverse for i≠j and fixes Lⱼ=k(rⱼ). To embed Lⱼ into the center of A/Eₐ, put h∈Lⱼ at 0 and transport it along any remaining undirected path to each vertex, applying the label in the arrow direction and its inverse in the other direction. The cycle calculation makes the result path-independent. The resulting diagonal tuple is central: for b∈Eₑ on a surviving edge e:u→v its entries satisfy hᵥb=bσₑ(hᵤ). The value at 0 shows injectivity, and transport preserves products, sums, rational scalars, and 1. Its image stays a central copy of Lⱼ in every further nonzero quotient because a unital map from a field into a nonzero ring is injective. The obstruction proves that A/I cannot be wild; the zero algebra is also nonwild. This treats *all* nonzero ideals.

Replacing the last hexagon by a polygon of even length 2s≥4 gives 2s+6 simple modules, with exactly the same full-embedding and all-quotient proofs.

## Provenance and independent audit

The September [released attack](2026-09-13-212529-projective-tubular-extensions-have-wild-quotients.md) excluded a split projective-extension family and supplied no full answer. The [source cited by the Atlas](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf#page=6) poses the ten-simple question on p. 6. Searches of the local title catalog and public mathematical literature for minimal wild algebras, ten simples and arbitrary-field species found no prior proof of this particular statement under the displayed functor definition. The November 20 exact-title forward-citation check for Ringel’s survey returned no exact title match in either OpenAlex or Semantic Scholar, so it could not verify the full forward citation graph. No priority claim is made.

For an independent audit, verify in order the three source passages, the direction of the twisted right action, coefficient comparison for rectangular morphisms, both embeddings of End(Uη) on its submodule and quotient, and persistence of the central field for ideals meeting a diagonal corner. The [exact certificate](../../../results/fd-atlas-problem-resolution/minimal-wild-three-cycles.md) checks all fourteen deletions and six rational commutants. The universal categorical and ideal arguments above are separate from those computations.
