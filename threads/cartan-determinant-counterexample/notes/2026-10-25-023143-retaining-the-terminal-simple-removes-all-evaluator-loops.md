# Retaining S2 removes the evaluator loops and gives its new simple prefix

Date: 2026-10-25T02:31:43+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed retaining S2 and selected m=d−4
from the actual Cartan border; /root/geometric_orientation and
/root/field_reductions supply the current full-cut source, tower,
orthogonal-target maps, and basicness. Status: proved/agent over Q;
not independently audited or owner-checked. This note does not infer
finite global dimension from removal of the displayed loops.

## 1. Current source and the changed generator

Use the full-cut-domain source of
`2026-10-25-020607-the-full-domain-repair-retains-an-actual-reverse-row-loop.md`.
In particular

```text
V=P0+T_z+P2,       V→A_C=A/kz2,
L=ker(V→A_C)=R0+X+J_(1-f),
U=P_W+N_zero,      U→W=W_m,       N=T_w,
K=ker(U→W),       M=Hom_k(A_C,K),
E=U(first)+V(second),   (u,v)theta=(theta pi(v),0).
```

The ordinary minimal cover is P_W=Q_A+P2^m, with
Q_A=P0+P2_c+P2_d. The tower pushout has exact 0→Y_m→W→A→0;
its attachment is j_f beta_b on the R0 part of L_A and fX in
the last tower block. The current generator and functor are

```text
G+=R_inflated+Z+E+S2,       H=Hom_B(G+,-).
```

The selected m=d−4 is supplied by the root's constructing Cartan
calculation. Every map statement below holds for any positive m in
this same source. The retained S2 is an additional split indecomposable,
distinct from the previously supplied basic source objects.

## 2. All reverse maps factor after retaining S2

We prove the actual statement

```text
Hom_R(W,L)=[add(R+S2)](W,L),                              (1)
```

where the right side denotes maps factoring through a finite sum of
the displayed ordinary modules.

First restrict a map W→L to Y_m. Into X or J_(1-f), it is specified
by arbitrary coefficient outputs of its m projective heads. Each
such map factors through P1: send the selected head to a'−c, and
then take the P1 vertex-one parameter t(1−x)^(-1) to realize a
desired coefficient output t. The inverse exists because the encoded
x has eigenvalue zero at f and its other eigenvalues are at least two.
The head multiplier of a'−c is 1−f, which kills the f coefficient
rows containing both attachment terms. Thus this lift extends to a
map W→P1 with zero Q_A component.

For target R0, the tower relations force each directed head image
to lie in the span of aa'−ac,ad,ba', in addition to coefficient
outputs. The actual P1² lifts are

```text
(a'−c,0),       (d,0),       (z12(1),a'−c).               (2)
```

Their coefficient multipliers kill f; coefficient-output lifts do
as well. Hence these maps also annihilate the attachment and extend
from Y_m to W with zero Q_A component. Subtracting the resulting
ordinary-projective factorization, the remaining map W→L kills Y_m
and factors through W→A.

Every A→R0 factors through old projectives. Its canonical directed
part is the inclusion A→P1 followed by a:P1→R0. Its remaining
coefficient head outputs factor through P2: send c,d to the required
coefficient vectors in P2 and then send the P2 head to aa' in R0.
For A→X or A→J_(1-f), the row J_f is killed, because it is generated
by coefficient products of the heads and the targets are coefficient-
annihilated. The two head outputs therefore factor through the actual
quotient A→S2². This proves (1).

The same argument, before its final step, proves
Hom_R(W,L)=[add(R+A)](W,L). Thus retaining A also removes these
reverse classes, although the root's separate actual Cartan calculation
rules out that particular adjunction by its even determinant. No A
resolution is pursued here.

## 3. The full evaluator loop space is zero

The supplied common-operator theorem writes every radical evaluator
endomorphism, in first/second block order, as

```text
[ alpha q    beta  ]
[ gamma q    delta ],

alpha:W→U, beta:V→U, gamma:W→L, delta:V→L.                 (3)
```

The actual source factorizations already give alpha and beta through
old projectives; the orthogonal cut is used for the N components.
Every delta factors through old projectives by (2) and the
a'−c construction for X,J_(1-f). Finally gamma factors through
R+S2 by (1). Each factorization is a B-factorization through the
corresponding inflated module. Hence

```text
rad End_B(E)=[add(R+S2)](E,E).                            (4)
```

All source objects are distinct split indecomposables. Each factor
through an old projective or the newly retained S2 is therefore in
the full radical square. Equation (4) proves that the Gabriel-loop
space at E is zero for G+. The previous reverse-row loop is genuinely
factored; it is not transferred to this changed generator.

In particular the radical submodule of the evaluator representable
has the natural description

```text
rad H(E)=H(ann_M E)=H(U+L).                               (5)
```

This is an actual equality of subfunctors: all old inflated sources
map into the annihilator, and every evaluator radical has image in it.
No projectivity of the right side of (5) is asserted.

## 4. Full radical cover at the newly retained S2

The top of W is S0+S2^(m+2). Write n=m+2, and let tau_i:W→S2,
1≤i≤n, be its terminal-top quotients, indexed by the c,d heads of
Q_A and the m heads of Y_m. Define maps from E to S2 by

```text
f_i(u,v)=tau_i(q(u)),       1≤i≤n,
f_*(u,v)=the T_z-top coefficient of v.                    (6)
```

They are B-linear, since their first components kill K and their
targets are inflated. These maps give a full radical right add(G+)
approximation

```text
f:E^(n+1)→S2,       f=sum_i f_i+f_*.                     (7)
```

Indeed the complete source quotient is W(first)+V(second). Its
maps to S2 have dimension n+2: the n first-head maps, the second
T_z top, and the second P2 top. The last map factors an f_i through
the actual beta block V→U taking that second P2 identically into
the corresponding projective summand of P_W. The old P2→S2
likewise factors through the first inclusion of that projective into
E. P0,P1,Z have no maps to S2, and End(S2)=k has zero radical.
This proves fullness on every source object.

The n+1 maps in (6) are also minimal. Under an evaluator radical,
q alpha has radical image in W: its P_W component is radical
because W has no ordinary projective summand, and its N_zero
component is killed. The gamma,delta components land in
L⊂rad V. On the selected second T_z, q beta is radical as well,
because T_z→P_W has radical image and q kills N_zero. Thus
radical precomposition cannot create any of the n first-head maps
or the second-T_z top map. The only remaining second top direction
is the already generated P2 direction. Old intermediate P2 paths
also contribute only that direction. This proves that (7) is the
minimal radical cover at the retained-S2 vertex.

Writing s_(S2) for the simple End_B(G+)-module at that vertex, (7)
therefore gives the exact projective prefix

```text
0→H(K_S)→H(E)^(m+3)→H(S2)→s_(S2)→0,
K_S=ker f.                                               (8)
```

## 5. Exact kernel equation and its ordinary restriction

Use one copy E_i for each first-head map, and a final copy E_* for
the second-T_z map. In E_i, select the corresponding P2 summand
of P_W⊂U_i. Denote its vector by p_i, and denote the final
second-T_z coordinate by t. All other coordinates map to zero.
The exact kernel equation is

```text
sum_i top(p_i)+top(t)=0.                                 (9)
```

The B-action is inherited coordinatewise from the evaluator: every
second V_i input evaluates into K⊂U_i in that same copy. Equation
(9) is preserved since K lies in the kernel of every first-head
quotient. This specifies the actual kernel without a chosen splitting.

As an ordinary R-module, the selected part has an explicit shear.
Let pi_z:P2→T_z be the ordinary quotient. Then

```text
(p_1,...,p_n,t)↦(p_1,...,p_n,t+sum_i pi_z(p_i))
```

identifies its kernel with P2^n+rad T_z, where rad T_z=X/kz22(z).
The other ordinary coordinates are unchanged. This ordinary shear
is not asserted to respect the evaluation action: its new final
coordinate can acquire the projected first-action outputs. Thus
neither an evaluator direct summand nor a periodic or terminating
relative resolution is inferred from this ordinary decomposition.

Equations (4) and (8) are the completed conclusions: all former
evaluator loops have been factored by the newly retained S2, and its
new simple has the explicit projective prefix and coupled kernel
(9). The global dimension of this changed negative-unit source is
not decided here.

Source provenance: frozen scratch SHA256 `b2ad6dcd130365ad0009dd37061b788c6a880d0f2148f76b9a95e4cb2eae6c34` before date, link, and record normalization.
