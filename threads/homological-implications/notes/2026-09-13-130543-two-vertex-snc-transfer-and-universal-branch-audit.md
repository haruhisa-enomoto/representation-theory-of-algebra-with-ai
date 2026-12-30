# A two-vertex Strong Nakayama transfer and the universal branches

Date: 2026-09-13T13:05:43+09:00
Agent: /root
Status: proved/agent for the new construction; constructing-agent check only
Scope: finite modules over finite-dimensional algebras over each fixed field k

## Result and its relation to the existing catalog

The universal implication S-tau => SNC was already established in claim
139, with independent audits of its earlier construction. It is not a
new arrow from this investigation. The construction below gives a second
realization: from an R-module M it adds two simple types and only
dim_k(M)+3 algebra dimensions. It also gives the whole positive self-Ext
sequence, without a multiplicity factor. This new proof has not received
an independent audit. It does not strengthen the universal conjecture map.

Here S-tau says that every self-orthogonal tau-tilting module is 1-tilting.
SNC says that Hom_R(M,R)=Ext_R^{>0}(M,R)=0 forces M=0. Self-orthogonality
means vanishing in every positive self-Ext degree, and |X| counts distinct
indecomposable summand types, not their multiplicities.

The universal branches currently established in the catalog are

    FDC => S-tau => SNC => C => TC1,
    FDC => WTC => C and GSC,
    BC => PIC => C,
    BC => MSOC => wMSOC <=> C.

C is the fixed-field equivalence class in claim 27. The boundedness
branch is literature-derived (claim 19). The FDC-to-S-tau and S-tau-to-SNC
transfers are claims 69 and 139, respectively. This investigation supplies
no new universal arrow between the displayed branches.

## The algebra and module

Let R be a nonzero finite-dimensional k-algebra and M a finite LEFT
R-module. Put H=[[k,k],[0,k]]. Give M a right H-action through the
character H->k selecting its upper-left diagonal entry, and form the
ordinary triangular algebra B=[[R,M],[0,H]]. Expanded into three blocks,
it has the shape

    B = [[R, M, 0],
         [0, k, k],
         [0, 0, k]],

where the product of the (0,1) and (1,2) blocks is DEFINED TO BE ZERO.
In particular this display must not be interpreted as unconstrained
ordinary three-by-three matrix multiplication. In tuple coordinates,

    (r,m,a,b,c)(r',m',a',b',c')
      = (rr', r m'+m a', aa', a b'+b c', cc').

Associativity follows from the R-H bimodule construction. Write e0,e1,e2
for the three block identities, P_i=B e_i, and jX=(X,0,0) for inflation
of a left R-module. Then

    P0=(R,0,0), P1=(M,k,0), P2=(0,k,k),
    S1=(0,k,0), S2=(0,0,k), U=P0 direct_sum P2 direct_sum S2.

The arrow in P2 acts as the identity from its last component to its
middle component. Right multiplication by the element in e1 B e2 gives

    0 -> jM -> P1 --d--> P2 -> S2 -> 0.                 (1)

Its image is S1. Both kernels in the resulting projective presentation
are contained in the relevant radicals, so P1->P2->S2 is minimal.
The exact functor j preserves projectives, since jR=P0.

## Tau-tilting for every M

Dualizing the minimal presentation by Hom_B(-,B) gives

    e2 B --d*--> e1 B -> Tr_B(S2) -> 0.

The map identifies e2 B=k with the arrow submodule of e1 B. Therefore
Tr_B(S2) is the right simple supported at e1 and tau_B(S2)=S1. Since
the other summands of U are projective,

    Hom_B(U,tau_B U)
      = Hom_B(P0,S1) direct_sum Hom_B(P2,S1)
        direct_sum Hom_B(S2,S1) = 0.

The first two groups are e0 S1 and e2 S1; the last vanishes by support.
Thus U is tau-rigid independently of any hypothesis on M. Its number
of distinct indecomposable summands is |R|+2=|B|, so it is tau-tilting.
This count does not require R to be basic or split: P0 contributes all
old projective types, and P2 and S2 contribute two distinct new types.

## Exact self-Ext and the counterexample transfer

Splice the j-image of a projective R-resolution of M into (1). For
every finite R-module X, Hom_B(P1,jX)=Hom_B(P2,jX)=0, so the resulting
Hom complex yields

    Ext_B^q(S2,jX)=0                              (q=0,1),
    Ext_B^q(S2,jX)=Ext_R^{q-2}(M,X)               (q>=2). (2)

For target P2, the first differential
Hom_B(P2,P2)->Hom_B(P1,P2) is the identity k->k; all subsequent terms
Hom_B(jP,P2) vanish. For target S2, Hom_B(P1,S2) and every subsequent
Hom_B(jP,S2) vanish. Hence

    Ext_B^{>0}(S2,P2)=Ext_B^{>0}(S2,S2)=0.

The remaining source summands of U are projective. Combining this
with (2), as k-vector spaces,

    Ext_B^1(U,U)=0,
    Ext_B^q(U,U)=Ext_R^{q-2}(M,R)                 (q>=2). (3)

Consequently U is self-orthogonal precisely when RHom_R(M,R)=0,
including degree zero. The Hom condition cannot be omitted: taking
R=k and M=k gives Ext_B^2(U,U)=k.

The annihilator of U is exactly the (0,1) block J=M: P0 detects the
R block, P2 detects the whole H block, and M acts as zero on all three
summands. Thus J^2=0. If M is nonzero then U is not faithful and hence
not 1-tilting. Alternatively the second syzygy in (1) is the nonzero
module jM, and minimality gives pd_B(S2)>1. More precisely,
pd_B(S2)=pd_R(M)+2 for M nonzero, with infinity allowed.

A counterexample to SNC therefore gives a counterexample to S-tau.
This proves their universal implication over the original field.
No actual SNC witness is constructed. Quantitatively,

    dim_k B = dim_k R + dim_k M + 3,
    dim_k U = dim_k R + 3,
    |B| = |R| + 2.

The previous construction in claim 139 has dimension
3 dim_k R + (dim_k R)(dim_k M) and twice as many simple types as R.
For dim_k R>=2 the new construction improves algebra and module
dimensions; it does not always improve the simple-type count. For R=k
it is larger by one algebra dimension. No connectedness assertion
is needed or made.

## Why the other routes did not produce universal arrows

These are obstructions to the examined arguments, not proofs that the
desired implications are false or impossible.

1. **SNC => unrestricted S-tau.** For a self-orthogonal tau-tilting T
   with I=Ann_A(T), the square-zero proof uses I as an A/I-module.
   When I^2 is nonzero that step is unavailable. Passing to I/I^2 or
   the last nonzero power of I does not preserve the required all-degree
   Ext vanishing by any established argument. The known square-zero
   result is not the unrestricted universal implication.

2. **PIC => MSOC.** If T is Wakamatsu tilting and T direct_sum M is
   self-orthogonal, it is tempting to apply PIC to the enlargement.
   This first requires proving it Wakamatsu tilting. The proper
   T-coresolution of A need not remain Hom_A(-,M)-exact. Its first new
   obstruction is surjectivity of Hom_A(T0,M)->Hom_A(A,M); positive
   Ext orthogonality between T and M does not supply it. Thus the
   rank argument alone is incomplete.

3. **BC or MSOC => full WTC through a finite completion.** Let T be
   Wakamatsu tilting with pd_A T=d>=1, and write its proper coresolution
   as 0->K_j->T_j->K_{j+1}->0, with K_0=A. Then

       Ext_A^{>0}(K_j,T)=0,
       Ext_A^{>0}(T,K_j)=0                         (j>=d),
       pd_A K_j <= d+j-1                           (j>=1),
       Ext_A^i(K_j,K_j)=Ext_A^{i+j}(K_j,A)         (i>=1).

   The last identity shifts along the first j target sequences using
   Ext_A^{>0}(K_j,T)=0. It guarantees self-Ext vanishing only for
   i>=d. For d=2 the residual Ext^1(K_j,K_j) is still uncontrolled;
   increasing j does not remove this degree. Thus these kernels do
   not automatically give self-orthogonal finite-pd completions.
   For d<=1 the previously established restricted result applies,
   but this is not progress toward a new unrestricted arrow.

No implication between BC and FDC/WTC/S-tau/SNC, nor an unrestricted
reverse S-tau<=SNC, is asserted from these tests. Likewise no relation
between PIC and MSOC beyond their common consequences is proved here.

## Source checks and novelty boundary

The local source catalog was checked before discovery. Relevant exact
primary-source locators are:

- Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
  generalization of tilting modules*, arXiv:2301.13498v2,
  `source/arxiv-source.tex`, lines 999-1015 and 1055-1102: definitions
  and the boundedness/Proj=Inj/maximality implication diagram.
- Takahide Adachi, Osamu Iyama, Idun Reiten, *Tau-tilting theory*,
  arXiv:1210.1036v4, `source/TAUTILTING5.tex`, lines 217-219 and 427-452:
  tau-tilting and the transpose computation used above.
- Xiaojin Zhang, *Self-orthogonal tau-tilting modules and tilting
  modules*, arXiv:1911.07667v4, `source/arxiv-source.tex`, lines 318-323:
  the closing comparison concerns self-injective algebras and does
  not state the universal S-tau-to-SNC transfer.
- Xiao-Wu Chen, Zhi-Wei Li, Xiaojin Zhang, Zhibing Zhao, *Comparing
  tau-tilting modules and 1-tilting modules*, arXiv:2501.02466v1,
  `source/arxiv-source.tex`, lines 167-185 and 386-447: the faithful
  tau-tilting dictionary and the SWC/SFC/S-tau conjecture diagram.
- Xiaojin Zhang, *Self-Orthogonal Tau-Tilting Modules and Tilting
  Modules II: Annihilator Separation*, arXiv:2608.27937v1,
  `source/self-orthogonal_tau-tilting_and_tilting_II.tex`, lines
  305-315 and 714-820: annihilator orthogonality and a conditional
  finitistic-dimension obstruction; not the universal SNC transfer.

Targeted searches for the named conjecture combinations did not locate
the exact S-tau-to-SNC implication in these sources. This is not proof
of publication novelty, and its prior establishment inside this project
must be distinguished from its possible publication history.

The forward-citation helper was run on arXiv:1911.07667v4,
arXiv:2501.02466v1, and the published Zhang paper's
doi:10.1016/j.jpaa.2021.106860. Semantic Scholar returned HTTP 429.
OpenAlex retrieved all seven citations it reported for the published
DOI; arXiv-only resolution was less informative. These metadata results
are not full-text checks of all citing papers. Novelty remains
uncertified. No new source originals or computational data were produced.

## Canonical implications

Retain claim 139 as the owner of S-tau_all,k => SNC_all,k and add this
alternative construction to its evidence. Do not create a duplicate
claim or count a new universal implication. Correct the current
opportunity wording so that only the unrestricted reverse direction
is presented as missing. Record the owner's universal-only direction;
fixed-algebra cases and side-symmetry reformulations are not the target.
