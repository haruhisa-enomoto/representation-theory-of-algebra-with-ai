# The socle-cut evaluator: a full corrected attached-row cover

Date: 2026-10-25T01:33:12+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed the socle cut and identified its
nonlifting terminal map; /root/field_reductions constructed the strict
cut and evaluation action; /root/geometric_orientation owns basicness
and the Cartan calculation. Status: proved/agent over Q, not independently
audited or owner-checked. This note stops at the completed full cover and
its explicit kernel. No new finite-global-dimension claim is made.

The strict source input is
`2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md`,
SHA256 `a03b538434e6faf2670b078f01b2fcc4d1f3ec560a9ff21bdd9cbf9dc676b837`.
The actual Hom/basicness and nonunit calculation are in
`2026-10-25-013222-the-socle-cut-evaluator-is-indecomposable-and-has-a-nonunit-cartan-determinant.md`,
SHA256 `586820db1e03281eba00dc9728286b3ae82e08a86b0e9174411df631056fba41`.

Use the current encoded coefficient source and the modules in
`2026-10-25-012243-the-idempotent-repair-returns-its-attached-augmentation-row.md`. Thus the left terminal actions
are f,h, with f²=f, fh=h, hf=0, and

```text
A=J_f+kc+kd,     J_f=(fT,fT,fT),
Q=P0+P2_c+P2_d,
pi:Q→A,         (e0,e2_c,e2_d)↦(f,c,d),
L=ker pi,       R0=rad P0.
```

Write z=fy≠0. In particular hz=hf y=0. Denote by w_c(z) the
coefficient vector z22(z) in P2_c. It maps to z at vertex two of A.
The constructing strict-cut input gives

```text
Q_C=Q/k w_c(z)=P0+T_z+P2_d,
T_z=P2/k z22(z),       A_C=A/k z2,
0→L→Q_C→A_C→0.                                         (1)
```

The inclusion of L in (1) is injective because pi(w_c(z))=z2≠0.
It is the original ordinary module L, rather than a quotient of L.

Let D0=A/(J_f)_2 and let barpi:Q_C→D0 be the induced quotient.
With M=Hom_k(D0,L), B'=R square-zero-extended by M, the evaluator is

```text
E=Q_C(first)+Q_C(second),
(v,w) theta=(j_L theta(barpi(w)),0),                       (2)
```

where j_L:L→Q_C is (1). In particular

```text
E/EM=A_C(first)+Q_C(second).                              (3)
```

The source generator is G'=R_inflated+Z+E. Write H'=Hom_B'(G',-).

## 1. The unique new stable map to A

Define delta:T_z→A by sending its projective top to d. This is an
actual R-map: the defining cut relation acts by

```text
d z22(z)=hz=0.
```

It does not lift through pi:Q→A. A lift must have coefficient one on
the P2_d top, because the other projective summands cannot supply the
terminal d head. Multiplication by z then gives the nonzero vector
z22(z) in that P2_d summand, and no coefficient correction can cancel
it. Thus the cut relation is not killed by any proposed lift.

Every other component of Hom_B'(E,A) lifts through pi. Here are the
actual maps establishing this assertion. A map A_C→A corresponds,
after precomposing A→A_C, to an endomorphism of A killing z2. The
supplied endomorphism description is

```text
End_R(A)=k id_A + Hom_k(kc+kd,(fT)_2),
```

with square-zero second summand. Killing z2 forces the scalar to be
zero. Such a map kills J_f and sends c,d to arbitrary coefficient
vectors r,s in fT at vertex two. It lifts to P2_c by sending c,d
to z22(r),z22(s), respectively, and killing the coefficient row.

A map T_z→A sends its top to a vector
alpha c+beta d+r2, where r∈fT. Killing z forces alpha=0. Its
coefficient-output part lifts to P2_c by the map taking the top to
z22(r); the remaining part is beta delta. Maps from the two ordinary
projective summands P0,P2_d of Q_C lift by projectivity. Formula (3)
now proves that the new stable map space is exactly one-dimensional,
represented by delta on the second T_z summand. Finally old projective
sources lift, and every Z→A has coefficient-row image and lifts to
P2_c in the same way. In the present coefficient input this last Hom
space is zero, but its vanishing is not needed.

Extend delta by zero on the other summands of E. The result is B'-linear
because it factors the second quotient in (3). We have therefore
constructed a full right add(G') approximation

```text
q:Q+E→A,       q(q0,e)=pi(q0)+delta(e).                    (4)
```

In particular

```text
0→H'(K_cut)→H'(Q)+H'(E)→H'(A)→0,
K_cut=ker q,                                             (5)
```

is an exact projective presentation. Its fullness is new: the original
Q→A approximation alone is not full for this evaluator.

## 2. Exact pullback relation and module action

Let sigma:P2→Q be the identity into the P2_d summand and put

```text
ell_z=sigma(z22(z))∈L.
```

The part of the ordinary pullback involving Q and the second T_z is

```text
P={(q0,[p])∈Q+T_z : pi(q0)+delta([p])=0}
  ≅ (L+P2)/k(ell_z,z22(z)),                              (6)
```

where the map from the displayed quotient to the pullback is

```text
[ell,p] ↦ (ell−sigma(p),[p]).                             (7)
```

The relation in (6) has the indicated plus signs: when p=z22(z),
the first component of (7) vanishes precisely for ell=ell_z.

Consequently the full ordinary kernel has the exact presentation

```text
(K_cut)_R = Q_C(first)+P0(second)+P2_d(second)
            +(L+P2_c)/k(ell_z,z22(z)).                   (8)
```

This is not asserted to be a B'-direct sum in all its displayed
coordinates. Its action is specified without choosing a section of
T_z. For a representative with second coordinates
v0∈P0, vd∈P2_d and [p]∈T_z, define

```text
w=(v0,[p],vd)∈Q_C.
```

Its product with theta∈M is j_L theta(barpi(w)) in the first Q_C
coordinate and zero in all other coordinates of (8). The action is
well defined on (6), since barpi(z22(z) in the c-copy)=0. This gives
both the pullback relation and the full square-zero ideal action.

For comparison, the already constructed ordinary isomorphism is

```text
L≅R0+X+X_(1-f),
(r,eta,t)↦(r,−f nu(r)+t−h eta,eta).                      (9)
```

Here ell_z corresponds to (0,z22(z),0), since hz=0. Thus only the
X coordinate of (9) enters the new relation in (6). As an ordinary
R-module, that part may also be written

```text
(X+P2)/k(z22(z),z22(z)) ≅ P2+(X/kz22(z)),
[x,p]↦(p−x,[x]).                                        (10)
```

No B'-splitting is inferred from (10).

## 3. A literal inflated R0 summand

There is, however, one B'-splitting that follows immediately from
the exact coordinates. Projection of K_cut to the P0 component of
its old Q coordinate lands in R0. Indeed the vertex-zero image of
delta is contained in hI⊂fI, whereas the P0 top maps to the nonzero
augmentation class of f in J_f/X_f. Thus this top cannot occur in
the kernel equation.

This projection is B'-linear: products with M have only a first-E
coordinate in (2), hence have zero old-Q projection. Its section is
the graph

```text
R0→K_cut,
r↦((r,−f nu(r),0),0_E).                                 (11)
```

The section has zero ideal action, and (11) is in the kernel because
nu(r) lies in X on R0 and f²=f. Projection followed by (11) is the
identity on R0. Therefore

```text
K_cut ≅ R0_inflated + K_remainder
```

as actual B'-modules, with no naturality-only or dimension argument.
Applying H' preserves this direct sum in the projective kernel (5).

The new defect delta is genuine, but it modifies the X part of the
old cover kernel and leaves its R0 graph intact. No later R0 cover
or complete recurrence is asserted in this bounded note. The source
agent's independent constructing Cartan calculation gives a basic
five-object algebra of dimension 22920440 and determinant -636699;
that nonunit verdict already ends this specified negative-unit attempt.

Source provenance: frozen scratch SHA256 `2ae633c4a5c7564da34c0dd28102a0c8c5021c88806bc1c04ca9c30f2ab32494` before date, link, and record normalization.
