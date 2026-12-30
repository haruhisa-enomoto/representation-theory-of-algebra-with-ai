# Hom formulas for the coupled first quotient and its loop-factor target

Date: 2026-10-25T02:06:07+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` specified the first quotient and then
adjoining T_z to factor the new evaluator loops. The actual source,
split localness, and loop proof are supplied by `/root/field_reductions`
in `2026-10-25-020607-retaining-the-attached-first-quotient-creates-independent-evaluator-loops.md`. Status:
`proved/agent` over Q; not independently audited or owner-checked.
Only the displayed matrix arithmetic is computed; all Hom counts come
from the literal ordinary maps described below.

The multiplicity m is retained symbolically to explain the construction,
not to enumerate choices. At `m=2d-5` the coupled source has determinant
-1. Adjoining its actual loop-factor target T_z gives determinant
`4d-s-4`, independently of m.

## 1. Source and operator blocks

Use R,A,D,V,Kbar,T_z from
`2026-10-25-020607-an-asymmetric-evaluator-restores-the-negative-cartan-unit.md`. Thus

```text
d=dim T,       s=dim fT,       z=fy,
A=J_f+kc+kd,       D=A/(fT)_2,
Q_A=P0+P2_c+P2_d,       L_A=ker(Q_A->A),
T_z=P2/kz22(z),       V=P0+T_z+P2,       Kbar=ker(V->D).
```

For an integer `m>=0`, define

```text
W*=A+T_z^m,
U*=Q_A+P2^m+T_z_zero,
q*:U*->W*,
K*=ker q*=L_A+S2^m+T_z_zero.                               (1)
```

The map q* is the attached-row cover on Q_A, the canonical covers on
the m P2 copies, and zero on the last T_z. Let

```text
M*=Hom_k(D,K*),       B*=R semidirect M*,
E*=U*(first)+V(second),       (u,v)theta=(theta pi(v),0).      (2)
```

The complete image, annihilator and quotient are

```text
E*M*=K*(first),
ann E*=U*(first)+Kbar(second),
E*/E*M*=W*(first)+V(second).                                (3)
```

The universal linear evaluation argument gives all endomorphisms:

```text
F11=lambda id_U*+alpha q*,       alpha in Hom_R(W*,U*),
F12=b,                          b in Hom_R(V,U*),
F21=gamma q*,                   gamma in Hom_R(W*,Kbar),
F22=lambda id_V+delta,          delta in Hom_R(V,Kbar).       (4)
```

The source agent proves that E* is split indecomposable. The relevant
ordinary-top order is `V -> projective part of U* -> T_z_zero`.
The new zero-operator map from a first P2 head into the last T_z head
is permitted, so the earlier two-block top argument is not imported.
These top maps are acyclic; a sufficiently high power of their ideal
raises the ordinary radical filtration. The exact source proof and
its actual-loop consequence remain attributed to the linked note.

## 2. Ordinary maps involving the cut projective

Write the old source-Hom matrix as

```text
C_R = [d+1, d,   d-1]
      [d+2, d+1, d  ]
      [d+4, d+3, d+1].
```

The source quotient kills one terminal coefficient line. Evaluation on
that line has rank one in each old projective, giving

```text
Hom(T_z,(P0,P1,P2))=(d+3,d+2,d).                           (5)
```

All maps `P2->T_z` already kill the source z line: the identity sends
it to zero in the quotient, and all coefficient maps kill it by
square-zero multiplication. Hence

```text
dim End(T_z)=d,
dim Hom(P0,T_z)=d-1,
dim Hom(P2,T_z)=d.                                         (6)
```

The endomorphism ring in (6) has scalar quotient k and square-zero
coefficient radical of dimension d-1. Thus T_z is split indecomposable.
The source construction also gives

```text
dim Hom(Z,T_z)=2,       dim Hom(T_z,Z)=1.                    (7)
```

For A as source, a map to T_z has zero coefficient-row component.
Indeed a directed coefficient lambda at the target P2 head would
force the image of `ft` at vertex one to equal `lambda t` for all t;
putting `t=1-f` forces lambda zero. The same equation then kills the
entire J_f row. Both terminal heads can independently map into the
coefficient space `T/kz` at vertex two. Thus

```text
dim Hom(A,T_z)=2d-2.                                       (8)
```

Combine this with the earlier actual attached-row counts

```text
Hom(A,(P0,P1,P2))=(2d+1,2d+1,2d).                          (9)
```

## 3. Maps into Kbar and the endomorphism dimension

The cut second source V is unchanged. Its established counts are

```text
dim Hom(V,Kbar)=9d-s+4,
Hom(V,(P0,P1,P2))=(3d+8,3d+5,3d),
dim Hom(V,T_z)=3d-1.                                       (10)
```

All maps `A->V` have zero composite with `V->D`. The coefficient
outputs are killed; the extra canonical map into P0 sends the c,d
heads to ac,ad, whose images in D are zero because its terminal
coefficient row has been removed. Therefore (8)--(9) give

```text
dim Hom(A,Kbar)=dim Hom(A,V)=6d-1.                          (11)
```

A map `T_z->D` has two possible terminal-head outputs. Only the c
head lifts to V, by the identity into its T_z summand. Lifting the d
head would force a nonzero identity component into the uncut P2,
which cannot kill the source z line. Thus

```text
rank[Hom(T_z,V)->Hom(T_z,D)]=1,
dim Hom(T_z,Kbar)=(3d+3)-1=3d+2.                           (12)
```

Equations (5)--(12), by direct sums in (1), now give

```text
h(A,U*)=(2m+8)d-1,
h(T_z,U*)=(m+4)d+3,
h(W*,U*)=(m^2+6m+8)d+3m-1,
h(V,U*)=(3m+12)d+7,
h(W*,Kbar)=(3m+6)d+2m-1.                                 (13)
```

Here h denotes the dimension of the indicated Hom space. Applying the
complete block formula (4) gives

```text
dim End_B*(E*)
 =1+h(W*,U*)+h(V,U*)+h(W*,Kbar)+h(V,Kbar)
 =(m^2+12m+35)d+5m+10-s.                                  (14)
```

## 4. The complete five-object matrix

Let `p_m=(2,0,m+5)^tr` and let `1=(1,1,1)^tr`. From (3), the incoming
old-projective column is

```text
u=C_R p_m-(s,s,4)^tr
 =((m+7)d-m-3-s, (m+7)d+4-s, (m+7)d+m+9)^tr.              (15)
```

The outgoing row uses the quotient `A+T_z^m+V` and is

```text
v=((m+5)d+3m+9, (m+5)d+2m+6, (m+5)d).                     (16)
```

The path-carrier entries are

```text
h(Z,E*)=m+8,       h(E*,Z)=m+4.                            (17)
```

Indeed U* receives three Z maps from Q_A, m from the uncut P2 copies,
and two from the zero T_z summand; Kbar receives three more. In the
opposite direction the terms are two from A, m from T_z^m, and two
from V.

Together with (14), these determine the entire source-Hom matrix in
order `(P0,P1,P2,Z,E*)`. Its old-R Schur complement is

```text
[ 0,              1       ]
[ m+4-2d,         3m-s+4   ].                              (18)
```

Since `det C_R=-1`,

```text
det End_B*(R+Z+E*) = m+4-2d,
dim End_B*(R+Z+E*) = (m+8)(m+10)d+12m+64-3s.               (19)
```

These are basic Cartan data, using the source agent's localness proof.
At the prescribed `m=2d-5`, `d=318351,s=297`, they are

```text
number of simples = 5,
dimension = 129057754166152222,
Cartan determinant = -1.
```

The linked source note separately constructs actual evaluator loops.
Those loops motivate the following specific adjunction; they are not
inferred merely from matrix entries.

## 5. Adjoining the actual loop-factor target T_z

Adjoin the inflated module T_z. It is split indecomposable by (6),
distinct from the old projectives and Z, and distinct from E* because
it has zero M*-action. Thus the enlarged generator is basic with six
summands.

Its new cross entries follow directly from (3), (10)--(13):

```text
h(T_z,E*)=h(T_z,U*)+h(T_z,Kbar)=(m+7)d+5,
h(E*,T_z)=h(A,T_z)+m h(T_z,T_z)+h(V,T_z)
          =(m+5)d-3.                                      (20)
```

Its old-projective and Z border is exactly (5)--(7), and its diagonal
entry is d. Hence the old-R Schur complement, in order `(Z,E*,T_z)`,
is

```text
[ 0,           1,         1 ]
[ m+4-2d,      3m-s+4,     m ]
[ 1,           3,         1 ].                             (21)
```

Taking its determinant and multiplying by `det C_R=-1` gives

```text
det End_B*(R+Z+E*+T_z)=4d-s-4.                             (22)
```

In particular the determinant is independent of m. This exact
cancellation is why varying the multiplicity in this specified
construction cannot repair the targeted loop-factor adjunction.
Its dimension is

```text
(m^2+20m+99)d+12m+73-3s.                                  (23)
```

For the prescribed input and multiplicity, (22)--(23) become

```text
number of simples = 6,
dimension = 129058159558454194,
Cartan determinant = 1273103.
```

No new global-dimension verdict is asserted for this adjunction. Its
nonunit determinant already excludes it as the negative-unit target.

The exact identities (18)--(23) were also checked with SymPy through
`uv run python`, on the displayed symbolic matrices only. They do not
replace the actual Hom calculations in Sections 2--5.

Source provenance: frozen scratch SHA256 `586557f0ef282828e8f50c7999f0aa0aa15a3df5417856f3b144c27d2d081447` before date, link, and record normalization.
