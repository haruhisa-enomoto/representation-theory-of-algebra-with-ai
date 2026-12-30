# The second input's kernel socle gives actual evaluator loops

Date: 2026-10-25T02:06:07+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root assigned the full second-block radical-square
test for the orthogonal-cut successor. /root/field_reductions supplies
the exact cut/source and /root/geometric_orientation supplies the common
operator and basicness. Status: proved/agent over Q; not independently
audited or owner-checked. No computation or independent source review
is used.

The result concerns the full endomorphism algebra, rather than the
singularity of an endomorphism quotient. It is independent of the
previous second-to-first identity-loop proof.

## 1. Actual source data

Keep the current repaired R and

```text
V=P0+T_z+P2,      T_z=P2/k z22(z),   z=fy≠0,
pi:V→D0=A/(J_f)_2,
Kbar=ker pi=L_A+S2^(s−1),      s=dim fT=297.              (1)
```

The direct sum in (1) is the supplied ordinary R-decomposition:
the simple summand is the coefficient section (fT)_2/kz in the
cut c-projective. Moreover Kbar⊂rad_R V. The latter follows directly
from the quotient: the P0 top and the two terminal c,d tops all
survive in D0, while the cut only removes a radical coefficient vector.

Let W be the specified tower pushout W_m, and let P_W→W be its
minimal ordinary cover. The exact cover is in
`2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`, SHA256
`3cefa0514e223961c004fbea792ffa9605701948bd3f8b64526432e8e0a09680`.
For the new source use

```text
U=P_W+N_zero,    q:U→W,    q|N_zero=0,
K=ker q,        M=Hom_k(D0,K),
B=R square-zero-extended by M,
E=U(first)+V(second),
(u,v)theta=(theta pi(v),0),
G=R_inflated+Z+E,       Lambda=End_B(G).
```

Here N is the specified orthogonal cut T_w. Its precise cut is not
used in the obstruction below. The source agents' actual Hom theorem
gives a scalar common operator and, in first/second block order, the
complete scalar-zero endomorphism space

```text
F = [ alpha q    beta  ]
    [ gamma q    delta ],                               (2)

alpha:W→U,   beta:V→U,
gamma:W→Kbar,   delta:V→Kbar.
```

The supplied split-localness of End_B(E) identifies (2) with its
radical. The source list is basic, so old P0,P1,P2,Z and E are all
possible intermediate vertices in the radical-square calculation.

## 2. Actual second-block maps and their detecting functionals

Choose sections i_j:S2→Kbar and retractions p_j:Kbar→S2 for the
s−1 simple summands in (1), with p_i i_j=delta_ij. Let

```text
tau:V→S2
```

be the ordinary top quotient on its T_z summand, zero on P0+P2.
For each j define a B-endomorphism d_j of E by zero on U and by
i_j tau on V, with values in the second Kbar. This is an actual
B-map: its image is annihilated by M, and it kills the first action
image. Its scalar operator is zero, so d_j is radical.

For any scalar-zero endomorphism, its 22 block lands in Kbar. Define

```text
ell_j(F)=the coefficient of S2 in
          p_j F_22 restricted to the chosen T_z top.
```

This is a linear functional on rad End_B(E), with
ell_i(d_j)=delta_ij. We now prove it kills every product contributing
to e_E(rad Lambda)^2 e_E.

## 3. Products through E

For two maps of the form (2), their 22 block is

```text
gamma_1 q beta_2 + delta_1 delta_2.                       (3)
```

The second term is killed by p_j, since delta_2 lands in
Kbar⊂rad V, while p_j delta_1:V→S2 kills rad V.

For the first term, p_j gamma_1:W→S2 kills rad W. Restrict beta_2
to the selected T_z. Its component into P_W has radical image.
Indeed a map T_z→P0 or P1 cannot reach a projective top, since their
tops are at vertices zero and one; a map T_z→P2 cannot have a
nonzero top coefficient, since its defining z22(z) relation would
then have nonzero image. Thus every map T_z→an ordinary projective
has radical image. Applying q keeps the image inside rad W. The
remaining beta_2 component lands in N_zero and is killed by q.
Consequently p_j gamma_1 q beta_2 is also zero on the selected top.

We have proved ell_j vanishes on products of any two evaluator
radicals. This step requires neither stableHom(T_z,N) nor any
description of Hom(W,T_z). In particular making those spaces smaller
does not remove this second-block obstruction.

## 4. Products through the old vertices

For a factorization E→P_i→E, the second component of the map
P_i→E lands in Kbar. After p_j, its composite is an R-map
P_i→S2. Restricting the first map to T_z gives a map T_z→P_i
with radical image, as just proved. The composite is zero.

For a factorization through Z, the same composite contains a map
Z→S2. This is zero because a':Z1→Z2 is onto. Thus ell_j also
kills every old-projective or Z intermediate path. These exhaust
the supplied basic source list.

It follows that the independent maps d_j give independent nonzero
classes in

```text
e_E rad Lambda e_E / e_E(rad Lambda)^2 e_E.
```

In particular the evaluator vertex has at least s−1=296 actual
Gabriel loops in the full endomorphism algebra. They are not merely
loops in a quotient by the old objects.

## 5. Consequence and exact boundary

The evaluator simple is one-dimensional by supplied split-localness.
Igusa--Liu--Paquette's strong no-loop theorem therefore gives its
infinite projective dimension, and hence infinite global dimension
of Lambda. The established primary-source locator is Theorem 2.2
of arXiv:1103.5361v1, recorded with its precise scope in
`2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md`.

This closes the specified orthogonal-cut source even if its incoming
second-to-first stable identity has been removed and its Cartan
determinant is -1. The mechanism uses the retained nonprojective
T_z input, the unused simple direct summands of ker(V→D0), and the
fact that all nonzero q-components come from ordinary projectives.
It does not depend on the extension class defining W.

To change this particular obstruction, a successor must change that
kernel-socle/input interaction or provide an actual factorization of
the d_j through additional retained objects. The statement is not
asserted after adding such objects, changing the second quotient,
or allowing nonprojective summands on which q is nonzero.

Source provenance: frozen scratch SHA256 `587e081b76a3a251ea3c2f9deeddcc3be82e886b2f32f993cac13c920fafb005` before date, link, and record normalization.
