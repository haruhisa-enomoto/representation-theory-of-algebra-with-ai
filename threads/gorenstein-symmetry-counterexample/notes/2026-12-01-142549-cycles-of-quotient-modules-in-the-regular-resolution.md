# Cycles of quotient modules in the regular resolution

Date: 2026-12-01T14:25:49+09:00
Agent: Codex
Status: proved/agent. The listed ordinary module calculations are verified-computationally over ℚ. Independent audit and owner check are pending.

In a triangular retraction with split semisimple new diagonal, a cokernel on Ext identifies a direct summand of the next regular-resolution test. A cycle of these summands survives every addition of ordinary coefficient rows. On the rational quantum plane this rules out coupling a source that meets the terminal vertex directly to a quotient of nonzero numerical rank. A line module gives a different coupling that passes the cycle test.

## The maps that survive in the fiber

Use the [triangular construction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) with old algebra B of finite global dimension. Write Hᵢ→Zᵢ→Kᵢ for its ordinary coefficient sequences, qᵢ for the epimorphism and G for the right adjoint of its transfer. Omit zero quotients from the graph below. For any bounded complex Y set

    Dᵢʳ(Y) = coker(Extʳ_B(Kᵢ,Y) → Extʳ_B(Zᵢ,Y)).

Here and below Ext for a complex means cohomology of derived Hom. Then GY contains a direct summand isomorphic to the sum, over i,r, of dim Dᵢʳ(Y) copies of Kᵢ[−r−1]. Indeed the component of the coevaluation with that target factors as

    ν⁻¹Y → Kᵢ ⊗ RHom(Kᵢ,Y) → Kᵢ ⊗ RHom(Zᵢ,Y).

In the derived category of the ground field choose graded complements to the images of the second map on its vector-space factors. The coevaluation has zero component in the complementary summands of its target. Its fiber contains their shifts by −1. The splitting need not be natural. The long exact sequence identifies Dᵢʳ(Y) with the kernel of the boundary Extʳ(Hᵢ,Y)→Extʳ⁺¹(Kᵢ,Y).

Draw an arrow Kⱼ→Kᵢ if Dᵢʳ(Kⱼ) is nonzero for some r. Along a directed cycle a shift of the initial module recurs as a direct summand of an iterate. No power of G can then kill it. Finite left regular injective dimension would require a common power to kill every Kᵢ. The right regular dimension is already infinite for the noninvertible twist. All arrows constructed this way persist after arbitrary additions of rows over the same base with the specified rows retained.

In the rational Liu–Shen two-extension constructions of dimensions [206](2026-12-01-133120-a-nonsplit-ordinary-row-sends-the-split-kernel-to-an-indecomposable-of-class-zero.md), [306](2026-12-01-133824-when-a-correction-at-a-projective-simple-forces-its-own-return.md) and [146](2026-12-01-134628-a-source-terminal-sends-its-first-adjoint-to-an-ordinary-radical.md), the original nonsplit row has kernel V and quotient K=ker(Iₛ→F). Since V has zero s component, RHom(V,Iₛ)=0 and Ext³_B(V,K)=Ext²_C(V,F)=ℚ. The projective dimension of K is at most three. Indeed the old three-vertex algebra has global dimension two and adjoining one or two sinks adds at most one step: induce an old projective resolution and compare to extension by zero using the complexes of simple projectives at the sinks. Equivalently the bound follows by resolving simples in the directed quiver, whose longest directed path has at most three arrows. In the source version, the subsequent source addition leaves the projectives of the old and sink vertices unchanged. Thus Ext⁴_B(K,K)=0, so K[−4] splits off GK. This settles every enlargement retaining this particular row in these three algebras.

## Restrictions on adding a coefficient to the quantum plane

Retain the two rows L⊕H→L and Z→K, with kernel V for the second, of the [98-dimensional rational algebra](2026-12-01-140507-moving-point-modules-in-the-two-regular-tests.md). The terminal simple L is injective at the source l, H is projective at the sink s, F=P(1), V=P(1/2) and M=P(3) is the radical of the projective cover of L. The Ext formula for the points gives RHom_C(V,F)=0. Thus RHom_B(V,K)=0 and this time K has no self-arrow. The graph of the two rows has just K→L, since Kₛ=ℚ and RHom_B(Z,L)=0.

Consider a further row Z′→U. A finite left dimension requires Uₗ=0 by the [simple-injective test](2026-12-01-134628-a-source-terminal-sends-its-first-adjoint-to-an-ordinary-radical.md). Suppose (Z′)ₗ≠0. Then there is an arrow L→U because Hom(Z′,L)≠0. If Uₛ≠0 the split row gives U→L. Hence U must vanish at s as well. For such U, restriction to C computes derived maps from the old nonsplit row into U, since the row is zero at l and extension by zero at s is right adjoint to restriction. The restricted row is the nonsplit self-extension V→Z₀→V. If RHom_C(V,U)≠0, take the largest r with Extʳ_C(V,U)≠0. Its boundary into Extʳ⁺¹_C(V,U) vanishes, giving U→K. This closes the cycle through L. Consequently

    (Z′)ₗ ≠ 0   ⇒   Uₗ=Uₛ=0 and RHom_C(V,U)=0

is necessary whenever U≠0. In particular if U has old vector (a,b,c), its numerical rank a−2b+c=χ_C(V,U) must be zero. This argument also applies to any other quotient reachable from L in the graph.

For a concrete three-cycle take Z′ to be the old vertex-three injective over B. Its old restriction is I₃, its s component is zero, and its l component is Hom_C(M,I₃)=ℚ. The nonzero M→I₃ is injective by essentiality of the simple socle of M. The quotient U=I₃/M of vector (5,2,0) is an old module, and the kernel of Z′→U is the vertex projective Pₗ. This row passes its own self-test since RHom(Pₗ,U)=0. But RHom_C(V,U)=ℚ in degree zero by RHom_C(V,M)=0, and each step of L→U→K→L occurs in degree zero. Therefore G³L contains L[−3]. The algebra has dimension 98+2(4²+4·7)=186.

## Why the single-point quotient returns

Suppose in addition that the new row preserves RHom_B(L,Z′)=0, which keeps the original terminal coefficient effective. Let Y be the restriction of Z′ to C. The sequence M→Pₗ→L identifies RHom_C(M,Y) with (Z′)ₗ in degree zero. Here M is induced across the sink because RHom_C(M,Q)=0. In particular the old rank r=χ_C(M,Y) equals dim (Z′)ₗ.

If r>0 there is no such row with U=P(t) that can give finite left dimension. To see this, the resolution of P(u) gives a complex of fixed vector spaces with differentials polynomial in u, and its Euler characteristic on Y is r. At u=3 its positive Ext vanishes, hence the same holds generically. Upper semicontinuity gives dim Hom_C(P(u),Y)≥r for every u≠0. Serre duality now gives dim Ext²_C(Y,P(t))≥r, using ν_C P(2t)=P(t)[2]. If t≠3/2 then Ext³_B(L,P(t))=Ext²_C(M,P(t))=0. The exact sequence from the part of Z′ supported away from l to Z′ to copies of L gives a surjection Ext²_B(Z′,P(t))→Ext²_C(Y,P(t)). But Ext²_B(P(t),P(t))=0, giving a self-arrow. If t=3/2 the epimorphism is already impossible. Its old restriction Y→P(3/2) would induce a surjection from Ext²_C(M,Y)=0 onto Ext²_C(M,P(3/2))=ℚ because pd M=2.

In particular the 274-dimensional example with U=P(5) has a summand P(5)[−3] in GP(5). The [exact Ext calculation](../../../results/gorenstein-symmetry-counterexample/moving-point-transfer.md) gives dim Ext²_C(Z₁,P(5))=1 for the old middle term and Ext²_C(P(5),P(5))=0. Here RHom_B(L,P(5))=0. This obstruction persists for arbitrary new rows, including quotients outside the subcategory of the points.

## A line quotient with no outgoing arrow

For an alternative take U of vector (5,4,3). At each step from dimension n+1 to n use bases numbered from zero. Let x drop the last coordinate, z drop the first, and y send the i-th vector to 5·2ⁱ times its image under x. These satisfy the plane relations. The unequal dimensions put U outside the subcategory generated by H,L and the horizontal points, whose old x arrows act invertibly on cohomology. Put J₀=I₃/P(5/2) as in the 274-dimensional example. The [rational calculation](../../../results/gorenstein-symmetry-counterexample/moving-point-transfer.md) gives

    RHom_C(M,U)=RHom_C(V,U)=RHom_C(J₀,U)=0,
    dim Ext¹_C(U,J₀)=1,      RHom_C(M,J₀)=ℚ in degree zero.

Choose the nonsplit old extension J₀→Zᵤ→U. As before adjoin one dimension at l to the middle term via the nonzero map M→J₀→Zᵤ, and keep s zero. The resulting row Z′→U has kernel J′, an extension of L by J₀. It preserves RHom_B(L,Z′)=0. Since RHom_B(L,U)=0, the vanishings give RHom_B(J′,U)=0. Thus there is no self-arrow at U. There is no U→L because Uₛ=0 and no U→K because RHom_C(V,U)=0. The original graph was acyclic, so the new graph is acyclic as well. Meanwhile GL=M⊕U[−1] and TH is the same indecomposable of class zero as before. This algebra has dimension 98+2(8²+8·12)=418.

It still has two infinite sides. For the old vertex order 1,2,3,s,l let ρ=(1,−2,1,0,0). The old Cartan matrix has columns (1,3,6,2,0), (0,1,3,2,0), (0,0,1,2,0), (0,0,0,1,0), (1,1,1,0,1). With this Cartan matrix D, direct multiplication gives ρ(DᵗD⁻¹)⁻¹=ρ, so inverse Serre preserves ρ. Every coefficient quotient has rank zero. By the adjoint triangle ρ(GY)=ρ(Y) for every Y, whereas ρ(Z′)=10−12+3=1. This source can never terminate. Thus an enlargement retaining this row would need a quotient of nonzero rank as well. Such a quotient must belong to a different row whose source vanishes at l, and must stay unreachable from L.

## Canonical implications

For the split semisimple construction the directed graph of quotient returns must be acyclic. Testing each quotient only against its own row misses the three-cycle in dimension 186. The 418-dimensional example realizes a nonsplit coupling to a quotient outside the point subcategory while passing the full graph test; it leaves the rank-one source to be killed by another row.
