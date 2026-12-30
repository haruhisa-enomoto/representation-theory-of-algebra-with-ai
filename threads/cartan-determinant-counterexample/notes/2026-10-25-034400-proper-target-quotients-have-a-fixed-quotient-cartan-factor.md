# Proper target quotients and exact Cartan cancellation

Date: 2026-10-25T03:44:00+09:00
Agent: `/root/field_reductions`.
The parent selected the uniform target quotients; the preceding actual
annihilator calculation is this agent's constructing input. Status:
`proved/agent` over Q, not independently audited or owner-checked.
This note proves the source, basicness, and determinant statements.
The homological obstruction for these quotients is separately owned by
`/root/graded_realization` and is not inferred from the determinants below.

## 1. The actual quotient algebra and its modules

Retain the identity-domain source

    B=R semidirect M,       M=Hom_k(D,K),
    D=A_C,       K=B_b,
    E=U(first)+D(second),       (u,v)theta=(theta(v),0),
    G=P0+P1+P2+Z+E+S2.

The selected multiplicity is m=d-1. Its actual basic Cartan matrix H
has determinant -1. The source and the annihilator of the induced
projectives are constructed in
[ACTUAL-ANNIHILATORS-AND-INFLATED-COLUMNS.md](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md).

Fix an actual R-submodule

    0 != L strictly contained in K,

and put Kbar=K/L. The subspace Hom_k(D,L) is an R-bimodule: the
left action is precomposition on D and the right action is the action
on L. Hence it is a square-zero ideal of B, and the quotient is

    B_L=B/Hom_k(D,L)=R semidirect Hom_k(D,Kbar).           (1)

For i=0,1,2 the proposed module is literally

    N_i(L)=e_iB_L
          =e_iB/(D_i^* tensor L),
    N_i(L)|R=P_i+(D_i^* tensor Kbar).                    (2)

All modules in (2) are viewed as right B-modules through the
quotient map (1). In particular this construction does not require
an arbitrary choice of an action on the residual ideal part.

## 2. The residual-action annihilators and inflated columns

Write J_D=Ann_R(D) and C_i=e_iJ_D. Since Kbar is nonzero, the full
space Hom_k(D,Kbar) separates every nonzero vector of D. Therefore

    ann_M N_i(L)=C_i+(D_i^* tensor Kbar).                 (3)

The C_i are exactly the same modules as for the induced projectives:

    C0=J0+kb+kba',
    C1=J1,
    C2=J_Q+S2_z,       Q={t in T:ft=ht=0}.               (4)

The numerical inputs proved in the preceding note are

    d=318351,       s=dim fT=297,
    dim hT=222,       b=s+dim hT=519,
    dim Q=d-b,
    dimvec D=(s,s,s+1),
    delta(C0),delta(C1),delta(C2)=(0,1,1).                (5)

Here delta(Y)=h(Z,Y)-dim Y_1+dim Y_0. For every inflated R-module Y,
(3) gives the actual, natural decomposition

    Hom_B(Y,N_i(L))
      =Hom_R(Y,C_i)+Hom_R(Y,Kbar)^(dim D_i).              (6)

Thus the incoming columns can certainly depend on Kbar, and

    delta(ann_M N_i(L))=delta(C_i)+(dim D_i)delta(Kbar).   (7)

That dependence will cancel from the determinant for the specified
common-L adjunction. No evaluator-to-N_i operator calculation is
needed for this cancellation.

## 3. Every outgoing map to the old generator factors P_i

For a B-module Y, the ordinary projective adjunction identifies
Hom_B(e_iB,Y) with Y_i. A vector y in that component induces a map
from N_i(L) precisely when it is annihilated by Hom_k(D,L).

If Y is inflated, the latter ideal already acts by zero. Thus every
map N_i(L)->Y factors through the canonical quotient N_i(L)->P_i.
For Y=E, write a vector at vertex i as (u,v), with v in D_i. Its
products with Hom_k(D,L) are theta(v). Since L is nonzero, all
these products vanish if and only if v=0. Consequently

    ann_(Hom(D,L)) E=U=ann_M E.                          (8)

Every N_i(L)->E map therefore also factors through P_i. Indeed the
corresponding P_i->E map is the one with image in the actual
annihilator U. We obtain natural isomorphisms, induced by the
quotient N_i(L)->P_i,

    Hom_B(P_i,Y) -> Hom_B(N_i(L),Y)

for every Y in add(G). In particular the complete outgoing row of
N_i(L) on the old generator equals the row of P_i exactly.       (9)

Both strict inequalities on L matter. For L=0, the second D_i
component in (8) survives, which is the different induced-projective
calculation. For L=K, the new object is merely the already retained
P_i.

## 4. Common target cuts leave the quotient Cartan block

For a common L, every B-map e_iB->N_j(L) descends through (1).
Consequently

    Hom_B(N_i(L),N_j(L))=(N_j(L))_i,
    h(N_i(L),N_j(L))=(C_R)_ij+(dim Kbar_i)(dim D_j).      (10)

By (3), the row of the old P_i on these new columns is

    h(P_i,N_j(L))=dim(C_j)_i+(dim Kbar_i)(dim D_j).       (11)

Subtracting that old row from the corresponding new row cancels
every old-generator entry by (9), and cancels the residual target
term in (10)--(11). The remaining new block is precisely the
source-row Cartan matrix of R/J_D:

    C_Q=[1,0,b-1;
         1,1,b;
         3,3,b].                                        (12)

Here the symbol C_Q denotes the quotient algebra's Cartan matrix;
it should not be confused with the coefficient module Q in (4).

More generally, for any index subset I of {0,1,2}, the same integral
row operations give the block-triangular matrix

    [ H       incoming_I ]
    [ 0       C_Q[I,I]   ].                             (13)

Therefore the exact identity for this one common-L construction is

    det End_B(G + sum_(i in I) N_i(L))
       = -det C_Q[I,I].                                 (14)

This is a principal-minor identity for arbitrary subsets, rather
than a search over modules or target parameters. In particular it
does not rely on knowing the E entries in the incoming columns.

## 5. Basicness and the numerical consequences

The modules N_i(L) are the indecomposable projectives of B_L,
inflated to B. Their endomorphism corners are square-zero
extensions of the split-local corners e_iRe_i; hence they are
split indecomposable and have pairwise different simple tops.
Their M-action is nonzero, since D_i and Kbar are nonzero, so they
are distinct from all retained inflated modules.

They are also distinct from E: every map N_i(L)->E has image in
the proper annihilator U by (8), so none can be an isomorphism.
Thus every list in (14) is actually basic, with one new summand
for each selected index.

The principal minors of (12) yield the following exact outcomes:

| Added indices | Added-block determinant | Actual determinant |
| --- | ---: | ---: |
| {0} or {1} | 1 | -1 |
| {2} | b | -519 |
| {0,1} | 1 | -1 |
| {0,2} | 3-2b | 1035 |
| {1,2} | -2b | 1038 |
| {0,1,2} | -2b | 1038 |

These statements hold for every nonzero proper common target cut
L. In particular the nonunit obstruction for the three full
induced projectives does not extend numerically to the single
N0, single N1, or joint N0+N1 proper-quotient additions.
Finite global dimension is not asserted for those negative-unit
cases. Their actual kernel visibility is the separate homological
task; (8) is the useful source map for that task.

## 6. Two actual cuts and their different delta values

The terminal line ks_N in K=B_b is an actual submodule, and

    K/ks_N=R0,
    delta(R0)=1-(d+2)+d=-1.                             (15)

This is the first proposed proper cut, and (14) applies literally.

For comparison the full coefficient row J_N=(T,T,T) is also an
actual proper submodule of K. The quotient has dimension vector
(0,2,5). Its vertex-one generators a_N,b_N have terminal products

    a_N c=ac,       a_N d=ad,
    b_N c=0,        b_N d=s_N.

The three displayed vectors ac,ad,s_N are independent. No nonzero
linear combination of a_N,b_N is killed by both c and d, so there
is no map Z->K/J_N. Hence

    delta(K/J_N)=-2.                                    (16)

Equations (15)--(16) show concretely that the residual-annihilator
columns vary with the cut. The determinant invariance in (14)
comes from the exact outgoing factorization, not from a fixed
delta value or a presumed vanishing of evaluator operators.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `ca01b9c9d530c47c10aac961fb20b6fbf74189ac78b10bcb57a5fcd52e74c5fe`. No independent mathematical audit was performed.
