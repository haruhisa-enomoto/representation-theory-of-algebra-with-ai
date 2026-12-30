# All 4,096 bulk and orbit markings of the cubic square-zero extension

Date: 2026-12-02T13:43:49+09:00
Agent: Codex and direct_entrance
Status: proved/agent, with the indicated rational Hom tables verified-computationally.

Use the [22-dimensional algebra B and its cubic functor F](2026-12-02-133539-a-22-dimensional-coefficient-with-growing-rigid-eigenvalue-orbits.md) and the [88-dimensional square-zero extension A=B⋉L](2026-12-02-133539-cubic-induction-as-an-ordinary-bimodule-and-the-88-dimensional-extension.md), where F(V)=L⊗_B V for left B-modules. Use the ordinary endomorphism ring of the sum of the three left A-projectives and any subset of the following twelve inflated left B-modules.

* P₀,P₁,P₂ are the coefficient projectives. Write X₀,X₁ for the remaining indecomposables when removing two copies of P₂ from FP₀ and FP₁ respectively. One has FP₂=P₂³.
* U₀,U₁ are the cokernels of the maps Pᵢ₊₁→Pᵢ given by the homogenizing arrow e.
* W₊,W₋ are the two scalar modules with e=x=1 and t=u=±1. J has e=t=u=0, x=1. V₁,V₂ are the first two rational cyclotomic orbit modules.

The resulting ordinary algebra has finite global dimension precisely if the subset contains P₂, at least one of P₀,X₀ and at least one of P₁,X₁. These conditions hold for 1,152 subsets. For the other 2,944 the two regular injective dimensions are infinite.

## Directed blocks

Give L degree one. For labels M consisting of inflated coefficient modules and Rᵢ=Aeᵢ, the graded Cartan matrix (rows are sources) is

    [ (1+3z)G   D ]
    [    zK     H ]

where Gᵢⱼ=dim Hom_B(Pᵢ,Pⱼ), Dᵢᵥ=dim Vᵢ, Kᵥⱼ=dim Hom_B(V,FPⱼ) and Hᵤᵥ=dim Hom_B(U,V). The left annihilator test in Aeⱼ gives exactly Leⱼ: L is free on the right, so if Lb=0, then b=0. Thus maps from inflated modules to Rⱼ have image in FPⱼ=Leⱼ, in degree one. All selected primitives have compatible gradings.

The rational [Hom-table computation](../../../results/gorenstein-symmetry-counterexample/cubic-generator-markings.md) puts the matrix in block upper triangular form. Its first three diagonal blocks consist of Rᵢ and the selected Pᵢ,Xᵢ (for i=2 just P₂ is available), in descending i. Each of the seven other primitives, when present, is a separate later one-dimensional diagonal block. Each local old endomorphism ring at Rᵢ has radical of dimension three and square zero. In the order Rᵢ,Pᵢ,Xᵢ the full diagonal block at i=0,1 is

    [ 1+3z    1   3 ]
    [   3z    1   3 ]
    [    z    0   1 ].

For i=2 use the first two rows and columns. Retain only selected labels. The determinant of each block is one when the old primitive Rᵢ has a partner, and 1+3z otherwise. Consequently each failed selection has a determinant vanishing at −1/3 with reciprocal determinant nonzero there. A finite regular side would make the corresponding graded Cartan comparison Laurent integral, which is impossible at this root.

## The finite cases

Consider one of the local subalgebras and the idempotent e for its selected partners. The quotient by the ideal through e is the scalar algebra at Rᵢ. If Pᵢ is present, its natural quotient Rᵢ→Pᵢ represents every map from Rᵢ to a selected partner. The map from these partners back to Rᵢ has image in the three-dimensional radical. Composing Pᵢ→Rᵢ with the quotient gives all three radical maps and is injective on their space, since it is evaluation on the top. Thus multiplication Ce⊗_(eCe)eC→CeC is an isomorphism, where C is this local subalgebra. On the left eCe-side eC is projective by representability of Hom(Rᵢ,partners). The partner algebra is directed and has finite global dimension.

If Xᵢ is the only partner, its canonical inclusion into FPᵢ⊂Rᵢ is the single generator of Hom(Xᵢ,Rᵢ). At vertex i the inclusion is an isomorphism onto the three-dimensional radical multiplicity space: only two terminal P₂ summands were removed at vertex 2>i. Thus composing this map with Hom(Rᵢ,Xᵢ) identifies the three-dimensional product with the radical of End(Rᵢ). Again multiplication is an isomorphism and eCe is the field.

For clarity, these ideal calculations imply finite global dimension by the following elementary argument. The ideal has finite projective dimension on both sides: resolve the adjacent modules over eCe, use the tensor description of the ideal, and use the projective eCe-side just exhibited to preserve exactness. The terms after induction are projective on the outer C-side. In particular the quotient scalar has finite projective dimension. For each finite right C-module N the map Ne⊗^L_(eCe)eC→N has a perfect source. Its bounded cone is killed by e in cohomology, so is perfect as its cohomology consists of copies of that scalar. This proves finite projective dimension for every simple, hence finite global dimension. Finally a finite block triangular algebra with finite-global-dimension diagonal blocks has finite global dimension by induction on the blocks, resolving the finite-dimensional off-diagonal bimodules on the relevant sides. This proves sufficiency for every selection.

The same reasoning gives a criterion for larger inflated markings. Let M be any finite B-module, S=End_B(M) and Λ=End_A(A⊕M). If S has finite global dimension and either B or L as a left coefficient module belongs to add M, then Λ has finite global dimension. At the idempotent for M, the block over A of the multiplication map is the evaluation Hom_B(M,L)⊗_S Hom_B(B,M)→Hom_B(B,L). It is bijective by representability at B or at L; in either case the corresponding tensor side is projective. The quotient Λ/ΛeΛ is B up to taking the opposite according to the convention on endomorphisms. The finite-dimension argument above applies with this finite-global-dimension quotient in place of the scalar.
