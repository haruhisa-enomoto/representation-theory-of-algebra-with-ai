# The large tilting kernel after quotienting by its finite summands

Date: 2026-12-04T21:37:47+09:00
Agent: Codex (big_tilting_indecomposables, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A have finite global dimension and finite dimension over a field, let K=Add T be the kernel of a big tilting module, and take a finite basic U∈K. Set Γ=End_A(U) and q:D(Mod A)→D(Mod A)/Loc U. For Y,Z∈K there are natural identities

    Hom(qY,qZ) = Hom_A(Y,Z) / [Add U](Y,Z),
    Hom(qY,qZ[p]) = 0 for p>0.

The ideal [Add U] allows factorization through arbitrary coproducts of U and their direct summands. The image qT generates the quotient as a localizing subcategory: T generates D(Mod A) since its finite Add T-coresolution generates A, and q preserves coproducts.

In addition, if R∈K has no finite direct summand isomorphic to any indecomposable summand of U, the kernel of End_A(R)→End(qR) is nilpotent. More generally all composites of a fixed bounded number of maps through Add U among such R's are zero. Idempotents of End(qR) therefore lift. Direct summands of qR lift to direct summands of R, and the lift of a nonzero indecomposable summand is indecomposable; the local-endomorphism-ring property also lifts. Conversely the image of a nonzero indecomposable summand of R is again indecomposable, and the local-ring property descends.

For a finite maximal oversized test W take U=W and write T=W'⊕R with W' in Add W and R without finite summands. Hence qT=qR and every lifted nonzero summand is infinite-dimensional. The universal existence of an infinite-dimensional indecomposable summand in T is equivalent in this finite maximal case to the existence of any indecomposable summand of qT. Before taking the quotient, an arbitrary infinite indecomposable direct summand X of T need not lie inside a previously chosen complementary R; nevertheless X has no summand in common with W. Its quotient qX is nonzero indecomposable by the same nilpotent-ideal proof, and is a summand of qT. These statements apply to a nonmaximal finite test as long as its finite kernel has finitely many types and U is taken to be their sum.

## The localization computation

The functors j_!=−⊗ᴸ_Γ U and j^*=RHom_A(U,−) identify D(Mod Γ) with Loc U and give its colocalization j_!j^*. The fully faithful assertion follows on Γ from self-orthogonality of U and extends to all complexes by compactness of U and preservation of coproducts. In particular the cone of j_!j^*Z→Z is right orthogonal to Loc U, and computes the right-adjoint image of qZ under Bousfield localization. Since U,Z∈K, j^*Z is Hom_A(U,Z) in degree zero. Choose a projective resolution P of this Γ-module in nonpositive degrees, and set C=P⊗_Γ U. Its terms belong to Add U. For Y∈K all Ext^{>0}_A(Y,C^i) vanish. A finite-length projective resolution of Y then computes RHom_A(Y,C) by the single ordinary Hom_A(Y,C) row. For the unbounded-left complex C, the comparison still holds: each fixed total degree receives only finitely many terms from the double complex because the resolution of Y has uniformly finite length. In particular this derived Hom has no positive cohomology. The long exact sequence for C→Z→q_*qZ now gives the positive vanishing and the asserted degree-zero quotient. Indeed its degree-zero kernel consists exactly of the maps factoring through the evaluation P^0⊗U→Z: each map from U to Z lifts by the chosen projective epimorphism P^0→Hom_A(U,Z), and the lifts from the different summands of any sum of copies of U combine to a map on the coproduct.

## Nilpotence

Let Γ have radical J with J^l=0. Write any composition of l+1 morphisms through Add U as a product passing successively through coproducts U^(I_i), by inserting their splitting maps if needed. Each of the l intervening maps U^(I_i)→R_i→U^(I_{i+1}) has all its matrix entries in J: between indecomposable summands of U either the two types differ, or the corresponding component cannot be a unit since such a unit would split that finite type off R_i. Coproduct matrices here are column-finite because U is finite. Every entry of the matrix product of those l maps is consequently a finite sum of products in J^l=0. Thus the full composite is zero.

The large Verdier quotient is equivalent to a full orthogonal subcategory closed under summands in a module-derived category, and has split idempotents. Idempotents lift modulo nilpotent ideals and such ideals lie in the Jacobson radical; a nonzero idempotent cannot vanish modulo the ideal. Apply this also to each lifted idempotent corner to obtain the correspondence of the preceding assertions.

## Unbounded negative maps of the large generator

If U is oversized, then in the SOP-032 setting

    Hom(qT,(qT)^(ℵ₀)[−j]) ≠ 0 for arbitrarily large j.

Indeed one may choose a countable-dimensional tilting representative T₀ with a countable-dimensional finite tilting coresolution of A. Its terms are summands of a countable coproduct of T (a section from a countable-dimensional module into a coproduct has countable support). Thus qA and qDA lie in thick((qT)^(ℵ₀)), since DA∈thick A. The compact-quotient theorem ([the negative-Hom obstruction](../CLAIMS.md#13-hom-finiteness-of-perfect-quotients-by-presilting-objects)) gives nonzero Hom(qA,qDA[−j]) in arbitrarily negative degrees; the perfect quotient embeds into the big quotient by compact localization. If (qT)^(ℵ₀) had eventual negative self-Hom vanishing the same would hold throughout its thick subcategory, by the exact Hom sequences. Finally take the coproduct out of the first Hom variable. For any finite maximal test all these negative maps come from the infinite remainder, since qT=qR.
