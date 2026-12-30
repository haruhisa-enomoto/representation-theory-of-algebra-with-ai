# A tail-dependent recurrence in the graph-free singular both-tail branch

Date: 2026-07-23T21:08:37+09:00
Agent: codex, with proof by `dim16_22_seed_deformations`
Status: proved/agent

## Outcome

In the tight rank-two-small-tail branch of

```text
G=(8,6),       Aker=(7,5),
```

assume that the transverse large quadratic pencil is singular with a common
left radical and that both its row and column graph maps vanish. Retain an
arbitrary compatible nonzero large quadratic-to-quartic tail. Over every
field there is an explicit nonprojective right module `R` of dimension
`(3,2)` satisfying

```text
R | Omega_A^2(R).                                       (1)
```

The construction covers every rank of the two tail functionals occurring on
the common-radical slice, including zero, proportional nonzero, and
independent pairs. It uses no division and is valid in characteristic two.
The common-right-radical case follows over `A^op`.

## Normal form with the tail retained

Write

```text
X=k a direct-sum U,       U=<b,f>,
Y=k c direct-sum V,       V=<d,e>,
alpha=a*,                 beta=c*.
```

Let `C:U tensor V->k` be the perfect small-tail pairing. The small products
are

```text
x y=alpha(x)beta(y)z0+C(xbar,ybar)w0,
z0 x=alpha(x)h0,
h0 y=beta(y)w0.                                        (2)
```

Choose `lambda in V*` with `lambda(d)=1`, `lambda(e)=0`. The graph-free
common-left-radical graded plane is

```text
Q=k(beta tensor alpha)
  direct-sum {lambda tensor u*:u* in U*}.               (3)
```

Write the actual large dual as `P=Q+k Delta`. Modifying `Delta` by `Q`,
normalize

```text
Delta(c,a)=0,       Delta(d,u)=0 for u in U,
q(u)=Delta(c,u),    p(u)=Delta(e,u),
r=Delta(d,a),       s=Delta(e,a).                       (4)
```

With `L_U={ell_u:u in U}`, the actual large quadratic space is

```text
Lhat=k ell_z direct-sum L_U direct-sum k w1,
```

and all tail coordinates are retained in

```text
c a=ell_z,       d u=ell_u,
c u=q(u)w1,      e u=p(u)w1,
d a=r w1,        e a=s w1,                              (5)
ell y=zeta(ell)beta(y)h1,
h1 x=alpha(x)w1.
```

## The recurrent module

Define `R` by

```text
R e0=<r1,r2,r3>,       R e1=<s1,s2>,

r1 a=s1,               r3 a=s2,
r1 u=q(u)s2,           r2 u=p(u)s2,
s1 c=r3,                                                  (6)
```

with every other arrow action zero. It embeds in `rad(P1)` through

```text
r1 |->c,             s1 |->ell_z,
r2 |->e-s h1,        s2 |->w1,
r3 |->h1.                                                (7)
```

The complementary submodule is

```text
N e0=k(d-r h1),       N e1=L_U,
```

because `(d-rh1)a=0`, `(d-rh1)u=ell_u`, and `L_UY=0`. Hence

```text
rad(P1)=R direct-sum N.                                  (8)
```

Let `rho:rad(P1)->R` denote this projection. The top of `R` is `S0^2`, so
its complete minimal cover is `P0^2->R` on `r1,r2`. In its kernel put

```text
Z=z0_2,            W=w0_1,          W'=w0_2,
t=h0_2,            A=a_2,
B_u=u_1-q(u)h0_1,
E_u=u_2-p(u)h0_1.                                      (9)
```

Then the complete first kernel `K=Omega(R)` is

```text
K e0=kZ direct-sum kW direct-sum kW',
K e1=kt direct-sum kA direct-sum B(U) direct-sum E(U),  (10)
```

with nonzero actions

```text
Zx=alpha(x)t,             Ay=beta(y)Z,
ty=beta(y)W',
B_u y=[C(u,ybar)-q(u)beta(y)]W,
E_u y=C(u,ybar)W'-p(u)beta(y)W.                         (11)
```

Perfectness of `C` shows that all of `K e0` is radical; `(K e0)X=kt`.
Thus the full top is

```text
H=kA direct-sum B(U) direct-sum E(U),       dim H=5,
```

and the complete second cover is `P1 tensor H->K`.

## The complete second kernel and split copy

Let `J=Omega^2(R)`. Its vertex-one part is

```text
J e1=(ker zeta tensor kA)
      direct-sum (Lhat tensor B(U))
      direct-sum (Lhat tensor E(U)).                    (12)
```

A general vertex-zero cover vector can be written

```text
(y_A+t_Ah1) tensor A
+H_B+h1 tensor B(v_B)
+H_E+h1 tensor E(v_E).
```

It belongs to `J e0` exactly when

```text
beta(y_A)=0,
t_A+Cbar(H_E)=0,
Cbar(H_B)-(beta tensor q)(H_B)
          -(beta tensor p)(H_E)=0.                      (13)
```

These are the full kernel equations; in particular `dim J=(17,19)`.

Choose `0!=u0` in the one-dimensional kernel of `C(-,e):U->k`. The single
scalar equation

```text
lambda q(u0)+mu p(u0)=0                                 (14)
```

always has a nonzero solution `(lambda,mu)`. Put

```text
g=B_(lambda u0)+E_(mu u0) in H.
```

Then (11), (14), and `C(u0,e)=0` give

```text
g c=g e=g h1=0.                                        (15)
```

Therefore the copy of `R` displayed in (7), placed in the `g`-labelled
projective summand, lies in `J`:

```text
i(r1)=c tensor g,          i(s1)=ell_z tensor g,
i(r2)=(e-s h1) tensor g,  i(s2)=w1 tensor g,
i(r3)=h1 tensor g.                                      (16)
```

Choose `theta in H*` with `theta(g)=1`. Contracting the `H` coordinate gives
an `A`-map `P1 tensor H->P1`. By (12), its restriction to `J` lands in
`rad(P1)`. Composing with `rho` from (8) produces `pi:J->R`, and (16) gives

```text
pi i=1_R.
```

This proves (1). Since no projective has dimension vector `(3,2)`, `R` is
nonprojective and the algebra has infinite global dimension.

## Canonical implications

- Remove the graph-free common-left-radical singular branch of the tight
  rank-two-small-tail both-tail cell over arbitrary fields, for every large
  tail; remove its common-right-radical mirror by opposition.
- The present construction does not close a singular pencil with a nonzero
  row or column graph map. That is a genuine remaining boundary.
