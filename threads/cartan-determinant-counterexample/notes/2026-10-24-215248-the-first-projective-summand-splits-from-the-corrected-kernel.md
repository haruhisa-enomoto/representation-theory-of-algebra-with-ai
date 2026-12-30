# The first P1 summand splits from the coupled kernel

Date: 2026-10-24T21:52:48+09:00
Agent: /root/field_reductions

The source projections are constructing inputs from /root/field_reductions; the source and operator maps are those of /root/geometric_orientation.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The source is the actual T2* kernel of
[`2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md`](2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md).
The ordinary coefficient quotients are the constructing input of
[`2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md`](2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md).
This note strengthens the map through J constructed in
[`2026-10-24-213841-the-second-terminal-attachment-factors-through-an-adjoined-object.md`](2026-10-24-213841-the-second-terminal-attachment-factors-through-an-adjoined-object.md).
The separate general attachment argument belongs to
`/root/graded_realization`.

## 1. The ordinary projection survives the actual quotient

Use T=Q<x,y>/(x^2,y^2,xy+yx), I=(x,y), z=xy, and the strict source

```text
U=(I tensor P0) plus P1,
t(i tensor p,v)=(ti tensor p+(t-epsilon(t)) tensor av,epsilon(t)v).
```

The actual second coefficient quotient removes

```text
I^2 U+L,
I^2 U=kz tensor aP1,
L=span{xac,yac+xad,yad,zac,zad}.
```

Every removed vector lies in I tensor P0, with zero P1 component.
The three projective buffers also survive this quotient. Consequently

```text
U2=P1 plus Axy plus Y_z plus P2^3                 (1)
```

is the actual coordinate decomposition, not merely a dimension-vector
identity. The projection p:U2->P1 is induced by the original projection
U->P1 and by zero on the buffers; it is R-linear.

The coupled kernel has underlying ordinary module

```text
T2*=U2(first) plus (Axy plus Y_z plus S2_c plus S2_d)(second).
```

Extend p to T2* by zero on the second coordinates. Its inclusion
i:P1->T2* into the first summand is automatically B++-linear, since
all first coordinates are annihilated by M+L. We prove that p is also
B++-linear by checking its value on every evaluation image.

## 2. The first P1 component of an evaluation

The old evaluation target is A=K plus X^3, where K=ker(U->X).
There is an explicit decomposition of K as a left T-module:

```text
K=(direct sum of 12 free coefficient T orbits)
   plus T C* plus T D* plus (I tensor Z).         (2)
```

For each coefficient basis vector j in the P1 row J1, its free orbit is

```text
theta_j(t)=((t-epsilon(t)) tensor a j,epsilon(t)j).
```

The two terminal orbits are

```text
C(t)=(t-epsilon(t)) tensor ac+epsilon(t)c-tx tensor aa',
D(t)=(t-epsilon(t)) tensor ad+epsilon(t)d-ty tensor aa'.          (3)
```

They are the orbits of C*=c-x tensor aa' and D*=d-y tensor aa'.
The last summand in (2) consists of B(v)=v tensor b and its a'
translate, for v in I. It occupies only the P0 coordinates.

For completeness, the displayed free orbits are independent: their
constant P1 components are the twelve independent coefficient vectors
and c,d. Their nonconstant coefficient components occupy I tensor J0;
the nonconstant terminal components occupy the independent directed
ac,ad,aa' coordinates. None occupies a b or ba' coordinate. Their
dimensions are 48+8+6=62, the dimension of K. Thus (2) identifies
the actual subspaces on which the P1 projection is being used.

Under the projection U->P1, the three types of free orbit in (2) map
as follows:

```text
theta_j(t) |-> epsilon(t)j,
C(t)       |-> epsilon(t)c,
D(t)       |-> epsilon(t)d.                     (4)
```

The I tensor Z summand and all three X buffer summands have projection
zero. These statements persist in U2 because the removed relations
have zero P1 component.

Every T-linear map I->T has image in I. Indeed x f(x)=f(x^2)=0
forces the constant coefficient of f(x) to vanish, and the same
argument with y applies to f(y); these elements generate I. Hence
every evaluation of an I input in any free orbit of (2) has zero
augmentation. Likewise a T-linear map from a free source T row,
evaluated on x or y, has zero augmentation in each free target orbit.

These are precisely the active second inputs of T2*: its vertex-zero
inputs are the whole I row, including z from Y_z; its vertex-1 and
vertex-2 inputs lie in span{x,y}. The separate S2_c,d inputs have
the latter images x,y and are included in this statement. Applying
(4) to every possible theta in Hom_T(X,A) therefore gives

```text
p(T2* M)=0.                                    (5)
```

The new L action on T2* is already zero. Its target P1 is inflated,
so (5), together with R-linearity, proves that p is a B++-map.

## 3. The actual split summand and its attachment consequence

The maps p and i satisfy p i=id_P1. Thus there is an actual
B++-decomposition

```text
T2*=P1_inflated plus Tred,
Tred|R=(Axy plus Y_z plus P2^3)(first)
        plus (Axy plus Y_z plus S2_c plus S2_d)(second).         (6)
```

The old M action takes values entirely in the first part of Tred;
the new L action is zero. In particular dim Tred=114. Neither (6)
nor its proof claims that the Y_z coupling inside Tred splits.

For every chosen generator G containing the inflated P1, (6) gives

```text
H_G(T2*)=P_(P1) plus H_G(Tred).                  (7)
```

More directly, let q0:Q0->H0 be any full right add(G)-approximation.
If an attachment increment d:T2*->H0 is supported on this first P1
summand, write d=v p with v:P1->H0. Fullness supplies an actual
lift vtilde:P1->Q0 with q0 vtilde=v. Therefore

```text
d=q0(vtilde p).                                 (8)
```

Every such attachment is already removable through the projective
middle term, regardless of whether v(P1) lies in N. The earlier
D-augmentation lift through J is one concrete realization of (8),
but the source splitting proves a stronger statement. To change the
remaining attachment obstruction, a successor must affect Tred or
change the source kernel itself. The following buffer-top maps give
the other elementary source input requested for the general criterion.

## 4. Buffer-top projections and their actual lifts

The three first buffer P2 copies need not split by their coordinate
projections as B++-summands: an evaluation can have a nonzero X=rad P2
component in a buffer. However every such output belongs to X, because
the universal old evaluation target is exactly K plus X^3. The U2
quotient removes only old P0-coordinate relations, so this remains
true in the actual three surviving buffers.

Consequently the coordinate maps followed by the ordinary top quotients

```text
b:T2* -> S2^3
```

are B++-linear. They kill the old M image, and the new L action on
T2* is zero. They kill every nonbuffer coordinate by definition.
This proves the top projection, not a splitting of the buffer P2's.

For the fixed H0=H_new plus L2 and N=D plus Z_b, the quotient is

```text
H0/N=Q_u plus Q_a,
```

the two identity chains. Its terminal basis vectors have actual
simple lifts in H0: u_2 in J_y<=H_new and h_a' in L2. Each is
annihilated by J_R and all remaining radical actions. Therefore

```text
Hom_R(S2,H0) -> Hom_R(S2,H0/N)
```

is onto, with the two displayed lifts. All these modules are inflated,
so the lifts are B++-linear as well.

In particular, if an attachment a:T2*->H0 is restricted to the three
first buffer coordinates and then reduced modulo N, its resulting
map factors through b: the quotient H0/N is annihilated by J_R,
and X=rad P2=e2 J_R. The two lifts just given produce an actual
map S2^3->H0 realizing that reduced buffer map. Subtracting its
composite with b leaves an attachment whose buffer image lies in N.
Since S2 is retained in G, this is a permitted projective-factor
correction. The full remaining attachment and recurrence argument
belongs to the separately constructed general criterion.
