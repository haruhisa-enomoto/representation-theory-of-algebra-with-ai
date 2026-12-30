# A socle arrow from a sink to a source and the two orthogonal classes

Date: 2026-12-05T14:29:29+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let E be a finite-dimensional split basic algebra of finite global dimension d over a field. Choose distinct vertices v,w with v a source and w a sink. They need not be connected by an arrow. Form A by adding one arrow c:w→v and imposing that the product of c with every radical element on either side is zero. Write Sᵢ for the simple left diagram at i. There is just one indecomposable A-module not inflated from E. It is the length-two projective-injective carried by c. The following describe all other modules, and clarify a possible route to F11 in finite global dimension.

* The algebra A has finite global dimension precisely when RHom_E(Sᵥ,S_w)=0. In that case gl.dim A≤2d+1.
* Every mutually positive-Ext-orthogonal family on A, after removal of that projective-injective, consists of E-modules forming a mutually positive-Ext-orthogonal family for E. Moreover, one of the following two conditions holds for the entire family, including when it is infinite: RHom_E(X,S_w)=0 for every member X, or RHom_E(Sᵥ,X)=0 for every member X.
* Conversely every mutually positive-Ext-orthogonal E-family in either of these two complete perpendiculars gives such an A-family and can be joined by the new projective-injective.

These assertions include Hom in degree zero in the two additional tests. The second and third assertions hold even without the finite-global-dimension assumption on E, interpreting derived Hom degreewise. If the two E-perpendiculars above both exclude infinite families and at least one allows unbounded finite families, the algebra A realizes F11. Finite global dimension requires the additional single endpoint comparison. No pair E,v,w satisfying all of these requirements for F11 is presently exhibited here.

## Why the arrow has only one new representation

For an A-representation, let I_w⊆X_w be the sum of the images of all old arrows ending at w. Let Kᵥ⊆Xᵥ be the intersection of the kernels of all old arrows from v. The new c vanishes on I_w and takes values in Kᵥ. Choose a complement to I_w at w and a complement to Kᵥ at v. Because w is an old sink and v an old source, both complements separate off the one ordinary linear map X_w/I_w→Kᵥ from the rest of the diagram as a direct summand. Its indecomposables are the two vertex simples and the identity on a line. The first two were already E-modules. The last is the projective at w and the injective at v in A. This also proves that every maximal family on A contains this last module.

## Counting the number of traversals of c

Write J=Sᵥ⊗ₖD S_w as an E-bimodule, where D is vector-space duality. Then A=E⋉J with J²=0. For inflated E-modules X,Y, the normalized relative bar resolution separates derived Hom into terms indexed by the number r of J-factors. One can replace J by a nonpositive projective E-bimodule resolution with square-zero multiplication to take all tensors over E in the derived sense. The endpoints annihilate J, and two J's multiply to zero. Thus the differential preserves r. A term of length r is shifted up by r in Ext, so only finitely many terms contribute in any fixed degree. The term of length zero is RHom_E(X,Y). The term of length r≥1 is the tensor product over k

    RHom_E(X,S_w) ⊗ RHom_E(Sᵥ,S_w)^{⊗(r−1)} ⊗ RHom_E(Sᵥ,Y),

with its groups in total degree the sum of the displayed degrees plus r. Indeed J⊗ᴸ_E X=Sᵥ⊗ₖD RHom_E(X,S_w); evaluate the next tensor, and then the final Hom. For finite projective resolutions this is an isomorphism of complexes up to quasi-isomorphism, and the same computation in each bounded initial degree holds with infinite resolutions. Each factor is cohomologically nonnegative.

For a self-orthogonal family no length-one term may survive between any ordered pair. If a member X has RHom_E(X,S_w) nonzero, tensoring over a field forces RHom_E(Sᵥ,Y)=0 for every member Y. Otherwise the first alternative holds. Conversely either complete vanishing makes all the added terms zero. If RHom_E(Sᵥ,S_w)=0 only length zero and one occur, giving the bound 2d+1 on Ext between simples and hence on global dimension. If it is nonzero, take X=S_w, Y=Sᵥ. Each endpoint has its identity, and a nonzero class in the middle factor can be tensored with itself any number of times. This produces nonzero Ext in unbounded degrees. The finite-global-dimension criterion is also the rank-one instance of the general criterion for square-zero extensions by Minamoto and Yamaura, in their section on finiteness of global dimension. [Minamoto–Yamaura, arXiv:1710.01469v1](https://arxiv.org/abs/1710.01469v1)

For example let E=k(v→u→w) with no relations. The two endpoint simples have zero derived Hom since they are separated by two arrows in this hereditary algebra. Adjoin c with c(u→w)=0 and (v→u)c=0. The new algebra has dimension seven and global dimension exactly three. The two old arrows give Ext¹_E(Sᵤ,S_w) and Ext¹_E(Sᵥ,Sᵤ); their product in the length-one term gives Ext³_A(Sᵤ,Sᵤ)=k. This small calculation illustrates how a whole-category positive-Ext test can coexist with finite global dimension.

## Bounding additional types above finitely many old modules

There is a useful companion fact for constructing the two perpendiculars. Let C be any finite-dimensional algebra, U a finite C-module, and C[U] its one-point source extension. Suppose a collection of pairwise nonisomorphic indecomposable triples (L,Y,f:U⊗ₖL→Y) is mutually Ext¹-orthogonal. If every Y is in add G for one finite module G having r indecomposable types, the collection has at most r+1 members. There is no rigidity hypothesis on G or projectivity hypothesis on U.

To see this, identify add G with the injectives of a finite-dimensional algebra Γ with r simple types: first identify it with the projectives of its endomorphism algebra, using the appropriate opposite, and then apply the Nakayama equivalence. On these injectives the functor H(Y)=Hom_C(U,Y) is represented by a finite Γ-module F. Indeed evaluate H at the injective cogenerator DΓ, transporting it back along the equivalence. Its value is a right Γ-module, and its vector-space dual F has the desired property at DΓ by ordinary linear duality. Finite sums and idempotents extend the identification to every injective.

The resulting triples identify fully faithfully with (L,I,L⊗F→I) over Γ[F], where I is injective. They still have zero first Ext between them. In detail the space of extensions of two original triples whose old C-components are split is the cokernel of

    Homₖ(L,L′) ⊕ Hom_C(Y,Y′) → Homₖ(L,Hom_C(U,Y′)).

Its elements are the choices of the off-diagonal entry for the arrow after splitting both vertex sequences. Changes of splitting give exactly the displayed image. This space injects into ordinary Ext¹. In the transported triples every extension has split old component because the old target is injective, so precisely this same cokernel gives all Ext¹ there. Every new triple has injective dimension at most one. Embed it into the coinduced injective on I, adding copies of the injective source simple to make the map at L injective. The cokernel is supported at the source and is injective. The classical summand bound for a partial cotilting module of injective dimension at most one is the number r+1 of simple types. Applying it to each finite subset proves the assertion also for a collection originally of unspecified size. Duality gives the sink version.

This last observation controls new indecomposables whenever all the old restrictions of a self-orthogonal family are supported on finitely many isomorphism types. In particular if U is projective then self-orthogonality of triples forces mutual self-orthogonality of the old restrictions: the vertex-to-arrow derived Hom sequence surjects onto Ext¹_C(Y,Y′) and identifies the groups above degree one. The unrestricted finite-global-dimension F11 problem still needs a class with unbounded finite choices and control of both perpendiculars simultaneously.
