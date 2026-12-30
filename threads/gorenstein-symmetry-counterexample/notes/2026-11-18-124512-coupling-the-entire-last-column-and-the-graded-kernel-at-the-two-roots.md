# Coupling the entire last column and the graded kernel at the two roots

Date: 2026-11-18T12:45:12+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Allow an arbitrary left triangular action in the [two-induced-row construction](2026-11-18-124407-both-regular-dimensions-for-arbitrary-induced-rows-and-first-products.md). Write c for the dimension vector of its ordinary coefficient C and w=(1,−1,1,−1,1)ᵀ. If wᵀc≠0, both regular dimensions of the ordinary algebra are infinite, regardless of the two maps defining its products. This includes a 565-dimensional example over ℚ whose left triangular action covers an entire column of J, whose first product is nonzero, and whose graded Cartan determinant is 1+y². Its auxiliary right primitive has injective dimension five.

## A coupled induced module

Let P be a finite left projective over the original Γ and Λ=[[Γ,P],[0,k_p]]. Take the Λ-Γ bimodule E with Γ row J, p row D C and structural map h:P⊗ₖD C→J, an arbitrary Γ-bimodule map. Form H=E⊗_Γ e_ΓΛ. The source arms remain iM',T,k_g, with T=S_p, and the first cyclic product is any Γ-map f:M'→J⊗_Γ P in the (Γ,p) entry. This entry is closed under the left and right actions needed for f to define a bimodule map. Denote its signed cone by K. Still H⊗_Λ^L T=0 and K⊗_Λ^L T=iM'[1]. The projective resolution of T and its scalar endomorphism therefore make the auxiliary forward comparison an isomorphism, for every h and f.

If M'=0, both regular dimensions are infinite even without the condition on c. Indeed K=H. On right old inputs Ind Z it gives Ind(Z⊗^L J); the right lowering sequence gives unbounded finite projective dimensions. On any left old Λ-complex X it gives E⊗_Γ^L X_Γ. Its Γ restriction is J⊗_Γ^L X_Γ. On the inflated left lowering module iM_j the Γ-component survives at depth j and dies at depth j+1. One further application kills the whole complex, independently of its p-component. The left dimensions are therefore finite and unbounded as well, by the [inflated-module test](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md).

## Necessary compatibility of the graded kernels

Let u be the dimension vector of M', and let a be the vector of multiplicities of the old primitive projectives in P. Use G for the old Cartan matrix, J_c=2AG for the matrix of J, v=(1,4,6,4,1)ᵀ and B(y)=G+yJ_c. In particular det B(y)=1, G⁻¹v=G⁻ᵀv=w and ker A=kv. The Jordan block A has size five. The old column P, its J-tensor, and the (p,p) part of H have dimensions Ga, J_ca and cᵀa. Ordering the vertices as the five original ones, p, g and the three cyclic sources, the ideal-graded Cartan matrix is

    C_R(y) = [[ B(y), Ga+yJ_ca, 0, u, 0, 0 ],
              [ ycᵀ,  1+y cᵀa,  0, 0, 1, 0 ],
              [ 0,    0,        1, 0, 0, 1 ],
              [ 0,    y,        0, 1, y, 0 ],
              [ 0,    0,        y, 0, 1, y ],
              [ yuᵀ,  0,        0, y, 0, 1 ]].

Eliminate g and the source coordinates as in the [three-cycle Schur calculation](2026-11-18-123437-the-graded-cartan-obstruction-for-every-nonsplit-first-arm-over-the-pure-tor-input.md). Equivalently, in the homogeneous kernel equations the g row cancels the last entry of the middle source row, which then sets the middle source coordinate to zero. The first source coordinate is then minus y times the p coordinate. Since Ga+yJ_ca=B(y)a, the resulting determinant is

    p(y) = 1 + y² cᵀB(y)⁻¹u
         = 1 + y² cᵀG⁻¹ (I+2yA)⁻¹u.

Finite regular injective dimension on either side gives a finite graded projective resolution of the corresponding dual regular module. The radical is homogeneous and the forgetful functor preserves minimal graded resolutions. Thus over the Laurent polynomial ring the columns of C_R(y⁻¹)ᵀ are in the column span of C_R(y), or the analogous row containment holds for the opposite side. Their determinant quotient is Laurent integral, so p(y) has leading coefficient ±1. Moreover at any nonzero complex z where C_R(z) and C_R(z⁻¹) both have corank one, either orientation implies

    ker C_R(z) = ker C_R(z⁻¹)ᵀ.

For the column containment evaluate at z⁻¹ and take annihilators. For the row containment evaluate at z. In each case the dimensions agree. The evaluations use the integer matrices of graded dimensions and require no extension of the algebra's base field.

Every coefficient of p in degree at least three is even. If one regular dimension were finite, the polynomial would therefore have degree at most two. Suppose wᵀc≠0. The covector r=cᵀG⁻¹ satisfies rv≠0. It is cyclic for the single Jordan block A, since im A⁴=kv. The higher coefficients say rA^ju=0 for j=1,…,4. Applying the spanning rows rA^j to Au gives Au=0, hence u=bv with b a nonnegative integer. For u≠0 one obtains p(y)=1+s y², where s=b wᵀc≠0 must be ±1.

At either root z of this polynomial a full right kernel vector has nonzero p coordinate, which we normalize to one. Indeed all other coordinates are determined by it in the preceding elimination. Its original component is x=−a+zB(z)⁻¹u and its first source coordinate is −z. The last source coordinate is consequently

    −z(uᵀx−z) = z(uᵀa+z),

since B(z)⁻¹u=bw and vᵀw=0. On the other hand every left kernel vector of C_R(y), for every nonzero y, has last source coordinate zero: subtract the g-column equation from the last source-column equation. Both roots have corank one by elimination and their inverses are again roots. The required equality of kernel lines forces uᵀa+z=0 at both roots. They are distinct, giving a contradiction.

## A surjective action on a full old column

Take C=S₄, so D C=e₄Γ, and P=(Γe₄)². Use the projective cover P→J e₄ as h. It covers all of the old (Γ,4) column. In the [right presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) the row e₀J is a quotient of two copies of e₀Γ by two degree-four relations, and [old reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) gives the stated cover. Let M' be semisimple of vector v. Choose f by sending its S₀ summand nontrivially into the bottom of J⊗P and killing the other summands. Thus both structural products are nonzero, and the first has a nonzero kernel.

The old base including g has dimension 144. The four entries of H have dimensions 256,120,1,2. The three cyclic sources and their arms and socle entries add 42. The resulting connected ordinary algebra has dimension 565. Its determinant is 1+y². As in the [projective-cover auxiliary resolution](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md), the regular cone at g has first tensor S₁. The second tensor is S₂⊗ₖ(D(iM')⊗_Λ^L T)[1] and the third tensor vanishes. The field complex in parentheses has dimension two in shift one by Hom_Γ(P,M')=k² and the resolution iP→Λp→T. The base dimensions of S₁ and S₂ are two and one, so the right g primitive has injective dimension five. The kernel contradiction applies to both full regular modules. At the intermediate primitive the field scalar evaluation D C⊗_Γ^L C→k is an isomorphism because C=S₄ is injective with endomorphism ring k.

## Canonical implications

A nonzero left triangular action can couple the old and intermediate parts of the regular evaluation, including by a surjection onto a full old column. In the induced-row construction a nonzero first arm and either finite regular side still require alternating sum zero for the dimension vector of C. The obstruction at nonzero alternating sum uses the graded kernel lines and does not depend on the rank of either product.
