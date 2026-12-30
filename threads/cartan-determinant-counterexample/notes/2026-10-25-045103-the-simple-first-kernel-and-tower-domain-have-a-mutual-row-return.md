# A simple first kernel and a tower second domain

Date: 2026-10-25T04:51:03+09:00
Agent: /root/geometric_orientation
The parent proposed the source q0:B_b->R0 and the tower domain.
The actual first-source Hom data are supplied by `/root/field_reductions`;
the mutual degree criterion was developed by `/root/graded_realization`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation is used.

## 1. The new source and its actual sign

Use the fixed current ordinary algebra R and the actual extension

```text
0 -> S2_s -> B_b --q0--> R0 -> 0,
R0=rad P0.
```

The module B_b has coefficient row J_N, directed generators a_N,b_N,
and the terminal vector s, with

```text
a_N J(t)=J_N(t),       b_N J(t)=J_N(xt),
b_N c=J_N,2(1),       b_N d=J_N,2(y)+s.
```

The kernel of q0 is ks. For any positive l take

```text
D=W_l,       M=Hom_k(W_l,S2_s),       B=R semidirect M,
E=B_b(first)+W_l(second),
(u,t)theta=(theta(t),0),
G=R+Z+S2+E,       H=Hom_B(G,-).
```

Thus EM=S2_s, ann E=B_b, and E/EM=R0+W_l. This is a changed
first quotient; U_m and its old kernel do not occur.

The first-source calculation is the constructing input in
`2026-10-25-045103-the-radical-first-quotient-has-exact-source-and-evaluator-defects.md`,
SHA256 `7f7b110ff940207f5cc3b94ae12bba4acab5cedeaa907e0a23b2ca7c75c796d7`.
In particular the actual outgoing row of R0 is

```text
h(R0,P0/P1/P2)=(d+2,d+1,d+1),
h(R0,Z)=2,       h(R0,S2)=0.
```

For an ordinary module F put

```text
beta(F)=h(F,Z)-h(F,R) C_R^(-1)(0,1,1)^tr,
gamma(F)=h(F,S2)-h(F,R) C_R^(-1)(0,0,1)^tr.
```

These give beta(R0)=-1 and gamma(R0)=1. The actual tower maps
give beta(W_l)=l+3-2d and gamma(W_l)=1. Also
delta(B_b)=h(Z,B_b)-dim(B_b)_1+dim(B_b)_0=-1.
The direct Schur expansion for a full identity-second evaluator,
using the retained Z and S2 rows, is

```text
det End_B(G)=delta(B_b)[beta(R0+W_l)
                                  +(d-1)gamma(R0+W_l)].
```

Hence the exact determinant is

```text
det End_B(G)=-l.                                        (1)
```

The negative-unit tower choice is l=1. The former provisional
beta(R0) value is not used. Basicness is established below, so
(1) is a basic Cartan determinant.

## 2. Cross maps into B_b and localness

The field agent's actual first-source calculation gives every
R0->B_b map in the form

```text
a |-> J_N(t),       b |-> mu J_N(zeta),
t in T, mu in k.                                       (2)
```

It factors the single ordinary P1_a->B_b map through
R0->P1, a|->J11(t), b|->mu J11(zeta). These maps are coefficient-
valued and have ordinary radical image.

For the new second source, every W_l->B_b map factors the actual
cover

```text
F_b=(a_N,b_N,s):P1^2+S2 -> B_b.                         (3)
```

Here are the literal lifts, with l independent of any earlier
tower length. A Y_l head can map with directed part in

```text
span(aa'-ac,ba',ad).
```

The first tower relation forces the coefficients of aa' and ac
to be opposite; each subsequent relation does the same. These
three vectors have P1_a+P1_b lifts

```text
(a'-c,0),       (J12(1),a'-c),       (d,0).              (4)
```

All lifts kill f before mapping to B_b. They therefore respect
the source tower relations and kill both f-row attachments
defining W_l, so extend by zero on Q_A. Coefficient-terminal
outputs lift through P1_a, and outputs in ks lift through S2.
After subtracting these lifts, the remaining map factors A.
Its directed part is the canonical A->P1_a->B_b map, and its
other two head outputs lie in J_N,2+ks and lift through (3).
This proves the full factorization, not just a dimension count.

The ordinary images of these maps lie in rad B_b: their
vertex-one images are coefficient vectors, and all terminal
outputs belong to the radical of the two-headed module B_b.
Consequently every scalar-zero evaluator endomorphism

```text
[ alpha q0   beta ],
[    0         0  ],
alpha:R0->B_b,       beta:W_l->B_b,                      (5)
```

has radical image. The full-evaluation scalar kernel is nilpotent,
so End_B(E) is split local with residue k. E has nonzero M-action
and is distinct from all retained inflated modules. Thus G is
basic. Equations (2)--(4) moreover factor both blocks in (5)
through R+S2 as actual B-maps. The evaluator vertex is loopless.

## 3. The B_b cover, including the terminal source

Map (3) is full for the new G. Old projectives lift its ordinary
epimorphism, Z maps lift through its coefficient-zeta chain,
and S2 maps are exactly the coefficient-terminal maps plus ks.
The E sources factor through R0+W_l, handled in (2)--(4).

It is still minimal. The two P1 head classes a_N,b_N cannot
be produced by E or Z maps, whose vertex-one images are
coefficient-valued. The extra S2_s term cannot be eliminated
through E. Indeed S2->E lands in

```text
soc_2(B_b)=J_N,2+ks
```

in the first coordinate. The quotient q0 kills s and maps J_N
into R0 times the coefficient ideal. Every R0->B_b map then
lands in B_b times that ideal, which is J_N; it has no s
component. The second W_l coordinate of E is zero on every
inflated S2 source. Thus no S2->E->B_b composite produces s.
The other retained factorizations also have coefficient image.

The exact kernel of (3), with its graph embedding, is the
constructing result in
`2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md`:

```text
ker F_b=Jrest+A,       Jrest=J_(1-f).                    (6)
```

It is the graph of the d* coefficient functional in the kernel
of (a,b):P1^2->R0. Applying H gives the exact minimal sequence

```text
0 -> H(Jrest)+H(A) -> H(P1)^2+H(S2) -> H(B_b) -> 0.       (7)
```

## 4. The new full A approximation

First, every R0->A map factors the c component of its ordinary
cover Q_A=P0+P2_c+P2_d->A. Since A_1=fT has zero coefficient
action, the source coefficient row maps to zero. Write the
images of a,b as v,w in fT. The relations bc and bd force
wx=wy=0. The right augmentation-socle is k zeta in the
different left row g, so w=0. The remaining parameter v in fT
has an actual P2 lift: send a to coefficient v, b to zero,
and then use the head c map P2->A. This proves the required
first-quotient lifting statement.

The complete directed classes from W_l to A are

```text
tau_0:W_l->A,
tau_i: tower head i |-> d,       1<=i<=l.                (8)
```

The tower z relations exclude a c output at each head; d kills
f, so these maps extend by zero on Q_A. After removing the
tower maps, End(A)=k id plus its coefficient-terminal head maps
gives (8). All remaining W_l->A maps have coefficient-terminal
image and lift the ordinary Q_A cover.

No nonzero linear combination of (8) lifts through Q_A. A map
W_l into an ordinary projective has ordinary radical image:
the tower cut relations exclude P2 heads, while the coefficient
annihilation and the source attachments exclude the P0 head.
More explicitly, the tower relations force each possible P2-head
coefficient to vanish successively, since f and z are independent.
For the remaining A map, its c product equation cannot have
a scalar P2 head with multiplier 1 instead of f. For a P0
target, the source P0 generator kills J00(1), while the target
P0 head does not; its scalar head coefficient is therefore zero.
Equivalently, the explicit projective-target maps consist of the
familiar directed radical lifts and coefficient outputs.
Therefore its composite into A has zero top on the source
C head and the individual tower d-head tests. Those tests are
independent on (8). This proves that their images form a basis
of the quotient by maps lifting Q_A, of dimension l+1.

Use (8) after the second projection E->W_l. The full map is

```text
F_A:Q_A+E^(l+1) -> A.                                  (9)
```

Old projective maps lift Q_A. Hom(Z,A)=0, and all S2 maps
lift Q_A through coefficient vectors in P2_c. The first R0
part of any E map lifts by the previous paragraph, and (8)
handles the complete second part. Thus (9) is full.

It is minimal. The ordinary projective heads f0,c,d cannot
be supplied through E: every inflated map into E lands in
first B_b, and every first R0->A map is coefficient-valued.
The l+1 remaining classes are independent modulo ordinary
lifts by (8), and precomposition with an evaluator radical
in (5) kills their second components. These tests prove
right minimality of (9).

## 5. The actual represented kernel and the mutual return

Let F=ker_B F_A. A map E->F has a scalar evaluation operator
in each E coordinate. In the second W_l equation, these scalars
give a linear combination of (8) that lifts Q_A. Their
independence modulo such lifts forces every scalar to vanish.
All evaluator-coordinate images therefore lie in first B_b.
Inflated sources already have annihilator-valued images.
The Q_A coordinate then lies in ker(Q_A->A)=L_A. Hence the
inclusion of the actual annihilator kernel induces naturally

```text
H(F)=H(L_A)+H(B_b)^(l+1),
L_A=R0+X+Jrest.                                        (10)
```

This is a sourcewise statement about the actual B-kernel of
(9); it does not discard its second W_l coordinates before
checking all source maps. We obtain the exact minimal sequence

```text
0 -> H(L_A)+H(B_b)^(l+1)
  -> H(Q_A)+H(E)^(l+1) -> H(A) -> 0.                    (11)
```

Equations (7),(11) are the mutual return identified by the
graded agent. If the represented modules had finite projective
dimensions a=pd H(A) and b=pd H(B_b), then these full minimal
covers would give respectively

```text
b>=a+1,       a>=b+1.
```

Their kernels are nonzero; in particular the H(B_b) summands
in (11) are detected by old projectives. The two inequalities
contradict one another. Thus the new algebra has infinite global
dimension for every positive l. This closes the actual negative
unit at l=1 while preserving the positive fact that its evaluator
has no loop. It does not use an old U_m or its degree relations.

Source provenance: frozen scratch SHA256 `786a6b8d68635fdda5189047ca43325ace18527cd69eb6648eb0310b0c3eb059` before date and reference normalization.
