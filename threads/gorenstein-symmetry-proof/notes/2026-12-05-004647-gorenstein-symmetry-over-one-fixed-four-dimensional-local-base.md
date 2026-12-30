# One fixed four-dimensional local base for the Gorenstein symmetry conjecture

Date: 2026-12-05T00:46:47+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

All plain tensor products are over k, and D denotes k-duality. Let

    B=k⊕V,    V=k³,    V²=0.

For every finite-dimensional k-algebra H of dimension d≥2 there is a finite B-generator G for which A=End_B(G)ᵒᵖ has

    id(_A A)=2+max(2,id(_H H)),       id(A_A)=2+max(2,id(H_H)),          (1)

with infinity allowed separately on either side. Thus the conjecture over each field is equivalent to its restriction to endomorphism algebras of generators over this single B. The construction produces exactly 2+s(H) simple types, where s(H) counts the types over H. If H has a generating set of size g≥1, choose m≥2 with (m−1)²≥g and set b=md. Then

    dim G=15+3b,          dim A=2b²+21b+d+49.

For example a basis containing 1 gives g≤d−1 and allows m=1+⌈√(d−1)⌉. The simpler choice m=d works as well. The dimension-one input is just k and is already symmetric.

## One additional three-arrow projective

Take E=H^m as a right H-module. Denote left multiplication by h on H by L_h. Let Y be the m by m superdiagonal shift on E, with identity H-blocks. Let Z have the identity in block (m,1). Fill g distinct blocks in rows 1,…,m−1 and columns 2,…,m with the operators L_h for a generating set of H; all other blocks are zero. These two matrices generate M_m(L_H). Indeed Y^(m−1) Z=E₁₁ and Z E₁₁=E_(m1). Multiplying this last matrix by powers of Y on either side gives every scalar matrix unit. They isolate each generator entry and transport it to any block. Conversely all entries of the generated algebra are left multiplications by elements of H. Its commutant is exactly the common right multiplications by H: commuting with the scalar matrix units first forces a single repeated diagonal operator, and commuting with L_H makes that operator right multiplication. The argument works in every characteristic.

Consider representations of the three-arrow Kronecker quiver directed from a source to a sink. Take T=(E,E;I,Y,Z) and take its direct sum with the projective L=(k,k³;the three coordinate inclusions) at the source. Write M=L⊕T with source fibre K=k⊕E, sink fibre U=k³⊕E, and arrow maps α₁,α₂,α₃:K→U. The simultaneous kernel is zero and their images span U. A morphism from T to L vanishes: the identity arrow forces its map on the sink to take values in the first coordinate line by the same source functional, and the second arrow forces that functional zero. Maps from L to T are indexed by elements of E. End(T)=Hᵒᵖ by the commutant calculation. Consequently

    C=End_Kr(M)ᵒᵖ=[[k,E],[0,H]],

where E=H^m on the right. Let p,q be its L and H idempotents. The source evaluation is K=pC as a right C-module, since L represents it. The map K³→U given by the arrows is an isomorphism at p and the surjection (I,Y,Z):E³→E at q. Its kernel is isomorphic at q to E² as a right H-module, giving

    0→(0,E²)→K³→U→0.                                                  (2)

Both preceding terms are right C-projective. Further, Ext¹_C(U,U)≠0. Applying Hom_C(−,U) to (2) gives the cokernel of a map from a space of dimension 3 dim(Up)=9 to one of dimension dim Hom_H(E²,E)=2m²d>9.

## The local generator and its derived square-zero coefficient

For a basis v₁,v₂,v₃ of V embed K in V⊗U by ι(k)=∑v_i⊗α_i(k), and put W=coker ι. Define N with top U and radical W, the action of v on u being [v⊗u]. Let G=B⊕N. A degree-zero endomorphism of N is a map β:U→U such that (1⊗β)ι(K)⊆ι(K). It induces a unique map γ on K, and the three equations β α_i=α_i γ identify these endomorphisms with End_Kr(M). A degree-zero N→B would give a functional U→k killing every image of α_i and hence vanishes. In the two-layer grading of A the degree-zero algebra and the ordinary square-zero coefficient are consequently

    Λ=[[k,U_C],[0,C]],      A=Λ⋉J,       J=P⊗Q,
    U₀=eΛ,                   P=D U₀,

where e is the new scalar idempotent selecting B and Q is the right Λ-module of the radical spaces. The top functor is represented by B, giving U₀. A map of degree one is arbitrary from the source top into the target radical, which gives the stated bimodule with the actual pre- and postcomposition actions. Let f=1−e, so fΛf=C, and continue to write p,q for the two inner idempotents. Then Qe=V, Qf=W, Qp=(V⊗k³)/k·∑v_i⊗e_i, and Qq≅E² as a right H-module: on T the first coordinate of ι is I. Likewise U₀q=E. Counting top and radical dimensions gives dim G=15+3b and dim J=(4+b)(11+2b); dim Λ=5+2b+d. This proves the dimension and simple-count assertions.

The V-action gives a second projective resolution in right Λ-modules

    0→(0,K)→U₀³→Q→0.                                                   (3)

Its map is the identity after the basis identification at e, and the quotient (V⊗U)→W at f, with kernel ι(K). The first term is Λ-projective since K=pC. Its monomorphism has image in the radical of U₀³ and nonzero source, so pd(Q_Λ)=1 and Ext¹_Λ(Q,Λ)≠0. Applying Hom_Λ(−,U₀) gives k³→Hom_C(K,U)=Up=k³. Its three vectors are exactly α_i of the generator of the source-projective summand L. They are the standard basis. Therefore

    RHom_Λ(Q,U₀)=0,       Q⊗ᴸ_Λ P=0,       J⊗ᴸ_Λ J=0.                 (4)

This is the effect of marking L in addition to T. Applying Hom_Λ(−,Q) to (3) gives V³→Wp=(V⊗k³)/ι(k), the quotient of its nine-dimensional tensor space onto the indicated eight-dimensional space. Thus Ext¹_Λ(Q,Q)=0 and Q⊗ᴸ_Λ DQ=D RHom_Λ(Q,Q) is concentrated in degree zero.

## The two triangular dimension bounds

For T′=[[k,Y],[0,R]] with a finite right R-module Y of pd≤a, restriction to R takes finite right projectives to modules of pd≤a and finite left projectives to projectives. A finite module on either side is perfect exactly when its R-component is perfect. More precisely an R-component of pd v<∞ gives pd_(T′)≤max(v,a+1) on the same side. On the right, (0,Z) for an R-module Z is induced by the projective row, hence has the same projective dimension as Z. Filter an arbitrary module by (0,Z) and by copies of the scalar simple, whose first syzygy is (0,Y). This proves the right upper bound. For the left bound, derived induction T′f⊗ᴸ_R Z maps onto (0,Z) in the derived category, with triangle

    (Y⊗ᴸ_R Z,0)→T′f⊗ᴸ_R Z→(0,Z)→.

The first term has projective dimension ≤a since its vector complex is supported in [−a,0] at the scalar projective vertex. The second has pd≤v. A general left module has an additional projective scalar submodule, which preserves the bound. Restriction gives the converses on perfection.

Apply this first to C with a=0, then to Λ with a=1 by (2). Thus a finite Λ-module of either orientation with q-component of H-pd v has Λ-pd at most max(2,v). On the left q-restriction still preserves projectives. On the right it also preserves projectives for the composite Λ→H corner: the restrictions of the projectives at e,p,q are respectively E,E,H, all projective on the right. Write l=id(_H H), h=id(H_H). In right DΛ the q-component equals D(qΛ)=D(_H H); thus pd(DΛ_Λ)≤max(2,l) for finite l and finite pd forces finite l. In left DΛ the q-component equals D(Λq) where Λq has right H-module E⊕E⊕H. In P=D U₀ the q-component is D(E_H); in left DQ it is D(E²_H). If h is finite, DΛ,P,DQ all have left pd at most max(2,h), and finite pd of left DQ forces h finite.

Two exact endpoints are needed for the numerical formula. First, when l<∞,

    max{i: Ext^i_Λ(DΛ,U₀)≠0}=max(2,l)                                (5)

in right Λ-modules. The scalar simple S_e=D(Λe) is a right injective summand. Its resolution starts with 0→(0,U_C)→U₀→S_e→0, giving Ext²_Λ(S_e,U₀)=Ext¹_C(U,U)≠0 by (2). For l≥2 take the usual natural sequence over a triangular ring

    0→(0,X⊗Y)→(X⊗eT′)⊕(0,Z)→(X,Z,φ)→0.

For the outer extension its kernel has pd≤1. Applying Hom_Λ(−,U₀) therefore surjects Ext^i_Λ(DΛ,U₀) onto Ext^i_C((DΛ)f,U) for i≥2. For the inner extension the kernel is projective, giving a further surjection onto Ext^i_H(D(_H H),E). At i=l this last group is nonzero by the last term of a minimal projective resolution of D(_H H), since E is a nonzero sum of regular modules. The upper bound was just proved, yielding (5).

Second, pd(_Λ P)=max(2,h). The restriction to H gives the lower bound h. For the lower bound two, the f-component of P is D U_C and its scalar submodule is projective. Apply the left induction triangle above to the quotient (0,D U_C), with target the left scalar simple S_e. Derived Hom from the induced term vanishes since f S_e=0. Thus

    Ext²_Λ(P,S_e) ≅ D Tor¹_C(U,D U) ≅ Ext¹_C(U,U),

up to the natural finite-dimensional bidual. This is nonzero by (2). The upper bound follows from the triangular estimate, including when h=0 or 1.

## The ordinary regular dimensions

Use the [two-layer projective dimension formula and its application to the dual regular module](2026-12-05-004647-transferring-both-regular-dimensions-to-a-generator-over-a-radical-square-zero-local-algebra.md) of Minamoto–Yamaura, arXiv:1710.01469v1, Theorem `projective dimension formula` (local TeX lines 2390–2461). On the right, put E_r=cone(DJ⊗ᴸ_Λ J→DΛ), with the actual dual-regular action. The dimension formula and (4) give the maximum of pd_Λ(DJ), pd_Λ E_r, and pd_Λ(E_r⊗ᴸ_Λ J)+1. The first term is zero, since DJ=DQ⊗U₀ is right-projective. As U₀⊗ᴸ_Λ P=eP=k, the source of E_r is DQ⊗Q and has right pd one. Hence a finite left regular dimension of A forces DΛ right-perfect and thus l finite. Conversely, for finite l write l′=max(2,l). The cone has pd≤l′, and (4) gives

    E_r⊗ᴸ_Λ J ≅ (DΛ⊗ᴸ_Λ P)⊗Q.

The scalar factor is D RHom_Λ(DΛ,U₀), whose lowest nonzero degree is −l′ by (5). Formula (3) gives pd(Q_Λ)=1. Since field complexes split, the translated cone has pd l′+1, and the additional +1 in the dimension formula proves id(_A A)=l′+2.

On the left, DJ is a sum of DQ, so finite id(A_A) forces h finite by the q-component of DQ. Write h′=max(2,h) in the finite case. Both DJ and DΛ have left pd≤h′. The source of E_l=cone(J⊗ᴸ_Λ DJ→DΛ) is P⊗(Q⊗ᴸ_Λ DQ)⊗U₀ and is a finite sum of P by (3)–(4) and the self-Ext calculation of Q. Thus pd_Λ E_l≤h′+1. Finally

    J⊗ᴸ_Λ E_l ≅ P⊗(Q⊗ᴸ_Λ DΛ).

The scalar complex D RHom_Λ(Q,Λ) has lowest nonzero degree −1. Since pd(_Λ P)=h′, the translated cone has pd h′+1, and its term of index one contributes h′+2. This proves the second formula of (1). 

## Every fixed number of loops at least three

For r≥3 replace B by k⊕k^r with square-zero radical. Use the r-Kronecker source projective L=(k,k^r) with all coordinate arrows and T=(E,E;I,Y,Z,0,…,0). The other arguments keep the same form. The right C-projective K=pC still represents the source, and the r arrows give a basis of Hom_C(K,U)=Up=k^r. Sequence (2) now has terms (0,E^(r−1)), K^r, U. In (3) the first term remains (0,K) and the middle term is U₀^r, so RHom_Λ(Q,U₀)=0 remains exact. The restriction Qq is E^(r−1), which detects finite id(H_H), and Qp=(k^r⊗k^r)/ι(k); hence Ext¹_Λ(Q,Q)=0 by the same surjection. This proves regular finiteness equivalence for every r≥3. If one also takes m large enough that (r−1)m²d>r², the calculation of Ext¹_C(U,U) through (2) again gives a nonzero space. Then both extremal degree-two groups in (5) and in pd(_Λ P) survive, giving exactly (1) for this r as well.
