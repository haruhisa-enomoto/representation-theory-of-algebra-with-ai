# The targeted graph quotient changes one survivor and has exactly two approximation defects

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent proposed the graph embedding e2↦q0+xac. This note constructs
its approximation defects and their pullback, including the obstruction
to extending the old xac/zd retraction. The source Hom/Cartan algebra is
assigned to `/root/geometric_orientation`; the remaining survivor and
global-dimension question are assigned to `/root/graded_realization`.
Their results are not independently audited here.

The old kernel and retraction are constructing inputs from
[`OLD-SIMPLE-KERNEL.md`](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md).
The paired approximation and its correction are established in
[`2026-10-24-152234-paired-quotient-approximation-maps.md`](2026-10-24-152234-paired-quotient-approximation-maps.md).

## 1. The actual graph embedding and its lift

Continue to use right Lambda-modules, with P_W=H(W), S=H(S2),
and K=H(KX). The old approximation has

```text
KX subset E3 direct_sum Z,
q=(a0,j):E3 direct_sum Z -> X,
K -> P_(E3),       (e3,z) |-> e3.
```

Call the last monomorphism kappa. In the underlying R-module,

```text
E3|R=(U/T0) direct_sum P2_q0 direct_sum P2_q1 direct_sum P2_q2
      direct_sum P1^3.
```

Let b0:P2->E3 be the inclusion of the displayed q0 buffer.
The graph map is

```text
g*:P2 -> E3,       e2 |-> q0+xac.                    (1)
```

It is monic because its projection onto P2_q0 is the identity.
Its image is in ann_M E3, so it is an actual B-map from the
inflated old projective. Write g for H(g*) and put

```text
Delta=coker[g:P_(P2)->P_(E3)].                        (2)
```

The old section s:S->K sends the generator to (xac,-ba'). Let
pi:P_(P2)->S be the old simple quotient, and let b:P_(P2)->K
be the buffer inclusion with zero Z coordinate. Then the map

```text
h0=b+s pi:P_(P2)->K
```

is the actual lift

```text
e2 |-> (q0+xac,-ba'),       kappa h0=g.              (3)
```

For the supplied retraction p:K->S, one has

```text
p h0=pi.                                            (4)
```

There is also a stronger statement about every retraction onto this
same section. Let g_plain:P2->E1 be the q2 buffer inclusion. The
old canonical map r:E1->KX is (t^2,-delta1), and

```text
b=H(r) H(g_plain).
```

Since Hom(P_(E1),S)=0, every Lambda-map v:K->S kills b. Thus

```text
v h0=(v s) pi.                                      (5)
```

In particular every retraction v with vs=1 has v h0=pi.

## 2. The old retraction meets a genuine new Ext defect

The projective presentation (2) gives

```text
Hom(Delta,S)=0,       Ext^1(Delta,S)=k[pi].           (6)
```

The class of h0 in Ext^1(Delta,K) maps to [pi] under p. It is
nonzero, since any map P_(E3)->S is zero. But its image in
Ext^1(Delta,P_(E3)) is zero: its representative kappa h0 is
g itself and extends by identity_(P_(E3)). Therefore

```text
[h0] belongs to ker[Ext^1(Delta,K)->Ext^1(Delta,P_(E3))],
p_*[h0] != 0 in Ext^1(Delta,S).                      (7)
```

This is an actual approximation defect that obstructs extending the
old retraction. Merely knowing Ext^1(Delta,S)≠0 would not establish
either part of (7).

The graph uses two source features simultaneously. Its buffer part
makes g monic. Its xac part makes (4) nonzero. For comparison, the
plain buffer quotient E1/g_plain(P2) has a nonzero Ext group with
S, but no corresponding approximation defect: every E1->E3 map
restricts along g_plain to a multiple of t^2g_plain, and that
restriction already lifts through r:E1->KX. The induced Ext map
from K into P_(E3) is injective for that presentation. This explains
why the graph term changes the relevant map.

## 3. The paired source and its corrected old cover

Retain the nine old Lambda-projectives other than P_Z and add

```text
D1=coker[P_Z --j1--> P_(E1)],
D2=coker[P_Z --i2--> P_(P2)].
```

Let Mbar denote this eleven-object sum. Put

```text
L2=H(X)/j(P_Z).
```

The preceding paired construction supplies the actual right
add(Mbar)-approximation

```text
delta=(a,alpha2):P_(E3) direct_sum D2 -> L2,          (8)
```

where a is induced by a0, and alpha2 is the correction represented
by the z-row epsilon-squared map h_z. Write K0=ker delta. The
explicit presentation and retraction are

```text
K0=(K direct_sum P_(P2))/im(h_z,i2),
p0:K0->S,       [k,u] |-> p(k).                     (9)
```

Let i:K->K0 be the inclusion. Under K0->P_(E3) direct_sum D2,
i(k) maps to (kappa(k),0).

Adjoin Delta to this list. Since Hom(Delta,S)=0, the old map
D2->S remains a right approximation for the enlarged list. The
new issue is the Delta-source component of the approximation of L2.

## 4. The two explicit new maps

Scalar multiplication by t on E3 gives

```text
t g*(e2)=yac=xad,       t^2 g*=0.                    (10)
```

Indeed t kills q0 modulo T0, sends xac to yac, and its next
iterate is zero. The equality yac=xad is precisely the second
relation in T0. This vector is nonzero.

Let h1:P_(P2)->K send e2 to (yac,0). Then

```text
kappa h1=t g,       p h1=0.                         (11)
```

Both a and a t kill g. For a this follows because a0(g*)=j(ba')
and jZ is zero in L2. For a t it follows from (10), whose rho-image
is zero. They therefore descend to actual maps

```text
alpha0:Delta -> L2,       alpha0 pi_Delta=a,
alpha1:Delta -> L2,       alpha1 pi_Delta=a t.        (12)
```

Relative to the old corrected cover (8), their connecting classes
are [i h0] and [i h1], respectively.

## 5. These maps form a complete basis of the new cover defect

The precise defect is

```text
coker[Hom(Delta,P_(E3) direct_sum D2)->Hom(Delta,L2)].
```

It has dimension two, with basis alpha0,alpha1 modulo maps through
(8). We prove both spanning and independence using the actual maps.

First lift any map Delta->L2 along its projective presentation:
its composite P_(E3)->L2 lifts through (8), since P_(E3) is
projective. Thus its connecting class is represented by restricting
a map

```text
F:P_(E3)->P_(E3) direct_sum D2
```

along g.

The D2 component of F restricts to zero. It lifts to a map
P_(E3)->P_(P2), which is an actual E3->P2 map. This map kills
E3M and, on the graph, sees only the jZ-socle vector of X.
Every Z->P2 map is a multiple of i2. Its resulting restriction
therefore has image in i2Z and is zero in D2.

For the E3 component, the source intertwiner description decomposes
an endomorphism into its scalar part c0+c1 t+c2 t^2 and a
zero-intertwiner correction. The latter factors through
X direct_sum P1^3 into ann_M E3. On g*, its P1^3 input is zero,
and its X input is the jZ-socle vector. Maps X->U3 and X->K1^3
have image in the old coefficient rows on this vector; they cannot
produce a directed simple path coordinate. The X-part of the
correction consequently lifts as an actual E3->KX map, with zero
Z coordinate. Its restriction contributes no defect. Equation (10)
kills the c2 term. The remaining c0 and c1 terms give exactly h0
and h1. This proves spanning.

For independence, a map P_(E3)->K0 lifts through the presentation
K direct_sum P_(P2)->K0 in (9), because P_(E3) is projective.
The restriction along g of its K component has only old coefficient-
row vectors: the canonical KX intertwiner is a multiple of t^2,
which kills g, and its zero-intertwiner restriction is as above.
The P_(P2) component also restricts into coefficient rows. Relations
(h_z,i2) in (9) involve only those same coefficient rows.

In contrast, i h0 has a nonzero q0 buffer-generator coordinate,
and i h1 has the nonzero directed path yac=xad. Neither coordinate
can arise in these restrictions or be removed by the coefficient-row
relations. They are independent. Thus

```text
coker Hom(Delta,delta)=k[alpha0] direct_sum k[alpha1]. (13)
```

Together with the already proved approximation property on Mbar,
this gives the actual right add(Mbar direct_sum Delta)-approximation

```text
(delta,alpha0,alpha1):
P_(E3) direct_sum D2 direct_sum Delta^2 -> L2.        (14)
```

No bounded resolution test is involved in this assertion.

## 6. The complete corrected kernel and its pushout

Let Knew be the kernel of (14). It has the explicit presentation

```text
Knew=(K0 direct_sum P_(E3) direct_sum P_(E3)) /
 { (i h0(u)+i h1(v), g(u), g(v)) : u,v in P_(P2) }. (15)
```

This is the usual pullback presentation with the displayed maps:
the first P_(E3) lifts alpha0 by its identity into the first
component of (8), and the second lifts alpha1 by t into that
component. More explicitly, the map from the numerator of (15)
to the kernel in (14) is

```text
(k,e0,e1) |->
 (inclusion_(K0)(k)-(e0+t e1,0), pi_Delta(e0), pi_Delta(e1)).
```

The relations in (15) are exactly its kernel. Thus

```text
0 -> K0 -> Knew -> Delta^2 -> 0                     (16)
```

has class vector ([i h0],[i h1]). Under p0, that vector maps to

```text
([pi],0) in Ext^1(Delta^2,S)=k^2.                   (17)
```

Every retraction of K0 onto its old section S has the same nonzero
first component. Its restriction to K satisfies (5), and the i h0
class cannot be killed. Therefore no such retraction extends across
Knew. This proves failure of the old splitting mechanism for this
actual correction, for every choice of its retraction.

The corresponding nonsplit pushout is also explicit. Put

```text
Qg=P_(E3)/g(H(X)).                                  (18)
```

The graph term xac is a simple socle vector, so
g|H(X)=H(b0)|H(X). There is an exact sequence

```text
0 -> S -> Qg -> Delta -> 0,                         (19)
```

representing the nonzero class [pi]. In particular it is nonsplit.
The kernel of P_(E3)->Qg is exactly the embedded H(X).

Writing W=ker p0, the pushout of (16) gives the actual exact sequence

```text
0 -> W -> Knew -> Qg direct_sum Delta -> 0.          (20)
```

For example the quotient map on a representative [k,e0,e1] in
(15) sends it to

```text
([e0-g(u)], [e1]),
```

where pi(u)=p0(k). Its first class is taken modulo g(H(X)), so
the formula is independent of the lift u. Relations in (15) map
to zero by (17). This verifies (20) by actual module maps.

Both h0 and h1 have zero V-layer component. The fate of other
possible simple summands of W, including the independently proposed
constant V-layer survivor, is a separate task. This note proves the
changed xac/zd interaction and the exact remaining kernel (20); it
does not claim that this source has finite global dimension.
