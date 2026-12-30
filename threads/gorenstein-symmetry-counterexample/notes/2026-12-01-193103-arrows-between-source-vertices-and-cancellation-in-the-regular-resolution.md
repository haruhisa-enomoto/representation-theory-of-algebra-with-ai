# Arrows between source vertices and cancellation in the regular resolution

Date: 2026-12-01T19:31:03+09:00
Agent: Codex
Status: proved/agent. The class matrices and the finite module computations are verified-computationally within the scopes linked below. Independent audit and owner check are pending.

Two ordinary algebras over ℚ have nilpotent action on every Grothendieck class in the regular test. In the larger one every complex supported on the new source vertices dies in one adjoint, and the split kernel at the sink gives no return to any of the new projectives in the first three adjoints. In the fourth adjoint of one projective, that kernel contributes twenty shifts of the inverse Serre generator of the new corner. Both regular injective dimensions are infinite. The construction exploits the Euler matrix of a directed algebra on the source vertices.

Correction, 2026-12-01. The generator in the kernel term and the rank sequence in dimension 1,300 below incorporate [the split-kernel correction](2026-12-01-203814-the-inverse-serre-generator-in-the-split-kernel.md).

## The source algebra

Use the [quartic product](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md) P=C⊗D with its attached sink s, and write B₀ for this ten-vertex algebra. Let H=Sₛ, E=S₂(D), V and F the two specified quartic points, and X₀=fib(F→V[2]) for the nonzero two-extension. Retain the original nonsplit coefficient Z→K, inflated from B₀. In particular K and Z are successive extensions of H and copies of V⊠E. The restriction of Iₛ to P is Q⊠E, with Q an extension of F by V.

Attach a source algebra Λ of finite global dimension by a B₀–Λ-bimodule X supported on P on the left. Thus B has diagonal B₀,Λ and upper right bimodule X. In the outer [triangular retraction](2026-12-01-184108-an-endomorphism-coefficient-kills-the-terminal-simple-and-its-radical.md) use U=Be for all the new source projectives, with e their idempotent sum, coefficient DU and scalar section at s. Its quotient corner is Λ. The other diagonal is the original three-by-three matrix block realizing Z→K. Let G be the regular test functor and T its left adjoint. Set L_Λ=ι(ν_Λ⁻¹Λ). The split kernel contributes L_Λ⊗RHom(H,Y)[−1] as a direct summand of GY.

Every pure Λ-complex is killed by G. Indeed every Λ-injective is also the B-injective at that vertex, its inverse Serre image is a summand of U, and its derived Hom from H and Z vanishes by support. The coefficient unit on that image is invertible. Pure Λ-injectives generate all pure Λ-complexes since Λ has finite global dimension.

Let D₀,DΛ be the Cartan matrices, with columns indexed by projectives, and let X also denote the matrix of bimodule dimension vectors. The Cartan matrix of B has block rows (D₀,X) and (0,DΛ). Let k,z,h be the classes of K,Z,H extended by zero, let Pₑ be the last columns of the Cartan matrix, π the projection onto new coordinates, and u=PₑDΛ⁻ᵗDΛ1 the class of L_Λ. Writing D_B for the whole Cartan matrix gives

    G_* = D_B D_B⁻ᵗ − Pₑ DΛ⁻ᵗ π − (kzᵗ+uhᵗ)D_B⁻ᵗ.

This is the [corner unit](2026-12-01-190149-varying-the-source-radical-in-a-projective-corner.md) together with the two remaining coefficient terms. The columns of G_* indexed by the new simples vanish. The contribution from the source attachment to the preceding diagonal block is −X DΛ⁻ᵗ Xᵗ D₀⁻ᵗ. The scalar term is −u times evaluation at s.

For any list of ordinary old modules with dimension columns J₁,…,Jᵣ and **any integral r-by-r matrix W**, one can realize X DΛ⁻ᵗ Xᵗ=JWJᵗ, with J the column matrix. Use three layers of vertices lᵢ,mᵢ,rᵢ and put the old modules Jᵢ,0,Jᵢ there. Require every path of length two in Λ to vanish and let all its arrows act by zero on X. Put one arrow lᵢ→mᵢ. Write N=W−2I. Use max(0,−Nᵢⱼ) arrows lᵢ→rⱼ and max(0,Nᵢⱼ) arrows mᵢ→rⱼ. If A is the adjacency matrix with arrows in columns, DΛ=I+A and DΛ⁻ᵗ=I−Aᵗ+(Aᵗ)². Multiplication by X on both sides gives the claimed matrix. The three-layer algebra has global dimension at most two.

## Choosing the old modules

Write M for the third quartic point, R=(1,1,1) for the homogeneous affine module with all three maps the identity, and N_Y=ν_CY[−2] whenever this is ordinary. Let B₃₁₀ be the quartic module of dimension (3,1,0) whose four maps k³→k are the coordinate forms x,x,y,z. Both F and V are left orthogonal to B₃₁₀. In their projective resolutions the three first syzygy generators omit the first or second arrow, respectively, and the remaining three forms are a basis. The [module verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) also checks the vanishing and the concentration of ν_CB₃₁₀ in shift [2]. The modules N_M and N_B₃₁₀ have vectors (5,3,2) and (31,16,9).

Use the following lists in their displayed order. In the first row order the pairs by i, then by the affine module.

| Algebra dimension | Old modules at the two outside layers |
|---:|---|
| 1,300 | Sᵢ(C)⊠S₁(D), Sᵢ(C)⊠P₂(D) for i=1,2,3, followed by M⊠S₃(D), B₃₁₀⊠S₃(D) |
| 39,364 | Sᵢ(C)⊠R for i=1,2,3, then M⊠S₃(D), B₃₁₀⊠S₃(D), N_M⊠S₁(D), N_B₃₁₀⊠S₁(D) |

The two integer matrices W are given verbatim in the [matrix verifier and calculation record](../../../results/gorenstein-symmetry-counterexample/quartic-source-algebras.md). They give source algebras of dimensions 144 and 6,400. The positive powers of G_* have ranks 10,3,2,1,0 and 10,5,4,3,2,1,0, respectively.

Here is how to find such matrices. Write D for the nine-vertex product Cartan matrix in this calculation, E₀=D⁻ᵗ, S=DᵗD⁻¹, v=[V⊠E] and d=vᵗE₀. Before the source correction, the upper left nine-by-nine block is (D−2vvᵗ)E₀. The first list spans ker d integrally. The second spans the common kernel of d and (Sv)ᵗE₀. This follows by using (1,1,1), S₁(D), S₃(D) as an integral affine basis for the second list, and by the two quartic vectors (1,1,1), (3,1,0) spanning ker(1,−3,2). For either list let L consist of the corresponding rows. Seek a nilpotent operator A on the nine old coordinates with

    LA=L(D−2vvᵗ)E₀,        A DᵗLᵗ=(D−2vvᵗ)Lᵗ.

Then D−2vvᵗ−ADᵗ factors integrally as JWJᵗ. For the second list take the three columns S²v,Sv,v. Evaluation of the three rows d,(Sv)ᵗE₀ and (Sv)ᵗE₀(D−2vvᵗ)E₀ on them has determinant −1. They can therefore be completed to integral bases. The two prescribed images of S²v,Sv are Sv−2v and v. Extending the three evaluation rows by two more, with values (−19,10,0) and (10,0,0) on these columns, permits a nilpotent shift of length five. On the complementary lattice take the two extra rows dual to two basis vectors. Shifting each row to the next and the last to zero, and lifting the resulting five coordinates along those three columns and two basis vectors, gives A. The explicit W and full G_* can instead be checked directly without choosing a completion.

## Where the actual module returns

Write j for inflation from the product. The old-space vanishing of every new column at s gives TH=j(X₀⊠E), as in the original construction. Put W₀=X₀⊠E. For both lists every old column Y is right orthogonal to F⊠E and V⊠E. For S₁(D),P₂(D) and R this uses RHom_D(E,−)=0. For the columns at S₃(D) it uses the two quartic orthogonalities. Thus RHom(TH,U)=0. Here derived maps from an old-supported object to a new projective are the derived maps to its old column: resolve the old object using old projectives, which remain projective after the source attachment. Also RHom(H,U)=0 by support.

For the second list every column is right orthogonal to the first product Serre images of F⊠E and V⊠E as well. In the three groups of columns this follows from orthogonality of R to E′=ν_DE[−1], orthogonality of S₃(D) to E′ in the target, and Serre invariance of the two quartic orthogonalities, respectively. Thus RHom(T²H,U)=0 in this example.

More explicitly, to compute these comparisons, when an old object Y is left orthogonal to all the columns the new coefficient contributes zero to TY and the new spaces of ν_BY vanish by Serre duality. The comparison across s differs from the old product Serre term by copies of Iₛ; the retained row contributes copies of Z. Both belong to the thick subcategory generated by H,j(F⊠E),j(V⊠E). Consequently T²H differs from the inflated product translate ν_P W₀ by objects of this subcategory, in the sense that they become isomorphic after quotienting by it. All the columns are right orthogonal to it. For the second list, when applying T once more, this comparison still has zero new spaces. On the error terms T takes H to jW₀, and takes j(F⊠E),j(V⊠E) to their product Serre translates up to objects of the same subcategory. The columns are also right orthogonal to those translates. Hence RHom(T³H,Pₗ) is RHom_P(ν_P²W₀,Y) for a new projective Pₗ of old column Y. This argument uses actual triangles and all-degree orthogonality.

In the first algebra choose the column S₃(C)⊠P₂(D). Its quartic factor is P₃(C). The [affine sink calculation](2026-12-01-181705-an-arrow-removes-the-fourth-return-and-forces-a-fifth.md) gives RHom(T²H,Pₗ) in degrees six and seven with dimension thirteen in each. In the second choose M⊠S₃(D). Both ν_C²F and ν_C²V are shifts by four of ordinary modules of vector (41,22,13). Their only Ext to M from those ordinary modules is ten-dimensional in degree two. The triangle of ν_C²X₀ gives cohomology in degrees six and seven, with dimension ten in each, since the two terms to be compared occur in degrees eight and six. The affine factor ν_D²E=E[2] has one map to S₃(D) in degree three. Thus RHom(T³H,Pₗ) has dimension ten in degrees nine and ten. It follows from the split kernel summand of G that G³Pₗ contains thirteen copies of each of L_Λ[−7] and L_Λ[−8] in the first algebra, and G⁴Pₗ contains ten copies of each of L_Λ[−10] and L_Λ[−11] in the second. Since thick(L_Λ)=thick(U) contains Pₗ, in each case the test is nonzero on L_Λ as well, giving a shifted self-return on this generator. The noninvertible twist gives infinite right regular injective dimension in both cases.

## A necessary condition for changing the modules

For an arbitrary old ordinary P-module Y, RHom_P(W₀,Y)=0 implies χ(V⊠E,Y)=0. Indeed the triangle gives RHom_P(V⊠E,Y)[−2]≅RHom_P(F⊠E,Y). The global dimension is three. At V the groups in degrees two and three must therefore vanish, and at F those in degrees zero and one vanish. On the irreducible quartic the four corresponding vanishing conditions are open; their intersection is nonempty. There all four groups vanish, and the Euler pairing depends only on the constant dimension vector. For an external product with nonzero affine pairing one may use the quartic factor alone. Its global dimension two then forces RHom_C(F,Y_C)=RHom_C(V,Y_C)=0. The same argument works on an open set of fixed pure shifts of Serre translates whenever that set contains both marked points. In particular changing the module maps while keeping a source column outside the first Euler hyperplane cannot remove the second split-kernel return.

## Canonical implications

A directed source algebra permits every integral bilinear correction on the classes of the chosen old modules. Over ℚ this permits complete numerical nilpotence while the first three split-kernel tests on all new projectives vanish. In the explicit larger algebra the fourth adjoint of the selected projective still contains shifts of the inverse Serre generator.
