# The common bridge factorization does not bound the number of Bocksteins

Date: 2026-08-09T22:29:48+09:00
Agent: codex
Type: proof and exact obstruction

## Statement

Retain the bounded one-loop setup and write

```text
p+f=1,       Gamma=fAf,       U=pAf,       V=fAp,
B=A/AfA~=k[z]/(z^d).
```

Choose a loop lift `a in p rad(A)p`. Since `z^d=0` in `B`, there are
`u_i in U` and `v_i in V`, for `1<=i<=m`, such that

```text
a^d=sum_i u_i v_i.                                      (1)
```

The right-module maps

```text
alpha:Gamma^m -> U,             alpha((g_i))=sum_i u_i g_i,
beta:U -> Gamma^m,              beta(u)=(v_i u)_i
```

satisfy

```text
alpha beta=L_(a^d),             beta alpha=H=(v_i u_j)_(i,j). (2)
```

The left-module factorization of right multiplication by `a^d` on `V`
has the same entries `v_i u_j`, with the transpose/opposite convention.
Every entry lies in `rad(Gamma)`, so both reverse-composite matrices belong
to the nilpotent ideals `M_m(rad(Gamma))` and
`M_m(rad(Gamma^op))`. This is the exact common ordinary Morita-context datum
behind the two first loop-relation null-factorizations.

Nevertheless, nilpotence of this common bridge matrix cannot bound the
number of higher Bocksteins along the infinite bridge resolution. There is a
three-column, vertically bounded-below double complex of finite free modules
over

```text
R=k[r,s]/(r^2,s^2)
```

whose every nonzero horizontal entry is the same square-zero element `r`,
but whose vertical-first spectral sequence has a `d_2` inducing an
isomorphism on `R/(r,s)`-tops in infinitely many vertical degrees.

Thus ordinary powers of the common reverse composite and repeated spectral
zigzags measure different things. A closing Extension argument must impose
an additional identity on the actual bridge resolutions; finite radical
nilpotence and simultaneous left/right factorization alone do not supply it.

## The common matrix factorization

The ideal `pAfAp` is the image of the multiplication map

```text
U tensor_Gamma V -> pAp.
```

Equation (1) therefore follows from the definition of the quotient `B`.
For `u in U`, associativity gives

```text
alpha beta(u)=sum_i u_i(v_i u)=a^d u,
```

and the `(i,j)` entry of `beta alpha` is `v_i u_j`, proving (2).

On the other side, put

```text
alpha_L:V -> Gamma^m,       alpha_L(v)=(v u_i)_i,
beta_L:Gamma^m -> V,        beta_L((g_i))=sum_i g_i v_i.
```

Then

```text
beta_L alpha_L(v)=v a^d,
```

and `alpha_L beta_L` is represented by the same products `v_i u_j` after
the standard row/column and opposite-ring conversion.

Because `p` and every primitive summand of `f` are distinct,

```text
U subset p rad(A)f,          V subset f rad(A)p.
```

Consequently

```text
v_i u_j in f rad(A)p rad(A)f subset rad(fAf).
```

The radical of the finite-dimensional algebra `Gamma` is nilpotent, hence
so is the matrix ideal `M_m(rad(Gamma))`. In particular the reverse
composite is a nilpotent matrix even though the maps `alpha` and `beta`
need not vanish.

On positive `Tor^Gamma(U,V)`, the action of `a^d` is zero precisely because
the first composite in (2) factors through the projective module
`Gamma^m`. The other composite `H` is what remains visible when a spectral
zigzag lifts through that projective factor. This identifies the finite
Morita-context input without asserting that every later prefix differential
is an ordinary power of `H`.

## Infinitely repeated square-zero Bocksteins

Let `K` be claim 37's double complex. It has columns `2,1,0`, vertical
support in degrees `0,1`, every nonzero horizontal entry equal to `r`, and
a second differential

```text
d_2:E^2_(2,0)(K) -> E^2_(0,1)(K)
```

which is an isomorphism on residue-field tops.

For `n>=0`, shift `K` upward by `2n` vertical degrees and form

```text
K_infinity=direct-sum_(n>=0) K[2n].                       (3)
```

The vertical supports of the summands in (3) are the disjoint pairs
`{2n,2n+1}`. Hence each bidegree of `K_infinity` is a finite free
`R`-module, the horizontal width remains three, and the vertical direction
is bounded below. Spectral sequences commute here with the degreewise finite
direct sum. Therefore for every `n>=0` the shifted copy supplies a `d_2`
which is an isomorphism on the top from vertical degree `2n` to degree
`2n+1`.

All these differentials use the same coefficient `r`, with `r^2=0`.
They do not compose as multiplication by `r^2`; each is a new lift through
the vertical differential in a different resolution degree. This is exactly
why nilpotence of `H` does not make the higher-operation ladder finite.

The complex (3) is an abstract locally finite spectral countermodel, not an
assertion that claim 36's full double-prefix complex is realized by it. Its
role is to isolate the extra theorem still required: one must use a
resolution-level compatibility special to `U=pAf`, `V=fAp`, and both actual
prefixes, beyond their common finite matrix factorization.

## Canonical implications

- The first left and right loop-relation factorizations share the bridge
  products `v_i u_j`, and their reverse composites are radical-nilpotent.
- This nilpotence does not bound the number of nonzero top Bocksteins in an
  infinite locally finite resolution.
- The surviving EC target is a compatibility theorem for the actual
  Morita-context resolutions, not an ordinary nilpotence statement about
  the first relation matrix.
