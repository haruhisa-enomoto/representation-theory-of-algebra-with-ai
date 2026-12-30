# Rank-one incidence reduction in `G=(7,6), Aker=(7,5)`

Date: 2026-07-23T18:02:51+09:00
Agent: codex; independently audited by `g43_cycle_audit`
Status: proved/agent

## Outcome

After claim 54 removes the rank-two middle tensor, the rank-one branch of
`G=(7,6), Aker=(7,5)` has four incidences according to whether its two
cubic outer factors align with the factor lines of the middle tensor. The
doubly aligned incidence is impossible by a pure minimal quartic
self-syzygy. Each mixed incidence is impossible by the split
relation-coordinate recurrence of claim 54, once in `A` and once in
`A^op`.

Only the doubly transverse incidence remains over either quadratic pencil

```text
P_A=<a*d*,b*e*+c*f*>,
P_B=<a*d*,a*f*+b*e*+c*d*>.                              (1)
```

The argument is over the original field, including characteristic two, and
does not assume that a universal cubic quotient equals its actual cubic
line.

## Rank-one setup

Normalize the middle tensor and small quadratic dual to

```text
L=a* tensor d*,       P=R^perp=<L,B> < X* tensor Y*.
```

The exact top tests give no common left or right radical for `P`. The
actual cubic and large-quartic dual tensors are

```text
h=L tensor alpha,
f=gamma tensor L,
Omega=gamma tensor L tensor alpha,                       (2)
```

for nonzero `alpha in X*`, `gamma in Y*`. The forced part of the large
quadratic dual three-plane is

```text
Q contains <d* tensor alpha, gamma tensor a*>.           (3)
```

Call `alpha` aligned if `alpha in k a*`, and call `gamma` aligned if
`gamma in k d*`.

## Doubly aligned incidence

If both are aligned, normalize `alpha=a*`, `gamma=d*`. After imposing all
quadratic and cubic relations, the actual cubic dual lines

```text
k(a*d*a*),       k(d*a*d*)
```

have the nonzero small-oriented tensor overlap

```text
k(a*d*a*d*).                                           (4)
```

The `G=(7,6)` profile has zero actual small quartic layer, so (4) must be
killed by a new pure minimal quartic relation. Its relation-top coefficient
is the surviving small cubic class `h`. Since every actual small quartic
product is zero, `hJ=0`; the relation-top vector is simultaneously top- and
socle-nonzero and splits `S0` from `Omega^2(S0)`. Hence this incidence has
infinite global dimension.

There is no hidden cubic-tightness premise. The quadratic and all minimal
cubic relations are imposed first, leaving precisely the two actual cubic
lines above; their degree-four quotient before new quartic relations is the
overlap (4).

## Mixed incidence with aligned `gamma`

Assume `gamma=d*` and `alpha` is transverse to `a*`. The forced subspace
in (3) is

```text
d* tensor <a*,alpha>.
```

Since `dim Q=3`, its left `Y*` support has dimension at most two. Choose

```text
0!=y0 in Y       with       Q(y0 tensor X)=0.            (5)
```

Then `y0 tensor X<=T=Q^perp` and `gamma(y0)=0`.

Put

```text
H={x in X:x tensor y0 in R}.
```

Because `L(-,y0)=0` and `P` has no common right radical, `B(-,y0)` is
nonzero. Thus `H=ker B(-,y0)` is a two-plane.

For the contraction

```text
D_gamma:R->X,       D_gamma(r)=(id_X tensor gamma)(r),
```

one has

```text
(im D_gamma)^perp={xi in X*:xi tensor gamma in P}.        (6)
```

The right side is exactly `k a*`. It contains that line because
`L=a* tensor gamma`; if it contained a second line, the two-plane `P`
would consist entirely of tensors with right factor `gamma`, contradicting
the no-common-right-radical test. Hence `im D_gamma` is another two-plane.

Choose

```text
0!=t in H intersect im D_gamma,
D_gamma(r)=t       with r in R,
s=t tensor y0 in R.                                      (7)
```

The two relations are independent because `D_gamma(r)=t!=0` while
`D_gamma(s)=gamma(y0)t=0`.

Let `z,w` generate the actual small cubic and large quartic layers, with

```text
y z=gamma(y)w.
```

For the large tail `tau:T->k`, (5) gives

```text
y0 x=tau(y0 tensor x)w.
```

Define `phi:rad(P0)->P0` on the arrow top by

```text
phi(x)=-tau(y0 tensor x)z
```

and kill `rad^2(P0)`. In the projective cover of
`Omega(rad(P0))`, put `phi` in the quadratic-relation coordinate `r`, the
natural radical inclusion in coordinate `s`, and zero in every other
coordinate. The images cancel componentwise:

```text
r phi(x)=-tau(y0 tensor x)t w,
s x=+tau(y0 tensor x)t w.
```

Projection to the `s` coordinate lands in `rad(P0)` by minimality and
retracts the inclusion. Therefore

```text
rad(P0) | Omega^2(rad(P0))=Omega^3(S0).                  (8)
```

This excludes the mixed incidence with aligned `gamma`.

## Opposite mixed incidence

If `alpha` is aligned and `gamma` is transverse, pass to `A^op`. Path
reversal transposes `L,P,Q`, exchanges `alpha` and `gamma`, and turns the
forced part of (3) into the preceding mixed type. Equation (8) over the
opposite algebra again forces infinite global dimension.

## Audit and remaining boundary

The independent audit checked that (4) gives a genuinely new minimal
quartic relation after the exact cubic quotients, that its cubic coefficient
is radical-killed, and that (6)--(8) have the correct relation-cover
orientation and retraction. It also checked the characteristic-two signs.

The only remaining rank-one data in this cell satisfy

```text
alpha notin k a*,       gamma notin k d*,                (9)
```

over one of the pencils (1), with an arbitrary three-plane `Q` containing
the two independent tensors in (3) and an arbitrary compatible nonzero tail
class on `T intersect (ker gamma tensor ker alpha)`.

## Canonical implications

- Remove the aligned and both mixed rank-one incidences from
  `G=(7,6), Aker=(7,5)`.
- Retain only the doubly transverse incidence over `P_A` and `P_B`.
