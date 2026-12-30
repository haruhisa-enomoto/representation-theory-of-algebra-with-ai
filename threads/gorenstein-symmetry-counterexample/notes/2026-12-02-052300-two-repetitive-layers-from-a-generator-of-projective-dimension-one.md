# Two repetitive layers from a generator of projective dimension one

Date: 2026-12-02T05:23:00+09:00
Agent: Codex with finite_gluing
Status: proved/agent. Owner check and independent audit pending.

Let A be a split basic finite-dimensional algebra. Use finite right A-modules and ordinary composition. Let V=A⊕L₁⊕⋯⊕L_s, where the L_i are distinct nonprojectives of projective dimension one. Write B=End_A(V), e for the A-summand, so eBe=A and Be=V on the right over A. Take two layers of the cyclic repetitive algebra of B and retain e at the first, all of B at the second. The resulting ordinary algebra has diagonals A and B, bimodules D(Be) from the first layer to the second and D(eB) back, with both mixed products zero. Denote it by K. We want right DK to have finite projective dimension and left DK to have infinite projective dimension.

If any T_i=Ext¹_A(L_i,A) has infinite left A-projective dimension, the proposed infinite side holds. The degree −1 component of the graded left dual of K includes the left A-module eB=Hom_A(V,A). It must have finite A-projective dimension for DK to be left K-perfect, by taking the lowest internal degree in a minimal graded projective resolution. The dual of a length-one projective resolution of L_i gives an exact sequence

    0 → Hom_A(L_i,A) → P₀* → P₁* → T_i → 0.

Thus this summand of eB has infinite left projective dimension.

The other side has a different test. Suppose the endomorphism algebra of the image of ⊕L_i modulo maps factoring through projectives is k^s and **all** T_i have infinite left projective dimension. Then the right K-module DK also has infinite projective dimension. This includes arbitrarily many new primitive types. When the field duals DT_i have finite right A-projective dimension, both the lowest component of the proposed finite side and its first evaluation cone are perfect over the layer algebras. Failure then comes from the subsequent tensor powers. Below we prove the assertion and exhibit this situation over ℚ.

## Relative resolutions in the finite-projective-dimension subcategory

Write h(X)=Hom_A(V,X) as a right B-module. Under the stable endomorphism hypothesis, any X with finite A-projective dimension d has pd_B h(X)≤max(2,d+1). Indeed, take a right add(V)-approximation P⊕L'→X using an ordinary projective cover P→X and enough maps from L' in add(⊕L_i). Its kernel has projective dimension at most max(1,d−1). Proper sequences remain exact under h. Reduce in this way to d≤1.

When X is projective, h(X) is projective. When d=1 the approximation has kernel K' in a short exact sequence 0→ΩX→K'→L'→0 with ΩX projective. For each i the stable maps from L_i into K' inject into the stable maps to L'. In fact a map whose composite factors through a projective can be corrected by lifting that factorization through K'→L'; the correction factors through ΩX. As soon as a stable map from L_i is nonzero, a component of its projection on L' gives a nonzero scalar in the stable endomorphism ring of L_i. That component is an actual automorphism, since End_A(L_i) is local and its proper ideal of projective factorizations is in the radical. The L_i summand of K' therefore splits off, and its image splits off L'; the complement extension still has the same projective kernel. Iterate. For the remaining summand of K' every map from the L_i factors through a projective, and its ordinary projective cover is a right add(V)-approximation with projective kernel. This proves the bound, including the reductions for d>1.

## The tensor powers on the actual evaluation cone

Put C=A×B and M=D(Be)⊕D(eB), so K=C⋉M. The right C-module DM is perfect: its components are eB over B and Be=V over A. The comparison controlling right perfection of DK is the right C-complex

    cone(DM ⊗ᴸ_C M → DC).

It vanishes on the A layer, since eB⊗_B D(eB)=DA. On the B layer its dual is, up to a shift, the cone of B→RHom_A(V,V), or equivalently the positive Ext term. Thus up to a shift it is the right B-module Z=D Ext¹_A(V,V), a sum of h(DT_i): the projective presentation gives Ext¹_A(L_i,V)=V⊗_A T_i. In particular Ze≠0. If all DT_i have finite projective dimension, the preceding bound makes Z perfect over B.

For clarity, if DK is perfect over K, this cone and each of its successive derived tensor products by M must be C-perfect and eventually zero. The induced map from a projective model of DM tensored with K into DK has cone the inflated evaluation cone by separating its two internal degrees. For an inflated complex Y, the internal weight t of Y⊗ᴸ_K C is (Y⊗ᴸ_C M^{⊗ᴸ_C t})[t]. The relative bar differential between different weights vanishes after augmentation, since both endpoint actions and the internal M-products vanish. One may use bounded-above projective bimodule and module models over the field; each fixed internal weight involves only finitely many factors. A bounded graded projective K-resolution after tensoring to C has only finitely many weights and is C-perfect in each. This gives the stated necessity without a global-dimension hypothesis on C. Compare the [inflation and evaluation triangles](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md).

Consider any perfect right B-complex Q with Qe nonzero. Its restriction Qe is perfect over A because V_A is perfect. The canonical map of (A,B)-bimodule complexes

    eB → RHom_A(V,A)

has cone Ext¹_A(V,A)[−1]. Its right B-action factors through the stable endomorphism algebra: precomposition through a projective acts by zero. By our split semisimplicity hypothesis it is the outer sum of the left A-modules T_i and the corresponding scalar simple right B-modules S_i. By derived evaluation on a bounded B-projective model of Q,

    RHom_B(Q,RHom_A(V,A)) ≅ RHom_A(Qe,A).

If RHom_B(Q,eB)=0, the right-hand complex would be a sum of T_i tensored over k with the shifted field complexes RHom_B(Q,S_i). This complex splits as a sum of shifts of T_i as left A-modules. It is nonzero and perfect by duality on perfect A-complexes. Every T_i has infinite projective dimension, so no nonzero such sum can be perfect. It follows that Q⊗ᴸ_B D(eB) is nonzero.

Conversely, for a nonzero perfect right A-complex X, its image under the forward crossing X⊗ᴸ_A D(Be) has nonzero restriction to e. In fact that restriction is X⊗ᴸ_A DA, the Nakayama image of X, which is nonzero by duality on perfect complexes. Start at Z. If DK were perfect on the right, every successive tensor would be perfect and eventually vanish. The two nonvanishing implications just proved, starting from Ze≠0, contradict this. This identifies the precise obstruction for the semisimple stable category of pd-one summands. Extensions with nontrivial stable morphisms among the added modules allow a different action on Ext¹_A(V,A).

## The two adjacent resolutions over the five-vertex input

Take A in the orientation for which the rational terminal module T is a left module. Set L=Tr T, the cokernel of the dual of its first projective relation s₃−2t₃. The dual is injective because Hom(T,A)=0: for lowering modules N_m of arbitrarily large projective dimension p with regular Ext T in the last degree, Hom(T,A)=Tor_p(N_m,A)=0 by identifying the last two dual projectives. The transposition gives pd_A L=1, and its stable endomorphisms are scalars, by transpose duality and End(T)=ℚ. Equivalently in the reversed travel presentation the map from P₄ to P₃ is injective and its cokernel is L. Its one positive regular Ext is T. Since Tor_p(N_m,T)=End(T)≠0 for unbounded p, T has infinite left projective dimension.

On the other hand, as an ordinary module T has the filtration by L₁ and L₀ described in the [top regular Ext calculation](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md). Dualizing gives 0→N₀→DT→N₁→0 with projective dimensions four and six for the outer modules. Thus pd_A DT=6. In particular h(DT) is perfect over B, with projective dimension between five and seven: restriction to A increases a projective length by at most one, and the relative approximation bound gives the upper estimate. This verifies the first nontrivial finite-side condition in the candidate. The two-period algebra has dimension 1,577. Although the ordinary Cartan left and right kernels coincide and the graded determinant equals (1−z²)^5, the crossing-degree comparisons have entries −3(z²+1)/(z(z²−1)) and 6z/(z²−1), respectively. These give a second test of the infinite regular dimensions in this case. [Exact construction and calculations](../../../results/gorenstein-symmetry-counterexample/repetitive-transpose.md).
