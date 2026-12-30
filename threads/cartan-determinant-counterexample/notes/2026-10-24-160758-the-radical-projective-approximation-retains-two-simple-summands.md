# The radical-P0 approximation has one coefficient defect and retains two simples

Date: 2026-10-24T16:07:58+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent proposed (a,b,ba') and its possible D2 defect. This note
proves factorization for every object in the fifteen-object source and
constructs the kernel. `/root/graded_realization` owns the Y-complement
covers and ensuing recurrence. The source module maps in
`../transfer/TWO-CHANNEL-KERNEL.md`, the inward-source notes, and
`2026-10-24-154742-adjoining-the-returned-quotient-preserves-negative-unimodularity.md` are constructing inputs,
used with their provenance and not independently audited here.

## 1. The original kernel and its embedding

Use right R-modules. Let J_R be the coefficient square-zero ideal of
the A38 source, J_i=e_i J_R, and P_i=e_i R. The directed arrows are
a,b:0->1 and a',c,d:1->2. The relevant relations and actions are

```text
bc=bd=z_02(1),
a:J1->J0 is the coefficient-row isomorphism,
b:J1->J0 is epsilon times that isomorphism,
right c on J_R multiplies by epsilon,
right d on J_R multiplies by epsilon^2,
right a' preserves the coefficient.                 (1)
```

Put R0=rad_R P0. The map (a,b):P1^2->R0 is onto: its images
contain a,b, all directed length-two paths and J0=aJ1. Its kernel
is the actual direct sum

```text
W=J1 direct_sum S2 direct_sum S2,                    (2)
```

embedded in P1^2 by

```text
j in J1 |-> (-epsilon j,j),
1 in the c copy |-> (-z_12(1),c),
1 in the d copy |-> (-z_12(1),d).                    (3)
```

Indeed ax+by=0 forces the e1 and a' coefficients of y to be zero:
their b and ba' outputs cannot lie in aP1. Thus y is in
J1 direct_sum kc direct_sum kd. The first coordinate is uniquely
determined because a:P1->P0 is monic, and (1) gives (3). The c
and d summands are simple submodules, including their first coordinates.

## 2. Exactness after the original Hom functor

Write H=Hom_B(Gplus,-), Lambda=End_B(Gplus), P_W=H(W), and
S=H(S2). Then H(a,b) is onto H(R0), and hence

```text
0 -> H(J1) direct_sum S^2
  -> P_(P1)^2 -> H(R0) -> 0                         (4)
```

is exact. Here is the full source factorization proving surjectivity.
Old R-projective sources lift through (a,b). An E_l-source map to
the inflated R0 factors through X_l direct_sum P1^l. Its P1^l
part lifts by R-projectivity. Its X_l part has image in J0:
X_l J_R=0, the J_R-annihilator in R0 is
J0 direct_sum kac direct_sum kad, and Hom_R(X_l,S2)=0. It
therefore lifts uniquely through a:J1->J0 into the first P1.
Finally every Z->R0 map has coefficient-row image and lifts through
the same a map. These are all summands of Gplus, proving (4).

## 3. The paired sources and the unique D2 defect

Recall

```text
D1=coker[P_Z --j1--> P_(E1)],
D2=coker[P_Z --i2--> P_(P2)].                       (5)
```

For D1, represent a map to H(R0) by E1->R0 killing j1. Any
lift through (a,b) kills E1M because P1^2 is inflated. Since
j1Z is in E1M, the lift descends to D1. There is no D1 defect.

For D2, a representative P2->R0 is specified by

```text
lambda aa'+mu ba'+gamma ac+delta ad+z in R0 e2,
z in J0 e2.                                        (6)
```

It kills i2 exactly when lambda=0: aa' carries the epsilon-squared
chain i2 to a nonzero chain, while all other terms in (6) kill it.
A lift with lambda=0 is

```text
(gamma c+delta d+a^(-1)z, mu a') in P1^2.            (7)
```

Its restriction to i2 is mu times (0,epsilon^2). Under (3) this
lies entirely in the J1 summand, represented by

```text
h_J:Z->J1,
b |-> z_11(epsilon^2),   ba' |-> z_12(epsilon^2).   (8)
```

This class cannot be changed by a map into W: every P2->J1 map
kills i2 by J_R^2=0, and every P2->S2 map kills i2 as well.
There is exactly one D2 defect. It is supplied by the actual map

```text
beta:D2->H(R0),       beta pi2=H(ba').               (9)
```

It descends since ba'i2=0. Its projective lift is (0,a'), whose
restriction to i2 is exactly the kernel map (8).

## 4. All three graph sources lift

For i=u,c,d, represent a map Delta_i->H(R0) by f:E3->R0
killing g_i. Again f factors through X direct_sum P1^3.

For g_u, the buffer input is killed and the remaining input is the
jZ-socle vector of X. Lift the X component through a:J1->J0.
Its vanishing on that vector is preserved because a is monic. The
P1^3 inputs of g_u are zero, so those parts lift arbitrarily. The
combined lift E3->P1^2 kills g_u and descends to Delta_u.

For g_c or g_d, the graph input in X is zero. The constant P1
layer sends its generator e1 to an element

```text
lambda a+mu b+j,       j in J0 e1.                  (10)
```

Multiplication by c gives lambda ac+mu z_02(1)+j epsilon.
The directed path, the constant coefficient vector and the
epsilon-divisible coefficient vectors are independent. Vanishing
forces lambda=mu=0 and j epsilon=0. Multiplication by d similarly
gives lambda ad+mu z_02(1)+j epsilon^2, forcing lambda=mu=0
and j epsilon^2=0. Thus the whole constant P1 image is in J0
and lifts through a:J1->J0, preserving the required vanishing on
c or d. Other layers and the X part lift as in Section 2 and do
not affect this graph restriction. Every Delta_i map therefore
factors through P_(P1)^2, with no further defect.

## 5. The Q source and the full right approximation

The module Q is P_(E3)/b0 H(X), where b0 is the q0 buffer
inclusion. Lift any representative E3->R0 of a Q-source map
through (a,b). The lift E3->P1^2 kills E3M; the entire q0
buffer lies in E3M. It therefore kills b0 H(X) and descends to
Q. This proves that there is no Q defect, with no projective-
dimension assumption on Q.

Retained Lambda-projectives lift through the epimorphism (4).
The preceding arguments now cover every summand of M15. Hence

```text
(H(a,b),beta):P_(P1)^2 direct_sum D2 -> H(R0)        (11)
```

is an actual right add(M15)-approximation.

## 6. The corrected kernel has a literal S-squared summand

The kernel of (11) is the pullback correction of (4) along beta.
Using (8),(9), it is explicitly

```text
K_R0=(H(W) direct_sum P_(P2)) /
       {(H(h_J)(z),i2(z)):z in P_Z}.               (12)
```

Here H(h_J) includes the J1-valued map into H(W). Its map into
the kernel of (11) sends

```text
[w,u] |-> (inclusion_W(w)-(0,a')(u),pi2(u)).         (13)
```

All the relations in (12) lie in H(J1) direct_sum P_(P2).
Thus (2) gives an actual Lambda-module decomposition

```text
K_R0 = ((H(J1) direct_sum P_(P2))/im(H(h_J),i2))
       direct_sum S^2.                             (14)
```

The simple sections and their projections are literal direct-sum
maps. With J15=Hom_Lambda(M15,-), the full approximation (11)
therefore gives an exact projective presentation of J15(H(R0))
whose kernel contains J15(S)^2 as an actual direct summand.

This is the map-level input for the separate Y-complement recurrence.
No right exactness of Hom on arbitrary source sequences is assumed:
the exactness used here is precisely the full factorization proved above.
