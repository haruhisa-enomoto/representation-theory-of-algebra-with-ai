# Graph-simple resolutions and the retained E5 mesh after adjoining Q

Date: 2026-10-24T16:07:58+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent assigned the simple-module side of the fifteen-object source.
The actual source and chain-map descriptions are constructing inputs of
`/root/geometric_orientation` in
`2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md` and
`2026-10-24-154742-adjoining-the-returned-quotient-preserves-negative-unimodularity.md`. The old E5 mesh is
the completed constructing calculation in
`../inward-image-adjunction/NEW-SIMPLE-KERNELS.md`. These inputs are
used with their provenance and are not independently audited.

## 1. Conventions and the three graph-simple prefixes

Write P_W=H_old(W), Lambda=End_B(Gplus), and

```text
M15=(nine retained Lambda-projectives) direct_sum D1 direct_sum D2
      direct_sum Delta_u direct_sum Delta_c direct_sum Delta_d direct_sum Q,
Gamma15=End_Lambda(M15),       J=Hom_Lambda(M15,-),
S=H_old(S2),                  N=J(S).
```

Each graph g_i:P_(P2)->P_(E3) restricts on H_old(X) to the
pure q0 buffer map b0. Therefore its quotient factors through
Q=P_(E3)/b0H_old(X), giving the actual exact sequence

```text
0 -> S --sigma_i--> Q --q_i--> Delta_i -> 0.         (1)
```

The section sigma_i sends the simple generator to the class of
g_i(e2). These are different submodules of Q for the different
graphs; all are isomorphic to the same Lambda-simple S.

The map q_i is a radical right approximation of Delta_i by
add(M15). We verify every source, including the new Q source.

For the retained Lambda-projectives, maps into Delta_i lift along
P_(E3)->Delta_i by projectivity. For D1,D2 the source construction
proves this same lifting property by the exact incoming-column maps.
All these lifts factor through q_i because P_(E3)->Delta_i
factors through Q.

For a different graph Delta_j, every map Delta_j->Delta_i factors
through P_(E3). Indeed the supplied chain-map quotient is
A_ji/B_j=0 for j!=i. For j=i it is k; its zero class consists
exactly of maps through projectives, so every radical endomorphism
of Delta_i factors through P_(E3). A factorization through any
Lambda-projective can be replaced by one through P_(E3), by lifting
its last map along P_(E3)->Delta_i.

Finally take f:Q->Delta_i. Its composite with P_(E3)->Q lifts
to an endomorphism F of P_(E3). Every such endomorphism preserves
b0H_old(X), as proved in the actual Q construction, and hence
descends to an endomorphism Fbar of Q. Then

```text
f=q_i Fbar.                                         (2)
```

This verifies the last source. Since q_i is a nonisomorphism between
distinct indecomposables, every map in its image is radical at the
Delta_i target. Applying J to (1) now gives

```text
0 -> N -> J(Q) -> J(Delta_i) -> s_(Delta_i) -> 0.    (3)
```

This is the proposed sequence with actual radical factorization at
every component. Both displayed projectives are indecomposable. The
epimorphism J(Q)->rad J(Delta_i) is a projective cover, so

```text
Omega_Gamma15^2 s_(Delta_i) = N,       i=u,c,d.       (4)
```

No derived transport of syzygies is used.

## 2. The old E5 mesh and the new-source defect table

The source mesh gives the exact Lambda-prefix

```text
0 -> P_(E5) --(pi,-t)--> P_(E4) direct_sum P_(E6)
  --(t,pi)--> P_(E5) -> s_(E5,old) -> 0.            (5)
```

Its image is the old radical of P_(E5). The new-source obstruction
is measured by applying Hom(A,-) for each added module A. Since
the kernel of the middle map is exactly P_(E5), if m_l denotes
dim Hom(A,P_(E_l)), the cokernel dimension is

```text
2m_5-m_4-m_6.                                      (6)
```

This uses the actual kernel in (5), not just an Euler relation.
The source Hom maps give the following table:

| A | m4 | m5 | m6 | defect |
|---|---:|---:|---:|---:|
| D1 | 46 | 50 | 54 | 0 |
| D2 | 44 | 50 | 56 | 0 |
| Delta_u | 127 | 138 | 149 | 0 |
| Delta_c | 110 | 120 | 130 | 0 |
| Delta_d | 121 | 132 | 142 | 1 |
| Q | 138 | 150 | 162 | 0 |

For D1, all E1->E_l maps kill j1 when l>=3, so these entries
equal Hom(E1,E_l). For D2 they are Hom(P2,E_l)-Hom(Z,E_l),
since every Z->E_l map factors through i2. The graph and Q rows
are the supplied actual Hom rows. Thus Delta_d is the only new
source requiring a correction to this mesh.

## 3. The explicit Delta_d correction

Define F5:E3->E5 to be the zero-intertwiner map from the constant
V-source P1 to U5 sending e1 to ya; it is zero on all other
quotient inputs. It is an actual B-map through the action quotient
and into the annihilator. Since yad=tau2=0 in U5, it kills g_d.
It therefore descends to

```text
beta5:Delta_d -> P_(E5).                            (7)
```

It represents the nonzero defect in the table. To see this with
maps, lift F5 to E6 by the identical formula F6(e1)=ya.
Its graph restriction is now

```text
F6 g_d=tau2,
tau1=(ad,-ac,0),       tau2=(0,ad,0).               (8)
```

The lift to the middle of (5) is (0,F6). Its restriction along
g_d is (0,tau2). Under the kernel identification (pi,-t) in
(5), this is represented by

```text
h5:P_(P2)->P_(E5),       e2 |-> -tau1.              (9)
```

Indeed pi(tau1)=0 in E4 and t(tau1)=tau2 in E6.

The class of h5 in Ext^1(Delta_d,P_(E5)) is nonzero. Canonical
E3->E5 intertwiners restrict on g_d to
tau1+d_2, d_3 and d_4. Their directed V-components cannot be
cancelled by zero-intertwiner corrections, whose V outputs lie in
coefficient rows. After their coefficients vanish, an old-U d
restriction lies in the span of xad,zd and coefficient rows.
It cannot produce tau1=xad-yac, since yad is the only relation
removed in U5. This proves nonvanishing in every characteristic.
Together with the one-dimensional table entry, beta5 supplies the
entire missing source direction.

## 4. The corrected retained-simple kernel

There is consequently an actual radical right approximation

```text
(t,pi,beta5):P_(E4) direct_sum P_(E6) direct_sum Delta_d
              -> P_(E5).                           (10)
```

Its image is the radical projective for the E5 simple of Gamma15.
Let K5 be its Lambda-kernel. The pullback presentation is

```text
K5=(P_(E5) direct_sum P_(E3)) /
       {(h5(u),g_d(u)):u in P_(P2)}.               (11)
```

The map from this quotient into the kernel of (10) sends

```text
[v,e] |-> ((pi,-t)(v)-(0,F6)(e), pi_Delta_d(e)).
```

Its relations are exactly those in (11), by (8),(9). Thus K5 is
the explicit nonsplit extension

```text
0 -> P_(E5) -> K5 -> Delta_d -> 0.                 (12)
```

Applying J gives the ordinary projective prefix

```text
0 -> J(K5) -> J(P_(E4) direct_sum P_(E6) direct_sum Delta_d)
  -> J(P_(E5)) -> s_(E5) -> 0.                     (13)
```

The extension (12) has Lambda-projective dimension at most one,
as is also visible from (11). This does not imply finite projective
dimension of J(K5). The retained-simple calculation stops at its
actual kernel and makes no independent termination claim. The separate
Y-complement recurrence supplies the global-dimension verdict for
the complete source.
