# Source-ring tensoring: exact action kernels and the surviving old module

Date: 2026-10-24T14:56:19+09:00
Agent: /root/graded_realization (constructing); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. No computation or parameter scan. The source-ring operation,
the S-module decompositions, and proposed section were supplied by `/root`;
this note constructs their maps, the action quotients, and the old-module
resolution. The full Hom/Cartan/basicization calculation is separately
owned by `/root/geometric_orientation`.

Use the fixed A38 source from
[`TWO-CHANNEL-KERNEL.md`](2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md), with right
modules and traversal-order path multiplication. Put X=rad P2,

```text
U=P0_x⊕P0_y⊕P1_z,
rho(x,y,z)=vx+epsilon v y+uz,
v=z20(epsilon),       u=z21(1),       I=ker rho.
```

Let S=k[t]/t^3 act on X by epsilon and on U by

```text
A(x,y,z)=(az,x,0),       A^2(x,y,z)=(0,az,0),
A^3=0,                  rho A=t rho.               (1)
```

Set V=S tensor_k P1 and D=S tensor_k S1, with their regular left
S-actions and the quotient V→D. Define M=Hom_S(D,I), B=R semidirect M,
and E=U⊕V with evaluation action V→D→I⊂U. For Z_l=S/(t^l), put
E_l=Z_l tensor_S E, for l=1,2,3. These definitions do not replace
Hom_S by Hom_k.

## 1. The exact source-ring reduction has zero boundary map

The map a:P1→P0 is injective. Choose any vector-space complement to
aP1 in P0. Equation (1) gives one length-three S-chain for every
basis vector of P1 and one length-two chain for every basis vector of
P0/aP1. Thus

```text
U≅S^13⊕Z_2^3       as S-modules.
```

The coefficient spaces of X are epsilon S,S,S at vertices 0,1,2.
Hence X≅Z_2⊕S^2 as an S-module. The following preimages give an
actual S-linear section sigma:X→U of rho:

```text
generator epsilon at X0  ↦ (e0,0,0),
generator 1 at X1        ↦ (0,0,e1),
generator 1 at X2        ↦ (0,0,a').                 (2)
```

The first image has A-chain length two, the other two have length
three, and applying rho to their powers gives the corresponding
epsilon powers. The section is S-linear; it is not asserted R-linear.
It follows that I≅S^11⊕Z_2^2 as an S-module and, for every l,

```text
0→I/t^l I→U/t^l U→X/t^l X→0                       (3)
```

is exact. In particular the kernel of the actual induced map
I/t^lI→U/t^lU is zero. Equivalently I intersect A^lU=A^lI.

For l=1,2, Tor_1^S(Z_l,X) is nonzero of dimension one. The point is
that its connecting map to I/t^lI is zero, since the S-sequence splits.
Indeed Tor_1(Z_l,U) has dimension three and surjects onto it. At l=3
all these Tor groups vanish because Z_3=S is free. Thus (3) is not
justified by a false assertion that all the Tor groups vanish.

The dimensions of I_l=I/t^lI, U_l=U/t^lU, X_l=X/t^lX are

```text
l           1       2       3
dim I_l    13      26      37
dim U_l    16      32      45
dim X_l     3       6       8.
```

## 2. Actual R-modules and evaluation annihilators

Let Y=P0/aP1. It has basis e0,b,ba'; its nonzero directed-arrow
maps are b:e0→b and a':b→ba'. The ideal J acts zero, and
0→P1 --a→P0→Y→0 is a minimal projective resolution. In particular
Y is nonprojective with projective dimension one. Since

```text
AU=(aP1)_x⊕(P0)_y,       A^2U=(aP1)_y,
```

there are literal R-module identifications

```text
U_1=Y⊕P1,
U_2=P0⊕Y⊕P1,
U_3=P0^2⊕P1.
```

Also V_l=Z_l tensor P1≅P1^l as an R-module. Hence

```text
E_1|R=Y⊕P1^2,            dimension 29,
E_2|R=P0⊕Y⊕P1^3,        dimension 58,
E_3|R=P0^2⊕P1^4,        dimension 84.
```

The first two are nonprojective of projective dimension one; E_3|R
is projective. This is a genuine change from a family consisting only
of R-projective restrictions.

Because S1 is one-dimensional and D=S tensor S1, specifying an
S-linear D→I map is the same as specifying its value on 1 tensor S1.
Thus M has dimension 37. The evaluation action on E_l is exactly
multiplication of Z_l coefficients on I_l, followed by the injection
in (3). It is B-linear after reduction because S is commutative and
evaluation commutes with its action. Since I contains a free S
summand, I_l is faithful over Z_l. Evaluation therefore detects every
nonzero element of D_l=Z_l tensor S1. It follows, using the actual
injection in (3), that

```text
E_l M=I_l⊂U_l,
ann_M E_l=U_l⊕(Z_l tensor K1),
E_l/E_lM=X_l⊕V_l.                                  (4)
```

No lost Tor term is being omitted in these formulas. The resulting
algebra B has dimension 38+37=75.

The R-representation X_l has spaces

```text
(epsilon S)/(epsilon t^l S),       S/t^l S,       S/t^l S;
```

a sends epsilon r to epsilon r, a' is the identity, b=0, c=t,
d=t^2, and J acts zero. Its dimension vectors are (1,1,1), (2,2,2),
(2,3,3). In particular a' is onto in every X_l, so
Hom_R(X_l,S2)=0. For example X_1=S0⊕N12, where N12 has one-dimensional
spaces at 1,2 and a' the identity. The actual first action kernel is
I_1≅rad Y⊕(J1,*⊕S2^2), by the maps in (3).

## 3. Scalar intertwiners and nonmonic truncation maps

For a B-map E_l→E_m, commuting with all evaluation maps forces its
induced D_l→D_m map to be multiplication by

```text
p in Hom_S(Z_l,Z_m)={p in Z_m:t^l p=0}.
```

The same multiplication is forced on I_l→I_m. One can see this
directly by evaluating on 1 in D_l and varying the element of I:
the restriction on I is multiplication by p. Evaluating on t^r then
forces the D-map to send t^r to t^r p, since the free S-summand of I
detects equality modulo t^m. Multiplication by p on E is a canonical
B-map E_l→E_m. Subtracting it leaves a map that kills I_l and has
image in ann_M E_m. Thus, at the level of actual vector spaces,

```text
Hom_B(E_l,E_m)=Hom_S(Z_l,Z_m)
     ⊕ Hom_R(X_l⊕V_l, U_m⊕(Z_m tensor K1)).          (5)
```

In particular the nonprojective U_m terms are retained; they cannot
all be removed as maps through old projectives. The independent full
Hom/basicization work uses these same explicit blocks.

The quotient maps pi_l:E_(l+1)→E_l and multiplication maps
iota_l:E_l→E_(l+1), iota_l(e)=t e, satisfy both compositions equal
to multiplication by t. Thus scalar t on E_2 factors through E_1,
and scalar t on E_3 factors through E_2. However iota_2 is not
injective. The exact sequences are

```text
0→E_1 --t→E_2→E_1→0,
0→Y→E_2 --t→E_3→E_1→0,
0→Y→E_1 --t^2→E_3→E_2→0.                          (6)
```

The inflated copy of Y in the middle line is
ker(A:U→U)/A^2U=(P0)_y/(aP1)_y. In the last line it is the Y
summand of U_1. These statements follow from the actual S-module
actions, and their maps commute with B. They establish the scalar
factorizations without asserting that every map used is a monomorphism
or that basicization has already been performed.

## 4. The actual approximation of the old module X

For the rest of the note set G=R⊕E_1⊕E_2⊕E_3 and H=Hom_B(G,-),
valued in right Lambda=End_B(G)-modules. We derive the needed old
kernel directly for this construction.

The explicit X_l representations give

```text
Hom_R(X_l,X)=t^(3-l)S,                              (7)
```

where an element is the corresponding multiplication map. Indeed
precomposing with X→X_l identifies such a map with an endomorphism
of X killed on t^lX. The a',c relations identify End_R(X) with S,
and X has free S-components at vertices 1 and 2.

Every map X_l→an old projective has image in J. To verify the source
restriction here, the J-annihilator of an old projective consists of
its J-row and terminal simple S2 path summands; the latter receive
no maps because Hom_R(X_l,S2)=0. In particular rho kills every map
X_l→U. Maps X_l→X factoring through old projectives are zero, since
the second factor also has J-valued image and J^2=0.

Consider the B-map

```text
q:U⊕E_3→X,       q(r,(u0,v0))=rho(r+u0).           (8)
```

It is a right add(G)-approximation. Maps from old projectives lift
through rho. A map E_l→X factors through X_l⊕V_l by (4).
Its X_l part in (7) is realized by the canonical multiplication map
E_l→E_3 followed by (8); its V_l part lifts through U because V_l
is R-projective. That lift, zero on U_l, is B-linear since it kills
E_lM. This proves H-surjectivity of (8) by actual source maps.

## 5. All maps into the first kernel have zero scalar intertwiner

Put Z=ker q. There is an R-module splitting

```text
Z≅I⊕E_3,       (r,(u0,v0))↦(r+u0,(u0,v0)).        (9)
```

It need not be B-linear. Its restriction to the annihilator gives

```text
ann_M Z≅I⊕U⊕K1^3.                                 (10)
```

Let b:E_l→Z be any B-map and extract the scalar intertwiner p of
its E_3 component, using (5). The U_l part of the equation qb=0
forces its induced multiplication map X_l→X to be zero. There
are no other terms on this quotient: the old U-coordinate of b
factors through X_l→U and is killed by rho, and the zero-intertwiner
U_l→U correction likewise factors through X_l→U. Source V_l
terms do not affect that U_l equation. By (7) the multiplication
map detects p faithfully, so p=0.

Consequently the E_3 component of b has image in ann_M E_3, and
b itself has image in ann_M Z. Maps from the inflated old R also
land there. Therefore there is an actual equality of H-values and
an actual direct-sum decomposition of Lambda-modules

```text
H(Z)=H(ann_M Z)≅H(I)⊕H(U)⊕H(K1)^3.                (11)
```

The H(U) term is projective. Equation (11) is obtained from the
specific evaluation and multiplication maps, not by applying the
one-pair common-action closure to the nonprojective U_l.

## 6. A concrete infinite-pd module in this specified chain

By (4), Hom_B(E_l,S2)=0: both Hom_R(X_l,S2) and Hom_R(V_l,S2)
vanish. Hence H(S2) is the old simple at P2, and

```text
0→H(X)→H(P2)→H(S2)→0
```

is exact. Combining this with (8) gives a projective-resolution prefix
whose second kernel is (11). The actual old kernel I=ker rho has
the split S2 vector t0=(-ac,0,d), with retraction extracting the d
coefficient in its P1 coordinate. This literal split source map is
recorded in the frozen
[`IMAGE-ADJUNCTION.md`](2026-10-24-135854-image-adjunction-retains-a-different-simple-relation.md),
Section 3. Thus H(I) contains H(S2) as a direct summand.

The nonprojective H(S2) consequently reappears in its second kernel,
so it has infinite projective dimension. The specified Lambda is
singular, independently of any remaining Cartan or basicization
calculation. This conclusion is not drawn from a scalar loop: the
scalar t factorizations (6) are fully compatible with the surviving
old-module resolution.

The construction really has nonprojective R-restrictions and a
nontrivial source-ring action on the quotients X_l. Its specific
approximation still uses E_3 to represent all maps (7), and their
faithful scalar action forces every kernel intertwiner to vanish.
No alternative source-ring action or additional tensor module is
proposed in this note.

## Canonical implications

The strict lift over k[t]/(t^3) supplies actual relative tensor modules, but an exact old-simple recurrence makes this construction singular. Its modules and maps are inputs to the later projective-buffer operations.
