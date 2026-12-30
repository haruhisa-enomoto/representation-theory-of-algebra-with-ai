# Initial obstructions to reducing the 336-dimensional witness

Date: 2026-10-19T12:15:58+09:00
Agent: /root (Codex)

The smaller-counterexample goal remains open. This note records exact
obstructions to reusing the existing modules and one actual tilting
replacement. It does not assert that any smaller algebra satisfies FDC.

Use the rational algebra A=A_l^op and right modules, as in the
[336-dimensional verifier](../../../results/openai-homological-counterexample-audit/gamma336-verification.md).
The previously proved modules have dimension vectors (m+1)delta, where
delta=(1,4,6,4,1), and projective dimensions 4+2m.

## A necessary integral condition

Let C have as rows the dimension vectors of the indecomposable right
projectives of a split basic algebra. If a finite module M has finite
projective dimension, its finite projective resolution gives

```text
dimvec(M) = z C,                 z in Z^r.
```

Thus, when C is invertible over Q, dimvec(M) C^(-1) must be integral.
This is a necessary condition only. In particular, integrality never
certifies finite projective dimension. The argument is elementary and
has `proved/agent` evidence; the exact rational matrices below are
`verified-computationally` by QPA and exact linear algebra.

For A the matrix is

```text
 3   2   0   0   0
15  13   2   0   0
30  35  13   2   0
30  50  35  13   2
13  30  30  15   3
```

Its determinant is 1, and delta C^(-1)=(1,-1,1,-1,1).

## All proper vertex corners

For e=sum of the idempotents indexed by a nonempty proper set S,
the Cartan matrix of eAe is the principal submatrix C[S,S]. The
restriction N_m e has dimension vector (m+1)delta[S]. All thirty such
submatrices are nonsingular, and delta[S] C[S,S]^(-1) is nonintegral
in every case. Therefore every proper corner makes N_0 e have infinite
projective dimension. In particular restriction of the entire original
finite-pd family cannot prove FDC failure on a proper corner.

For the five four-vertex corners the determinant and the least common
denominator of those Euler coordinates are both 81. Omitting an endpoint
gives dimension 243; omitting an interior vertex gives dimension 189.
If N_m e has finite projective dimension for any of these corners, then
81 divides m+1. This leaves subsequences and different modules undecided.

## Removing a return arrow

Every N_m annihilates the return-arrow ideal, so each is a module over
the quotient by a chosen return arrow. QPA directly computes the quotient
presentation by deleting that arrow and specializing all its occurrences
to zero in the original relations. The two choices u_i,v_i have equal
Cartan data at each position:

| Removed arrow | Quotient dimension | Cartan determinant | Necessary divisor of m+1 |
|---|---:|---:|---:|
| u_0 or v_0 | 245 | 11 | 11 |
| u_1 or v_1 | 175 | -80 | 80 |
| u_2 or v_2 | 175 | -80 | 20 |
| u_3 or v_3 | 245 | 11 | 11 |

All these quotients therefore give N_0 infinite projective dimension.
This does not rule out infinite finitistic dimension of a quotient, or
finite projective dimension of some N_m with the indicated divisibility.

## All subspaces of the top graded component

The eight-dimensional degree-six component consists of paths from 4 to 0
containing one return arrow. Multiplication on either side by every arrow
is zero. Consequently every subspace K of this component is a two-sided
ideal and annihilates every N_m. If dim K=r, 1<=r<=8, then

```text
dim(A/K)=336-r,        C_(A/K)=C-r E_(4,0),
det C_(A/K)=1-16r.
```

The least common denominator of delta C_(A/K)^(-1) is exactly 16r-1.
This follows either by the rank-one inverse formula or the eight exact
matrix calculations. Hence pd_(A/K) N_m finite implies

```text
(16r-1) divides (m+1).
```

In particular, no codimension-one quotient of this form preserves
finite projective dimension of N_0. This statement covers every subspace
of every listed dimension, not just coordinate ideals: its proof uses
only the common endpoints and the dimension of K.

## A tilting replacement that increases dimension

Write P_i=e_i A. Every map P_0 -> P_j for j!=0 factors through the five
maps P_0 -> P_1 given by E_0,F_0,H_0,t_0,s_0: a path ending at 0 must
end with one of these arrows. Their direct sum f:P_0 -> P_1^5 is minimal
because the five arrows are independent modulo the square of the radical.
It is monic: its s_0 component is the injection at the left end of the
audited projective resolution of N_0.

Put X=coker f and T=X direct_sum P_1 direct_sum ... direct_sum P_4.
The approximation property gives Ext^1(X,P_j)=0 for j!=0, and pd X<=1
then gives Ext^1(X,X)=0. The defining sequence recovers P_0 from T,
so T is a classical tilting module. Its dimension vector for X is
(72,63,10,0,0). Replacing the first projective class by
5[P_1]-[P_0] in the Euler form gives the endomorphism dimension 1,111.
This is an agent calculation from the proved resolution and the exact
Cartan matrix, not a smaller witness. A separate exploratory GF(101)
approximation agreed with this dimension; no field extension is inferred
from that exploratory run.

The tempting vector [P_0]-[P_1]+[P_2] instead belongs to
Y=Omega^2 N_0. Its Euler self-pairing is 5 and some formal basis replacements
give totals below 336, but the actual module is unsuitable for a single
replacement. In its resolution P_0 -> P_1 -> P_2, applying Hom(-,P_0)
gives Ext^2(Y,P_0) of dimension 3: composing either return arrow with s_0
is zero by the endpoint mixed relations. Also Ext^2(Y,P_1)!=0, since
Hom(P_0,P_1) has dimension 15 whereas Hom(P_1,P_1) has dimension 13.
Any replacement of one projective by Y retains at least one of these two
obstructions. Nonnegative Euler entries alone are insufficient.

## Evidence and canonical implications

The [finite verification manifest](../../../results/openai-homological-counterexample-audit/gamma336-reduction-obstructions.md)
gives the program, exact scope, output path, and regeneration commands.
The [campaign state](../CAMPAIGN-BELOW-336.md) records the owner's full
target and the unresolved construction issue. No claim-catalog entry is
added: these are route-specific obstructions, not a new strongest-current
counterexample. The best established dimension remains 336.
