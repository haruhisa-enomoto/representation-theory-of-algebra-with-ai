# A negative Euler unit with two reverse leaves at every private site

Date: 2026-11-19T19:45:54+09:00
Agent: /root/endomorphism (profile, contractions and certificate), /root (one-point extensions and replay)
Status: proved/agent for the reductions; verified-computationally for the four displayed determinants. No independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.


Each old edge i→j has a single lower with exterior brick X at both ends, four parallel uppers when i<j and three when i>j. It has three private sites when i<j and two when i>j. Denote their count matrix by A=3F+2Fᵀ for the strictly upper-triangular ones matrix F. At every private v on i→v→j use the common-quotient initial upper X_i⊗DB₀, both reverse outputs Q₁⊗DX_i and Q₂⊗DX_i, and both new reverse uppers L₄,j⊗DK_v and L₅,j⊗DK_v. The satellite notation agrees with [the single reverse upper](2026-11-19-192139-four-first-marked-triangles-and-a-single-reverse-upper.md). In particular K=ker(Y→B₀), with Y the double regular Kronecker brick. The standard single Kronecker sites and the remaining old outputs have the types in [the parallel-brick construction](2026-11-19-190736-parallel-brick-outputs-and-private-kronecker-products.md). Initial uppers ending in DY_v may be kept.

### Passage through satellite sites

In the external-tensor Euler reduction, a slot ending in the dual of W pairs with an exiting slot starting in V by χ(V,W). The lower has negative and the upper positive incidence. Eliminating a single satellite introduces an additional minus sign from the Schur complement. For a private site the possible exiting module types are Y,Q₁,Q₂. Their respective pairings against the three possible incoming types are

| Exiting type | Y | B₀ | K |
| --- | ---: | ---: | ---: |
| Y | 0 | 1 | −1 |
| Q₁ | 0 | 1 | −1 |
| Q₂ | 0 | 1 | −1 |

Indeed χ(Y,Y)=χ(Q_h,Y)=0, χ(Y,B₀)=χ(Q_h,B₀)=1, and [K]=[Y]−[B₀]. At every standard site the incoming duals to that site are DY, and any exiting slot has left factor Y, so the saturated standard-site contraction is zero. Standard terminal uppers may have nontrivial old right factors; their left factor is still Y.

Consider an ordinary old site followed by a private site v, another satellite w, and an old site. If, for example, the first arrow is the new reverse j→v ending in DK_v, its contraction with the beginning of v→w is −1. But the latter connecting arrow is unchanged and ends in DY_w. If w is private, the entire first column of the table vanishes on its exits, including its two reverse Q_h. If w is standard its pairing is again χ(Y_w,Y_w)=0. Consequently continuing from w to any old site gives zero, even if this last arrow is an upper with a different old exterior factor. The same computation applies when the first arrow ends in DB₀ instead. Every path containing at least two consecutive internal satellites has such a zero contraction. The entire satellite-only block has determinant one: the ordinary Cartan factors have determinant one and all compositions of two intersatellite transfers vanish, since each connecting arrow ends in an unchanged DY. The vanishing of the internal part can also be seen by ordering the nonzero private input rows before the neutral DY rows, giving a strictly triangular transfer. Thus it suffices to add the separate one-site Schur corrections.

For a private v on i→j let E_v denote its optional third-old destinations k (k≠i,j). Every output to k has exterior Y⊗DX_k. The effective correction of this one site is

    −(X_i−L₄,j−L₅,j) ⊗ (2DX_i−DX_j+Σ_{k∈E_v} DX_k).

The two terms ending in DX_i are the two reverse Q outputs. The minus coefficient of DX_j comes from the terminal lower. In particular a path starting j→v via either DK and continuing with the terminal lower contributes minus one L_l,j⊗DX_j. Its two returns to i instead give plus two L_l,j⊗DX_i, and each optional exit to k gives plus one L_l,j⊗DX_k. A route starting at an unrelated old vertex and entering v through DY contributes zero. The same is true for the old→private lower and for any initial upper ending in DY.

### The five-site incidence and its determinant

For distinct i,j,k, n_ijk counts private sites on i→j with optional destination k. Assign the arrow to the first n_ijk private copies on that oriented old edge in their fixed local order. Choices for distinct k give different arrows, including when their private source coincides. Define D_ik=Σ_j n_ijk and U_jk=Σ_i n_ijk. Let s and c be the row- and column-sum vectors of A. The old X-to-DX block and the corrections to the physical L₄,L₅-to-DX blocks are

    V=2I+2A−2diag(s)−D,       H=2Aᵀ−diag(c)+U.

Before eliminating the private sites the X-to-DX block was 2I+A, since the old lower cancels one old parallel upper at every off-diagonal edge. The physical L_l matrices are old counting matrices; write L′₄=L₄+H, L′₅=L₅+H, L′₆=L₆ for their signed effective entries. A negative diagonal of L′ or V describes a Schur correction. The right-leaf incidences remain R₄=F+Fᵀ and R₅=R₆=F. Put R=ΣR_l, L=ΣL′_l, Z=I−4R, W=V+R−Σ R_l L′_l and C=I−L+5Z⁻¹W. With J the unchanged source-to-sink incidence, the order-15 integral matrix and order-five expression are

    [Z      0       W      ]
    [−5J    I+J     −JL    ],       det(Z) det((J−2I) C +3I).
    [10I    −3I     I+2L   ]

The 30×30 integral matrix is I+V_full (K_old⊗I), with V and L′ in their indicated blocks and K_old the existing six-row contraction table. For a separate check before elimination, let V_old denote the old incidence with the original physical leaves and with 2I+A in the parallel block. Form the column h_v=X_i−L₄,j−L₅,j in the 30-dimensional left-factor indexing and the row e_v=2e_i−e_j+Σe_k supported on the five DX slots. Stack the 50 columns and rows into h,e. Then V_full=V_old−he. The 80×80 integral check uses upper-left block I+V_old(K_old⊗I), upper right h, lower left e(K_old⊗I), and lower right I₅₀.

The physical incoming leaf numbers (at labels 4,5,6) are (2,2,2) on increasing edges, (4,4,3) on decreasing edges except for (3,4,4) on 4→2. The negative witness has

    J = [[2,1,0,0,0],[1,2,0,1,1],[0,0,2,1,0],[1,2,0,2,0],[1,0,1,1,2]],
    D = [[0,3,2,3,3],[2,0,1,3,0],[0,1,0,4,0],[2,0,4,0,2],[0,3,2,3,0]],
    U = [[0,1,3,5,0],[1,0,4,1,3],[0,2,0,1,1],[2,3,1,0,1],[1,1,1,6,0]].

The 38 optional arrows with these two margins are listed by the 30 nonzero n_ijk in the self-contained verifier. All satisfy 0≤n_ijk≤A_ij. The 80-, 30- and 15-dimensional integral determinants are each −1; the raw order-five determinant is 1/180959, with prefactor −180959. The final three leading order-15 minors are −4451195981, −4831427465, −1.

The [arithmetic record](../../../results/cartan-determinant-counterexample/2026-11-19-private-reverse-unit.md) gives the replay command.
