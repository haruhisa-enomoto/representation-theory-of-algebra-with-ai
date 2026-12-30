# The repaired second domain has an actual reverse-row evaluator loop

Date: 2026-10-25T02:06:07+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed the explicit reverse map from the
attached c head into the X row; /root/field_reductions supplies the
orthogonal-cut factorization and /root/geometric_orientation supplies
the current common-operator theorem and basicness. Status: proved/agent
over Q, not independently audited or owner-checked. This constructs the
full radical-square certificate and does not infer singularity from a
quotient algebra.

The exact repaired domain, common-operator theorem, Hom ranks, and
basicness are supplied by
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`, SHA256
`2be6f0c818ddc535991de256f3d7dfc2b4934c84d62d9683b13bb99e35aa1057`.

## 1. The current domain repair and source maps

Keep the repaired coefficient source, z=fy, T_z=P2/kz22(z), and

```text
A=J_f+kc+kd,
Q_A=P0+P2_c+P2_d,
L_A=ker(Q_A→A)=R0+X+J_(1-f),
kappa(r,eta,w)=(r,−f nu(r)+w−h eta,eta).                  (1)
```

The kernel decomposition in (1) is the actual ordinary isomorphism
already constructed; in particular p_X:L_A→X is its eta projection.
The fixed second source is V=P0+T_z+P2. Its quotient is now

```text
pi:V→A_C=A/kz2,        ker pi=L_A.                       (2)
```

Thus the previous extra S2^(s−1) summands are absent. The new proof
does not use the corresponding second-block simple loops.

Let W=W_m be the iterated quotient pushout and P_W→W its minimal
ordinary cover from `2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`.
Write N=T_w for the specified orthogonal cut, and set

```text
U=P_W+N_zero,     q:U→W,     q|N_zero=0,
K=ker q,         M=Hom_k(A_C,K),
B=R square-zero-extended by M,
E=U(first)+V(second),
(u,v)theta=(theta pi(v),0),
G=R_inflated+Z+E,    Lambda=End_B(G).
```

The constructing source results give split-local End_B(E) and the
scalar-zero radical maps

```text
F=[ alpha q    beta  ]
  [ gamma q    delta],

alpha:W→U, beta:V→U, gamma:W→L_A, delta:V→L_A.             (3)
```

They also give the actual factorization of every W→N through old
ordinary projectives. This is the orthogonal-target result, rather
than a claim based solely on a stable-Hom dimension. The source list
R,Z,E is basic.

## 2. Every second-diagonal correction factors through old R

It suffices to consider maps from the T_z summand of V into the three
summands of L_A. The other two source summands are projective.

Every T_z→R0 has a coefficient-output part and directed image in
the span of aa'−ac,ad,ba'. These have the actual lifts through
(a,b):P1²→R0

```text
(a'−c,0),    (d,0),    (z12(1),a'−c),                    (4)
```

respectively. All kill z, using (1−f)z=hz=0 and bc=z02(1).
Coefficient-output maps lift the first P1 coefficient row.

For T_z→X or T_z→J_(1-f), a map is specified by the image t of its
top at vertex two. The target is coefficient-annihilated, so the
source coefficient rows are killed. The source map

```text
T_z→P1,      e2↦a'−c
```

is defined because (a'−c)z=(1−f)z=0. Its composite with P1→X
having vertex-one value a is t=a(1−x). The element 1−x is invertible
in this encoded coefficient algebra: x has eigenvalue zero at f
and its other eigenvalues are distinct integers at least two.
Taking a=t(1−x)^(-1) gives the desired map. For the J_(1-f) target
this parameter remains in the same right ideal.

Thus every delta in (3) factors through an old ordinary projective.
Likewise every alpha:W→U factors through old projectives: its P_W
component does so tautologically and its N component does so by the
supplied orthogonal-target construction. These are actual B-map
factorizations of the 11 and 22 blocks through inflated projectives.

## 3. The explicit reverse map

Let omega:W→A be the pushout quotient. Define the ordinary map

```text
psi:A→X,       c↦1 in X2=T,       d↦0,       J_f↦0.
```

It is R-linear: X is coefficient-annihilated, and all coefficient
products of the terminal heads are killed. Insert X in L_A by
eta↦kappa(0,eta,0). This gives

```text
gamma0:W→A→X→L_A.                                      (5)
```

Let F0 be the B-endomorphism of E with 21 block gamma0 q and all
other blocks zero. It kills the first action image K and lands in
the second annihilator L_A, so it is an actual B-map. Its square
is zero and its scalar operator is zero.

Write c_hat for the image in W of the top of the P2_c summand of
Q_A. For a radical map F as in (3), its 21 block factors uniquely
through the epimorphism q. Define

```text
ell(F)=epsilon( p_X gamma(c_hat) ).                       (6)
```

Then ell(F0)=1. We prove that ell kills the full radical square.

## 4. Old-projective and Z paths have zero value

First consider a map W→P_j or W→Z. Its restriction to Y_m kills
the attachment alpha:L_A→Y_m. This is seen directly from the tower
relations z_i=f_(i−1), with z_1=0. For target P1, a head image has
directed part a_i a'+b_i c+c_i d and coefficient multiplier
a_i 1+b_i f+c_i h. The tower relations force a_i+b_i=0 for all i,
since f,z are independent. Its multiplier therefore kills f.
For target P0 the analogous multiplier is
a_i 1+b_i f+c_i h+d_i x, with the same conclusion. For P2 all
head coefficients are zero by those relations, so the maps are
coefficient-output maps. A map to Z kills coefficient rows as well.

Both attachment terms are in f coefficient rows: j_f beta_b in the
first block and fX in the last block. They are therefore killed by
every such map. The restriction of W→P_j or W→Z to Q_A consequently
kills L_A and factors through an actual map A→P_j or A→Z.

It remains to inspect their compositions into X. The supplied
ordinary A-map calculation gives the following explicit description.
For a map A→P1, the row parameter is a scalar multiple of f and
the directed c,d images are the same scalar multiples of c,d.
For target P0 they are ac,ad; target P2 has only coefficient-output
images. Composing with any old-projective map into X therefore gives
the head-output pair

```text
(t x,t y)
```

for some t∈T, or zero. Both have augmentation zero. A factorization
through Z gives augmentation-socle multiples of zeta, also with
augmentation zero. Hence every path E→P_j→E or E→Z→E has zero
value under (6), after projecting its second component onto X.
This proves vanishing on the full old-object factorization ideal
in the 21 block, not just on selected basis maps.

## 5. Products through the evaluator and the actual loop

For two radical maps from (3), their 21 block is

```text
gamma_1 q alpha_2 q + delta_1 gamma_2 q.                  (7)
```

Section 2 shows that the first-diagonal alpha_2 q and the
second-diagonal delta_1 factor through old projectives. Thus both
terms in (7) factor through old projectives and are killed by
Section 4. Combined with the old-object paths, this exhausts every
intermediate vertex in the supplied basic generator. Therefore ell
descends to

```text
e_E rad Lambda e_E / e_E(rad Lambda)^2 e_E
```

and is nonzero on F0. This is an actual Gabriel loop in the full
endomorphism algebra. In particular no singularity-transfer claim
from an endomorphism quotient is used.

The evaluator simple is one-dimensional. The strong no-loop theorem
therefore gives infinite projective dimension for that simple and
infinite global dimension for Lambda. The exact literature scope
and primary-source locator are recorded in
`2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md`.

The domain repair (2) really removes all previous stable second-
diagonal corrections, as Section 2 proves. The surviving obstruction
is different: the c-head-to-unit map (5) is not an old-projective or
Z factorization and cannot enter a radical-square product through the
remaining blocks. Changing the unused kernel socle alone does not
remove this reverse-row map.

Source provenance: frozen scratch SHA256 `f8149d5c5404d3a570c6e222f4979f1ae68062c1cac7116c014479876e1c48ba` before date, link, and record normalization.
