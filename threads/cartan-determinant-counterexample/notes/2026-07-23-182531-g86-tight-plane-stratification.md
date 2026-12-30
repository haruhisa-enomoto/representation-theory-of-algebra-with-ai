# Tight-plane stratification in `G=(8,6), Aker=(7,6)`

Date: 2026-07-23T18:25:31+09:00
Agent: codex, with proof by `dim16_22_quadratic_classifier`
Status: proved/agent

> **Correction (2026-07-23T19:51:33+09:00).** The translation-based grading
> arguments in `Positive gradings` do not preserve the simultaneous
> pure-small-tail/no-large-tail normalization. The conclusions for
> transverse rank one with an invertible generator and for regular pencils
> with a vanishing graph *gauge class*, as well as the resulting exact
> residual, are withdrawn. The rank-zero functional and common-radical
> self-syzygy arguments remain valid. See
> [`2026-07-23-195133-g86-tight-plane-gauge-correction.md`](2026-07-23-195133-g86-tight-plane-gauge-correction.md).

## Outcome

Consider the tight residual type

```text
G=(8,6),       Aker=(7,6),       (r,s)=(1,1)
```

left by claim 55. Its three-dimensional large quadratic dual `Q` contains
the repeated rank-one tensor `z=beta tensor alpha`. The transverse rank

```text
m=rank[Q/kz -> V* tensor U*]
```

splits the plane into exact arbitrary-field strata:

```text
m=0:                         S1 | Omega_A^3(S1);
m=1, rank-one transverse:    N | Omega_A(N);
m=1, invertible transverse:  positive arrow grading;
m=2, singular pencil:        N | Omega(N), in A or A^op;
m=2, regular pencil with a zero row or column graph class:
                              positive arrow grading.
```

Here syzygies are written for right modules. A nonprojective module which
splits from one of its positive syzygies has infinite projective dimension;
finite-dimensional algebras have finite left global dimension exactly when
they have finite right global dimension.

Consequently the only remaining locus in this cell is

```text
m=2,
the transverse two-plane is a regular 2-by-2 matrix pencil,
both row and column translation-gauge classes are nonzero.          (R)
```

No algebraic closure or root extraction is used.

## Block invariant

Retain the repeated rank-one normal form

```text
X=k a direct-sum U,       U=ker alpha=<b,f>,
Y=k c direct-sum V,       V=ker beta=<d,e>,
```

and let the rank-two small quadratic-to-quartic tail be the perfect pairing

```text
C:U tensor V -> k.
```

Modulo `kz`, decompose

```text
(Y* tensor X*)/kz = R direct-sum C0 direct-sum M,
R=beta tensor U*,       C0=V* tensor alpha,
M=V* tensor U*.                                             (1)
```

Writing `P=Q/kz`, cubic tightness is exactly

```text
P intersect R=0,       P intersect C0=0.                    (2)
```

This makes the transverse rank `m` intrinsic. If `m=2`, the plane is the
graph over a two-plane `S<M` of maps

```text
r:S->U*,       c:S->V*.                                    (3)
```

Translations of `c` and `a` alter these maps by

```text
delta_R(v0)(H)=H(v0,-),
delta_C(u0)(H)=H(-,u0).                                    (4)
```

Thus the two quotient classes

```text
[r] in Hom(S,U*)/im(delta_R),
[c] in Hom(S,V*)/im(delta_C)                               (5)
```

are exact gauge invariants.

## The transverse-rank-zero split

For `m=0`, equations (1)--(2) make `P` the graph of an isomorphism

```text
gamma:U*->V*,
q_r=beta tensor r+gamma(r) tensor alpha.                   (6)
```

Put `T=Q^perp`, `L=(Y tensor X)/T`, and let

```text
D(t)=sum alpha(x_i)y_i       for t=sum y_i tensor x_i.
```

Every `t in T` has a unique form

```text
t=c tensor u+v tensor a+H,
H in V tensor U,       u=-gamma*(v),       D(t)=v.         (7)
```

The covectors `q_r` define a surjection `u_hat:L->U`; its restriction to
`L0=ker(z:L->k)` is an isomorphism. Define the perfect pairing

```text
B_gamma(gamma*(y),v)=C(gamma*(v),y).                       (8)
```

The complete third kernel from claim 55 has

```text
K3 e1=ker[D tensor z:T tensor L->V]
      direct-sum (T tensor k w1).
```

On it put

```text
Psi(t tensor ell)=B_gamma(u_hat(ell),D(t)),
Psi(T tensor w1)=0.                                       (9)
```

For a vertex-zero kernel vector `U0=sum t_j tensor y_j` and an arrow
`x in X`, the radical formula gives

```text
Psi(rho_x(U0,H))
 =B_gamma(x_bar,sum beta(y_j)D(t_j))
  +alpha(x) sum B_gamma(gamma*(ybar_j),D(t_j)).            (10)
```

The first kernel equation kills the first term. Equation (7), followed by
the second kernel equation and `beta(D(H))=0`, kills the second. Since `D`
is onto and `u_hat|L0` and `B_gamma` are nondegenerate, (9) is nonzero on a
socle vector `t tensor ell` with `ell in L0`. It therefore splits a copy of
`S1` from `Omega_A^3(S1)`.

## The common-radical self-syzygy

Suppose the transverse image has a common left radical: there is
`0!=y0 in V` with

```text
y0 tensor U <= T.                                        (11)
```

Choose `u0 in U` with `C(u0,y0)=1`. Define a right module `N` by

```text
N e0=<n,w>,       N e1=U^top direct-sum k h,

n x=alpha(x)h,       h y=beta(y)w,
u^top y=C(u,y)w,
```

all other arrow actions being zero. It has dimension vector `(2,3)` and
minimal cover

```text
F=P0 direct-sum (U tensor P1) -> N.                       (12)
```

For `K=ker(F->N)`, the full kernel is

```text
K e1=U direct-sum k h0 direct-sum (U tensor L)
     direct-sum (U tensor k w1),

K e0=k w0
 direct-sum {(s p,H) in k p direct-sum (U tensor Y):s+C(H)=0}
 direct-sum (U tensor k h1).                              (13)
```

Set

```text
ell0=pi(y0 tensor a),
g=p-u0 tensor y0,
h'=h0-u0 tensor ell0.                                    (14)
```

Then `g in K e0` and (11) gives

```text
g x=alpha(x)h',       h' y=beta(y)w0.                    (15)
```

Together with the first `U` summand in (13), the spaces

```text
B e0=<g,w0>,       B e1=U direct-sum k h'
```

form a copy of `N`. The projections

```text
r1(u+lambda h0+V_L+W_w1)=u+lambda h',
r0(s p+t w0+H_Y+H_h1)=s g+t w0                           (16)
```

are well defined on (13), are the identity on `B`, and satisfy

```text
r1(k0 x)=r0(k0)x,
r0(k1 y)=(C(u,y)+lambda beta(y))w0=r1(k1)y.               (17)
```

Thus `N | Omega_A(N)`. A common right radical gives the transposed
construction over `A^op`.

When `m=1` and the nonzero transverse matrix has rank one, (11) applies.
When `m=2` and every member of the transverse pencil is singular, two
independent rank-one `2 by 2` matrices have either a common left or a common
right radical: singularity of their sum forces dependence of one of their
two factor pairs. Hence (16)--(17) close every singular pencil over every
field, including `GF(2)`.

## Positive gradings

The remaining closed strata have the following homogeneous positive arrow
weights, in the order `(a,b,f,c,d,e)`.

For `m=0`, and for `m=1` after an invertible transverse generator has had
its row and column parts removed, use

```text
(1,2,2,1,2,2).                                           (18)
```

The row-column graph has weight three, every pure transverse term and the
small tail have weight four, and `acac` has weight four.

For `m=2`, if `[r]=0`, translate away the row part and use

```text
(1,1,1,1,3,3).                                           (19)
```

If `[c]=0`, use the mirror weights

```text
(1,3,3,1,1,1).                                           (20)
```

All large quadratic relations and the filtered small-tail relation are
homogeneous. The established positive-grading obstruction therefore
excludes these strata from determinant `-1` at finite global dimension.

## Exact residual and finite-field audit

In the residual (R), choose an invertible member of the regular transverse
pencil and use paired bases to make it the identity. Translations make its
graph generator pure. The second generator is then

```text
q_I=I,
q_A=A+beta tensor r+sigma tensor alpha,                   (21)
```

where

```text
I,A are linearly independent,
r in U* is nonzero,       sigma in V* is nonzero.         (22)
```

Replacing the pencil basis acts by `A |-> lambda A+mu I`; paired changes
of `U,V` give the remaining matrix-pencil equivalence. This is a covering
normal form over the original field. The factorization type of
`det(sI+tA)` and the positions of `r,sigma` are natural next invariants.

As a finite sanity audit, the existing exact `GF(2)` list of 154 tight
orbits splits as

```text
m=0: 3,       m=1: 30,       m=2: 121.
```

The structural arguments above close 105 representatives:

```text
m=0 split                                  3
m=1 invertible grading                    10
common-radical self-syzygy                48
regular m=2 with one zero gauge class     44
```

Exactly 49 representatives lie in (R). Six of those happen to have a
positive weight in their displayed presentations; the other 43 have neither
a positive diagonal arrow weight nor a recursive Saorin guard there. These
counts support the stratification but are not used to extend it beyond
`GF(2)`.

## Canonical implications

- Replace the tight `G=(8,6), Aker=(7,6)` cell by the exact regular-pencil
  residual (21)--(22).
- Remove every transverse-rank-zero or -one plane, every singular transverse
  pencil, and every regular pencil with a vanishing row or column gauge class
  over arbitrary fields.
- Keep both nonzero gauge classes and all factorization types of
  `det(sI+tA)` in the next attack.
