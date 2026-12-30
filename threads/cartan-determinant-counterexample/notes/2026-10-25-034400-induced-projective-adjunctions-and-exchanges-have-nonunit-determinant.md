# Induced-projective adjunctions and exchanges have nonunit determinant

Date: 2026-10-25T03:44:00+09:00
Agent: /root
Status: proved/agent over Q, not independently audited or owner-checked.
The scalar polynomial identities are additionally verified-computationally.

Fix the identity-domain construction with d=318351, s=297, and arbitrary
integer m>=1. Write G=P0+P1+P2+Z+E+S2. Its exact basic source-row Hom
matrix A has determinant d-m-2. Let F_i=e_iB be the actual projectives
of the square-zero extension B. The [complete border](2026-10-25-034400-the-induced-projectives-have-a-complete-basic-cartan-border.md)
and [annihilator construction](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md) are supplied
constructing-agent inputs. This note develops their determinant consequence;
it does not independently audit their module calculations.

For every nonempty subset I of {0,1,2}, both operations below have
nonunit Cartan determinant for every positive m:

- adjoin the F_i for i in I to G;
- replace P_i by F_i for i in I, retaining the other P_j and Z,E,S2.

Consequently none of these algebras has finite global dimension. This
closes these operations on this source, without imposing a dimension bound.
It makes no assertion about other deletions or other noninflated modules.

## Integral row reduction for adjunctions

Set n=(s,s,s+1)^tr and let C_Q be the source-row Cartan matrix of
R/Ann_R(D), where D=A_C. The exact annihilator construction gives

```text
C_Q = [[1,0,b-1], [1,1,b], [3,3,b]],       b=519.
```

Write the full nine-object matrix as [[A,V],[W,C_B]], with old order
(P0,P1,P2,Z,E,S2). The projective adjunction and actual old-source maps give

```text
W - A[first three rows] = n e_E^tr,
C_B - V[first three rows] = C_Q,
ell A = -e_E^tr,       ell=(1,-1,0,1,0,0),
ell V = a=(-s,1-s,-s).
```

First subtract row P_i from row F_i. Then add n_i times the linear
combination ell of the old rows. These are integral determinant-preserving
row operations. They give a block upper triangular matrix with diagonal
blocks A and

```text
T=C_Q+n a
 =[[1-s²,       s(1-s),           b-s²-1],
   [1-s²,       s(1-s)+1,         b-s²],
   [3-s(s+1),   3+(1-s)(s+1),     b-s(s+1)]].
```

The argument uses no inverse of A, so it remains valid when d-m-2=0.
It restricts to every subset I. Thus the adjunction determinant is
(d-m-2) det T[I,I]. Its seven factors are

| I | det T[I,I] |
|---|---:|
| 0 | -88208 |
| 1 | -87911 |
| 2 | -87987 |
| 0,1 | -88208 |
| 0,2 | 240723 |
| 1,2 | 328707 |
| 0,1,2 | 329819 |

Every factor has absolute value greater than one. At the previous
negative-unit multiplicity m=d-1 the all-projective adjunction therefore
has determinant -329819.

## Exchanges

The same full matrix also gives each exchange as a principal matrix on
(F_i if i in I, otherwise P_i), followed by Z,E,S2. Exact polynomial
expansion gives:

| I | Cartan determinant |
|---|---|
| 0 | -296(635807m+94867705) |
| 1 | 264(3224910m+541) |
| 2 | 297m²-28294452044m+94867559 |
| 0,1 | 33(5734601m-2865141) |
| 0,2 | 97905512182m²+271902914317m-98404377773 |
| 1,2 | -12(12114331929m²+4214422935m-4020671278) |
| 0,1,2 | -3(16262379266m²+7451729m-157299) |

Five polynomials are divisible by a fixed integer greater than one.
For I={0,2}, substitute m=t+1: every coefficient is positive and the
constant is 271404048726. This excludes units for every integer t>=0.
For I={2}, setting the polynomial equal to -1 or 1 gives respective
discriminants

```text
800576016357513116656,
800576016357513119032.
```

Both lie strictly between 28294452042² and 28294452043². Their offsets
above the lower square are 475146892 and 475149268; their distances below
the upper square are 56113757193 and 56113754817. Neither equation has
an integer solution. This is an all-m exclusion, not a multiplicity scan.

## Computation and homological scope

The [scalar certificate](../../../results/cartan-determinant-counterexample/2026-10-25-induced-projective-cartan.md)
embeds the full matrix and verifies these identities with exact integer
and polynomial arithmetic. Module maps and basicness remain proved/agent
inputs. The computation performs no algebra or module operations.

The [changed kernel](2026-10-25-034400-induced-projectives-detect-the-second-layer-of-the-attached-row-kernel.md) explains why one cannot simply transfer
the old degree contradiction: the induced vertices detect a nonzero second
D layer. The nonunit determinant is the separate obstruction here. Proper
quotients in the target tensor factor behave differently, as their
[quotient Cartan formula](2026-10-25-034400-proper-target-quotients-have-a-fixed-quotient-cartan-factor.md) records.

## Canonical implications

The proposed induced-projective adjunction or exchange has been completed
and excluded on the whole current positive-m family. The next construction
must change these maps or the retained objects. No CDC counterexample has
been certified.
