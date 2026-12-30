# A projective row kills the positive field cokernel and every unused summand forces both regular returns

Date: 2026-11-18T18:43:09+09:00
Agent: Codex /root
Status: proved/agent over ℚ. Independent audit and owner check are deferred.

Let Pᵢ=Γeᵢ, Gᵢ=eᵢΓ and Rᵢ=eᵢJ for the original five-vertex Γ. In the ordinary triangular construction take P=Pᵢ, B=Gᵢᵇ, C=Rᵢ, with b≥1. Use the evaluation Pᵢ⊗Rᵢ→J for the original triangular action and zero for the added action. Choose old modules M,U with Mᵢ=Uᵢ=0 and any first product (fⱼ,φ):M→J eᵢ ⊕ Uᵇ. Here fⱼ denotes the component into the original ideal. These choices give an exact calculation of the tensor after coinduction and kill the inflated projective right row in one step.

## The tensor on coinduced inputs

Write Λ for the triangular base, E for the right projective simple at its new vertex, and Q,Q′ for signed left and right tensor. The exact left coinduction is τZ=(Z,Zᵢ,ev), with ev:Pᵢ⊗Zᵢ→Z. It is fully faithful on bounded derived categories since restriction is its exact left adjoint and restriction of τ is the identity. Define the Γ-bimodule complex

    L = cone(M⊗Gᵢ → J ⊕ Uᵇ⊗Gᵢ).

Its first component sends m⊗w to fⱼ(m)w. Its second is φ⊗1. On coinduced inputs there is a natural isomorphism QτZ≅τ(L⊗ᴸΓZ). Indeed the unsigned old part is J⊗ᴸZ ⊕ Uᵇ⊗Zᵢ and the field is (J⊗ᴸZ)ᵢ, acting by evaluation. The signed source is M⊗Zᵢ. On the original part its map is induced by fⱼ and evaluation, and on the added part it is φ⊗1 since the structural map of τZ at i is the identity. The two added old modules have zero i coordinate. This identifies the cone including its structure map. The same verification of the old and field parts for a general input shows that the output is coinduced, since evaluation at i is an isomorphism from the output field to its old space there.

Write rGᵢ for the right row inflated with zero field. There is a short exact sequence E→Ind Gᵢ→rGᵢ. One has Q′E=Ind Rᵢ and Q′Ind Gᵢ=Ind Rᵢ. For the second equality the ordinary tensors with U and M vanish by Uᵢ=Mᵢ=0, and Gᵢ is projective. On the inclusion of the field at the identity of eᵢΓeᵢ the induced tensor map is the identity of Ind Rᵢ by the evaluation action. Thus Q′rGᵢ=0 independently of the first product. This changes the outcome of the [surviving inflated row at zero](2026-11-18-184252-a-terminal-source-matches-all-positive-extensions-and-the-inflated-projective-row-returns.md).

The graded determinant is one whenever dim M=b dim U. Indeed the Euler row of Gᵢ is eᵢᵗ and that of Rᵢ is eᵢᵗA for A=dim(J) dim(Γ)⁻¹ in matrix coordinates. The mixed term of the determinant cancels for proportional vectors, and its remaining nonconstant part is b y eᵢᵗ(1+yA)(1+yA)⁻¹ dim U=b y dim Uᵢ=0.

## A 465-dimensional algebra whose positive marked cokernels die

Take i=4, b=1 and M=U=V⊕P₀, where V is the shifted original column on vertices one and two. Set φ=1 on V and zero on P₀. Let fⱼ include P₀ as any bottom line of J e₄ and vanish on V. This product is injective. For every old W in every degree j≥1 the map Extʲ(U,W)→Extʲ(M,W) induced by φ is an isomorphism, and fⱼ induces zero. Each added positive block therefore has field inclusion E→Ind G₄ with cokernel rG₄, killed by Q′. This realizes the eventual positive field isomorphisms themselves. Original target terms whose extension groups are nonzero still enter the full regular evaluation.

Here the effective L is the ordinary bimodule J/(P₀⊗G₄) ⊕ P₀⊗G₄. In the quotient the removed line is the chosen one in e₀J e₄. Indeed the identity on V cancels those two terms of the cone and the remaining map is the specified bottom inclusion. The ordinary triangular algebra has dimension 465. In the [dimension formula](2026-11-18-175617-an-original-row-quotient-forces-right-infinity-through-its-kernel-triangle.md#the-integral-vector-and-its-first-product) the projective column has dimension 31, J e₄ has dimension 60, the rows B,C have dimensions 1,4, their evaluations on P₄ have dimensions 1,2, and |U|=|M|=5.

## A direct summand at any vertex

For any i assume the effective bimodule L has a direct summand Y⊗Gᵢ with Y an ordinary nonzero module and Yᵢ=0. This occurs, for example, when Y is a direct summand of Uᵇ whose projection annihilates φ. Then both regular dimensions of the ordinary triangular algebra are infinite. The hypothesis allows any choice of fⱼ and any other summands of U.

The old arrows join adjacent vertices. Since Yᵢ=0, its lower and upper parts split; retain any nonzero part. Let s be its largest nonzero vertex. Whenever Xᵢ=0 we have L⊗ᴸX=J⊗ᴸX. If X is an ordinary module supported through j<4 this tensor is ordinary, is supported through j+1, and has dimension 2 dim Xⱼ at j+1. Indeed all original right row relations are at four, Rⱼ₊₁ has exactly two generators at j, and rows further up start above j. The tensor also preserves any lower support bound in these steps: Rₖ is generated at k−1 and k, or just at zero for k=0. [Original projective row presentations](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)

If s<i, after i−s steps the space at i has dimension 2ⁱ⁻ˢdim Yₛ≥2. The next tensor supplies at least two copies of Y. If Y lies above i, after 4−s steps we obtain an ordinary Z still above i with dim Z₄=2⁴⁻ˢdim Yₛ. The next tensor is J⊗ᴸZ. At i its ordinary part vanishes and its first homology consists of at least two copies of Z₄. Indeed the generators of Rᵢ evaluate to zero, while its first projective term is G₄ with multiplicity 2,10,20,20 for i=0,1,2,3 respectively. Tensoring once more supplies at least two copies of Y with the same shift. This includes s=4.

It follows that τY is a direct summand of arbitrarily high signed left powers; in one return power there are at least two copies. Finite left regular dimension gives the left version of the [eventual Hom comparison](2026-11-18-160711-two-required-tensor-vanishings-and-the-central-extension-of-the-first-raising-module.md#transporting-vanishing-across-the-regular-evaluation). It applies to τY and all its successive signed tensors since each belongs to the thick subcategory generated by arbitrarily high powers. It would preserve the endomorphism dimension all the way to the return power. Two copies already have four times dim End(τY)>0, a contradiction.

For the right dimension the intermediate row of the signed coefficient is the ordinary Ind Rᵢ. Its dual is τ D Rᵢ. In the forward regular evaluation Qτ D Rᵢ→D(eₚΛ) the target is the left intermediate simple. The source contains copies of τY since (D Rᵢ)ᵢ has dimension 2,12,12,12,2 at the five respective choices of i. They map to zero: Yᵢ=0, so τY is the old inflation and a map to the intermediate simple vanishes. Their shifts split from the regular cone and survive by the preceding return. This proves right infinity, including for the 465-dimensional algebra.

## Exact positive comparison on every module

At any of the five choices of i suppose dim M=b dim U and φ induces an isomorphism Ext¹(Uᵇ,W)→Ext¹(M,W) for every old W. If φ is not an isomorphism of modules, then the preceding direct-summand obstruction applies.

First φ has an inverse modulo maps through projectives. For completeness, the universal extension of a module X by its syzygy ΩX is the sequence of its projective cover. Any natural transformation from Ext¹(X,−) to Ext¹(X′,−) sends this class to a class in Ext¹(X′,ΩX) whose pushout to the projective cover of X is zero. The exact sequence in the target variable shows that this class is pulled back from the universal extension along a map X′→X, unique modulo maps through the cover. Every extension with source X is a pushout of the universal one. Thus the inverse natural transformation is induced by a stable inverse to φ.

The components of φ between the sums of its nonprojective indecomposable summands now form an isomorphism. Indeed maps through projectives belong to the radical between nonprojective indecomposables, so the stable inverse gives an inverse there modulo the radical. By changes of source and target coordinates one can cancel this isomorphism. The remaining projective terms have the same dimension vector, hence the same multiplicity at each vertex since the old Cartan matrix is invertible. Cancel the invertible scalar blocks between copies at the same vertex. If anything remains, take the least vertex s of the remaining projectives. No remaining projective maps nontrivially into the target Pₛ via a radical entry. A nonzero radical map into Pₛ requires a source projective at a strictly smaller vertex. The projection onto this target copy therefore annihilates φ, after the indicated changes of basis. Its copy of Pₛ⊗Gᵢ splits off L regardless of fⱼ, giving both infinities as asserted.

## Canonical implications

An added projective row can kill the positive field cokernel in one tensor even with a nonzero original product. At any of the five vertices, every unused target summand returns with multiplicity at least two and enters both regular tests. A singular marked map identifying first extensions on every old target cannot produce an asymmetry in this construction under the equal-vector hypothesis.
