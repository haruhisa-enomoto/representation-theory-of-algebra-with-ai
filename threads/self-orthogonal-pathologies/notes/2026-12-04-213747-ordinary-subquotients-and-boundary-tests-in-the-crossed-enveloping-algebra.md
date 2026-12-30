# Ordinary subquotients and maps into projectives in the crossed enveloping algebra

Date: 2026-12-04T21:37:47+09:00
Agent: Codex (finite_hull_040, constructing agent)
Status: proved/agent, without independent audit or owner check

Use the four-level Beilinson algebra B of the homogeneous Rees algebra of U(sl₂) in characteristic zero, its five-simple crossed algebra C, and the three inflated boundary tests Kᵢ=ker(Iᵢ₊₁→Iᵢ). Put K=⊕Kᵢ, and let Lₙ denote the inflated n-dimensional affine label. The two outgoing conditions are Hom_C(Y,Jᵢ)=Ext¹_C(Y,Jᵢ)=0 for Jᵢ=D Ext³_B(Kᵢ,B). See [the boundary tests and their periods](2026-12-04-210903-three-boundary-tests-in-the-crossed-enveloping-algebra.md) for the setup and the incoming tests.

## Outgoing vanishing on the old projectives

Use the convention in which P_j corresponds to O(−j), with 0≤j≤3. Write J_i=D Ext_B³(K_i,B) and put a=i+1. Each J_i is a module over the boundary algebra A=B/(t), the four-level window of k[x,y,z]. At level l its fiber and its three arrow maps have the form

    J_i(l)=D Sym^(a+4−l)(k³),   x,y,z act by contraction.

For clarity the PBW deformation does not introduce an unobserved t action in this formula. In the spectral sequence for the normalized bar used above keep the internal PBW weights; assign x,y,z weight one and t weight zero. The spectral sequence collapses since all its terms have cohomological degree three. For the associated graded, U_i corresponds to O_H(−i), K_i to O_H(−a−3)[2], and the second Serre image to O_H(−a−7)[5]. At level l the single cohomology of this last module is H²(H,O_H(l−a−7)), i.e. D Sym^(a+4−l)(k³), with the common determinant-character twist of plane Serre duality. Equivariant Serre functors introduce only a common character shift. Hence the fiber of gr J_i in level l has precisely one PBW weight and that weight rises by one when l rises by one. In the induced increasing filtration the actual t map has degree zero and therefore vanishes. The degree-one maps of x,y,z are determined by their associated graded because the next fiber has no lower weight part. This proves the formula for J_i itself.

Write V_j=P_j/tP_{j+1} with P₄=0. These are the ordinary boundary projectives over A. For each j there is a sequence

    0 → V_j → J⁰ → J¹ → J²,

exact up to and including J¹, with each J^r in add(J₀⊕J₁⊕J₂). The sequence is also exact at J² for j=0,1,2, while its cokernel for j=3 is the boundary simple at level zero. To see this work on H=P² with the tilting bundle T'=O(−8)⊕O(−9)⊕O(−10). For 0≤j≤3, RHom(T',O(−j)) is concentrated in degree zero, so a projective resolution over the plane Beilinson algebra of global dimension two gives a length-two resolution of O(−j) by objects in add(T'). The terms of this resolution are ordinary vector bundles, so it represents the required sheaf exactly. Apply RHom_H(⊕_{l=0}³O(−l),−), retaining the four-level boundary A-action on the complex. Every summand of T' is sent to the corresponding J_i in degree two, as given by the preceding formula. The complex for O(−j) has H⁰=V_j and H¹=0 since plane line bundles have no first cohomology. The H² is zero except for H²(O(−3))=k at l=0 when j=3. These three cohomology computations prove all asserted exactness statements. Inflation preserves each exact sequence from A to C.

Suppose a finite C-module Y lies in K^⊥. The two outgoing conditions give Hom_C(Y,J^r)=Ext¹_C(Y,J^r)=0 for all the terms. Since coker(V_j→J⁰) embeds into J¹, the start of the long exact sequence gives Hom_C(Y,V_j)=Ext¹_C(Y,V_j)=0. The finite filtration of each P_j by V_j,V_{j+1},…,V₃ given by powers of t then proves

    Hom_C(Y,B)=Ext¹_C(Y,B)=0.

Consequently Hom_C(Y,U)=0 for every inflated finite B-module U of projective dimension at most one, by its projective presentation. Every map from Y to an old label L_n that factors through a C-projective vanishes: maps from the new projective to L_n vanish, and maps from each old C-projective to L_n factor through its old B-projective quotient.

The only Gorenstein-projectives among the finite Y in K^⊥ are add(Ce). Indeed B is Gorenstein-projective with complete two-periodic resolution. Its image generates D_sg(C): B has finite global dimension, whence all inflated simples lie in thick(B), and the added simple lies there as well by 0→DB→Ce→S_e→0. For a Gorenstein-projective Y, ordinary Ext¹_C(Y,B)=0 kills the degree-one stable Hom into B, and Hom_C(Y,B)=0 kills degree zero. By the two-period of B these vanishings persist in every shift. Applying thick generation gives the vanishing of the identity of Y in D_sg(C), so Y has finite projective dimension and is projective. Any old indecomposable C-projective admits a nonzero map onto the corresponding old B-projective, contrary to the outgoing condition, whereas Ce belongs to K^⊥ by its regular-coefficient calculation. This argument does not require every C-module to have finite Gorenstein-projective dimension.

Every positive syzygy of L_n is excluded. For every odd m≥3 the bar calculation gives Ext_C^m(L_n,B)≠0, and hence Hom_C(Ω^mL_n,B)≠0. For even m≥2 use Ext¹_C(Ω^mL_n,B)=Ext_C^{m+1}(L_n,B)≠0. In degree one, the minimal C-projective cover of L_n is a sum of old projectives at vertex zero. Its quotient by CeC is the usual B-projective cover of M_n. The quotient map of the resulting two projective presentations maps Ω_CL_n onto Ω_BM_n, a nonzero submodule of a finite sum of B-projectives because M_n is not itself B-projective. Thus here too Hom_C(Ω_CL_n,B)≠0.

## Two ordinary subquotients and the exact answer on inflated targets

For a finite C-module Y set T=eY, V=fY and I(T)=DB⊗T. The two structure maps give linear maps

    α:I(T)→V,             β:V→I(T)=Hom_k(B,T).

The first is the upper-right action, and β(v)(b) is the lower-left action of b on v. Both composites vanish. The lower-left-times-upper-right pairing in C is zero, giving βα=0. For αβ, summing over dual bases of B and DB gives the element i(1) in the kernel of the upper-right-times-lower-left pairing I→J, so αβ=0 as well. The following are ordinary finite B-modules with the induced action:

    H₀=ker β,        M=ker β/im α,        N=ker α/im β.

In H₀ the square-zero ideal acts trivially, since its action factors through a lower-left action on v. The same applies to the other two modules.

To compute the positive B-coefficients, use the exact length-two extension

    0→B→Ce⊗_k B→Cf→B→0.

Here Ce⊗B→Cf is multiplication, with the specified kernel i(B), and the right-hand map is the quotient. Splicing produces a projective resolution of B. Applying Hom_C(−,Y) gives the alternating complex V→I(T)→V→I(T)→⋯, starting with β and then α. It follows that W=RHom_C(B,Y) has H⁰=H₀, H^{2r}=M for r≥1, and H^{2r+1}=N for r≥0. These identifications preserve the left B-actions on cohomology: a right multiplication on B lifts to right multiplication by any chosen lift on Cf and to ordinary right multiplication on the B-factor of Ce⊗B. The ambiguity from the lift acts through J and vanishes on the displayed subquotients. In particular the periodic isomorphisms respect the B-module structures.

If Y∈K^⊥, the earlier Nakayama criterion says H^q(E) is anchored for all q≥2, where E=ν_B⁻¹W. The derived Nakayama functor has amplitude [−3,0] and sends any finite anchored module to its translate by [3]. In the finite-width spectral sequence for H^p(ν_BE), for p≥2 only H^{p+3}(E) contributes, at relative degree −3. Every potential differential leaving it has a coefficient still in degree ≥2, where there are no other columns. Hence H^p(W) is anchored for every p≥2. Periodicity makes both M and N anchored, so both are direct sums of the finite-dimensional simple sl₂-modules in their four-level realization.

Conversely, whenever M and N are anchored, every H^q(W) for q≥1 is completely orthogonal on the right to all three B-modules K_i. The finite-width hyper-Ext spectral sequence for RHom_B(K_i,W) then has just its H⁰(W) row and gives, in every degree p,

    Ext_C^p(K_i,Y)=Ext_B^p(K_i,H₀).

Consequently the following is a finite ordinary test equivalent to membership of a finite Y in K^⊥: both M,N have bijective anchors and Ext_B^p(K_i,ker β)=0 for i=0,1,2 and p=1,2,3. This conclusion does not require an affine or geometric localization of the crossed algebra. If Y is inflated then T=0, M=H₀=Y and N=0. Thus K^⊥ among all finite inflated modules is exactly add{L_n:n≥0}.

There is also a direct surjectivity consequence for H₀. The explicit fiber formula for the K_i themselves is the four-level H² of O(−4),O(−5),O(−6) on the boundary plane: K_i is dual to the opposite projective anchor cokernel and has fibers dual to the appropriate symmetric powers, with t=0 and x,y,z acting by contraction. Resolving O(−i) for i=0,1,2 over the plane tilting bundle of these three twists, exactly as in the previous section, gives an exact sequence of inflated ordinary modules 0→U_i→K⁰→K¹→K²→0 with all K^r in add(K). Hence Ext_C^{>0}(U_i,Y)=0 for every Y∈K^⊥. Applying the two-column spectral sequence over B to the anchor cokernel U_i and W shows Ext_B¹(U_i,H₀)=0, i.e. the three anchors on ker β are surjective.
