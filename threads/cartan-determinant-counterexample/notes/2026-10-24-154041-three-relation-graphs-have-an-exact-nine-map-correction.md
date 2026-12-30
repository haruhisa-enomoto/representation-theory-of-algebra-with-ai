# The three coupled graph quotients have an explicit nine-map correction

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation or module search is used.

The parent proposed adjoining the three specified graph quotients
simultaneously. Their actual Hom algebra and basicization are constructed
by `/root/geometric_orientation` in
[`2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md`](2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md). The complete
split-simple inventory is the separate constructing input of
`/root/graded_realization` in
[`2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md`](2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md). This note constructs
the right approximations and their kernels. It makes no assertion about
termination of the resulting ordinary resolution.

The previous exact maps are in
[`2026-10-24-152234-paired-quotient-approximation-maps.md`](2026-10-24-152234-paired-quotient-approximation-maps.md) and
[`2026-10-24-154041-relation-graph-defects-hit-the-old-split-section.md`](2026-10-24-154041-relation-graph-defects-hit-the-old-split-section.md). They are retained with their
constructing provenance, without independent audit.

## 1. Source, graphs, and the old corrected cover

Use the right Lambda-module notation P_W=H(W) and S=H(S2).
The nine retained projectives and D1,D2 form Mbar. Write

```text
L2=H(X)/j(P_Z),
Q=P_(E3) direct_sum D2,
delta=(a,alpha2):Q -> L2,
K0=ker delta=(K direct_sum P_(P2))/im(h_z,i2),
K=H(KX),       i:K->K0.
```

The map delta is the known right add(Mbar)-approximation. Its
kernel embeds by

```text
[k,u] |-> (kappa(k)-ell_z(u),pi2(u)),
ell_z(e2)=z a'.                                    (1)
```

The underlying E3 has the old-U summand U/T0, the three P2
buffers, and three V=P1 layers with coefficients 1,t,t^2.
Write c_j,d_j for the directed paths c,d in V-layer j, j=0,1,2.
Let q0 denote the bottom buffer generator, killed by t in E3.

The three actual B-monomorphisms P2->E3 are

```text
g_u(e2)=q0+xac,
g_c(e2)=q0+c_0,
g_d(e2)=q0+d_0.                                    (2)
```

Their projection onto the q0 copy of P2 is the identity; their
images lie in ann_M E3. Their Lambda images are also denoted g_i.
Set Delta_i=coker g_i. All three have projective presentations

```text
0 -> P_(P2) --g_i--> P_(E3) -> Delta_i -> 0.         (3)
```

Thus Hom(Delta_i,S)=0 and Ext^1(Delta_i,S)=k, identified by
the top quotient pi:P_(P2)->S. In particular D2->S remains
a right approximation after adding all three quotients.

## 2. The nine maps and their actual lifts

Besides the canonical t endomorphism of E3, define two
zero-intertwiner B-endomorphisms:

```text
F_x:E3 -> E3,   V_0=P1 -> U/T0 by e1 |-> xa,
F_z:E3 -> E3,   V_0=P1 -> U/T0 by e1 |-> z e1.
```

They are zero on all other quotient components. More precisely they
factor the actual quotient E3->X direct_sum P1^3 through the
indicated constant P1 layer and then into ann_M E3. Hence these
are B-maps with zero induced scalar intertwiner.

Let s_U:S->K be the old section (xac,-ba'), and write

```text
h_s=s_U pi,
h_t(e2)=(yac,0)=(xad,0) in KX,
b(e2)=(q0,0) in KX.
```

For each graph, the following operator F on P_(E3) satisfies
a F g_i=0, so a F descends to an actual map
alpha_(i,F):Delta_i->L2. Its lift h:P_(P2)->K satisfies
kappa h=F g_i and is displayed in the final column.

| Graph | Operator F | Lift h into K |
|---|---|---|
| u | identity | b+h_s |
| u | t | h_t |
| c | identity | b+c_0 pi |
| c | t | c_1 pi |
| c | F_x | h_s |
| d | identity | b+d_0 pi |
| d | t | d_1 pi |
| d | F_z | h_s |
| d | F_x | h_t |

In this table c_j pi and d_j pi mean the actual simple-vector
maps into the indicated K1 layer of KX, with zero Z coordinate.
The first u lift has Z coordinate -ba'. The h_s lifts in the
c and d rows also have Z coordinate -ba'. All other lifts have
zero Z coordinate. These signs make q=(a0,j) vanish on each lift.

For example F_x g_c=xac, F_z g_d=zd=xac modulo T0, and
F_x g_d=xad=yac. The old rho-images of xac and zd are j(ba'),
which becomes zero in L2. The other listed images have zero rho-image.
This verifies descent and the connecting maps directly.

## 3. Reduction of the Hom defect to restrictions on the graphs

For each i, consider

```text
D_i=coker[Hom(Delta_i,Q)->Hom(Delta_i,L2)].           (4)
```

Every map Delta_i->L2 lifts from P_(E3) through delta, since
P_(E3) is projective. Thus its class is represented by restricting
a map P_(E3)->Q along g_i and identifying its image in K0.

The D2 component of a map P_(E3)->Q contributes no class in (4).
Indeed it lifts to an old map v:P_(E3)->P_(P2). Every underlying
E3->P2 map has image in the old coefficient ideal J_R: it factors
through X direct_sum P1^3; maps from X land in coefficient rows,
and P1->P2 maps also have coefficient-row images. The map alpha2
is represented by the coefficient endomorphism z22(1), and therefore
alpha2 pi2 v=0. More concretely ell_z v has coefficient-row image
in KX. The pair (ell_z v,v) in (1) supplies a map into K0 whose
image in Q is (0,pi2 v). This removes the entire D2 component,
not just its restriction for one graph.

It remains to restrict endomorphisms of E3. The supplied intertwiner
description writes such a map as

```text
lambda0 identity + lambda1 t + lambda2 t^2
  + a zero-intertwiner correction.                  (5)
```

The correction factors through X direct_sum P1^3 into
ann_M E3=U3 direct_sum K1^3. Its graph restriction depends only
on the X input for g_u and on the constant P1 input for g_c,g_d.

## 4. Exact dimensions of the three defect spaces

For g_u, the full calculation in GRAPH-DEFECTS gives

```text
D_u=k[alpha_(u,identity)] direct_sum k[alpha_(u,t)].
```

Here t^2g_u=0; coefficient-row corrections lift into K; and the
q0 generator and the directed path yac give the two independent
remaining restrictions.

For g_c and g_d, the t^2 restrictions are c_2 and d_2. They
already lift through the canonical map E3->K whose scalar part
is t^2. They therefore contribute zero to (4). The identity and
t restrictions give the first two listed c or d classes.

To calculate all zero-intertwiner contributions, only the image of
e1 under a map P1=V_0->U3 is relevant. Apart from coefficient-row
vectors and buffers, the possible directed coordinates at vertex 1 are

```text
xa, xb, ya, yb, z e1.                               (6)
```

The condition of lying in P/T0, and hence giving a map into the
old kernel, removes xa and z e1: their rho-images have respective
epsilon and constant coefficients at vertex 1. It retains ya,xb,yb
and the coefficient rows.

For restriction along g_c, multiplication of (6) by c gives

```text
xa c=xac,
ya c=yac=xad,
z c=zc,
xb c and yb c in coefficient rows.                 (7)
```

The zc term cannot represent a defect at all: its rho-image has
an epsilon coefficient and is not in jZ, so its image under a
does not vanish. The yac term already comes from the allowed
kernel vector ya and therefore lifts into K. The coefficient-row
terms also lift. The only new correction class is xac, represented
by F_x. Thus

```text
dim D_c=3,
basis: identity, t, F_x.                            (8)
```

For restriction along g_d, the corresponding products are

```text
xa d=xad=yac,
ya d=0,
z d=zd=xac,
xb d and yb d in coefficient rows.                 (9)
```

Both xad and zd satisfy the vanishing condition in L2. Neither
comes from an allowed old-kernel vertex-1 vector in this d-restriction.
They give the independent F_x and F_z classes. Consequently

```text
dim D_d=4,
basis: identity, t, F_z, F_x.                       (10)
```

These spanning assertions include corrections into K1^3 and the
buffers. A map P1->K1 has image of e1 in coefficient rows, so
its c or d restriction cannot give a directed c_j or d_j vector.
The same observation handles the buffer targets. All their surviving
coefficient-row restrictions lift into K.

For independence in (8),(10), lift a map P_(E3)->K0 through
K direct_sum P_(P2) in (1). The canonical part of its K component
restricts only to c_2 or d_2. For its zero-intertwiner component,
the allowed old-U vectors are exactly ya,xb,yb and coefficient
rows as above. Its K1 and buffer components have the restrictions
just described. The additional P_(P2) component and the relations
(h_z,i2) have coefficient-row images. None can produce the q0
generator, the V-layer-1 c or d vector, or the excluded U-path
classes listed in (8),(10). These coordinates prove the required
independence. Thus the dimensions in (8),(10) are exact, rather
than upper bounds.

## 5. The full right approximation and its literal kernel

Let

```text
Mjoint=Mbar direct_sum Delta_u direct_sum Delta_c direct_sum Delta_d,
Jjoint=Hom_Lambda(Mjoint,-).
```

Equations (4),(8),(10) and the old approximation property give the
actual right add(Mjoint)-approximation

```text
Qtot=Q direct_sum Delta_u^2 direct_sum Delta_c^3 direct_sum Delta_d^4
   -> L2,                                          (11)
```

using delta and the nine alpha maps in the table. This need not be
a minimal cover, but it is a full right approximation.

Index the table rows by r=1,...,9. Let i(r) be its graph label,
F_r its operator, and h_r its lift. The kernel Kjoint is

```text
(K0 direct_sum P_(E3)^9) /
 { (sum_r i h_r(u_r), (g_i(r)(u_r))_r)
        : (u_r)_r in P_(P2)^9 }.                    (12)
```

Its map into the kernel of (11) is

```text
[k,(e_r)] |->
 ( inclusion_(K0)(k)-sum_r(F_r e_r,0),
   (pi_Delta_i(r)(e_r))_r ).                        (13)
```

The identities kappa h_r=F_r g_i(r) verify (12),(13) directly.
In particular

```text
0 -> K0 -> Kjoint
  -> Delta_u^2 direct_sum Delta_c^3 direct_sum Delta_d^4 -> 0. (14)
```

Applying Jjoint to the two actual right approximations gives the
ordinary projective prefix

```text
0 -> Jjoint(Kjoint) -> Jjoint(Qtot)
  -> Jjoint(D2) -> Jjoint(S) -> 0.                  (15)
```

Thus subsequent termination questions concern the explicit module
Kjoint in (12), not an unspecified or partial approximation kernel.

## 6. What the correction does to the identified split simples

The separately constructed inventory gives five split S sections in
K0, represented by

```text
U=(xac,-ba'),       c_0, c_1, d_0, d_1.
```

Let their coordinate retractions be p_U,p_c0,p_c1,p_d0,p_d1.
They kill the buffer map b, since b factors through P_(E1) and
Hom(P_(E1),S)=0. Their values on the nine extension classes in
the displayed order are

```text
             u0 u1 c0 c1 cU d0 d1 dU dT
p_U           1  0  0  0  1  0  0  1  0
p_c0          0  0  1  0  0  0  0  0  0
p_c1          0  0  0  1  0  0  0  0  0
p_d0          0  0  0  0  0  1  0  0  0
p_d1          0  0  0  0  0  0  1  0  0.           (16)
```

The entries mean multiples of the generator in Ext^1(Delta_i,S).
This matrix has rank five over every field. More intrinsically, a
map v:K0->S which extends to Kjoint must kill h_u0, h_c0,
h_c1, h_d0 and h_d1. Since their buffer terms factor through
P_(E1), this forces v to kill all five displayed sections, regardless
of the chosen coordinate retractions. None of their nonzero split
linear combinations retains a retraction extending through (14).

This proves absorption of that identified split family by the actual
coupled correction. It does not prove that Kjoint has no new simple
direct summand arising through its nine extra projective terms.
The exact inventory in the separate note gives
dim Hom(K0,S)=11. In conjunction with (16), the long exact Hom
sequence of (14) yields

```text
dim Hom(Kjoint,S)=6,                                (17)
```

because Hom(Delta_i,S)=0. These remaining functionals require an
actual socle-pairing analysis in Kjoint; their existence alone is
neither a survivor nor a termination certificate.

The joint source has the separately proved negative Cartan determinant.
Its finite- or infinite-global-dimension verdict is left to the
remaining-kernel analysis. No determinant calculation is used here
as a substitute for that analysis.
