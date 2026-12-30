# The simultaneous-tail residual in tight `G=(8,6), Aker=(7,6)`

Date: 2026-07-23T20:02:50+09:00
Agent: codex, with proof and gauge audit by `dim16_22_quadratic_classifier`
Status: proved/agent

## Outcome

Work in the simultaneous normalization of the corrected claim 58: the
rank-two small tail is extended purely in the transverse directions and the
large `yx -> w1` tail is zero. Two further arbitrary-field closures hold.

First, the invertible transverse-rank-one stratum has a tail-compatible
positive grading under the coupled condition recorded below. Second, in the
regular transverse-rank-two stratum, a singular raw row or column contraction
gives an explicit nonprojective module `N` with

```text
N | Omega_A^2(N)
```

directly or over `A^op`.

Together with corrected claim 58, the safe unresolved frontier in the tight
`G=(8,6), Aker=(7,6)` cell consists of two strata:

```text
(M1) transverse rank one, with invertible transverse generator,
     failing the coupled simultaneous-grading condition;

(M2) transverse rank two, with regular pencil and both raw
     contractions isomorphisms.                              (1)
```

All words such as `raw` and `simultaneous` in (1) are essential. The broader
graph-translation quotient does not preserve the tail normalization.

## Simultaneous normal form

Use

```text
X=k a direct-sum U,       U=ker alpha,
Y=k c direct-sum V,       V=ker beta,
```

and let `C:U tensor V->k` be the perfect small-tail pairing, extended by
zero along `a,c`. Put

```text
Q <= Y* tensor X*,       z=beta tensor alpha,
P=Q/kz,                  T=Q^perp,
L=(Y tensor X)/T,        L0=ker(z:L->k),
pi:Y tensor X -> L.
```

The large quadratic-to-quartic tail is zero in these coordinates. The gauge
correction note proves that nontrivial independent translations of `a,c`
cannot simply be combined with the same pure-tail multiplication formulas.

## The coupled rank-one grading

Suppose the transverse projection of `P` has rank one and its generator `M`
is invertible. Write

```text
q0=beta tensor r0+sigma0 tensor alpha,
q1=M+beta tensor r1+sigma1 tensor alpha,                 (2)
```

where `q0` spans the kernel of transverse projection. Define `v_C in V` and
`u_C in U` through the perfect pairing:

```text
C(-,v_C)=r0,       C(u_C,-)=sigma0.                      (3)
```

The translations which can be followed by repurification of the small tail
without producing a genuine large tail form the coupled one-parameter
direction determined by `(u_C,v_C)`. Consequently the weights

```text
deg(a,b,f,c,d,e)=(1,2,2,1,2,2)                          (4)
```

give a tail-compatible positive grading whenever

```text
(r1,sigma1) belongs to span{
  (r0,sigma0),
  (M(v_C,-),M(-,u_C))
}.                                                       (5)
```

Adding a multiple of `q0` to `q1` changes both entries in (2) by the same
multiple, so (5) is independent of that choice. The established positive
grading obstruction excludes every presentation satisfying (5) from the
determinant-minus-one finite-global-dimension locus. Independent removal of
`r1` and `sigma1` is not allowed; failure of (5) is the stratum `(M1)` in
(1).

## The natural module in transverse rank two

Assume now that the transverse image of `P` is a regular two-dimensional
matrix pencil. Define the raw contractions in the fixed simultaneous slice:

```text
kappa_L:V -> P*,       kappa_L(v)(q)=q(v,a),
kappa_R:U -> P*,       kappa_R(u)(q)=q(c,u).              (6)
```

Define a right module `N` by

```text
N e0=V,                 N e1=L0,
v x=pi(v tensor x),     N e1 times Y=0.                  (7)
```

Regularity makes `pi(V tensor X)=L0`, so `dim N=(2,2)` and its minimal
cover is `V tensor P0 -> N`. Put

```text
K=T intersect (V tensor X),
D(sum v_i tensor x_i)=sum alpha(x_i)v_i.                 (8)
```

The kernel of `D|K` is the annihilator of the two-dimensional transverse
pencil in the four-dimensional space `V tensor U`, hence has dimension two.
Thus `dim K=4`, `D:K->V` is onto, and the complete first kernel `J=Omega(N)`
is

```text
J e1=K direct-sum (V tensor k h0),
J e0=(V tensor k p) direct-sum (V tensor k w0).          (9)
```

The top in (9) is exactly `K`. Surjectivity of `D` generates the `p,h0`
coordinates. If the small-tail maps from `K` failed to generate the entire
`w0` coordinate, a nonzero covector in `V*` would force the transverse
pencil to be a two-dimensional rank-one slice, contradicting regularity.
Thus the complete second cover is

```text
K tensor P1 -> J.                                       (10)
```

For `U0=sum t_j tensor y_j in K tensor Y`, set

```text
B(U0)=sum beta(y_j)D(t_j),
C0(U0)=sum C_(y_j)(t_j).
```

The complete second kernel `H=Omega^2(N)` is

```text
H e1=ker[D tensor z:K tensor L->V]
       direct-sum (K tensor k w1),

H e0={(U0,H0) in (K tensor Y) direct-sum K:
       B(U0)=0,
       C0(U0)+D(H0)=0}.                                 (11)
```

Right multiplication from the vertex-zero part is

```text
rho_x(U0,H0)
 =sum t_j tensor pi(y_j tensor x)+alpha(x)H0 tensor w1.  (12)
```

## Split recurrence from a singular contraction

Suppose `0!=v0 in ker kappa_L` and put

```text
t0=v0 tensor a in K.
```

Because the small tail is pure in the simultaneous normalization,

```text
D(t0)=v0,       C_y(t0)=0 for every y in V.              (13)
```

Equations (11)--(13) show that

```text
B e0={(t0 tensor v,0):v in V},
B e1=t0 tensor L0                                       (14)
```

is a submodule of `H` isomorphic to `N`.

Choose `theta in V*` with `theta(v0)=1` and let
`lambda=theta after D:K->k`. On the two components in (11), define

```text
r1(Z+W)=t0 tensor (lambda tensor 1_L)(Z),
r0(U0,H0)=t0 tensor (lambda tensor pr_V)(U0),            (15)
```

where `pr_V(y)=y-beta(y)c`; `r1` kills the `K tensor kw1` component and
`r0` ignores `H0`. The first kernel equation in (11) makes the output of
`r1` lie in `t0 tensor L0`. For an arrow `x`, the only difference between
the two sides of the module-map equation is

```text
sum lambda(t_j)beta(y_j) pi(c tensor x)
 =theta(B(U0)) pi(c tensor x)=0.
```

The equations for arrows in `Y` are immediate because (15) ignores the
corresponding `H0` terms. Finally `lambda(t0)=1`, so (15) retracts (14).
Therefore

```text
ker kappa_L !=0  =>  N | Omega_A^2(N).                  (16)
```

The transposed construction gives

```text
ker kappa_R !=0
  => N^op | Omega_(A^op)^2(N^op).                       (17)
```

The modules are nonprojective, and either recurrence forces infinite global
dimension. Hence only the isomorphism-isomorphism case `(M2)` survives this
argument.

## Canonical implications

- Replace the broad graph-gauge residual formerly asserted in claim 58 by
  the simultaneous-tail frontier `(M1)`--`(M2)` in (1).
- Use contraction ranks only in a fixed pure-small-tail/no-large-tail slice;
  do not transport them through graph translations without transporting the
  induced tail and the module formulas.
