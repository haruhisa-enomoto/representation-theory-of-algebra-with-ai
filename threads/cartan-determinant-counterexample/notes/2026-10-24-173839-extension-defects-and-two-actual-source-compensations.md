# Extension defects and the two specified W compensations

Date: 2026-10-24T17:38:39+09:00
Agent: /root/graded_realization
with the two compensation operations and their proposed borders supplied
by `/root`. Status: `proved/agent`, over Q; not independently audited or
owner-checked. This is symbolic construction and exact matrix arithmetic,
not a module-family search.

The nonprojective evaluation source W=Y_c retains the intended obstruction
to lifting W->S2 through P2. However, adjoining the inflated W gives an
actual basic algebra with determinant +12, while replacing the old P2
by W gives determinant +16. Neither operation preserves determinant -1.
The rank-one correction preceding these operations has an exact
extension-theoretic interpretation: it counts the terminal S2 relations
removed in the coefficient targets. Those particular W-maps still lift
through the ordinary projective quotients.

The source and its Hom spaces are the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-173839-the-nonprojective-source-has-cartan-determinant-two-hundred-eleven.md`](2026-10-24-173839-the-nonprojective-source-has-cartan-determinant-two-hundred-eleven.md).
The actual nonlifting boundary and first pullback kernel are the input
of `/root/field_reductions` in
[`2026-10-24-173839-a-nonprojective-evaluation-source-breaks-the-old-projective-lift.md`](2026-10-24-173839-a-nonprojective-evaluation-source-breaks-the-old-projective-lift.md).
We use these proofs with their provenance rather than independently
auditing them.

## 1. The actual source extension

All modules are right modules. Keep the ordinary exterior source R,
the coefficient cover S, and the five coefficient modules

```text
Z1=S/J, Z2=S/J^2, Z3=S/J^3, Z4=S, Z5=T,
n=(1,3,7,9,4)^tr,       r=(1,3,4,4,4)^tr.
```

Write P_i=e_iR, X=rad P2, J1 for the full coefficient row at vertex 1,
and W=ka' direct_sum J1 as an R-module. This time the evaluation source
is V=S tensor W with quotient D=S tensor S2. It gives the nonsplit
ordinary sequence

```text
0 -> J1 -> W --eta--> S2 -> 0.                    (1)
```

The coefficient action, target U', and square-zero evaluation ideal
are otherwise those of the supplied construction. Let E_i denote its
five B-modules, and let Z=rad(P0/aP1) be the inflated image module.
The supplied nine-object generator is

```text
G_W=P0 direct_sum P1 direct_sum P2
    direct_sum E1 direct_sum ... direct_sum E5 direct_sum Z.
```

The list is basic, and its endomorphism algebra has dimension 8670
and Cartan determinant +211. We use source-row Hom matrices, whose determinants agree with
the transposed composition-Cartan convention.

There is also the literal monomorphism

```text
a':P2 -> W,       e2 |-> a',
0 -> P2 --a'--> W -> S0 -> 0.                    (2)
```

Its image contains I at vertex 0 and all of W at vertices 1 and 2;
the missing quotient is J10/I=k at vertex 0. With u=z_10(1), the
projective cover of W is (a',u):P2 direct_sum P0->W. The pullback
along P0->S0 in (2) gives an actual presentation

```text
0 -> rad P0 -> P2 direct_sum P0 -> W -> 0.         (3)
```

The kernel map sends p in rad P0 to (-(a')^(-1)(up),p).
This uses the actual injection a', not only its dimension vector.

## 2. A precise boundary formula for the residual Hom pairing

For any R-module Y define

```text
kappa_W(Y)=dim Hom_R(W,Y)-w H_R^(-1) dimvec Y,
w=(8,7,4),
H_R=[[5,4,3],[6,5,4],[8,7,5]].
```

Here w is the actual row Hom_R(W,(P0,P1,P2)), and dimvec Y is a
column. Direct multiplication gives

```text
det H_R=-1,       w H_R^(-1)=(2,-3,2).             (4)
```

This integer-valued pairing is defined by the displayed Hom expression;
it is not being identified with an Euler characteristic of a finite
resolution of W.

For an exact sequence 0->A->B->C->0, let

```text
delta:Hom_R(W,C)->Ext_R^1(W,A)
```

be its connecting map. Exactness of the Hom sequence and additivity
of dimension vectors prove the identity

```text
kappa_W(C)=kappa_W(B)-kappa_W(A)+rank delta.        (5)
```

Thus the extension class appears through an actual boundary rank.
In particular kappa_W(P)=0 for every ordinary projective P.

The supplied source Hom data are

```text
End_R(W)=k direct_sum k^4,       (k^4)^2=0,
dim Hom_R(W,J1)=4,
dim Hom_R(W,S2)=1,
dimvec W=(4,4,5),       dimvec J1=(4,4,4).
```

Consequently

```text
kappa_W(W)=-1,       kappa_W(J1)=0,
kappa_W(S2)=-1.                                   (6)
```

The map Hom(W,W)->Hom(W,S2) in (1) is onto because the identity
maps to eta. The boundary in (5) is therefore zero for (1), even
though (1) itself is nonsplit.

By contrast, for 0->X->P2->S2->0 the map
Hom(W,P2)->Hom(W,S2) is zero. The relation

```text
u a=a' z_21(1)
```

and the absence of a unit in J20=I prevent an a'-top map from
lifting. Thus its boundary has rank one. Formula (5) yields
kappa_W(X)=2. This is the nonprojective-source obstruction retained
in both operations below. Its full coefficient version is the
injection D(Z_i)->Ext_B^1(E_i,X) proved in the first-kernel note.

## 3. Why the Schur correction is alpha

Let Y=P0/aP1, Z0=P0/(kac direct_sum kad), and

```text
Axy=(P0_x direct_sum P0_y)
    /span{x ac, y ac+x ad, y ad}.
```

The kernel of P0->Z0 is S2^2, and that of P0^2->Axy is S2^3.
The supplied actual Hom dimensions show that both quotient maps
are onto after applying Hom_R(W,-):

```text
dim Hom(W,P0)-dim Hom(W,S2^2)=8-2=6=dim Hom(W,Z0),
dim Hom(W,P0^2)-dim Hom(W,S2^3)=16-3=13=dim Hom(W,Axy).
```

Also Hom(W,P0)->Hom(W,Y) is onto, with dimensions 8-7=1.
Applying (5) therefore gives

```text
kappa_W(Y)=0,       kappa_W(Axy)=3,
kappa_W(Z0)=2.                                    (7)
```

The actual coefficient targets are

```text
U1=P1 direct_sum Y^2 direct_sum P2,
U2=P1 direct_sum Axy direct_sum Y direct_sum P2^3,
U3=P1 direct_sum P0^2 direct_sum Z0 direct_sum P2^3,
U4=P1 direct_sum P0^3 direct_sum P2^3,
U5=P1 direct_sum Axy direct_sum Z0 direct_sum P2^3.
```

Their residual row is consequently

```text
alpha=(kappa_W(U1),...,kappa_W(U5))=(0,3,2,0,5).    (8)
```

These entries count the terminal simple relations removed in the
targets. They do not count failed lifts of W-maps into those
quotients: the relevant boundary ranks above are zero.

In the actual evaluation Hom formula, the W-dependent term is
dim(Z_i) Hom_R(W,U_j). Since kappa_W(J1)=0, elimination of the
old R block leaves exactly the correction n alpha to the previous
five-by-five Schur matrix C:

```text
C=[[4,6,11,12,5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]],       det C=15.
```

Writing one for the all-ones column, b=one-r and
c=(3,4,7,9,4), the old-block residual matrix on E1,...,E5,Z is

```text
[[C+n alpha, b+2n],
 [c,         0   ]].                              (9)
```

Every entry here comes from the supplied ordinary Hom compiler.

## 4. Adjoining the actual middle term W

Consider the specified generator G_W direct_sum W. Inflated W is
split indecomposable because its endomorphism ring in Section 2 is
local. Its dimension 13 distinguishes it from the old projectives
and Z. It is distinct from each E_i because M acts trivially on W
and nontrivially on E_i. Hence this is a basic ten-object generator.

The actual extra Hom entries are

```text
Hom((P0,P1,P2),W)=(4,4,5)^tr,
Hom(W,(P0,P1,P2))=(8,7,4),
dim Hom(E_i,W)=r_i+5n_i,
dim Hom(W,E_j)=dim Hom(W,U_j)+4n_j,
dim Hom(Z,W)=dim Hom(W,Z)=1,
dim End(W)=5,
dim Hom(W,U_j)=(13,33,41,43,38)_j.
```

The first E-to-W summand consists of maps X_i->J1, while the
second consists of maps from the W quotient. In the opposite
direction all images lie in the actual annihilator U_j direct_sum
J1^(n_j). Both Z maps are the evident terminal coefficient maps.
Thus the enlarged algebra has dimension 8670+150+284+5=9109.

After eliminating H_R, the complete residual matrix is

```text
[[C+n alpha, b+2n, r-n],
 [c,         0,    1  ],
 [alpha,     2,   -1  ]].                          (10)
```

Eliminating its last entry -1 replaces the upper block by

```text
[[C+r alpha, one+r],
 [c+alpha,   2    ]].                             (11)
```

This shows the actual limitation of the proposed cancellation:
factoring the W correction through the newly adjoined middle term
removes n alpha, but the nonzero X_i->W maps leave r alpha and
alter the image border at the same time.

For an exact determinant evaluation,

```text
C^(-1)r=(1/5)e5,
C^(-1)(one+r)=(1/3)e1+(2/15)e5.
```

Therefore det(C+r alpha)=30 and

```text
(C+r alpha)^(-1)(one+r)=(1/3)e1+(1/15)e5.
```

The last Schur scalar in (11) is 2-8/5=2/5, so (11) has
determinant 12. Including the eliminated -1 and det H_R=-1,

```text
det Cartan End_B(G_W direct_sum W)=+12.            (12)
```

## 5. Replacing P2 by W along its actual inclusion

The second specified operation uses (2): retain P0,P1,E1,...,E5,Z
and replace P2 by W. This is an ordinary change of generator;
no derived equivalence or tilting assertion is made. The list is
basic by the same actual indecomposability and distinction argument.

Its source-row Hom matrix, ordered P0,P1,W,E1,...,E5,Z, is

```text
[[5,4,4,13,36,56,64,44,0],
 [6,5,4,15,42,63,71,51,1],
 [8,7,5,17,45,69,79,54,1],
 [9,8,6,23,57,87,98,66,2],
 [27,24,18,63,166,255,291,198,4],
 [60,53,39,134,355,546,625,426,8],
 [76,67,49,168,445,684,784,534,10],
 [36,32,24,83,220,338,386,264,5],
 [1,1,1,5,10,14,16,11,1]].
```

Its entries sum to 8682. The leading three-by-three block has
determinant +1. Its residual five-by-five block is

```text
[[6,15,19,18,16],
 [12,40,51,51,48],
 [15,52,67,68,64],
 [15,52,67,69,64],
 [15,52,66,66,64]],
```

with Z column (2,4,5,5,5)^tr, Z row (5,13,15,15,15), and
diagonal 2. Subtracting its third row from the fourth, and then
using the difference between its third and fifth rows, reduces
the determinant to

```text
det[[6,15,16,2],
    [12,40,48,4],
    [15,52,64,5],
    [5,13,15,2]]=16.
```

Thus this exact source-extension replacement gives

```text
det Cartan End_B(P0 direct_sum P1 direct_sum W
                direct_sum E1 direct_sum ... direct_sum E5
                direct_sum Z)=+16.               (13)
```

Both (12) and (13) are nonunit Cartan determinants, so the resulting
algebras have infinite global dimension. Removing P2 would change
the first projective approximation obligation at S2, but no new
resolution calculation is needed to decide these two algebras.
The nonsplit source boundary remains actual; these two compensation
operations fail at the integral Cartan-unit requirement.
