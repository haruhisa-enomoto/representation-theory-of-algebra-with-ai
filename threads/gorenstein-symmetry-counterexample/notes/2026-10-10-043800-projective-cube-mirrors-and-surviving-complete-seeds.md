# Ordinary cube mirrors with projective kernel coefficients

Date: 2026-10-10T04:38:00+09:00
Agent: /root/cotilting_construction
Status: proved/agent ordinary construction, not independently audited or
owner-checked. The regular-side decisions are separate exact seed tests.
Field: Q. Sections1–5 are the constructing-agent proof. Section6 is
the parent’s exact Euler computation, using these Hom inputs.

## 1. The changed ordinary generator

Use the [complete-cube model](2026-10-10-041551-nonselforthogonal-direct-cube-mirror-and-surviving-seeds.md) and [rectangular seed derivation](2026-10-10-043531-partial-cube-mirrors-and-rectangular-complete-seeds.md).
Retain the rational A25 algebra, C=k(1->2->3)^tensor4, Gamma=A25 tensor C,
and the ordinary staircase module M=J(M_T). Their dimensions are

    dim Gamma=32400, dim M=8926, dim End(M)=9752.

The ordinary chain end algebra End(M) has finite global dimension at
most4 by the completed three-step heredity construction. It is not the
1383-dimensional quotient by null-homotopies. The three summands of M
are ordered M_E,M_F,M_Z, encoding T_E,T_F,Z=G[2].

As before, let the80 auxiliary kernel words be the nonempty words in
the alphabet(I,P,U), where

    I=P2=(0,1,1), P=P1=(1,1,1), U=S2=(0,1,0),

and nonempty means not I^tensor4. For an arbitrary subset S put

    K_S^p=A25 tensor (direct_sum_(w in S) w),
    H_S^p=M direct_sum K_S^p,
    E_S^p=End_Gamma(H_S^p)^op.

The only change from the injective-coefficient family is DA25 to A25.
All these modules are ordinary. We prove below that every E_S^p has
finite global dimension, even though Hom(K_S^p,M) need not vanish and
H_S^p need not be selforthogonal.

Use the source-row A-projective Hom matrix

    C_A=[[1,0,0],[4,1,0],[13,5,1]].                (1)

Thus Hom(P3,P2)=k^5 and Hom(P2,P1)=k^4, while maps in the opposite
directions vanish. The module dimension columns of P1,P2,P3 are also
the columns of C_A, in the fixed left-module convention.

## 2. Actual cross maps from staircase heads and tails

Write the five terms of T in degrees-4,...,0 as

    T^(-4+i)=direct_sum_j P_j tensor k^(R_i[j,-]),

where the columns are T_E,T_F,Z and

    R0=[[0,0,0],[0,0,0],[35,7,1]],
    R1=[[0,0,0],[70,14,2],[15,3,0]],
    R2=[[35,7,1],[15,3,0],[12,0,0]],
    R3=[[5,1,0],[10,0,0],[0,0,0]],
    R4=[[3,0,0],[0,0,0],[0,0,0]].                 (2)

The actual universal-extension complexes have H^-4(T)=0 and H^0(T)=E.
The first differential T^-4->T^-3 is therefore injective, and the
cokernel of T^-1->T^0 is E. The archived positive-Serre calculation
gives S_A E=M_E[2], where M_E is an ordinary module of dimension vector
(119,50,12). Since S_A E=D RHom_A(E,A), this implies

    Hom_A(E,A)=0.                                (3)

This is an existing exact rational computation, with the actual M_E
matrices in the higher-Serre archive; no new vanishing is inferred just
from its dimension vector. A durable locator is
`results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md`,
with archive member `higher_serre_modules.json` in
`data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`.

For a word w let r be its number of initial consecutive U letters.
The one-factor Hom complexes used in the cube construction give the
actual complex identity

    RHom_Gamma(P_j tensor w,M)
      =RHom_A(P_j, brutal-head_(-4,...,r-4) T)[-4]. (4)

If r=0, its degree-zero cohomology is Hom_A(P_j,T^-4). If r>=1,
that degree-zero group is Hom_A(P_j,ker(T^-4->T^-3))=0. Thus every
ordinary incoming map is specified by

    Hom(P_j tensor w,M)=
       (k^35,k^7,k) when j=3 and w1 is not U,
       0 otherwise.                              (5)

These maps are determined by their first staircase component. Their
components extend to the next term through d^-4, with support in the
first two staircase terms. The differential condition holds exactly
when w1 is I or P. Here I2=(1,1,0).

If w contains U, RHom_Gamma(M,P_j tensor w)=0 in every degree.
If w has only I,P and its last P occurs in position s, the actual
outgoing complex is

    RHom_Gamma(M,P_j tensor w)
      =RHom_A(brutal-tail_(s-4,...,0) T,P_j).      (6)

For s<=3 its degree-zero cohomology is Hom_A(E,P_j), which vanishes
by(3). For s=4, the tail consists of T^0=P1^3 in the M_E column.
Consequently

    Hom(M,P_j tensor w)=
       (k^3,0,0)^t when j=1, w has no U, and w4=P,
       0 otherwise.                              (7)

These maps are determined by the three projections T^0=P1^3->P1,
and extend over the last two staircase terms.

In particular both compositions through the two families are zero.
Incoming maps have support in the first two staircase terms and
outgoing maps in the last two. Those supports are disjoint, so each
component of either composite is zero.
This does not assert vanishing of higher Ext; for example the previously
computed Ext^2,Ext^3,Ext^4 from A tensor U^tensor4 to M remain nonzero.

## 3. Finite global dimension for every subset

Separate the projective-coefficient kernel summands according to their
A label, and order the four groups as

    {P3 tensor w}, {P2 tensor w}, {M_E,M_F,M_Z}, {P1 tensor w}. (8)

Equations(1),(5),(7) show that all cross-group ordinary Hom point forward
in this order. The first, second and fourth diagonal blocks are copies
of the auxiliary end algebra of the chosen words. That algebra is the
incidence algebra of the induced finite face poset and is directed.
The third block is the9752-dimensional quasihereditary End(M).

Thus End(H_S^p) is a triangular four-block algebra, with finite-global-
dimension diagonal blocks and finite-dimensional intervening bimodules.
Iterating the elementary triangular-algebra projective-resolution bound
shows that it has finite global dimension. The same holds for its
opposite E_S^p. No composition-injectivity claim for the whole kernel
ideal is needed, and no assertion that the higher Ext vanished is used.

This proves ordinary eligibility for every subset, including the empty
and complete subsets. The full generator still generates the categorical
preimage of the exceptional block under the cube quotient, since A is
a generator of Db(A) and the80 words generate the auxiliary kernel.
That generation statement is not a tilting or selforthogonality claim.

## 4. Complete ordinary matrix input and dimensions

Let d(S) be the sum of the dimensions of the retained auxiliary words,
and h(S) the number of ordered comparable pairs of retained words. Put

    n_in(S)=number of w in S with w1 not U,
    n_out(S)=number of w in S with no U and w4=P.

Then

    dim H_S^p=8926+25d(S),
    dim E_S^p=9752+25h(S)+43n_in(S)+3n_out(S),
    dim R_S^p=92404+50d(S)+25h(S)+43n_in(S)+3n_out(S),
    number of simples of R_S^p=246+3|S|,          (9)

where the actual ordinary inflated mirror is

    R_S^p=End_(T(Gamma))(T(Gamma) direct_sum D H_S^p).

For all80 words, d=1280,h=544,n_in=53,n_out=8, so

    dim H_full^p=40926,
    dim E_full^p=25655,
    dim R_full^p=172307, with486 simples.         (10)

The ordinary source-row Cartan matrix E has MM block

    [[7556,1511,206],[355,71,10],[35,7,1]].

Its KK entry is the auxiliary incidence value times C_A[j,j']; its KM
row for(w,P3) is(35,7,1) when w1 is not U, and otherwise zero. Its MK
column for(w,P1) is(3,0,0)^t when w has no U and w4=P, and otherwise
zero. The ordinary class matrix G keeps the staircase columns from(2),
and uses the projective columns C_A[:,j] for all retained kernel words.

For the derived cross Euler blocks, (4) gives

    chi(K_w,M)=C_A sum_(i=0)^r (-1)^i R_i.        (11)

For a U-free word with last P at s, (6) gives

    chi(M,K_w)=(sum_(i=s)^4 (-1)^i R_i)^t C_A;    (12)

the latter block vanishes if w contains U. These are useful checks of
the exact head/tail convention but do not replace the ordinary entries.

## 5. Actual return and every auxiliary seed retained

Let C_Gamma be the projective dimension matrix, let G have all the
3+3|S| ordinary generator columns, and let E be the ordinary Cartan matrix
just specified. With T=C_Gamma^t C_Gamma^-1 and
D=G^t C_Gamma^-t G, the actual claim20 return and seed matrices are

    Q=cone(H_S^p tensor_(E_S^p)^L D H_S^p -> D Gamma)
        tensor_Gamma^L -,
    [Q]=T-G E^-1 G^t C_Gamma^-1,
    [W]=[Q]G+G E^-1 E^t,
    [Z]=-T^-1 G E^-t E-G E^-t(E-D)E^-t E,
    [Q^R]=C_Gamma^t[Q]^t C_Gamma^-t.              (13)

Here W=a S_B^2(Bf) and Z=J^R S_B^-1(Bf) include every bottom projective
of B=[[Gamma,0],[D H_S^p,E_S^p]]. The ordinary criteria are

    id((R_S^p)_(R_S^p)) finite iff some Q^n W is zero,
    id(_(R_S^p) R_S^p) finite iff some (Q^R)^n Z is zero.

Thus the construction is ready for a complete finite Euler obstruction
before any large ordinary End expansion. No finite regular side or
asymmetry is claimed by the finite-global-dimension argument alone.

## 6. Exact complete-kernel exclusion

For the full80-word subset, /root computed the exact integer matrices
from section4. Use the basis of all243 ordinary generator classes,
in which D=G^t C_Gamma^-t G is invertible. Then

    Q=(D^-1−E^-1)D^t,
    W=Q+E^-1E^t,
    Z=−(D^-1D^t)^-1 E^-tE−E^-t(E−D)E^-tE,
    Qʳ=D^-1Q^tD.

These are the complete ordinary seeds transported from(13), not
intrinsic tests on the original exceptional block. The difference D−E
has only the two cross blocks, and factors through a six-dimensional
space. The generator computes Q=UV, N=VU and the corresponding right
adjoint factorization over exact integers. Both reduced matrices obey
N p(N)=0, where

    p(t)=t^5+1451t^4−73979t^3−221329t^2+299536t−5680.

Thus Q²p(Q)=0 and the analogous right-adjoint identity hold. Since
p(0)≠0, every eventually vanishing class is already killed by the
second power. The first-coordinate witnesses from the first complete
regular-seed column are

    (Q²W)[0,0]=124006260,
    ((Qʳ)²Z)[0,0]=−107718598954.

Both are nonzero. The actual objects therefore survive every power,
and the ordinary172307-dimensional mirror has both regular injective
dimensions infinite. This is a computation over Q on proved/agent Hom
inputs; it is not an all-characteristic claim or a GSC counterexample.
The [manifest and small verifier](../../../results/gorenstein-symmetry-counterexample/projective-direct-cube-mirror.md)
record the full deterministic recipe and the local certificate. No
large algebra presentation or extended resolution was allocated.

## Canonical implications

Projective coefficients give another actual ordinary mirror for every
subset of the auxiliary kernel. The complete subset still retains both
regular seeds. No assertion about all2^80 subsets follows from this
single complete-kernel calculation.
