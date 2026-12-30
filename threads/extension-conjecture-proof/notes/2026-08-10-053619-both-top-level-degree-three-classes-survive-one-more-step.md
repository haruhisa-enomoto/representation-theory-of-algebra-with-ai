# Both top-level degree-three classes survive one more step

Date: 2026-08-10T05:36:19+09:00
Agent: codex
Type: finite-window propagation theorem

## Statement

Retain claim 53's arrow-level rank-one periodic excursion, now in the
minimal nonsplit `d=2` ladder of claim 49 and with arbitrary projective
multiplicity. Use arrows

```text
x:p->p,       m:p->1,       q=(q_1,...,q_c):p->2,
u:1->2,       v:2->p,       t_i:i->i,       h:2->1,
```

and suppose the following displayed relations are minimal:

```text
x^2=q lambda v,       xm=mt_1+qsh,       mu=0,
xq=qW,       uv=0,       t_1u=ut_2,
hu=0,       vx=t_2v.                                  (1)
```

Here `lambda` is unimodular and the Morita identities include

```text
W^2=lambda(vq),       W lambda v=lambda t_2v.          (2)
```

Then, over every field,

```text
dim_k Ext_A^3(S_p,S_p)>=2,
dim_k Ext_A^4(S_p,S_p)>=2.                             (3)
```

Claim 53 supplies the first inequality. The second is new: both of its
independent marked classes have successors, and no choice of the remaining
higher relations can cancel those successors in the fourth projective top.

## The second differential

Let the first-projective generators for `x,m,q` be `e_x,e_m,e_q`. Denote
the second-projective generators for the first four relations in (1) by

```text
X,       Y,       Z,       T=(T_1,...,T_c),             (4)
```

so that

```text
d_2(X)=e_xx-e_q lambda v,
d_2(Y)=e_xm-e_mt_1-e_qsh,
d_2(Z)=e_mu,
d_2(T)=e_xq-e_qW.                                     (5)
```

Claim 53's independent marked syzygies are

```text
alpha=Xx-(T lambda)v,       beta=Zv.                   (6)
```

Let `A_3,B_3` be their marked projective-cover generators, so
`d_3(A_3)=alpha` and `d_3(B_3)=beta`.

## Two complementary syzygies

There are also syzygies ending at vertex `2`:

```text
theta=Xq-TW,
delta=Yu+Zt_2.                                         (7)
```

Indeed, (2) gives

```text
d_2(theta)
 =e_x(xq-qW)+e_q(W^2-lambda(vq))=0.                   (8)
```

For the second element, (1) gives

```text
d_2(delta)
 =e_xmu-e_m(t_1u-ut_2)-e_qs(hu)=0.                    (9)
```

Choose lifts `C_3,D_3` in the third projective with

```text
d_3(C_3)=theta lambda,       d_3(D_3)=delta.           (10)
```

Such lifts exist because `d_3` is the projective cover of `ker(d_2)`.
They end at vertex `2`.

## The two fourth-degree returns

Define

```text
sigma_alpha=A_3x-C_3v,
sigma_beta =B_3x-D_3v.                                 (11)
```

For the first element, equations (2), (6), and (7) give

```text
d_3(sigma_alpha)
 =(Xx-(Tlambda)v)x-(Xq-TW)lambda v
 =X(x^2-q lambda v)+T(Wlambda v-lambda t_2v)=0.       (12)
```

For the second,

```text
d_3(sigma_beta)
 =Zvx-(Yu+Zt_2)v
 =Z(t_2v-t_2v)-Yuv=0.                                 (13)
```

Thus both elements lie in `ker(d_3)`.

They give independent nonzero classes in its top. Since `C_3,D_3` end at
vertex `2`, every coordinate they have in the marked summands `A_3pA` and
`B_3pA` lies in `pJ e_2`; multiplication by the return arrow `v` puts those
coordinates in `pJ^2p`. Modulo `J^2`, the two marked-coordinate vectors of
(11) are therefore

```text
(x,0),       (0,x).                                    (14)
```

Minimality gives `ker(d_3) subset P_3J`, and hence
`ker(d_3)J subset P_3J^2`. Equation (14) proves that neither class lies in
`ker(d_3)J` and that their classes there are independent. The fourth
projective consequently contains at least two copies of `pA`, proving the
second inequality in (3).

The left-module statement follows by passing to `A^op`.

## Boundary exposed

The doubled return from claim 53 is not a one-degree accident. One class
propagates through the matrix associativity syzygy `Xq-TW`; the other
propagates through the commuting periodic syzygy `Yu+Zt_2`. Both acquire a
fresh leading loop arrow in degree four.

At the next step, multiplying (11) by `x` produces residual terms involving
`Wlambda-lambda t_2` and `vq`. Those residuals vanish only after
multiplication by `v`; they are not themselves zero in the complementary
projective. Further propagation therefore requires the `r`-layer of the
periodic corner and cannot be obtained by repeating the two-line argument
above verbatim.

## Canonical implications

- Every unimodular arbitrary-multiplicity packet in the minimal nonsplit
  rank-one `d=2` ladder has at least two marked returns in both degrees
  three and four.
- The two successors use different identities: Morita associativity for
  the loop-square class and the corner commuting square for the periodic
  class.
- A bounded packet in this branch must absorb at least a two-dimensional
  marked window before degree five.
