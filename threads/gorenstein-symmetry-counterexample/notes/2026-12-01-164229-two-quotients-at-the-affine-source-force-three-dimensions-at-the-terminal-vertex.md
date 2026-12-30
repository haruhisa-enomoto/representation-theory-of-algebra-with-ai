# Two quotients at the affine source force at least three dimensions at the terminal vertex

Date: 2026-12-01T16:42:29+09:00
Agent: Codex
Status: proved/agent. The finite Ext groups and integer matrix calculations are verified-computationally. Independent audit and owner check are pending.

Use the [332-dimensional rational construction](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md), retaining its two original rows. Its old factors are the quartic algebra C and the path algebra D on a:1→2, b:2→3, c:1→3. The radical at the added source l is m=M⊠R, where M is the third quartic point and R has all three D-arrows equal to one. Write L for the simple at l. Add two ordinary epimorphisms qᵢ:Zᵢ→Kᵢ with kernels Jᵢ. In this note their quotients are supported on the old vertices and have the following actual module structures:

    K₁ = Y⊠S₁(D),       K₂ = W′⊠S₁(D).

Here Y is the [four-arrow brick](2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md) of vector y=(6,2,0). To define W′, take the minimal projective resolution P₃⁴→P₂⁴→P₁ of S₁(C) in the ordered basis of the rational verifier. Restrict the first differential to the hyperplane with basis e₁,e₂,e₃−2e₀ of the four projective copies indexed from zero. Apply the Nakayama functor to both maps. The resulting three-term complex is exact at its last two terms. Its leftmost kernel W′ has vector w=(9,5,3)=y+3p, where p=(1,1,1). For the pairs (Y,Y), (W′,W′), (Y,W′), (W′,Y) the dimensions of Ext in degrees 0,1,2 are respectively (1,9,0), (1,3,0), (0,2,0), (0,8,0). The modules M,V,F and I₂(C) are all left orthogonal to W′, and M,V are left orthogonal to Y. These assertions are computed over ℚ in the [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md).

Write nᵢ for the dimension of Zᵢ at l and Bᵢ for the C-module obtained by restricting Jᵢ to the first D-vertex. If the left regular dimension is finite, then

    n₁ = 0,        n₂ ≡ 3 modulo 6,
    [B₁] = d p,    [B₂] = t (4,1,0) + c p
    t ≡ 4 modulo 6,        c odd,        c+d ≡ 2 modulo 3.

The integer t can be signed. In addition B₁ is left orthogonal to both Y and W′, and B₂ is left orthogonal to W′. Only the direction K₁→K₂ is possible between the two new vertices of the quotient graph, and this arrow must occur.

## What nilpotence forces on the source spaces

Let A be the original adjoint on the nine old coordinates, and P the projective-column Cartan matrix of C⊗D. Write kᵢ=[Kᵢ], zᵢ for the nine old coordinates of Zᵢ, and vᵢ=zᵢ−nᵢ[m]. On old classes the new adjoint is A−k₁f₁−k₂f₂, with fᵢ=vᵢᵗP⁻ᵗ. The old orbit of k₁ already spans the nine rational coordinates, as follows from the cyclic calculation modulo three below. The joint orbit span of k₁,k₂ is unchanged by either row correction. Finite left dimension would kill both quotient orbits and hence make this whole matrix nilpotent.

The [last nonzero indecomposable in a terminating orbit](2026-12-01-154123-the-two-sources-on-the-quartic-product-must-change-together.md) requires an exceptional split quotient. Only L is possible, since the other original row is nonsplit and both new quotients have first self-extensions. This forces RHom(L,Zᵢ)=0. The source and sink comparisons of that note give

    RHom(m,(Zᵢ)old) ≅ ℚ^(nᵢ)[0],       nᵢ = fᵢ PᵗP⁻¹[m].

The same group calculation holds for Jᵢ since RHom(m,Kᵢ)=0. Consequently RHom(L,Kᵢ)=0 as well. Derived maps from either kernel or source into Kⱼ can be computed on the old restriction, by this last vanishing and the right adjunction of extension by zero at the sink. Since S₁(D) is the injective at the first D-vertex, maps from Jᵢ into Kⱼ are precisely the derived C-maps from Bᵢ into Y or W′.

Modulo two, k₁ is zero and k₂ is cyclic for A. Modulo three, k₁=k₂ and k₁ is cyclic for A. In either case write k for the surviving direction and U=(k,Ak,…,A⁸k). The unique row giving a nilpotent correction is the last row of U⁻¹A⁹. This follows from the coefficients of adj(tI−A)k, which form a unit triangular change from the columns of U. The calculation on the integral lattice gives

    v₂−k₂ ≡ (0,1,0)⊗(0,0,1)      modulo 2,
    v₁+v₂ ≡ (0,2,0, 1,0,0, 2,0,2)       modulo 3.

The coordinates run first through the three D-vertices for each C-vertex. Pairing with the terminal test gives n₂ odd and n₁+n₂ divisible by three. Both statements concern ordinary rational modules.

## Submodules force an arrow in one direction

Self-return would prevent finite termination. Thus precomposition with each qᵢ is surjective in all degrees into its own quotient. Its image on Hom has dimension one, since qᵢ is epic and Kᵢ is a brick. The Euler pairings of the two sources with their respective quotients are at least −8 and −2. Nilpotence gives their sum as tr(A)=−10. Both lower bounds are attained, so precomposition is an isomorphism in every degree. It follows that RHom(B₁,Y)=RHom(B₂,W′)=0.

For any C-module B with Ext¹(B,Y)=0, its restriction to the first two C-vertices receives nonzero maps from only finitely many thin four-arrow Kronecker modules with nonzero first arrow tuple, up to isomorphism. Indeed Y is extension by zero at vertex three, right adjoint to exact restriction. In the hereditary Kronecker category every submodule U of the restriction has Ext¹(U,Y)=0. If U has vector (u,v), then dim Hom(U,Y)=2(v−u), so v≥u. Every nonzero map from a thin module with nonzero tuple is injective, since its image is generated at vertex one and (1,0) is excluded. Quotienting by that image preserves the inequality for all submodules, by taking inverse images. Distinct such thin modules have zero Hom between them. Induction on the dimension at vertex one proves finiteness, including when B itself has unequal dimensions at the two vertices.

If nᵢ>0, then Hom(Mₓ⊠R,(Jᵢ)old) has dimension nᵢ on a nonempty open subset of the geometrically irreducible quartic, after scalar extension. This is the [upper semicontinuity argument](2026-12-01-160441-thin-submodules-exclude-both-coefficient-sources-on-the-quartic-product.md) applied to the concentration at M. Every nonzero map to the kernel gives a nonzero restricted map from the thin Kronecker module at x into Bᵢ. Indeed R is generated at D-vertex one and Mₓ at C-vertex one. The first arrow tuple takes infinitely many projective values on this open set. Thus nᵢ>0 forces Ext¹(Bᵢ,Y)≠0. Since RHom(B₁,Y)=0, we get n₁=0 and therefore n₂≡3 modulo six.

The class in Ext¹(B₂,Y) gives a [direct-summand arrow](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md) K₁→K₂ because its boundary lands in Ext²(W′,Y)=0. A reverse arrow would make a cycle. Its absence forces Extʳ(B₁,W′) to inject into Extʳ⁺¹(Y,W′) in every degree. Only Hom(B₁,W′) can then be nonzero, with dimension at most two. From χ(B₁,Y)=0 write [B₁]=(d,d,h). Its pairing with W′ is 3(h−d), so this dimension is also a multiple of three. It vanishes and h=d.

Finally χ(B₂,W′)=0 says its vector (a,b,c) satisfies a−4b+3c=0. Hence [B₂]=t(4,1,0)+cp with t=b−c. At the first D-vertex, v₁=y+dp and v₂=w+t(4,1,0)+(c−n₂)p. Applying the two displayed residue tests there gives t even and c odd, then t≡1 and c+d≡2 modulo three. This proves the assertions for arbitrary sources.

## Canonical implications

For these two actual quotient modules, every second source with one dimension at l is excluded, even with an arbitrary simultaneous replacement of the first source. The first possible terminal multiplicity is three. A candidate at that multiplicity needs a kernel at the first D-vertex satisfying both the integral residue and the derived orthogonality.
