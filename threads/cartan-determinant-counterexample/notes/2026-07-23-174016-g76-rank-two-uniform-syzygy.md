# Uniform syzygy splitting in the rank-two `G76/A75` branch

Date: 2026-07-23T17:40:16+09:00
Agent: codex; independently audited by `g43_cycle_audit`
Status: proved/agent

## Outcome

In the arbitrary-field `G=(7,6), Aker=(7,5)` cell, the branch whose middle
tensor has rank two is impossible at finite global dimension. For the
vertex-zero simple `S0`,

```text
rad(P0)=Omega(S0) | Omega^3(S0).
```

The splitting is parameter-free and does not assume that either universal
cubic quotient, or a universal quartic overlap, already equals its actual
radical layer. Thus the cell reduces to the two rank-one pencil normal forms
recorded below.

## Tensor setup

Let `X,Y` be the three-dimensional arrow spaces. In this branch the exact
small quadratic kernel and its annihilator are

```text
R < X tensor Y,          P=R^perp=<L,B> < X* tensor Y*,
dim R=7,                 rank L=2.
```

Let `X_L<=X*` and `Y_L<=Y*` be the two-dimensional factor supports of `L`.
The actual cubic and large-quartic dual tensors have the forced forms

```text
h=L tensor alpha,
f=gamma tensor L,
Omega=gamma tensor L tensor alpha,                       (1)
```

where `alpha in X_L` and `gamma in Y_L` are nonzero. Choose

```text
0!=y0 in Y_L^perp <= Y.
```

The exact top test gives no common right radical for `P`. Hence
`B(-,y0)` is nonzero and

```text
H={x in X:x tensor y0 in R}=ker B(-,y0)                  (2)
```

is a two-plane.

Contract the exact quadratic relations against the quartic factor:

```text
D_gamma:R -> X,       D_gamma(r)=(id_X tensor gamma)(r).
```

Then `dim im D_gamma>=2`. Indeed,

```text
(im D_gamma)^perp={xi in X*:xi tensor gamma in P}.        (3)
```

If the right side of (3) had dimension at least two, the two-plane `P`
would consist entirely of tensors having right factor `gamma`. This is
impossible because `P` contains the rank-two tensor `L`.

The two subspaces `H` and `im D_gamma` of the three-space `X` therefore
meet nontrivially. Choose

```text
0!=t in H intersect im D_gamma,
D_gamma(r)=t       for some r in R.
```

Equation (2) supplies a second exact quadratic relation

```text
s=t tensor y0 in R.                                      (4)
```

These relations are independent: `D_gamma(r)=t!=0`, while
`D_gamma(s)=gamma(y0)t=0` because `gamma in Y_L`.

## Tail multiplication

Let `z` generate the actual small cubic layer and let `w` generate the
actual large quartic layer. Normalize them using (1), so

```text
y z=gamma(y)w       for every y in Y.                    (5)
```

For `Q=T^perp`, the rank-two formula is

```text
Q=(Y_L tensor k alpha)+(k gamma tensor X_L).
```

Both summands vanish on `y0 tensor X`; hence `y0 tensor X<=T`. If
`tau:T->k` is the large quadratic-to-quartic tail, then

```text
y0 x=tau(y0 tensor x)w       for every x in X.            (6)
```

## Split relation-coordinate map

Put

```text
M=rad(P0)=Omega(S0).
```

The arrows `X` are the top of `M`. Define an `A`-map `phi:M->P0` by

```text
phi(x)=-tau(y0 tensor x)z       for x in X,
phi(rad^2(P0))=0.                                      (7)
```

This is well-defined because the small quartic layer is zero in the `G76`
profile, so `zJ=0`.

The projective cover `P1 tensor X -> M` has one top relation generator for
each vector of the exact quadratic kernel `R`. Its kernel may also have top
generators from new minimal cubic or quartic relations; include their
projective covers as additional coordinates. Choose a basis of `R`
containing `r,s` from (4).

Define a map from `M` to this next projective cover by putting

```text
phi                  in the r coordinate,
the inclusion M->P0  in the s coordinate,
0                    in every other coordinate.          (8)
```

It lands in the cover kernel. It is enough to check a top arrow `x in X`.
Equations (5) and (7) give, in the `X`-indexed first cover,

```text
r phi(x)=-tau(y0 tensor x)D_gamma(r)w
        =-tau(y0 tensor x)t w,
```

while (4) and (6) give

```text
s x=t(y0 x)=tau(y0 tensor x)t w.
```

The two terms cancel over every field. Thus (8) defines

```text
Psi:M -> Omega^2(M)=Omega^3(S0).                          (9)
```

The intervening projective cover is minimal, so its kernel lies in the
radical of every projective coordinate. Projection of (9) to the `s`
coordinate therefore lands in `rad(P0)=M`. Its composite with `Psi` is the
identity because the `s` coordinate in (8) is the natural inclusion. Hence
`Psi` is a split monomorphism.

Since `M` is nonzero and is a direct summand of its second syzygy, it has
infinite projective dimension. The algebra cannot have finite global
dimension.

## Scope and audit

- Extra minimal cubic or quartic relations only add zero coordinates to
  (8); no universal-tightness premise is used.
- The tail may have any parameter or rank. No tail scalar is divided by.
- The cancellation uses literal additive inverses and is valid in
  characteristic two.
- An independent audit checked the right-module cover orientations,
  independence of `r,s`, componentwise cancellation, minimality, and the
  retraction.
- A targeted `GF(2)` QPA probe for
  `P=<ad+be,af+cd>`, `Q=<da,db,ea>`, and tail `ec+fb` constructed exactly
  the two-coordinate split map. This is corroboration, not a premise.

## Rank-one residual pencils

For clarity, the complementary tensor branch also has a short
arbitrary-field reduction. If `rank L=1`, normalize `L=ad` and write
`P=<L,B>`. Relative to the decompositions determined by the `a` and `d`
lines, write a matrix for `B` as

```text
B=[m  r]
  [c  N].
```

Replacing `B` by `B-mL` kills `m`. The exact top tests say that `P` has no
common left or right radical. Equivalently, the bottom two rows `[c N]` and
the right two columns `[r;N]` both have rank two. Hence `rank N` is one or
two.

If `rank N=2`, normalize `N` to the identity and use the allowed shears to
kill `r,c`. If `rank N=1`, normalize `N` to `diag(1,0)`; the two rank
conditions make the remaining entries of `r,c` nonzero, so scalings and
shears normalize them to one. This gives exactly

```text
P_A=<ad,be+cf>,
P_B=<ad,af+be+cd>.                                      (10)
```

The reduction only divides by entries already known to be nonzero and is
valid in every characteristic. The still-open data over either pencil are
nonzero `alpha in X*`, `gamma in Y*`, a three-plane `Q` containing

```text
<d tensor alpha, gamma tensor a>,
```

and a nonzero compatible tail class on
`T intersect (ker gamma tensor ker alpha)`. In particular, the aligned,
two mixed, and transverse incidences must all be retained.

## Canonical implications

- Remove the rank-two middle-tensor branch from the arbitrary-field
  `G=(7,6), Aker=(7,5)` frontier.
- Retain only its rank-one pencils
  `<ad,be+cf>` and `<ad,af+be+cd>`, with all four incidences of
  `(alpha,gamma)` and arbitrary compatible `Q` and tail class.
