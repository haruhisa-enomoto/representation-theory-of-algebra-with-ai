# Tail-corrected rank-zero split in the tight rank-two both-tail branch

Date: 2026-07-23T19:15:17+09:00
Agent: codex, independently audited by `dim16_22_quadratic_classifier`
Status: proved/agent

## Outcome

In the tight rank-two-small-tail branch of

```text
G=(8,6),       Aker=(7,5),       (r,s)=(1,1),
```

let

```text
m=rank[Q/kz -> V* tensor U*]
```

be the transverse rank of the large graded quadratic dual. If `m=0`, then,
with the arbitrary nonzero large quadratic-to-quartic tail retained,

```text
S1 | Omega_A^3(S1).                                     (1)
```

Thus the entire `m=0` stratum has infinite global dimension over every
field. The proof extends claim 58's small-tail-only functional by the exact
large-tail correction `tau tensor z`.

## Normal form

Write

```text
X=k a direct-sum U,       Y=k c direct-sum V,
alpha=a*,       beta=c*,       z=beta tensor alpha,
Q=(R1^gr)^perp,       T=Q^perp,       L=(Y tensor X)/T.
```

The small tail is the perfect pairing

```text
C:U tensor V->k.
```

The large actual quadratic dual is

```text
P=<Q,delta>,       tau=delta|T,
```

and multiplication is

```text
y x=pi(y tensor x)+delta(y,x)w1.                         (2)
```

When `m=0`, cubic tightness makes `Q/kz` the graph of an isomorphism

```text
gamma:U*->V*,
q_r=beta tensor r+gamma(r) tensor alpha.                 (3)
```

For `t=sum y_i tensor x_i in T`, put

```text
A(t)=sum alpha(x_i)y_i.
```

Every `t` has a unique block form

```text
t=c tensor u+v tensor a+H,
H in V tensor U,       u=-gamma*(v),       A(t)=v.       (4)
```

The covectors in (3) define `u_hat:L->U`; its restriction to
`L0=ker(z:L->k)` is an isomorphism. Define the perfect pairing

```text
B_gamma(gamma*(y),v)=C(gamma*(v),y).                     (5)
```

## Full third kernel and the corrected functional

Claim 57's tail-corrected cover calculation gives

```text
K3 e1=ker[A tensor z:T tensor L->V]
      direct-sum (T tensor k w1),

K3 e0={(U0,H) in (T tensor Y) direct-sum T:
       A_B(U0)=0,
       A_C^tau(U0)+A(H)=0}.                              (6)
```

For `U0=sum t_j tensor y_j`, choose `y_*` with `beta(y_*)=1` and write

```text
A_C^tau(U0)=
 sum_j [C_(y_j)(t_j)-tau(t_j)beta(y_j)y_*].              (7)
```

Since `s=1`, there is no extra projective-cover coordinate. Right
multiplication from (6)'s vertex-zero kernel is

```text
rho_x(U0,H)=
 sum_j t_j tensor pi(y_j tensor x)
 +[sum_j delta(y_j,x)t_j+alpha(x)H] tensor w1.           (8)
```

Define on `K3 e1`

```text
Psi(t tensor ell)=
 B_gamma(u_hat(ell),A(t))+tau(t)z(ell),
Psi(T tensor w1)=0.                                     (9)
```

The first term of (9), evaluated on the `T tensor L` part of (8), is

```text
B_gamma(x_bar,A_B(U0))+alpha(x)S,

S=sum_j B_gamma(gamma*(ybar_j),A(t_j)).                  (10)
```

The first kernel equation kills the first summand. Equation (4) gives

```text
beta(A_C(U0))=-S.                                       (11)
```

Applying `beta` to the second kernel equation in (6), using
`beta(A(H))=0`, yields

```text
S=-sum_j tau(t_j)beta(y_j).                              (12)
```

Meanwhile the correction in (9) contributes on (8)

```text
sum_j tau(t_j)z(pi(y_j tensor x))
=alpha(x)sum_j tau(t_j)beta(y_j).                        (13)
```

Equations (10), (12), and (13) cancel in every characteristic. The
large-tail contribution in (8) lies wholly in `T tensor w1` and is ignored.
Thus `Psi` annihilates the complete radical of `K3`.

Choose `t in T` and `ell in L0` with

```text
B_gamma(u_hat(ell),A(t))!=0.                             (14)
```

Such a pair exists because `A:T->V` is onto,
`u_hat|L0:L0->U` is an isomorphism, and `B_gamma` is perfect. The vector
`t tensor ell` lies in the `S1`-socle of `K3`. Since `z(ell)=0`, the tail
correction in (9) vanishes on this vector, so (14) is still its nonzero top
functional value. This splits the copy in (1).

The sign calculation, absence of extra cover coordinates, and treatment of
the full `w1` component were independently reconstructed.

## Canonical implications

- Remove transverse rank `m=0` from the tight rank-two-small-tail branch of
  `G=(8,6), Aker=(7,5)` over arbitrary fields.
- Retain only transverse ranks `m=1,2` in that rank-two branch, together with
  the separate tight rank-one-small-tail branch.
