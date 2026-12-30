# Lower-block tilting mutations do not reduce the ARC dimension

Date: 2026-10-10T06:06:36+09:00
Agent: /root
Status: proved/agent, using the specified exact rational QPA calculations

None of the fifteen nonempty one-step lower-block mutations described below
reduces the dimension of the 7708-dimensional ARC algebra. The fourteen
proper subsets have lower bounds at least 11377; the full subset has
dimension strictly greater than 7708. This is an obstruction for this
specific family of basic tilting endomorphism algebras. It does not exclude
other mutations, iterated changes, or subsequent corners and quotients.

The calculation uses the left-module decomposition of the connecting
bimodule. Its complete action matrices are unnecessary. The proof is a
constructing-agent argument, not independently audited or owner-checked.
The [finite manifest](../../../results/auslander-reiten-counterexample/triangular-mutation-bounds.md)
records the exact scope and regeneration command.

## 1. The construction being tested

Write the current algebra as Lambda=[[R,0],[F,R]], with dim R=190 and
dim F=7328. In this note F is the quotient connecting bimodule called F_bar
in the [7708 proof](2026-10-09-222659-arc-7708-compatible-quotients.md).
Let P_i and Q_i be the upper and lower indecomposable left Lambda-projectives.
Order the four vertices by (0,1,m,p), numerically (0,1,2,3).
The matrix of Hom dimensions in order (P_0,...,P_3,Q_0,...,Q_3) is

    [[C,0],[B,C]],

where

    C = [[20,12,16,6],       B = [[436,412, 672,276],
         [12,20,16,2],            [412,340, 608,284],
         [16,16,24,8],            [672,608,1024,432],
         [ 6, 2, 8,6]],           [276,284, 432,160]].

Choose a nonempty subset U of lower indices. Keep every P_i and all Q_j
with j outside U. For each i in U, take a minimal left approximation
f_i:Q_i→A_i by direct sums of these kept projectives, and replace Q_i by
the two-term complex [Q_i→A_i], with Q_i in degree -1.

These complexes are in fact modules. The
[left splitting calculation](2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
gives

    F e_j = direct-sum_l (R e_l)^(L_lj) + J_l^(a_j),

    L = [[ 2, 2, 2, 0],       a=(14,10,16,6),
         [ 2, 2, 2, 2],
         [14,10,24,12],
         [20,28,32, 8]],

with dimvec J_l=(2,6,8,2). In particular F e_0 contains every
indecomposable left R-projective. Thus Q_i embeds into P_0, and that
embedding factors through its left approximation f_i. Hence f_i is
injective.

The cokernels Y_i together with the kept projectives form a tilting module.
Indeed they have projective dimension at most one. Left approximation gives
Ext^1(Y_i,W)=0 for each kept projective W. A map Q_i→Y_j lifts through
A_j→Y_j, then factors through f_i, proving Ext^1(Y_i,Y_j)=0. The defining
short exact sequences recover each omitted Q_i, so the module generates.

This tilting module is basic. Every component of f_i is between distinct
indecomposable projectives, so A_i→Y_i is a projective cover and
Omega Y_i=Q_i. Consequently a decomposition of Y_i could only have one
nonprojective summand; any projective summand would split off an unused
summand of A_i, contrary to minimality of f_i. The Y_i are indecomposable
and mutually distinct because their syzygies Q_i are distinct. They are
also distinct from the kept projectives. Thus the dimension bound below
already concerns the basic endomorphism algebra, not an artificially
repeated tilting generator.

## 2. Necessary upper approximation sizes

First approximate R e_i using only retained lower projectives:

    f_i^0:R e_i→A_i^0,       K_i=ker f_i^0,       C_i=coker f_i^0.

QPA computes f_i^0 by taking the reject of the retained projectives,
passing to the quotient, and embedding that quotient into its injective
envelope. Since R is weakly symmetric, the envelope is a sum of the
retained projectives. Its essentiality makes this approximation minimal.

For each upper index j, let d_ij be the dimension of the remaining maps
Q_i→P_j modulo those factoring through A_i^0. The displayed decomposition
of F determines these numbers using only small R-module operations:

    b_i = dim(J_l)_i - dim Hom_R(A_i^0,J_l) + dim Hom_R(C_i,J_l),
    d_ij = sum_l dim(K_i)_l L_lj + b_i a_j.                 (1)

For a projective target R e_l, its injectivity identifies the residual
Hom space with Hom_R(K_i,R e_l), of dimension dim(K_i)_l. For the J_l
target, the kernel of Hom_R(A_i^0,J_l)→Hom_R(R e_i,J_l) is
Hom_R(C_i,J_l). This proves (1).

If the full approximation adds M_ik upper copies of P_k, their images
must generate all these residual maps under composition. Necessarily

    M_i C >= d_i                                      (componentwise).

Put m=sum_(i in U) M_i, d=sum_(i in U) d_i, s=sum_j d_j, and
p=C(1,1,1,1)^t=(54,50,64,22)^t. Then

    m C >= d,       m·p >= s.                              (2)

These inequalities require only dimensions; the full residual module and
its projective cover were not computed.

## 3. A lower bound for the endomorphism dimension

Let D be the four-by-four class-change matrix for the lower-only
approximations: unchanged columns are unit vectors, and the column at
i in U is the multiplicity vector of A_i^0 minus the ith unit vector.
Write

    v=D(1,1,1,1)^t,       c_U=sum(D^t C D),
    b=v^t B,             b_0=190+c_U+sum_j b_j.

The total class of the tilting module has upper component 1+m and lower
component v. Since it is tilting, its ordinary endomorphism dimension
equals its Euler self-pairing. Therefore

    dim End(T_U) = b_0 + m C m^t + (2p^t+b) m^t.          (3)

The leading principal minors of C are 20,256,2048,4096, so C is positive
definite. Cauchy–Schwarz in this positive form gives

    m C m^t >= (m·p)^2 / 190.

For each proper nonempty U, the computation gives b_j>0 for all j. Put
rho=2+min_j(b_j/p_j). Equations (2)–(3) then imply

    dim End(T_U) >= b_0 + rho s + s²/190.                 (4)

All entries and bounds below are exact; the last column is the ceiling
of the rational bound in (4).

| U | c_U | b_0 | d | s | Lower bound |
|---|---:|---:|---|---:|---:|
| 0 | 414 | 11456 | (6,6,6,0) | 18 | 12350 |
| 1 | 438 | 11936 | (6,6,6,6) | 24 | 13211 |
| m | 208 | 6846 | (42,30,64,30) | 166 | 12168 |
| p | 246 | 8196 | (20,28,32,8) | 88 | 11377 |
| 0,1 | 414 | 11996 | (20,20,20,10) | 70 | 15763 |
| 0,m | 464 | 11254 | (114,86,176,78) | 454 | 34894 |
| 0,p | 510 | 11984 | (26,34,38,8) | 106 | 17378 |
| 1,m | 252 | 5550 | (258,190,364,176) | 988 | 34839 |
| 1,p | 486 | 12416 | (26,34,38,14) | 112 | 18602 |
| m,p | 246 | 5224 | (206,202,320,122) | 850 | 28135 |
| 0,1,m | 280 | 3510 | (666,514,982,486) | 2648 | 79449 |
| 0,1,p | 470 | 12484 | (40,48,52,18) | 158 | 21186 |
| 0,m,p | 470 | 4840 | (574,610,908,322) | 2414 | 75873 |
| 1,m,p | 414 | 5848 | (422,362,620,268) | 1672 | 62796 |

For the full subset, D=-I and d=(1796,1644,2736,1152), with sum 7328.
Write t=m C-d, which is componentwise nonnegative. Formula (3) becomes

    dim End(T_U) = 7708 + 2 sum_j t_j + m·t.

Equality would require t=0. But d C^(-1)=(-45/4,55/4,83,88), which is not
nonnegative. Thus the full-subset dimension is strictly greater than 7708
as well.

## Canonical implications

This settles the displayed one-step lower-block tilting family. The core
dimensions alone were not enough: some bare Euler values were below 7708,
but the upper approximation terms force the increase. No dimension record
has changed. Other simultaneous mutations and subsequent reductions remain
outside this calculation.
