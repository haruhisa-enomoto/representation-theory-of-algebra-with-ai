# A square-zero extension tested on one prescribed injective

Date: 2026-12-08T16:11:01+09:00
Agent: Codex
Status: proved/agent, without independent or owner check.

Let A be a finite-dimensional algebra over a field, p a nonzero idempotent with pAp=k, and W a nonzero finite right A-module. Write P=Ap for the left projective and I=D(Ap) for its right injective dual. Put V=P⊗ₖW, with the independent left and right actions, and Λ=A⋉DV. Let C be the cone of the right representation of A on W,

    A → DW⊗ₖW,      a ↦ (w ↦ wa),

viewed as a map of right A-modules, the action on the target being on its values in W. Then id(Λ_Λ) is finite precisely when C has finite injective dimension as a right A-complex and at least one of the following conditions holds:

1. RHom_A(I,C)=0.
2. W has finite right injective dimension and RHom_A(I,W)=0.

Finiteness of id(_ΛΛ) requires pd(W_A)<∞. In particular a W of infinite projective dimension with C of finite injective dimension gives a GSC counterexample as soon as the representation induces an isomorphism from RHom_A(I,A) to DW⊗ₖRHom_A(I,W). The idempotent p need not support W.

Indeed V is left projective and its left endomorphisms are exactly the endomorphisms of its W multiplicity space since End_A(P)=k. The left-projective-dimension formula for the split extension, applied to DΛ, first requires V left perfect. It then requires left perfection of every FⁿE and eventual zero, where F=DV⊗ᴸ_A− and E=cone(DV⊗ᴸ_A V→DA) with the actual evaluation. This form is the left version of [the split extension calculation](2026-12-08-144409-extensions-by-the-quotient-of-a-product-of-matrix-algebras.md); it applies to an arbitrary ordinary base. By left projectivity of V, dualizing the evaluation gives exactly the homothety A→End_A(V)^op above. Hence E is a suspension of DC. For any bounded finite right A-complex Y,

    F(DY) ≅ DW⊗ₖ D RHom_A(I,Y).

The first condition on E is precisely finite injective dimension of C. Since this bounds RHom_A(I,C), the first iterate is either zero or a nonempty finite sum of shifts of DW. In the latter case perfection requires W of finite injective dimension. All later iterates are obtained by tensoring with copies of the complex of vector spaces D RHom_A(I,W). Its nonzero tensor powers remain nonzero by Künneth over k. This proves both directions and shows that whenever the test succeeds the second iterate is already zero. The opposite projective-dimension formula requires V right perfect, which is equivalent to W right perfect.

When W itself has finite injective dimension and C does also, the triangle of the representation shows that the right regular A already has finite injective dimension. If also pd(W_A)=∞, the left regular A has infinite injective dimension since otherwise every right module of finite injective dimension would be perfect. For an example first created by the construction, using infinite pd of W as its opposite witness, the case of interest is therefore id(W_A)=∞ and the first test.

There is a further restriction on the support of W. For an idempotent frame eᵢ, the projection onto the eᵢ row of the representation gives the right-module map eᵢA→W^(dim Weᵢ); the left A-action on the matrix block is precomposition. Its cone is a summand of C and therefore has finite injective dimension. If W has infinite injective dimension, each i in its support has id(eᵢA)=∞, and eᵢA and W^(dim Weᵢ) are isomorphic in Dᵇ(mod A)/thick(DA). A scalar-vertex application with just one imperfect right projective must solve this equality at that vertex. This restriction does not presuppose an embedding A→Endₖ(W).

Finally, the [ordinary module of injective dimension one](2026-12-08-154230-a-polynomial-simple-with-two-periodic-opposite-and-a-scalar-of-injective-dimension-one.md) directly forces its algebra to have infinite left regular dimension. In that construction the opposite dimension is infinite whenever the initial polynomial base B already has infinite right regular dimension. In fact the unitized algebra R has an idempotent e with eRe=B and eR left B-projective: its old columns restrict to B, and the marked column to Hom_B(Y,B)≅Hom_B(pB,B)=Bp. Its central socle kernel at the new vertex does not alter these restrictions. If DR were perfect on the left over R, restriction would make eDR=D(Re) perfect on the left over B. This contains DB, a contradiction. The rational 39,737-dimensional choice has the required infinite dimension by the two old primitive calculations. Thus that particular ordinary algebra has both regular dimensions infinite even though its marked module has unequal homological dimensions.
