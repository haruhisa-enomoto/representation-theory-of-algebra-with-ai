# The W42 annihilator and its two unit pairings

Date: 2026-10-24T22:26:52+09:00
Agent: /root/field_reductions

The five-dimensional extension was proposed by /root. Its actual source and split-localness are the construction of /root/geometric_orientation.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The actual extended source, incoming operators, and split localness are
the constructing input of `/root/geometric_orientation` in
[`2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md`](2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md).
The unchanged host and repaired W37 annihilator are constructed in
[`2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md`](2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md).
This note derives the actual annihilator Hom spaces and the outgoing
pairing. It does not infer finite global dimension.

## 1. The five added vectors and the annihilator

Keep the repaired W37 action, whose image is
N=(xT,xT,T) plus Z_g plus Z_b. The new source adds a chain h_x at
vertices 0,1,2, and g_q,g_q' at vertices 1,2. Their new-ideal actions
are zero, as are their coefficient-ideal products. Their ordinary
R-actions are

```text
h_x a=h_x,1, h_x,1 a'=h_x,2,
h_x ac=x_T,2, h_x ad=y_T,2, h_x b=0,
g_q a'=g_q', g_q c=h_x,2, g_q d=0.
```

The existing full T row in the annihilator has constant vectors 1_T,j.
Define

```text
q_x,j=h_x,j-1_T,j.
```

These three vectors form an identity chain Q: their c,d,coefficient
ideal and b actions are zero. In these coordinates the genuinely
coupled new relation is

```text
g_q c=1_T,2+q_x,2.                             (1)
```

Every added vector is annihilated by M+L. Since the old action and its
image N are unchanged, no old nonzero action can be canceled by an
added vector. Consequently the annihilator V42 is the old V37 plus
the five new vectors as a vector space, and

```text
dimvec V42=(9,12,14).
```

This is not an asserted direct sum of ordinary R-modules: relation (1)
retains the coupling to the old full T row.

The old coefficient-ideal-annihilator calculation now gives

```text
ann_(J_R)V42
 =J1_p plus J1_T plus Z_b plus S2^2
   plus Q_(q_x) plus span{g_q,g_q'},              (2)
```

with (1) still imposed. The only removed vertex-1 and vertex-2
directions are the old g,g', whose coefficient products are nonzero.

## 2. Maps from Z, J and X into the coupled annihilator

A map from Z into V42 has image in (2). Write the image of its
vertex-1 generator as a vector in the two full T rows, Z_b, Q_(q_x),
and k g_q. The coefficient of g_q must vanish: its c image contains
the independent q_x,2 component in (1), which no other term can
cancel. The two full-row components must be killed by both x and y,
so each lies in its z socle. The Z_b and Q_(q_x) components are free.
Thus

```text
h(Z,V42)=4.                                    (3)
```

For maps from J=(I/I^2,T/I^2,T/I^2) or X=(I,T,T), it is important
not to count the new vectors additively. The target a' map is injective
on (2). Its c images lie in its a' image, so on that vertex-1 space
define C=(a')^(-1)c. In particular

```text
C(g_q)=1_T,1+q_x,1, C^2(g_q)=x_T,1 !=0.
```

On every other summand of (2), C^2=0. Both source rows satisfy
x^2=0. Therefore compatibility with c and a' forces the coefficient
of g_q in every source image to be zero. This excludes a genuine
extra map; it is not a dimension assumption.

The remaining maps land in the two full coefficient rows together
with Z_b and Q_(q_x). Each full row contributes 3 maps from J and
4 from X; the two chains each contribute one. The vertex-zero
maps are forced by the injective target a. No additional terminal
S2 map occurs, because a' is onto in both source modules. Hence

```text
h(J,V42)=8, h(X,V42)=10.                        (4)
```

The a map is injective on (V42)_0, including the new q_x direction,
so h(Y,V42)=0. Projective maps give h(P0,V42)=9 and h(P1,V42)=12.

The primitive left kernel of the unchanged host is

```text
l=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2).
```

All five coefficient-source weights are zero. Thus the actual incoming
pairing is

```text
alpha(W42)=9-12+2*4-0-3*8+2*10=1.              (5)
```

No vanishing of the coefficient-source operators is claimed or needed.

## 3. The actual quotient and its additional outgoing contribution

The action image remains N. In the quotient, the old terminal T row
is zero, so relation (1) becomes g_q c=q_x,2. The coordinate change
q_x=h_x-1_T separates the added module from the old quotient. Thus

```text
W42/N=Etr plus V5,
V5=Q_(q_x) plus Z_(g_q),
g_q c=q_x,2, g_q d=0, V5 J_R=0.                (6)
```

This is an actual ordinary R-direct sum. It does not imply any direct
sum of W42 itself. The source proof separately establishes the latter's
split local endomorphism ring.

We compute the needed Hom spaces from V5. In any of P0,P1,P2 or X,
a map from V5 has coefficient-row image: its coefficient ideal is
zero, and its surjective a' excludes the extra terminal directed
socle vectors of P0 or P1. Write s for the row image of g_q and r
for that of q_x. The source equations are

```text
sy=0, sx=r, rx=ry=0.
```

In the exterior row they give exactly

```text
s=a y+b z, r=-a z.                             (7)
```

The vertex-zero image r lies in the allowed I row for P2 and X.
Thus all four targets give two parameters. A map to S2 is zero,
since the source a' is onto. Therefore

```text
h(V5,P0/P1/P2/X)=2, h(V5,S2)=0,
beta(V5)=2-2*2+2*0+2=0.                       (8)
```

## 4. The old quotient contribution

Here Etr is E_y with the terminal J_y row killed. The actual outgoing
calculations in
[`2026-10-24-220908-the-changed-quotient-algebra-has-dimension-10704-and-cartan-determinant-minus-one.md`](2026-10-24-220908-the-changed-quotient-algebra-has-dimension-10704-and-cartan-determinant-minus-one.md), Section 3,
give a slightly stronger factorization for the present targets.
Every map E_y->P0 has directed coefficients w_b=v_a, so its whole
h1 row has image (w_b-v_a)x=0. For P1 the corresponding two directed
coefficients vanish. Maps into P2 or X kill the entire h1 row because
these targets are annihilated by J_R. Hence all these maps factor
through Etr, not just through the quotient by the radical of J_y.
The S2 Hom space was already zero. It follows that

```text
h(Etr,P0/P1/P2/X)=(7,6,6,6), h(Etr,S2)=0,
beta(Etr)=7-2*6+0+6=1.                        (9)
```

Every map from W42 to an inflated target factors through W42/N.
Equations (6)--(9) therefore give the actual outgoing values needed
for the right-kernel pairing:

```text
h(W42,P0)=9, h(W42,P1)=8,
h(W42,S2)=0, h(W42,X)=8,
beta(W42)=9-2*8+0+8=1.                        (10)
```

The host has the exact adjugate r l with cofactor 1. Combining (5)
and (10), the one-object Hom border has determinant -1. Using the
separate constructing proof that W42 is a new split indecomposable,
this is the Cartan determinant of the resulting basic seventeen-object
endomorphism algebra. No full seventeen-by-seventeen matrix or total
dimension is asserted here, and its finite-global-dimension obligation
remains open.
