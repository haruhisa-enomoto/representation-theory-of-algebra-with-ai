# Filtered ambient rank defects control coordinate recurrence

Date: 2026-07-30T03:54:46+09:00

Agent: codex

Status: proved/agent

## Statement

Let `(A_x)` be a flat family of finite-dimensional filtered bound-quiver
algebras with common associated graded algebra `B`. Fix a coordinate module
`M=M_ell` as in Claim 57 and suppose that every fiber has a common-form
minimal presentation

```text
F_x:P_x -> Q_x,       ker(F_x)=Omega^2_(A_x)(M).
```

Give the spaces in Claim 57's ambient matrices compatible filtrations and
suppose their symbol maps are the corresponding homogeneous matrices:

```text
gr C_hat_x=C_hat_0,
gr D_hat_x=D_hat_0,
gr T_hat_x=T_hat_0.
```

Put

```text
c0=rank C_hat_0,       d0=rank D_hat_0,
t0=rank T_hat_0,       e0=t0-c0-d0,

delta_C(x)=rank C_hat_x-c0,
delta_D(x)=rank D_hat_x-d0.
```

If `e0>0`, then

```text
mult(M,Omega^2_(A_x)(M))
 >= e0-delta_C(x)-delta_D(x).
```

Consequently

```text
delta_C(x)+delta_D(x)<=e0-1
```

forces `M | Omega^2_(A_x)(M)` and hence
`pd_(A_x)(M)=infinity`.

If constant unit pivots reduce the two constraint matrices on a flat
coordinate chart to

```text
C_hat_x ~ I_(c0) direct sum S_C(x),
D_hat_x ~ I_(d0) direct sum S_D(x),
```

then `delta_C+delta_D=rank(S_C direct sum S_D)`. It is therefore enough
that every `e0`-minor of `S_C direct sum S_D` vanish on the flat locus.
Over a binary chart this becomes exact Boolean ideal membership after the
field equations are imposed.

## Proof of the defect inequality

For a filtered linear map between finite-dimensional filtered spaces,

```text
rank(gr f)<=rank(f).
```

Indeed, the image filtration has associated graded dimension equal to the
dimension of the image, while the image of `gr f` is a graded subspace of
that associated graded image. The common-symbol hypothesis gives

```text
rank T_hat_x>=t0.
```

Claim 57 gives the exact multiplicity formula

```text
mult(M,Omega^2(M))
 =rank T_hat_x-rank C_hat_x-rank D_hat_x.
```

Substitution proves the displayed lower bound. Constant unit pivots are
invertible row and column operations in every fiber, so their Schur
complements have ranks exactly `delta_C` and `delta_D`; the determinantal
form follows.

This argument does not assert that a homogeneous direct summand lifts. It
measures precisely how much the two constraint ranks are allowed to grow
before the homogeneous pairing excess can disappear.

## The fixed P9666 presentation

Use right modules. Let the arrow spaces be

```text
V:0->1,       W:1->0,
```

put `u=x0`, `a=x1`, and let `M` have dimension vector `(1,1)`, with `a`
acting as one and `u,W` acting as zero. Its projective cover is
`Q=e_0A -> M`. If `J=rad A`, then

```text
K=Omega(M)=uA+e_0J^2,
KJ=uJ+e_0J^3,

(K/KJ)_1=k u,
(K/KJ)_0=e_0J^2/(uJ+e_0J^3).
```

For the first certified P9666 homogeneous orbit,

```text
uW=span{x0y1,x0y2},       g=x1y0,
```

while for certified orbits 55, 56, and 70,

```text
uW=span{[x0y1]=[x1y0],[x0y2]},       g=x1y1.
```

In either case `g` complements `uW` in the three-dimensional quadratic
quotient. Filtered relation tails have degree greater than two, so this
calculation modulo `J^3` is unchanged on every flat completion. Nakayama's
lemma therefore gives the literal minimal presentation

```text
P=e_0A direct sum e_1A -> Q=e_0A,
F(b0,b1)=g b0+u b1,
ker F=Omega^2(M)
```

in every fiber.

## The common-symbol filtration

Use the radical filtration `F^r(e_iA)=e_iJ^r`. For a filtered space `E`,
write

```text
F^r(E<s>)=F^(r-s)E.
```

Give the presentation source and target the filtrations

```text
P=e_0A<2> direct sum e_1A<1>,       Q=e_0A.
```

Then `F` has filtered degree zero and its symbol is the homogeneous
presentation. On the flat locus its vertex ranks are constantly `(7,8)`,
so `F` is strict and `gr ker F=ker(gr F)`.

Give dual spaces the opposite filtration

```text
F^r(E^*)={lambda:lambda(F^(1-r)E)=0}.
```

Right multiplication by `X=P(a)`, `U=P(u)`, and `Y_j=P(w_j)` has degree
one, while `XY_j` and `Y_jX` have degree two. With
`m=dim ker(ell)` and `n=dim W`, use the following shifted domains and
target:

```text
E_C =
 Q_0^*
 direct sum (P_1^*<1>)^m
 direct sum (P_0^*<2>)^n,

Z =
 P_1^*<1>
 direct sum (Q_0^*)^m
 direct sum (Q_1^*<-1>)^n,

E_D =
 (P_0^*)^m
 direct sum (P_1^*<-1>)^n.
```

The ambient maps

```text
C_hat:E_C->P_0^*,

D_hat:Z->E_D,
D_hat(c,q_i,r_j)
 =((U_i c+F_0q_i)_i,(Y_jXc+F_1r_j)_j),

X_hat:Z->P_0^*,       X_hat(c,q_i,r_j)=Xc,

T_hat:E_C direct sum Z -> P_0^* direct sum E_D
```

all have filtered degree zero. Taking associated graded commutes with the
duals, shifts, sums, and compositions used here, so their symbols are
exactly Claim 57's ambient blocks for the homogeneous quotient. This proves
the common-symbol hypothesis on all four certified P9666 flat families.

## Exact relation to the certified families

For this P9666 presentation,

```text
dim P=(17,19),       dim Q=(8,9),
C_hat:17 by 95,      D_hat:93 by 63,
T_hat:110 by 158.
```

The first orbit has homogeneous ambient ranks `(14,47,63)`, hence
`e0=2`; its certified fibers have `delta_C=0` and `delta_D<=1`. Orbit 55
has homogeneous ambient ranks `(15,48,64)`, hence `e0=1`. Both defects
vanish on half of that flat family; on the other half the invariant
degree-six tail changes the ambient ranks to `(15,49,64)`, so
`delta_D=1`. Orbits 56 and 70 have homogeneous ambient ranks
`(16,48,65)`, hence `e0=1`, and both defects vanish throughout. Thus the
inequality recovers the first, orbit-56, and orbit-70 depth-two closures,
and is sharp on the orbit-55 split. The remaining orbit-55 fibers are
closed instead by the `x0`-coordinate module recurring at the third
syzygy. None of these arguments makes the false general inference from a
split associated graded module.

For a new P9666 homogeneous orbit the proposed exact screen is:

1. choose a coordinate line and verify the common minimal presentation;
2. compute the homogeneous excess `e0`;
3. remove homogeneous unit pivots from `C_hat,D_hat`;
4. test the `e0`-minors of `S_C direct sum S_D` on the exact flat locus.

For `e0=1` this asks only that both residual matrices vanish. For `e0=2`
or `3`, it asks for rank at most one or two. The construction supplies a
rigorous whole-family target, but it does not itself prove the required
minor identities for the other P9666 orbits.

## Canonical implications

- Add the filtered ambient rank-defect criterion to the prerequisite claim
  catalog.
- Replace the former open P9666 symbol-lifting question by the sharper open
  problem of proving small residual determinantal identities on its flat
  charts.
