# The boundary cokernel needs both kinds of labels

Date: 2026-11-11T06:46:50+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

The [tilted restriction theorem](2026-11-11-062743-tilted-boundary-transfer-and-the-cokernel-obstruction.md)
reduces Asai, for a bicompact pair with A in F and faithful boundary sum G,
to finite length of (B/A)[-1] in the HRS heart H=F*T[-1], where
B=End_(End_A(G))(G)^op. This note excludes two stronger assertions which
would have simplified that test: B/A need not belong to Fac_A(D), and it
need not belong to Filt_A(D), for the canonical lower labels D.

Both failures occur for one functorially finite pair in type A6 over every
field. All labels are nonsimple and rigid, the sum of the upper labels
alone is faithful, A belongs to F, and DA belongs to T. In this example
(B/A)[-1] has length 11, including upper-label factors. Thus neither
failure is a counterexample to Asai.

## 1. The canonical pair

Let A=kQ, with finite-dimensional right modules and

```text
0 <-a- 1 -b-> 2 <-c- 3 -d-> 4 <-e- 5.
```

There are no paths of length two, and dim A=11. Write [i,j] for the thin
interval module supported on vertices i through j, with identity maps on
its arrows. Set

```text
D0=[0,1],   D1=[3,5],   D2=[1,2],
U0=[4,5],   U1=[0,3],   U2=[3,4],
D=D0+D1+D2,             U=U0+U1+U2,      G=D+U.
```

In the order D0,D1,D2,U0,U1,U2 the Hom-dimension matrix is

```text
1 0 0 0 0 0
0 1 0 0 0 0
0 0 1 0 0 0
0 1 0 1 0 0
1 0 0 0 1 0
0 1 0 0 0 1.
```

The three nonidentity maps are the inclusions U0 -> D1 and U2 -> D1,
and the projection U1 -> D0. In particular D and U are semibricks and
Hom(D,U)=0. The arrow equations give exactly the following indecomposables
in D^perp:

```text
[0,0], [0,2], [0,3], [0,4], [0,5],
[2,2], [2,3], [2,4], [2,5], [3,4], [4,4], [4,5].
```

This is an exhaustive check because the indecomposables of a type-A path
algebra over any field are precisely its thin intervals. All entries in
the list except [0,4], [0,5], [2,4], [2,5] embed in one of the U_j.
The four exceptions are extensions, respectively, of [0,3] by [4,4],
of [0,3] by U0, of [2,3] by [4,4], and of [2,3] by U0. Thus every entry
belongs to F(U). Conversely D^perp is submodule- and extension-closed
and contains U. Hence

```text
F(U)=D^perp,           (T,F)=(T(D),F(U)).
```

This torsion pair is functorially finite since A is representation-finite.
The semibrick correspondences identify the displayed D and U as its exact
canonical label sets.

The indecomposables in T are

```text
[0,1], [1,1], [1,2], [1,3], [1,5], [3,3], [3,5], [5,5].
```

All projectives S0,[0,2],S2,[2,4],S4,[4,5] are in F. All injectives
[0,1],S1,[1,3],S3,[3,5],S5 are in T. The upper sum is faithful: U1
detects a,b,c, U2 detects d, and U0 detects e; all vertex idempotents are
also detected. These operators are linearly independent matrix units on
the sum. Thus G is faithful as well.

All six labels are nonsimple. Each has endomorphism ring k, and the
hereditary Euler form evaluates to one on its dimension vector, so each
has zero self-Ext^1. The same Euler formula and the displayed Hom matrix
give Ext^1_A(D_i,U_j)=0 for all i,j. These verifications are independent
of the characteristic.

## 2. The double centralizer and its action

Let R=End_A(G), using ordinary composition. It has dimension nine.
An endomorphism commuting with R preserves every label summand. On D1,
with coordinates 3,4,5, it must preserve the two image planes
span(4,5) and span(3,4). Its actions on U0,U2 are then determined. Denote
this five-dimensional matrix algebra by K; its permitted matrix units are

```text
E33, E34, E44, E54, E55.
```

On U1, with coordinates 0,1,2,3, the endomorphism must preserve the kernel
span(2,3) of U1 -> D0. Its action on D0 is determined by the quotient.
Denote this twelve-dimensional matrix algebra by H0; in row-action
notation its permitted units E_rs have either r<2 or s>=2. The isolated
label D2 supplies the full four-dimensional matrix algebra L on coordinates
1,2. Therefore, with row actions and multiplication in application order,

```text
B=End_R(G)^op = H0 x K x L,          dim B=12+5+4=21.
```

The original algebra acts on H0 through U1, on K through D1, and on L
through D2. Thus a,b,c occur in H0, d,e in K, and b also in L. Each
idempotent acts diagonally on all components in which its vertex occurs.
These descriptions specify the inclusion A -> B over every field.

Grouping matrix units by their column gives

```text
dim_vector B_A = (2,4,6,5,3,1),
dim_vector A_A = (2,1,3,1,3,1),
dim_vector C   = (0,3,3,4,0,0),       C=B/A.
```

The induced b:C1 -> C2 is an isomorphism. Indeed b maps B1 injectively
to a four-dimensional subspace of B2; its intersection with A2 is exactly
k b. The images of e2 and c have, respectively, an H0 row-2 and row-3
entry outside this subspace. The induced c:C3 -> C2 is surjective with
one-dimensional kernel: its image in B2 is the four-dimensional H0 column-2
space, whose intersection with A2 is exactly k c, since b and e2 have
independent nonzero L-components.

All other arrows on C are zero by its dimension vector. Choosing bases
in C1,C2,C3 consequently gives the all-field isomorphism

```text
C = X^3 direct-sum S3,          X=[1,3].             (1)
```

## 3. Neither quotients nor lower-label filtrations suffice

The Hom dimensions from D0,D1,D2 to X are (0,0,1). The unique nonzero
map D2 -> X is the inclusion of [1,2]. Of these labels only D1 maps
nontrivially to S3, and its map is an epimorphism. Thus the trace of D
in C is D2^3 direct-sum S3, and

```text
C / trace_D(C) = S3^3 != 0.
```

This proves C is not in Fac_A(D). It is not in Filt_A(D) either: C has
zero coordinates at 0 and 5, excluding D0 and D1 as filtration factors.
The remaining label D2 has zero coordinate at 3, whereas dim C3=4.
Additivity of dimension vectors gives the contradiction.

The heart behaves differently. The ordinary exact sequences

```text
0 -> U0 -> D1 -> S3 -> 0,
0 -> D2 -> X -> S3 -> 0
```

give exact sequences in H=F*T[-1]

```text
0 -> D1[-1] -> S3[-1] -> U0 -> 0,
0 -> D2[-1] -> X[-1] -> S3[-1] -> 0.
```

Since the displayed labels are simple in H, S3[-1] has length two and
X[-1] has length three. By (1), C[-1] has length 11, with multiplicities
four D1[-1], three D2[-1], and four U0. Upper-label factors are therefore
necessary even though C is an ordinary torsion module.

## Verification and consequence

The [fixed verifier](../../../experiments/brick-semibrick-bicompact/verify_boundary_cokernel.py)
checks the label Hom and Ext spaces, faithfulness, A in F and DA in T,
the 21-dimensional commutant and all its displayed matrix units, the image
of A generated by the identity, the cokernel isomorphism (1), the trace
quotient and the two exact sequences over GF(5). It does not repeat the
discovery search. Its [manifest](../../../results/brick-semibrick-bicompact/boundary-cokernel.md)
records the certificate and regeneration command. The proof over every
field is the matrix-unit and interval argument above, not an extrapolation
from that finite-field calculation.

## Canonical implications

Claim 179's criterion remains unchanged. Its cokernel cannot generally be
handled by asserting either C in Fac_A(D) or C in Filt_A(D), even after
the nonsimple-label, joint-faithfulness, A in F and DA in T reductions.
The upper sum can itself be faithful. A proof must control extensions
involving both types of heart simple, or use some other property of C.
This is a route obstruction, not a new catalog claim or a resolution of
any full network conjecture.
