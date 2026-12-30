# Rational-curve and thickening formal-hull obstructions

Date: 2026-08-05T06:16:18+09:00
Agent: codex

## Status and conclusion

The two theorems below are `proved/agent`.  They close the two most natural
ways to move beyond P27 in the geometric Extension-conjecture search.

First, for every smooth rational curve `C` on the Krah--Mattoo surface with
`C^2>=-1`, projection kills the motion of `C` inside its linear system, but
the resulting nonnegative brick still has an infinite completed
Maurer--Cartan algebra by a uniform Golod--Shafarevich inequality.  This
includes every `(-1)`-curve at twist zero, every rational ruling fiber, every
line, and every smooth rational curve of larger self-intersection.

Second, replacing a `(-1)`-curve by a higher nonreduced thickening does not
produce a new brick: every natural projected block-line-bundle twist on
`mC`, `m>=2`, has at least two additional degree-zero endomorphisms.

## 1. A universal smooth-rational-curve calculation

Let `C` be a smooth rational curve with

```text
s=C^2>=-1,             h=(-F).C,
K=O_X(-C).
```

Since `-F` is ample, `h` is a positive integer.  Projection `P` to the
phantom kills `O_X`, so the divisor triangle gives

```text
P(O_C) ~= P(K)[1].                                      (1)
```

In particular, as `C` varies inside its complete linear system, the
projected structure sheaf remains the fixed object `P(K)[1]`.  The usual
reduced support-motion argument is therefore unavailable; this is a genuine
test of whether projection can create a finite obstructed hull.

### Reflected coordinates and moments

Put

```text
H'=-F,              E_i'=-D_i,              x_i=E_i'.C.
```

The reflected classes satisfy

```text
(H')^2=1,       (E_i')^2=-1,       K_X=3H'-sum_i E_i'.
```

Writing `C=hH'-sum_i x_iE_i'`, squaring and using adjunction
`K_X.C=-s-2` gives

```text
sum_i x_i=3h+s+2,             sum_i x_i^2=h^2-s.       (2)
```

The endpoint dimensions used below are nonnegative.  Indeed, for a proper
strict transform `C=dH-sum_i m_iE_i`, adjunction gives

```text
sum_i m_i=3d-s-2,
h=d+6s+12,                    x_i=m_i+2s+4.             (3)
```

Here `d>=1` and `m_i>=0`.  For an original exceptional divisor, take
`d=0`, one `m_i=-1`, and the rest zero.  Thus throughout the stated range

```text
h>=6,                         x_i>=1.                   (4)
```

### Endpoint cohomology

Use the block

```text
A=O(-2F), B=O(-F), C_i=O(-D_i), O=O_X.
```

For a nonterminal block line bundle `L`, set

```text
y=L.C,              w=dim Ext_X^2(L,O_X).
```

The three cases are

```text
(y,w)=(2h,6) for A,       (h,3) for B,
(y,w)=(x_i,1) for C_i.                                  (5)
```

Block semiorthogonality gives

```text
RΓ(L)=0,                      RΓ(L^-1)=C^w[-2].         (6)
```

The restriction sequence for `L(C)` and (4)--(6) give

```text
RHom_X(K,L)=RΓ(L(C))=C^(y+s+1)[0].                     (7)
```

Likewise, from

```text
0 -> L^-1(-C) -> L^-1 -> L^-1|_C -> 0
```

and `L^-1|_C=O_P1(-y)`, one gets

```text
RHom_X(L,K)=RΓ(L^-1(-C))=C^(y-1+w)[-2].               (8)
```

Finally `RΓ(O(-C))=0`, by the divisor sequence and
`H^1(O_X)=H^2(O_X)=H^1(O_C)=0`.  Thus the reverse endpoint at the terminal
vertex `O` contributes nothing.

### Degeneration and exact self-Ext vector

Every contributing path with `ell` nonterminal vertices has endpoint
degrees zero and two and `ell-1` internal degree-two arrows.  It lies at

```text
E_1^(-ell,2ell)
```

in Mattoo's projection spectral sequence and contributes to total degree
`ell`.  No differential connects two such positions or one to the ambient
scalar at `(0,0)`.  The sequence degenerates.  Hence `P(K)` is nonzero, is a
brick, has no negative self-Homs, and has self-Ext only in degrees
`0,...,3`.

Put `e_j=dim Ext^j(P(K),P(K))`.  The one-vertex paths, the weighted arrows
`A->B`, `A->C_i`, `B->C_i`, and the paths `A->B->C_i`, together with (2),
give

```text
e_1=6h^2+6hs+18h+s^2+9s+9,
e_2=42h^2+36hs+60h+7s^2+27s+20,
e_3=6(2h+s+1)(3h+s+2).                                (9)
```

There are no longer paths ending at a contributing vertex.  As a check,
`1-e_1+e_2-e_3=0`, as required by `K_0(P)=0`.

Set `u=h-1>=0` and `v=s+1>=0`.  Direct expansion gives

```text
e_1^2-4e_2 =
 36u^4+72u^3v+288u^3
+48u^2v^2+444u^2v+636u^2
+12uv^3+204uv^2+708uv+480u
+v^4+26v^3+179v^2+298v+97.                           (10)
```

Every coefficient is positive or zero and the constant is positive, so

```text
4e_2<e_1^2                                                    (11)
```

uniformly.  P21's complete Golod--Shafarevich theorem makes the completed
Maurer--Cartan algebra of `P(K)` infinite-dimensional.

Three calibrations illustrate the scope:

```text
(h,s)=(6,-1):  (1,289,1656,1368)    original exceptional divisor;
(h,s)=(13,0):  (1,1257,7898,6642)   ruling fiber H-E_1;
(h,s)=(19,1):  (1,2641,17040,14400) line in P^2 avoiding the points.
```

The first agrees with P27.  The latter two were also checked independently
by generic finite-field interpolation, but (2)--(10) supersede those ranks
and make no computation load-bearing.

## 2. Higher `(-1)`-curve thickenings are not bricks

Let `C` now be any `(-1)`-curve, let `L` be any of the thirteen block line
bundles, let `m>=2`, and put

```text
K_m=L(-mC).
```

The multiples of `C` are fixed and

```text
h^0(O(mC))=1.                                           (12)
```

Moreover `h^0(O(-mC))=0` and `h^2(O(-mC))=0`.  For the latter, Serre
duality gives `h^0(O(K_X+mC))`; if this divisor were effective, its negative
intersection with `C` would force `C` as a component repeatedly and
eventually make `K_X` effective, contradicting `p_g(X)=0`.  Riemann--Roch
therefore gives

```text
h^1(O(-mC))=N_m=m(m+1)/2-1.                            (13)
```

At the vertex `L`, the one-vertex projection term contains

```text
Hom_X^0(K_m,L) tensor Ext_X^1(L,K_m)
 =H^0(O(mC)) tensor H^1(O(-mC))
 =C^(N_m)                                                     (14)
```

at `E_1^(-1,1)`, hence in total degree zero.  It survives every
differential:

- its outgoing `d_1` lands in
  `E_1^(0,1)=Ext_X^1(K_m,K_m)=H^1(O_X)=0`;
- `E_1^(-2,1)=0`, since a two-vertex path already has an internal
  degree-two arrow;
- an incoming `d_r`, `r>=2`, would start in `E_r^(-1-r,r)`, while every
  path there has `r` internal degree-two arrows and vertical degree at least
  `2r>r`;
- every higher outgoing target has positive column and is absent.

The ambient scalar at `(0,0)` also survives, so

```text
dim End(P(K_m))>=1+N_m>=3.                              (15)
```

Thus `P(K_m)` is not a brick.  Since `P(L)=0`, the restriction triangle
also identifies

```text
P(L|_(mC)) ~= P(L(-mC))[1].                            (16)
```

No natural block-line-bundle object on a nonreduced higher `(-1)`-curve
thickening can therefore be the positive derived endomorphism object of an
ordinary simple.

## Sources

- Mattoo, arXiv:2510.26107v1,
  `Arxiv-10.29.25-Submission.tex` lines 101--154 and 251--297: the reflected
  collection, internal weighted graph, projection complex, and spectral
  sequence.
- Mattoo, same source, lines 653--674: ampleness of `-F`.
- P21 supplies the complete Golod--Shafarevich formal-hull criterion.
- P27 supplies the original exceptional-divisor calibration.

## Canonical implications

- Close `P(O_C)` for every smooth rational curve with `C^2>=-1`, even when
  projection annihilates all motion of the reduced support.
- Close natural higher `(-1)`-curve thickenings before the formal-hull gate:
  they are not bricks.
- A surviving geometric Extension candidate must leave reduced rational
  divisor sheaves, their block twists on rigid thickenings, and the full
  `(-1)`-curve line-bundle family of P27.

