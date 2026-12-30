# A torsionless top Ext with both regular dimensions infinite

Date: 2026-12-05T00:09:34+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

All modules, projective covers and injectives below are ordinary modules of one finite-dimensional algebra.

Let k be a field and B=k⊕V with V²=0. Choose a proper nonzero subspace K⊂V, a complement W and a basis of V adapted to V=K⊕W. Write h=dim K, b=dim W, r=h+b. Put N=B/K, G=B⊕N and A=End_B(G)ᵒᵖ. The left simple M at the N vertex has grade two and its nonzero T=Ext²_A(M,A) is torsionless. Both projective and injective dimension of T are infinite. Explicit primitive injective syzygies give infinite regular dimension on both sides of A. The smallest member has dimension nine and T has dimension vector (1,1).

## Paths and the grade-two simple

Use path traversal order. There is one arrow a:B→N represented by the natural epimorphism, and there is one arrow c_i:N→B for each basis vector v_i of V, sending the top generator to v_i. The algebra has the monomial relations

    c_i a=0        for v_i∈K,           c_i a c_j=0        for all i,j.

These compositions vanish. To see that the resulting quotient is A, the only additional paths besides vertices and arrows are a c_i for all i and c_j a, a c_j a for v_j∈W. These paths realize bases of V in End B, W in rad End N, and W in the radical-valued maps B→N, respectively. The arrows already realize the top projection and all maps N→B. Thus the presentation is faithful. Its dimension is 3+2r+2b. The ordinary Cartan has rows (1+r,1+b),(r,1+b) in the Hom convention and determinant 1+b over the rationals.

The B-projective presentation 0→K→B→N→0 gives

    Hom_B(G,B)→Hom_B(G,N)→M→0,

since the maps N→N factoring through B are exactly multiplication by W. The first two groups Hom_A(M,A) and Ext¹_A(M,A) vanish by the [ordinary generator argument](2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md). For Z=B,N, the right module T is the covariant functor T(Z)=Ext¹_B(N,Z)=coker[Hom_B(B,Z)→Hom_B(K,Z)]. Explicitly,

    T(B)=Hom_k(K,V)/k·incl,             T(N)=Hom_k(K,W).

Indeed the restriction of an endomorphism of B to K is scalar inclusion, and any map B→N kills K. Postcomposition with a gives projection V→W, so T(a):T(B)→T(N) is surjective. Returning arrows kill W⊂N and hence act by zero on T(N).

Let S_B denote the right simple at B. Let L_B be the right module of dimension vector (1,1) on which a is the identity and all c_i are zero. Taking a vector-space complement to the kernel of T(a) gives

    T ≅ S_B^(h²−1) ⊕ L_B^(hb).

If v_i∈K the principal right ideal c_iA is S_B; if v_j∈W then c_jA is L_B. Both are submodules of P_N=e_N A. Thus T embeds in a finite sum of projectives, and it is nonzero since hb>0.

## The regular dimensions and the dimensions of T

Write P_B=e_B A, P_N=e_N A for right projectives and I_B=D_k(Ae_B) for the right injective. All paths starting B with positive length factor through a. Multiplication on the left by a identifies P_N with aA. The natural cover P_B→L_B kills precisely the summands a c_i A in rad² P_B. These are S_B for i labelling K and L_B for i labelling W. Consequently

    Ω_r L_B ≅ S_B^h ⊕ L_B^b.                                   (2)

Since b>0 and L_B is nonprojective, it has infinite right projective dimension.

The dual of the paths ending in B gives a basis of I_B. Its top has one generator (a c_i)* at B for each i=1,…,r. On the cover P_B^r→I_B, a from the i-th top gives c_i*, and subsequent c_j gives δ_ij e_B*. All a c_j a in each copy act by zero on these generators. Thus the kernel at B is the trace-zero space in Mat_r(k) on the basis (a c_j)_i, of dimension r²−1. The kernel at N has basis (a c_j a)_i for the r b choices (i,j) with v_j∈W. On these two kernel spaces a projects the matrix onto the b columns indexed by W. This projection is surjective since one diagonal entry from K can absorb the trace constraint. Every c_j acts by zero on the kernel. It follows that

    Ω_r I_B ≅ S_B^(rh−1) ⊕ L_B^(rb).                            (3)

Equations (2) and (3) prove id(_A A)=∞.

For left modules put L_N=D_k L_B, with top at N and a acting isomorphically to its simple submodule at B. Each left ideal A c_i is L_N, and each A c_j a with v_j∈W is L_N as well. The cover Ae_N→L_N kills the direct sum of the ideals A c_j a, v_j∈W. Thus

    Ω_l L_N ≅ L_N^b.                                             (4)

In particular id_r L_B=pd_l L_N=∞. Since (2) and (4) apply to the nonzero L_B summand of T, both pd_r T and id_r T are infinite.

For completeness compute the left primitive injective J_B=D_k(e_B A). Its top consists of the duals to the right socle paths a c_i (v_i∈K) at B and a c_j a (v_j∈W) at N. In its cover (Ae_B)^h⊕(Ae_N)^b→J_B, minimality puts the kernel inside the radical. The elements a in the b copies of Ae_N map to the independent vectors (a c_j)* for v_j∈W. They cannot be cancelled by the images of any other radical paths. Thus the kernel lies in the sum of the radicals of the Ae_B copies and the second radicals of the Ae_N copies. The first contributes hr blocks A c_i≅L_N, the second b² blocks A c_j a≅L_N of this sum. Each block maps either to zero or isomorphically to the same L_N in J_B, with basis a*,e_B*, according to whether the two indices agree. There is at least one diagonal pair. Therefore

    Ω_l J_B ≅ L_N^(hr+b²−1).                                     (5)

This multiplicity is positive because h,b≥1. Equations (4) and (5) prove id(A_A)=∞ over every field.

For r=2, h=b=1 the two simple crossing arrows into B correspond to x,y; the single path relation of length two is c_x a=0. Then T=L_B, Ω_r I_B=S_B⊕L_B², and Ω_l J_B=L_N². The witness thus realizes all the module conditions of the [dimension-two criterion](2026-12-04-230956-the-first-two-extensions-from-the-stabilized-top-regular-ext.md). The principal summand that proves torsionlessness recurs in a primitive injective syzygy and forces infinite left regular dimension.
