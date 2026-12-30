# A uniform recurrence in the tight rank-one both-tail branch

Date: 2026-07-23T19:29:16+09:00
Agent: codex, with proof by `dim16_22_seed_deformations`
Status: proved/agent

## Outcome

Consider the cubic-tight rank-one-small-tail branch of the dimension-sixteen
cell

```text
G=(8,6),       Aker=(7,5).
```

For every exact top-safe presentation in this branch, over every field and
with the nonzero large quadratic-to-quartic tail retained, there is a
nonprojective right module `M` such that

```text
M^(dim W) | Omega_A^2(M),       dim W>=2.                (1)
```

Thus this entire branch has infinite global dimension. The proof uses the
actual four-dimensional large quadratic image and does not require a grading,
an algebraic closure, or a finite-field orbit classification.

## Normal form and the two graph isomorphisms

Let

```text
X=<a,b,f>:0->1,       Y=<c,d,e>:1->0,
alpha=a*, gamma=b*,   beta=c*, delta=d*,
D=ker beta=<d,e>.
```

The normalized rank-one small tail has quadratic tensors

```text
B=alpha tensor beta,       C=gamma tensor delta.
```

Write the resulting small-corner basis and products as

```text
M_0=<z,w0>,       M_1=<a,b,h0>,
ac=z,             bd=w0,
za=h0,            h0 c=w0.                              (2)
```

Here `rad(P0)=M direct-sum kf`, because `fA=kf`; in particular `M` is a
nonprojective direct summand of the first simple syzygy.

The exact large flag is

```text
kz < Q < P < Y* tensor X*,       dim(Q,P)=(3,4).
```

Put

```text
Lhat=(Y tensor X)/P^perp,       Gamma:Y tensor X -> Lhat,
zeta=beta tensor alpha,         Lhat_0=ker(zeta:Lhat->k).
```

Thus `dim Lhat=4`; it includes the actual large tail rather than only the
graded quadratic image. If `w1` denotes the resulting large quartic vector,
then `zeta(w1)=0`. The two exact top-safety tests from claim 57 dualize to
isomorphisms

```text
F:Y -> Lhat_0,       F(y)=Gamma(y tensor f),
E:X -> Lhat_0,       E(x)=Gamma(e tensor x).             (3)
```

Both are load-bearing below: `E` proves completeness of the second cover,
whereas `F` solves the correction equations in the final split inclusion.

## The complete first and second kernels

Use the cover `P1^2 -> M` on the generators `a,b`. Put

```text
H=D direct-sum Y,
lambda(r,y)=beta(y),
iota(r,y)=(r-delta(y)h1,y),
s=(0,h1).
```

The complete first kernel `K=Omega(M)` is

```text
K_0=iota(H) direct-sum ks,
K_1=Lhat_0 direct-sum Lhat,                              (4)
```

with actions

```text
iota(r,y)x=(Gamma(r tensor x)-delta(y)alpha(x)w1,
             Gamma(y tensor x)),
s x=(0,alpha(x)w1),
(ell_0,ell)y=zeta(ell)beta(y)s.                          (5)
```

Its vertex-zero radical is `ks`, so the vertex-zero top is `H`. There is no
vertex-one top: `E` generates the first `Lhat_0` coordinate from
`iota(e,0)X`, while the second projection of `iota(0,Y)X` is all of `Lhat`
and its first-coordinate error can be cancelled in the already generated
`Lhat_0`. Hence the complete minimal second cover is

```text
P0 tensor H -> K,       e0 tensor h |-> iota(h).         (6)
```

Let `J=Omega^2(M)`. Its vertex-zero component is

```text
J_0=(z tensor ker lambda) direct-sum (w0 tensor H).      (7)
```

For the vertex-one component write an element as `(U,v)`, where
`U in H tensor X`, `v in H`, and decompose

```text
U_D=sum r_i tensor x_i,       U_Y=sum y_i tensor x_i,
kappa(U)=sum delta(y_i)alpha(x_i).
```

Then the complete kernel equations are

```text
Gamma(U_D)-kappa(U)w1=0,
Gamma(U_Y)+lambda(v)w1=0.                                (8)
```

In particular `dim J=(9,13)`. The actions needed below are

```text
(z tensor h+w0 tensor h')x=alpha(x)h0 tensor h,

(U,v)y=
 z tensor [beta(y)(1_H tensor alpha)(U)]
 +w0 tensor [delta(y)(1_H tensor gamma)(U)+beta(y)v].    (9)
```

## Correction space and split copies of `M`

Since `F` is an isomorphism, `F(D)` is a hyperplane in `Lhat_0`. Define

```text
phi=beta after F^(-1),       ker phi=F(D).
```

For `u=(r,y) in ker lambda`, put

```text
chi_a(u)=phi(delta(y)w1-Gamma(r tensor a)),
chi_b(u)=phi(Gamma(r tensor b)),
W=ker lambda intersect ker chi_a intersect ker chi_b.   (10)
```

The five-dimensional space `H` is cut by at most three linear equations,
so

```text
dim W>=2.                                                (11)
```

For `u in W`, the defining equations in (10) give unique `r_a,r_b in D`,
and (3) gives unique `y_a,y_b in Y`, satisfying

```text
F(r_a)=delta(y)w1-Gamma(r tensor a),
F(r_b)=-Gamma(r tensor b),
F(y_a)=-Gamma(y tensor a),
F(y_b)=-Gamma(y tensor b).
```

Set `sigma_a(u)=(r_a,y_a)` and `sigma_b(u)=(r_b,y_b)`. Equations (8)
then show that the following vectors lie in `J`:

```text
z     |-> z tensor u,
w0    |-> w0 tensor u,
a     |-> a tensor u+f tensor sigma_a(u),
b     |-> b tensor u+f tensor sigma_b(u),
h0    |-> h0 tensor u.                                  (12)
```

The products in (2), together with `fA=kf`, show directly that (12) defines
an `A`-homomorphism `i_u:M->J`.

Choose a basis `u_1,...,u_m` of `W` and extend its dual basis to functionals
`ell_1,...,ell_m in H*`. Contracting the `H` coordinate gives projective
maps `P0 tensor H -> P0`. Their restrictions to `J` land in `rad(P0)`.
Compose with the module projection

```text
rad(P0)=M direct-sum kf -> M.
```

The `f` corrections in (12) vanish under this projection, so the resulting
maps `pi_i:J->M` satisfy

```text
pi_i i_(u_j)=delta_ij 1_M.
```

This proves (1). Since `M` is nonprojective, it cannot have finite
projective dimension, and neither can the algebra have finite global
dimension.

## Canonical implications

- Remove the complete tight rank-one-small-tail branch from
  `G=(8,6), Aker=(7,5)` over arbitrary fields.
- In that both-tail cell, only the tight rank-two-small-tail branch with
  transverse ranks one and two remains after claims 57, 61, and this note.
