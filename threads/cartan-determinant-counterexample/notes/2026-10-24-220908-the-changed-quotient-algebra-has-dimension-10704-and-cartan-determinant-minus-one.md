# The full outgoing border and local endomorphism ring of W40

Date: 2026-10-24T22:09:08+09:00
Agent: /root/field_reductions

The incoming source maps are the construction of /root/geometric_orientation and /root. The separate radical adjunction is the construction of /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The Hom calculations are symbolic. The matrix arithmetic at the end is
exact integer arithmetic, with separately attributed incoming data.

The actual W40 source and its incoming operators are the construction of
`/root/geometric_orientation` from the parent's E_y proposal, recorded in
[`2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md`](2026-10-24-220908-changing-the-inflated-quotient-gives-an-actual-nonremovable-attachment.md).
The sixteen-object host is constructed in
[`2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md`](2026-10-24-220908-the-augmentation-ideal-evaluation-host-has-a-changed-left-cartan-kernel.md).
This note derives the outgoing border, End(W40), and its split localness.
It does not infer finite global dimension from the Cartan matrix.

## 1. Presentation and notation

Write T=Q<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy. The ordinary
quotient E_y is the pushout of the standard presentation of R0=rad P0
along

```text
J1 plus S2_c plus S2_d -> J_y plus Q_h2,
J1 -> J_y=T/xT, c->(Q_h2)_2, d->0.
```

It has generators p,q at vertex 1, a row h(t mod xT), and an identity
chain k. Its relations needed here are

```text
q z_1j(t)=p z_1j(xt)+h_j(t mod xT),
qc=p z_12(1)+k_2, qd=p z_12(y).                 (1)
```

The h row is J_y: its constant has c action zero and d action its
y radical. Its radical is an identity chain Q_y, and E_y/Q_y is
the previously constructed E. The k row is an identity chain.

For W=W40, the target fiber has a full T row, an independent scalar
Q row, and g,g' with g z_1j(t)=xt in the full T row. The row quotient
to J_y is (t,s)->t mod xT+s y. Its kernel D_I, together with Z_b,
is the action image N. Thus

```text
W(M+L)=WL=N, W/N=E_y,
V=ann_(M+L)W, W/V=Z.                            (2)
```

These are actual source identities from the companion construction.
The dimensions of V are (10,13,15); it omits exactly p,pa' from W.

## 2. No outgoing coefficient operator survives

Consider a map W->F_i^N. It induces an ordinary R-map Z=W/V->X_i.
For i>=2 the image of every such map has coefficient augmentation zero:
for X2=S0 plus J the image lies in the radical of T/I^2, and for
X3=X4=X5=X it lies in its z socle. The extra S0 component contributes
no Z map. New-L compatibility therefore forces the entire map on
N=WL to vanish. Old-M compatibility then makes the putative X_i image
annihilated by every evaluation. The fixed evaluation test separates
X_i, so that image is zero.

For i=1 the possible operator is a scalar lambda on the Z component
of X1=S0^2 plus Z. New-L compatibility forces N->N_first to be
lambda id_N. Evaluate the old free coefficient orbit at its unit
vector j. On W its action is x in the nonzero Itilde row of N; on
F1 it is the corresponding old first-coordinate coefficient vector.
These belong to independent ordinary direct summands of F1^N.
Their equality forces lambda=0.

Consequently every W->F_i^N map kills N and has annihilator image.
Conversely every ordinary R-map from E_y to that annihilator defines
a B_N-map. Thus

```text
Hom_BN(W,F_i^N)
 =Hom_R(E_y,ann_M F_i) plus Hom_R(E_y,N).         (3)
```

Maps to any inflated old object likewise factor through E_y. The
argument uses the actual old action J1->xT, not its earlier scalar
augmentation version.

## 3. Why the old target counts do not acquire an extra map

We first show that every E_y map into any old U_i or O_i kills Q_y.
It is enough to treat P0,P1,P2,Axy,Z0,Y, their actual summands.

For a map to a P0-type target, let v,w be the images of p,q. At
vertex 1, write their directed parts in each retained P0 coordinate
as A a+B b and A' a+B' b. The relation h(x)=0 in (1) gives
w z_1j(x)=0, forcing A'=0 in every coordinate. The terminal image
of Q_y is then (B'-A) times the coefficient z vector in that coordinate.
But the k relation in (1) has constant coefficient B'-A. An identity
chain map into these targets has coefficient-socle image, so that
constant must vanish. Hence B'=A and the Q_y image is zero.

This applies to P0, Axy and Z0. Their defining relations remove only
directed terminal vectors; the coefficient rows used in this argument
remain independent. To justify the identity-chain assertion directly,
its vertex-zero image must be killed by J_R, so no projective top can
occur; the a,a' equations then give coefficient rows, and the c,d
equations restrict those rows to their z socles.

For a P1 target, write the directed coefficients of v,w as A,A'.
The same h(x)=0 equation forces A'=0, and the constant coefficient
in the k relation forces A=0. Thus Q_y again maps to zero. Finally
P2 and Y are annihilated by J_R. In any such target the first equation
of (1) forces the whole h row to vanish, so in particular it kills Q_y.

Each K_i^o is an actual submodule of O_i. Composing a map into K_i^o
with its inclusion shows that it too kills Q_y. Since
ann_M F_i=U_i plus K_i^o, we have proved the actual factorization

```text
Hom_R(E_y,ann_M F_i)=Hom_R(E,ann_M F_i).          (4)
```

The same argument applies to all inflated targets in the fixed list.
In particular J is J_R-annihilated, so h(E_y,J) does not gain a
map from the partial deaugmentation.

The existing exact E-target maps in
[`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md)
therefore give, by (4),

```text
h(E_y,ann_M F_i)=(26,60,69,69,69),
h(E_y,P0/P1/P2)=(7,6,6),
h(E_y,Z/Y/Axy/Z0/S2/S0/J/X)=(2,2,14,7,0,1,5,6).               (5)
```

This use of the earlier counts is justified by the actual factorization
just proved, rather than by assuming unchanged dimensions.

## 4. The genuinely new target D_I

Use row coordinates x,e=y-q,z for Itilde, with xy=z and ex=-z.
A map E_y->D_I is determined by v=f(p),w=f(q). Write them as a
row vector plus a multiple of g. The first relation of (1) forces
the h row to have the form

```text
h(1)|->beta x, h(y)|->beta z,
```

where beta is the g coefficient of w. The k relation and the d
relation then give precisely

```text
v=s, s arbitrary in Itilde,
w=beta g+a e+b z,
k(1)|->-a z.                                   (6)
```

Indeed, before imposing these equations, let the g coefficient of v
be alpha and the row part of w be t. The k terminal image is
t x-alpha x, which must be a z-socle vector; thus alpha=0.
The d relation is t y=0 and removes the x coefficient of t. These
are all constraints. Formula (6) exhibits six independent parameters.
The beta map is an actual map nonzero on Q_y, so it is not covered by
the old-target factorization in Section 3.

Every E_y->Z map kills h,k and sends p,q independently to the Z
generator, giving two parameters. Therefore

```text
h(E_y,D_I)=6, h(E_y,Z)=2, h(E_y,N)=8.            (7)
```

Combining (3)--(7), the full outgoing row in the fixed sixteen-object
order is

```text
v_W=(7,6,6,34,68,77,77,77,2,2,14,7,0,1,5,6),
sum v_W=389, v_W r=1.                           (8)
```

## 5. Hom from E_y into the annihilator of W

We now compute End(W), without inferring it from the Cartan pairing.
In V at vertex 1, use independent coordinates

```text
P(t): old p coefficient row, t in T;
H(t): full T fiber row, t in T;
Q: the independent scalar fiber row;
g, h_a, h_b, q_ext.
```

Their relevant J_R actions are

```text
g J(t)=H(xt),
q_ext J(t)=P(xt)+H(t),
all other displayed vertex-1 coordinates kill J_R.             (9)
```

The c,d actions on P,H are right multiplication by x,y; those on
g,Q,h_a,h_b are zero. The external q has
q_ext c=P(1)+h_a' and q_ext d=P(y).

Let v,w be the images of the source p,q. In the h(x)=0 equation,
the q_ext coefficient of w multiplies the independent H(x), so it
must be zero. The k terminal image must lie in

```text
span{P(z),H(z),Q},                              (10)
```

because these are exactly the terminal images of identity-chain maps
into V. The constant H coefficient in the k relation then forces
the q_ext coefficient of v to vanish as well.

Write d for the g coefficient of v, D for that of w, and A,B in T
for the P,H coefficients of w. The remaining h row is D H(xT).
The k relation gives

```text
k_2=P(Ax)+H(Bx-dx),
```

so epsilon(A)=0 and epsilon(B)=d. The d relation is

```text
P(Ay)+H(By)=d H(z).
```

It forces the x coefficient of A to vanish, and then forces d=0
and the x coefficient of B to vanish. Thus the complete parameter
description is

```text
v=P(a)+H(b)+c Q+e h_a+f h_b, a,b arbitrary in T;
w=P(A_y y+A_z z)+H(B_y y+B_z z)+C Q+D g+E h_a+F h_b.
```

There are 11 parameters in v and 8 in w. The remaining source images
are uniquely

```text
h(1)|->D H(x), h(y)|->D H(z),
k(1)|->-A_y P(z)-B_y H(z),
```

with identity transports across the rows. All their defining relations
hold. Injectivity of a and a' on the vertex-zero part of V excludes
additional choices with the same terminal image. Consequently

```text
h(E_y,V)=19.                                    (11)
```

## 6. Endomorphism ring and split localness

Every endomorphism of W preserves V and induces a scalar on W/V=Z.
Every scalar is realized by a scalar identity. Its kernel consists
exactly of maps W->V, and these factor through W/N=E_y by (2).
Therefore

```text
dim End_BN(W)=1+h(E_y,V)=20.                    (12)
```

Here is an explicit localness argument. For an endomorphism in the
scalar kernel, its induced endomorphism of E_y sends p,q into the
radical: the displayed v,w in Section 5 have no external p,q component,
and g vanishes in E_y. The image of the source k top is a coefficient
socle vector, also in the radical. These p,q,k are the three
projective-cover top generators of E_y. Hence the induced endomorphism
sends all of E_y into its radical and is nilpotent by its radical
filtration. The original endomorphism kills N, since its image lies
in V and N=WL. Thus one further power kills W. Every element of the
scalar-kernel ideal is nilpotent, and the same is true after multiplying
by any endomorphism. The ideal is therefore contained in the Jacobson
radical. The quotient is Q, proving that End(W) is split local.

The source W has dimension 40, different from the five enlarged
coefficient dimensions, and has nonzero evaluation action. It is
therefore a new split indecomposable relative to the old basic list.

## 7. The complete matrix and one supplied follow-on border

The incoming source calculation of the parent and
`/root/geometric_orientation` supplies

```text
u_W=(10,13,15,31,72,88,94,78,5,0,10,4,13,0,9,11)^tr,
sum u_W=453, l_N u_W=1.
```

With the host of the companion note, (8) and (12) give the actual
basic seventeen-object matrix

```text
C17=[H_N u_W; v_W 20],
det C17=-1, dim C17=9842+453+389+20=10704.        (13)
```

The integer arithmetic is preserved in
[`data/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.json`](../../../results/cartan-determinant-counterexample/2026-10-24-deaugmented-evaluation-cartan-arithmetic.md).
The incoming column remains attributed to its constructing source proof.

For the parent's one specified follow-on adjunction of inflated R0,
the same arithmetic file separately records the supplied symbolic input

```text
u_R0=col_0(C17)-e_0,
v_R0=(6,5,5,29,57,64,64,64,2,2,12,6,0,0,5,5,16),
h(R0,R0)=6.
```

On those root-supplied values the Schur factor is -4, so the bordered
determinant is +4 and the dimension is 11252. This is an exact arithmetic
consequence of that input, not an independent Hom derivation in this
note. It excludes the supplied border if its source proof is retained.
No homological conclusion for C17 follows from (13).
