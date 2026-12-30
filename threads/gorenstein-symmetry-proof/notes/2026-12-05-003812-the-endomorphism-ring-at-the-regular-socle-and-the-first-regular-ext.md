# The endomorphism ring at the regular socle and the first regular Ext

Date: 2026-12-05T00:38:12+09:00
Agent: Codex
Status: proved/agent

Let A be basic finite-dimensional over a field. Select e once for all the primitive types occurring in the socle of the left regular module. Write B=eAe, G=eA, C=End_B(G)ᵒᵖ, and R=A/AeA. There is an inclusion A→C by right multiplication. Indeed its kernel as a left A-module is killed by e since eA→eC is an isomorphism, by evaluation on the B-summand of G. A nonzero left ideal always has a simple submodule of a type supported at e. Put J=C/A, with its left R-action and its ordinary right A-action. These are all finite modules and algebras.

Suppose id(_A A)=2 and id(A_A)=∞. There is a simple left B-module L and a nonzero finite left R-module M, embedded into J to the power dimₖ Hom_B(L,G), with the following properties.

- As **right** A-modules, Hom_B(L,G) embeds in Ext¹_A(M,A), which itself embeds in a finite sum of eA.
- The left A-module M has zero Hom into every left A-module of finite projective dimension, of arbitrary cardinality.
- For every primitive i with Hom_B(L,eAeᵢ)≠0, Jeᵢ admits no embedding in a left module of finite projective dimension. In particular if C or J has finite left projective dimension, symmetry holds at dimension two.

Here eAeᵢ means the B-module eA eᵢ, allowing i outside e. In a two-simple algebra of left regular dimension two write S for the simple missing from the left regular socle. In any failure Ext¹_A(S,A) is a nonzero torsionless right module and Ext¹_A(S,Aeᵢ)≠0 at **both** primitive targets. The second regular Ext of S is also nonzero. These restrictions concern the ordinary Ext of the same simple.

## The saturation of the regular module

For every left R-module N there are Hom_A(N,C)=0 and Ext¹_A(N,C)=0. The first is the adjunction Hom_A(N,Hom_B(eA,G))=Hom_B(eN,G). For the second, a short exact sequence with submodule C and quotient N becomes an isomorphism on the first map after applying e. The unit of restriction and coinduction on its middle term yields a retraction, since the unit on C is invertible. Thus the connecting map identifies Hom_R(N,J) with Ext¹_A(N,A), naturally with its right A-action. In particular J≅Ext¹_A(R,A) as a left R, right A-bimodule.

A two-sided failure at the indicated finite dimension gives a nonzero ordinary left X with RHom_A(X,A)=0 that preserves monomorphisms of finite right projectives under tensor. [The simultaneous injection tests](2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md) Write Z=eX and W=R⊗_A X. Each finite right projective eᵢA embeds in a finite sum of eA: inside C, precompose maps from eA eᵢ to G with a finite free B-cover of eA eᵢ. The left multiplication inclusion eᵢA⊂eᵢC and eC=eA give the claimed right A-monomorphism. Consequently Z≠0, by tensoring these monomorphisms with X. Every simple left B-module embeds in G, since its corresponding simple at e embeds in A. Thus any chosen simple quotient L of Z has U=Hom_B(L,G)≠0. Such a quotient exists since the radical of B is nilpotent.

Hom and first Ext from X to A vanish. The quotient C→J therefore induces a right A-isomorphism

    Hom_B(Z,G) ≅ Hom_A(X,C) → Hom_A(X,J) = Hom_R(W,J).

In particular W≠0. For a k-basis of U view its members as maps X→J by this comparison and precomposition with Z→L. Their simultaneous image is a finite nonzero R-module M⊂J^(dim U). Since X surjects onto M, evaluation embeds U in Hom_R(M,J), and Hom_R(M,J) embeds in Hom_B(Z,G). A finite-dimensional submodule of the latter embeds into a finite sum of G by evaluating at finitely many elements of Z: the kernels intersect in zero and finite-dimensional descending chains stabilize. This proves the asserted embeddings. For each i in the statement, a nonzero map L→eA eᵢ yields a nonzero map X→Jeᵢ by the same isomorphism.

In fact RHom_A(X,P)=0 for every left module P of finite projective dimension. Arbitrary products of copies of A are in this orthogonal since products of vector spaces are exact. Every free left module is a summand of such a product, by splitting the inclusion of a vector-space direct sum in its product over k and tensoring with the finite-dimensional A. This handles arbitrary projectives, and the general case follows by the finite resolution. It gives Hom_A(M,P)=0 by surjectivity and excludes an embedding Jeᵢ→P for the indicated i. If C or J is perfect over A on the left, so is the other by the short exact sequence defining J, hence no failure is possible.

In the two-simple case e has one primitive type by [the two-simple resolution](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md). Every nonzero eA eᵢ contains the unique B-simple, and all these modules are nonzero by the choice of e. Both Jeᵢ are therefore nonzero. The algebra R is local, so its unique simple S embeds into each Jeᵢ. This gives Ext¹_A(S,Aeᵢ)≠0. Since W has S as a quotient, Hom_R(S,J) embeds in Hom_R(W,J), which embeds on finite submodules into finite sums of eA. This gives torsionlessness. The terminal injective in a minimal length-two resolution of the left regular has only the missing label, by the same two-simple resolution result.

## The first Ext can already be sincere and projective

To see the boundary, take the path algebra with r≥2 arrows xⱼ from 0 to 1 and s≥1 arrows yₕ from 1 to 0, with every xⱼ yₕ zero, writing paths in travel order. Use **right** modules in this example, or take the opposite algebra for the orientation above. Write Pᵢ=eᵢA. Since rad P₁≅P₀ˢ and rad P₀≅S₁ʳ, the right simple S₁ has projective dimension one and S₀ has dimension two. Both regular dimensions are two by the simple resolutions and their opposite analogues. Only S₁ embeds in the right regular module.

Dualizing the resolution of S₀ gives, in degrees zero through two,

    Ae₀ → (Ae₁)ʳ → (Ae₀)ʳˢ.

The first differential takes u to (uxⱼ)ⱼ. The second sends the j-th component vⱼ to its products vⱼ yₕ. Its kernel is (rad Ae₁)ʳ, since every positive-length path ending at 1 ends in an xⱼ and each yₕ is nonzero. Now rad Ae₁ is a direct sum of r copies of Ae₀ by right multiplication by the xⱼ. In these coordinates the first differential inserts the diagonal into r of the r² copies. Hence

    Ext¹_right(S₀,A) ≅ (Ae₀)^(r²−1).

This is a sincere projective left module. The corner at 1 is the radical-square-zero local algebra on the rs paths yₕxⱼ, and R=k at 0. Here J on the right is a sum of copies of the finite-projective-dimension simple S₀. Thus the separate requirement that Jeᵢ admit no finite-projective-dimension embedding matters even when the first Ext has both desired primitive components and is itself projective.
