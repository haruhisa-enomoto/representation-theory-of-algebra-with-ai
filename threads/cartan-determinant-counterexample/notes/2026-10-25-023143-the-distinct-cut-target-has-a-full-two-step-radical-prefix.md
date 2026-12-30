# The cut-target carrier and a full prefix ending in rad P1

Date: 2026-10-25T02:31:43+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` identified the path-carrier pullback and
the need to include the retained S2 maps in its next approximation.
The coefficient cut and tower inputs are the constructing proofs linked
below. Status: `proved/agent` over Q; not independently audited or
owner-checked. No computation is used.

The result is an actual two-step projective prefix for the retained-S2
source. It does not import an evaluator-loop proof from the preceding
generator and does not assert a completed return from rad P1.

## 1. Current source and the orthogonal cut

Use the full-cut evaluator from
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`,
and retain the inflated terminal simple S2. Thus

```text
G+=R+Z+E+S2,       H=Hom_B(G+,-),
E/E M=W_m(first)+V(second),       V=P0+T_z+P2.
```

The current negative-unit parameter is `m=d-4`, as supplied by
`2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md`. The maps below are valid for
the same construction at every positive m.

The orthogonal target is `T_w=P2/kw22(w)`, where `w=ry`, `rx=0`, and
the actual reserved-entry construction gives

```text
Hom_R(Z,T_w)=k j_zeta + k j_r.                              (1)
```

Both maps are coefficient maps at vertices one and two. The first
lifts to P2. The second does not: its d product in P2 is w, which
vanishes only after taking the quotient. These are the supplied maps
in
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.

## 2. The full T_w cover and its literal kernel

Let `bar:P2->T_w` be the old projective quotient and define

```text
q_w:P2+Z->T_w,       q_w(p,z)=bar(p)+j_r(z).                 (2)
```

This is full for the actual G+. Old projective sources lift through
bar. The only extra Z class is j_r and is included. Every map
`E->T_w` factors through an old R-projective: its W_m component is
coefficient-valued and has a coefficient lift to P2, while its V
component uses the proved old-projective factorizations of
`T_z->T_w` and the two projective summands of V. Finally every
`S2->T_w` map has coefficient-terminal image and lifts through the
coefficient socle of P2. This proves fullness of (2).

Its ordinary and B-linear kernel has basis

```text
u=(r,-z_1) at vertex one,
v=(r,-z_2) at vertex two,
t=(w,0) at vertex two.
```

The only nonzero directed products are

```text
u a'=v,       u d=t,
```

and `u c=0`; the coefficient ideal acts zero. Denote this actual
module by

```text
Z_d=(0,k,k^2; a'=(1,0), c=0, d=(0,1)).                    (3)
```

It has a nonsplit sequence `0->S2_t->Z_d->Z->0`. In particular
`Hom_R(Z,Z_d)=0`, since the nonzero d product prevents a section.
Applying H to (2) gives

```text
0->H(Z_d)->H(P2)+H(Z)->H(T_w)->0.                           (4)
```

## 3. All maps from the current generator to Z_d

Old projective evaluation gives the column `(0,1,2)^tr`, and

```text
Hom_R(Z,Z_d)=0,       dim Hom_R(S2,Z_d)=2.                  (5)
```

For the evaluator use its actual inflated quotient. Every map
`A->Z_d` kills the coefficient row: A's vertex-zero row maps to zero,
and its a,a' transports force the remaining row images to vanish.
The two terminal heads c,d may independently map to either terminal
vector of Z_d. Thus `h(A,Z_d)=4`.

Every map `Y_m->Z_d` has arbitrary terminal-head images, giving
dimension 2m. The target is coefficient-annihilated, so these maps
kill both components of the tower pushout map alpha. They therefore
extend to W_m by zero on Q_A. The connecting map is zero, and

```text
h(W_m,Z_d)=2m+4.                                          (6)
```

All maps just described have terminal image. The same holds for
`V->Z_d`: P0 has no map, and the cut and uncut P2 summands each
give two terminal images. Hence

```text
h(V,Z_d)=4,
h(E,Z_d)=2m+8,                                            (7)
```

and every map in (7) factors through the retained S2. Therefore, in
order `(P0,P1,P2,Z,E,S2)`, the complete H dimension vector of Z_d is

```text
(0,1,2,0,2m+8,2).                                         (8)
```

The raw dimension in (7) is compatible with a smaller generating
set for maps from E to S2: it counts the full Hom space, not the
number of evaluator copies in a minimal relative approximation.

## 4. A full cover of Z_d and its actual kernel

Let `p:P1->Z_d` send the projective head to u. Let
`i_v,i_t:S2->Z_d` be the two terminal inclusions. The map

```text
q_d=(p,i_v,i_t):P1+S2^2->Z_d                               (9)
```

is full for G+. The ordinary P1 map is an epimorphism, so all old
projective maps lift. Equation (5) accounts for Z and S2, and every
evaluator map factors through the two retained S2 summands by (7).

Its kernel is literally rad P1. Write
`phi_a',phi_d:rad P1->S2` for the coefficients of the two directed
terminal vectors a',d. These are R-maps because all their radical
products are coefficient vectors, and every coefficient vector is
killed by the two functionals. Then

```text
rad P1 -> ker q_d,
r -> (r,-phi_a'(r),-phi_d(r))                              (10)
```

is an isomorphism, with inverse the P1 projection. Indeed a vector
in the kernel cannot have a P1 head component; once its P1 component
lies in the radical, its two S2 coordinates are uniquely determined.
All modules and maps here are inflated, so (10) is B-linear.

Combining (4) and (9)--(10) gives the full exact prefix

```text
0->H(rad P1)->H(P1)+H(S2)^2
  ->H(P2)+H(Z)->H(T_w)->0.                                (11)
```

Every displayed middle term is projective over End_B(G+), because its
representing module is retained. Minimality is not needed for (11).

## 5. The precise next obstruction to an ordinary cover

The ordinary projective cover of rad P1 is not automatically full
for this generator. The tower gives actual new head maps: send one
Y_m head to `a'-c` in rad P1, or to d, and all other heads to zero.
Both choices respect the tower relations, since

```text
(a'-c) f=0,       (a'-c) z=0,
d f=0,           d z=0.
```

They kill all coefficient fT rows, so kill both parts of alpha and
extend to W_m by zero on Q_A. Composing with the first quotient of E
gives actual `E->rad P1` maps with nonzero ordinary-head image.

These first-quotient maps do not factor through the old R-projectives:
every `W_m->P_i` has radical image, and a projective-to-radical map
then sends it into the radical of rad P1. They also do not factor
through the retained S2 or Z, whose maps to rad P1 have coefficient
image and no such directed head. Thus a new relative approximation
must account for them. The prefix (11) does not on its own close a
finite resolution or prove an infinite return.

Source provenance: frozen scratch SHA256 `d021f8fdccade1b1668ea2cbf9c1430da52dafdbc202339ab18dc2f50cb8175e` before date, link, and record normalization.
