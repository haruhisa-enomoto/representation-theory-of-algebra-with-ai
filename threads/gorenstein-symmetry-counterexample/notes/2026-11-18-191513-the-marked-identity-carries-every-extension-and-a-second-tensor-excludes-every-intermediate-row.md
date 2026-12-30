# The marked identity carries every extension and a second tensor excludes every intermediate row

Date: 2026-11-18T19:15:13+09:00
Agent: Codex /root
Status: proved/agent over ℚ, using exact rational module and Cartan calculations. Independent audit and owner check are deferred.

Keep the [volume receiver U](2026-11-18-191228-a-volume-class-clears-higher-self-extensions-and-higher-extensions-into-the-original-ideal.md) and the right last-edge row B with h=s=1 and e=f=z=0. For every k≥0, every source M=Uᵏ, every finite intermediate right row C, every old projective column P and all structural actions and first products, the associated ordinary algebra has both regular injective dimensions infinite. The example with k=1, C=B⊗ᴸJ and P=P₄ has dimension 569 and determinant one. Taking the marked map to be the identity makes its first product split monic after every derived tensor and split epic on every extension pullback.

## The unavoidable quotient of the field

Write B₁=B⊗ᴸJ. It is ordinary of vector (0,0,2,4,2), B⊗ᴸU=0, and B₁⊗ᴸU has homology dimensions 3,2,1 in degrees zero through two. Every map U→JP factors through an old projective. In fact into original columns J eⱼ the dimensions of the spaces of projectively factoring maps are (0,0,0,2,2), equal to the full Hom dimensions. [Extension, factorization and tensor calculations](../../../results/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.md)

Let E be the right projective simple at the intermediate vertex and Ind right induction from Γ to the triangular base. Since End(U)=ℚ, the marked component of the first product M→U⊗ₖ(B⊗P) is given by a linear map ℚᵏ→B⊗P. Denote its image by L, of dimension l. Define Z as the ordinary quotient of Ind B by E⊗ₖL, included in its field at the intermediate vertex. Its old restriction is B and its field is (B⊗P)/L with the natural surjective structural map. Thus End(Z)=ℚ since an endomorphism on the field is determined by its action on B. This includes l=0 and Z=Ind B.

The opposite regular evaluation at old vertex zero contains Z[1] in its source. Its ordinary input has D(J e₀) in the old restriction, and Ext¹(U,J e₀) has dimension six. The unsigned added target in degree one includes six copies of Ind B. The structural map into these added coordinates factors through a map of field complexes from the ordinary old evaluation on P to the tensor with U. Its projection to this positive homology is zero. Each original first-product component factors through an old projective and also has zero first tensor on the ordinary input. Splitting the field complexes, each of these six blocks is therefore the cone of Eᵏ→Ind B shifted by one. Its ordinary cokernel is Z, and the remaining kernel copies split from the source of that map. The positive shift of Z maps to zero in the ordinary regular target. Consequently finite left regular dimension requires Z to die under sufficiently high signed right tensors Q′. [Opposite evaluation and separation of the field blocks](2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md#one-tensor-step)

## The second tensor always brings Z back

One has Q′E=Ind C and Q′Ind B=Ind B₁. The second identity uses B⊗ᴸU=B⊗ᴸM=0. Apply Q′ to the inclusion E⊗L→Ind B. This gives

    Q′Z = Ind V,      V = cone(g:C⊗ₖL → B₁).

Every coordinate of g factors through a sum of the original right rows eᵢJ. Indeed a vector of L⊂B⊗P specifies a map from the projective right dual of P to B. The original structural action first maps C to the corresponding direct sum of rows and tensoring the projective map with J gives the map into B₁. The added structural term vanishes on this step by B⊗ᴸU=0.

Every original right row has projective dimension at most one. Hence Tor₂(g,U)=0. The nonzero Tor₂(B₁,U) injects into H₂(V⊗ᴸU). The complex V has homology only in degrees zero and one. All original first-product maps from U factor through old projectives, so H₂(V⊗ᴸf_J)=0. In Q′Ind V the unsigned term is Ind(V⊗ᴸJ) plus Ind B tensored with V⊗ᴸU. The degree-two component of the signed source maps only to the added term, using the same k marked vectors. The field splitting therefore gives at least one Z[2] as a direct summand of (Q′)²Z, together with k−l unused kernel copies of E[3] per such block. This proves survival and infinite left regular dimension for every C and product.

## The right regular dimension

The graded calculation also fixes the possible integral vectors. Put H₀(y)=G+y dim(J) and H(y)=H₀(y)+yu bᵀ. Its determinant is

    d(y)=1−2y²+8y³.

Every complex root of a nonconstant full determinant under either finite regular dimension must be a root of d. Indeed the reciprocal kernel condition gives a nonzero old vector in the kernel of H at that root. The cubic d is irreducible over ℚ by the rational-root test. Thus any nonconstant full determinant, with constant term one, would be a positive power of d. Its leading coefficient exceeds one, contrary to integral graded duality. Finiteness on either side would require full determinant one. This argument holds for arbitrary M,C with the fixed U,B. [Reciprocal kernel condition](2026-11-18-190256-a-reciprocal-cartan-condition-for-projective-terminal-rows-and-a-family-passing-integral-duality.md#the-common-kernel-over-a-ring-of-truncated-polynomials)

For m=ku the rank-one cross terms in the full determinant cancel, giving

    p(y)=1+y (bᵀ+ky cᵀ)G⁻¹(1+yA)⁻¹u,     A=dim(J)G⁻¹.

Using bᵀG⁻¹u=0, the identity p=1 says (kcᵀ−bᵀG⁻¹ dim(J))G⁻¹Aⁱu=0 for i≥0. The orbit of u has rank four and is killed by wᵀ=(1,−1,1,−1,1). Since wᵀG=vᵀ for v=(1,4,6,4,1), one obtains kc=dim B₁+nv for an integer n. In particular k=0 cannot meet determinant one.

A finite right regular dimension would preserve endomorphisms under Q′, and under its second power, on high signed right images. The return Z[2] makes this comparison apply to Z itself, by the closure under shifts and summands. If l<k, (Q′)²Z already contains a shifted E as well as Z[2]. If l=k, the old Euler vector of V is −nv. Thus both V⊗ᴸJ and V⊗ᴸU have zero Euler vectors or characteristic, respectively, since vᵀG⁻¹ dim(J)=0 and vᵀG⁻¹u=0. The old Euler vector of (Q′)²Z is consequently zero, whereas the summand Z[2] has nonzero old vector b. Its complement is nonzero. In either case (Q′)²Z has at least two independent degree-zero endomorphisms, contradicting End(Z)=ℚ. This proves right infinity as well. [Eventual endomorphism comparison](2026-11-18-175617-an-original-row-quotient-forces-right-infinity-through-its-kernel-triangle.md#right-infinity-for-all-sources-of-this-vector)

For the concrete 569-dimensional realization take M=U, P=P₄ and C=B₁. Use the marked identity and any original map U→J e₄, including either nonzero projectively factoring map. The structural action can be zero. The determinant is one with n=0. In the ordinary dimension formula |C|=8, |P|=31, |JP|=60, |M|=|U|=24 and the B and C evaluations on P have dimensions one and two. All old field comparisons of the first product split through the marked identity. Their triangular cokernel has the second-power return just proved.

## Canonical implications

Replacing the source by the receiver solves all signed-source extension comparisons and leaves a recurrent triangular quotient. At the indicated right edge the degree-two tensor of BJ with U forces that quotient back for every intermediate row and every number of copies of U. A different edge needs its own tensor calculation.
