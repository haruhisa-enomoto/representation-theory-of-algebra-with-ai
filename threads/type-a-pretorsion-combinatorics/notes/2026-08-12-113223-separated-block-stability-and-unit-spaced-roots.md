# Separated-block stability and unit-spaced pretorsion roots

Date: 2026-08-12T11:32:23+09:00
Agent: codex
Type: proof and literature synthesis
Strand: EAP-ROOT

## Summary

For `n>=0`, let `H_n` be the hypergraph on

```text
{a_1,...,a_n,b_1,...,b_n}
```

whose edges are the supports

```text
E_(I,J)={a_i:i in I} union {b_j:j in J},
```

where `I,J` are nonempty subsets of `[n]` satisfying `max I<=min J`.
Let `A_(n,k)` be the number of `k`-edge matchings of `H_n`, and put

```text
A_n(t)=sum_(k=0)^n A_(n,k)t^k.                         (1)
```

Claim 35 proves the rising-factorial identity

```text
Q_n(x)=sum_(k=0)^n A_(n,k)(x)^overline(k),             (2)
```

where `Q_n(x)=D_(n+1)(1,x-1,1)` and
`(x)^overline(k)=x(x+1)...(x+k-1)`.

The hidden matching polynomial has a full stability theorem:

```text
A_n(t) has n distinct negative roots, and
A_(n-1)(t) strictly interlaces A_n(t).                 (3)
```

A theorem of Fisk on the rising-factorial transform then gives

```text
Q_n(x) has n distinct negative roots,
and every two roots of Q_n are at distance at least 1. (4)
```

The same operator has a stronger complex Hurwitz-stability property.  It
implies that the consecutive-rank pencil

```text
Q_n(x)+zQ_(n-1)(x)                                    (4a)
```

is nonvanishing whenever `Re x>0` and `Re z>0`.  Equivalently,
`Q_n/Q_(n-1)` maps the open right half-plane into itself.

Consequently the pretorsion event polynomial

```text
F_n(y)=D_(n+1)(1,y,1)=Q_n(y+1)                         (5)
```

has `n` distinct roots, all strictly below `-1`, whose mutual distances are
at least one.  Thus the all-real-rootedness part of O8 is resolved, with a
unit-spacing strengthening.  Consecutive-rank interlacing of the polynomials
`Q_n` themselves remains open: (4a) is Hurwitz compatibility, which is
strictly weaker than ordinary alternation of their negative real roots.  In
contrast, (3) establishes ordinary strict interlacing for the hidden matching
polynomials.

The separated-block transfer and its stability proof are `proved/agent`.
The general stability-preserver theorem and the rising-factorial root-spacing
theorem are `proved/literature`.  The interpretation of `F_n` as the
pretorsion event polynomial remains conditional on Claim 1.

## 1. Open and closed separated blocks

Process the pairs `(a_i,b_i)` from left to right.  After processing the first
`i` pairs, allow two kinds of pairwise disjoint blocks:

- an open block contains a nonempty set of processed `a`-vertices and no
  `b`-vertex;
- a closed block contains both kinds of vertices and already satisfies the
  separation condition `max I<=min J`.

Unused vertices have weight one.  Give every open block weight `s` and every
closed block weight `t`, and denote the resulting polynomial by `R_i(s,t)`.
When `a_i` is processed, it may be unused, start a new open block, or join any
existing open block.  Hence this half-step is the operator

```text
U=1+s+s partial_s.                                     (6)
```

When `b_i` is processed, it may be unused, join any existing closed block, or
close any existing open block.  Hence the second half-step is

```text
V=1+t partial_t+t partial_s.                           (7)
```

It follows that

```text
R_0(s,t)=1,
R_i(s,t)=V U R_(i-1)(s,t).                             (8)
```

At the end, setting `s=0` discards configurations with an unclosed block.
Every remaining closed block is an edge of `H_n`, and every matching of
`H_n` has a unique history under this scan.  Therefore

```text
A_n(t)=R_n(0,t).                                       (9)
```

This proves the transfer combinatorially, without using the determinant or
D-permutation model.

## 2. Stability of the two half-step operators

Use upper-half-plane stability.  For dual variables `p,q`, the
transcendental symbols of (6)--(7) are

```text
barG_U(s,t;p,q)
 =(1+s-sp)exp(-sp-tq),

barG_V(s,t;p,q)
 =(1-t(p+q))exp(-sp-tq).                               (10)
```

The polynomial `1+s-sp` is stable: if it vanished with `s,p` in the upper
half-plane, then `p=1+1/s` would lie in the lower half-plane.  Likewise
`1-t(p+q)` is stable, since `p+q` lies in the upper half-plane whereas `1/t`
lies in the lower half-plane.  Finally,

```text
exp(-sp-tq)
 =lim_(N->infinity)(1-sp/N)^N(1-tq/N)^N
```

locally uniformly, and every approximant is stable.  Thus both symbols in
(10) belong to the real multivariate Laguerre--Polya class.

The transcendental-symbol classification of Borcea--Branden now says that
`U` and `V` preserve real stability.  Starting from `R_0=1`, equation (8)
therefore proves that every `R_n(s,t)` is real stable.  Real specialization
preserves stability or gives zero; (9) has constant term one, so it is not
zero.  Hence `A_n(t)` is real-rooted.  Its coefficients are nonnegative and
its constant term is one, so every root is strictly negative.

The exact literature boundary is Borcea--Branden, *The Lee--Yang and
Polya--Schur Programs. I. Linear Operators Preserving Stability*, Invent.
Math. 177 (2009), 541--569, arXiv:0809.0401v3.  The transcendental symbol and
real-preserver classification are in the TeX source lines 402--471; the
specialization closure used above is in lines 488--521.

## 3. Strict interlacing of the matching polynomials

Write the first two `s`-coefficients as

```text
R_m(s,t)=A_m(t)+s C_m(t)+O(s^2).                       (11)
```

The standard lowest-two-coefficient consequence of real stability gives

```text
C_m << A_m.                                            (12)
```

For completeness, this follows only from the closure operations already
used above: reverse `R_m` in `s`, differentiate all but one time in `s`,
reverse again, and positively rescale `s`.  The result is the stable linear
polynomial `A_m(t)+sC_m(t)`.  The multivariate Hermite--Biehler theorem then
gives (12).  In one variable, `C_m` interlaces `A_m`; at every simple root
`r` of `A_m`, the Wronskian sign in (12) gives

```text
C_m(r) A_m'(r)>=0.                                     (13)
```

Taking the constant term in `s` after one application of `VU` in (8) gives

```text
A_(m+1)(t)
 =(1+t)A_m(t)+t A_m'(t)+2t C_m(t).                    (14)
```

Suppose inductively that `A_m` has simple roots
`r_1<...<r_m<0`.  At such a root, (13)--(14) give

```text
A_(m+1)(r_i)=r_i(A_m'(r_i)+2C_m(r_i)),                 (15)
```

which is nonzero and has the sign opposite to `A_m'(r_i)`.  The values in
(15) alternate.  Together with `A_(m+1)(0)=1` and the monic leading term,
they force one root of `A_(m+1)` in each of

```text
(-infinity,r_1), (r_1,r_2), ..., (r_(m-1),r_m), (r_m,0).
```

This accounts for all `m+1` roots and proves both their simplicity and the
strict interlacing in (3), starting from `A_0=1` and `A_1=1+t`.

## 4. Rising-factorial transfer and the unit mesh

Fisk proves the following exact statement.  If

```text
B(t)=sum_k b_k t^k
```

has only negative real roots, then

```text
T(B)(x)=sum_k b_k (x)^overline(k)                      (16)
```

has only negative real roots and the distance between any two roots is at
least one.  In Fisk's notation this is the rising-factorial part of the
affine-transform corollary, followed by its coefficient restatement.

Apply (16) to `B=A_n`.  Equation (2) identifies the output with `Q_n`, so
(4) follows immediately.  Translation by one proves (5) and its asserted
root location and spacing.

The exact source is Steve Fisk, *Polynomials, Roots, and Interlacing*,
arXiv:math/0612833v2, `affine.tex` lines 1045--1065.  In particular, lines
1061--1065 state (16) directly in coefficient language.

## 5. Consecutive-rank Hurwitz compatibility

There is a genuine consecutive-rank statement which is stronger than merely
applying the root-spacing theorem separately.  Since `A_(n-1)` strictly
interlaces `A_n` and all their roots are negative, the quotient

```text
A_n(t)/A_(n-1)(t)
```

maps the open right half-plane into itself.  An elementary verification is
as follows.  Write the root magnitudes in alternating order

```text
0<alpha_1<beta_1<alpha_2<...<beta_(n-1)<alpha_n,
```

where the `-alpha_i` are the roots of `A_n` and the `-beta_i` those of
`A_(n-1)`.  For `Re t>0` and `Im t>0`, put
`theta(c)=arg(t+c)`.  Then

```text
theta(alpha_1)>theta(beta_1)>...>theta(beta_(n-1))
 >theta(alpha_n)>0.
```

The argument of `A_n(t)/A_(n-1)(t)` is the resulting alternating sum.  It is
positive when grouped as

```text
sum_(i<n)(theta(alpha_i)-theta(beta_i))+theta(alpha_n),
```

and is smaller than `theta(alpha_1)<pi/2` when grouped from the other end.
Complex conjugation handles `Im t<0`, and the positive real axis is
immediate.  Consequently

```text
A_n(t)+zA_(n-1)(t) != 0       if Re t>0 and Re z>0.    (17)
```

Fisk also proves that the operator

```text
T(t^k)=(x)^overline(k)
```

preserves complex Hurwitz-stable univariate polynomials.  Fix any `z` in the
open right half-plane and apply this theorem to the polynomial in `t` in
(17).  Linearity and (2) give

```text
T(A_n+zA_(n-1))=Q_n+zQ_(n-1),                         (18)
```

which proves (4a).  Since `Q_(n-1)` has no right-half-plane zero, (18) says
that `Q_n/Q_(n-1)` has nonnegative real part there; the minimum principle,
together with positivity on the positive real axis, makes the real part
strictly positive.

The exact complex Hurwitz-preserver statement is Fisk, `stable.tex` lines
1916--1936.  It is important not to confuse (18) with ordinary real-root
interlacing.  The same source explicitly distinguishes Hurwitz interlacing
from ordinary interlacing, and the rising-factorial operator does not preserve
arbitrary negative-parameter substitutions.  Thus (18) supplies a new
analytic constraint for O8 but does not by itself resolve it.

## 6. Numerical and probabilistic consequences

The first matching rows are

```text
A_0(t)=1,
A_1(t)=1+t,
A_2(t)=1+5t+t^2,
A_3(t)=1+17t+16t^2+t^3,
A_4(t)=1+49t+141t^2+42t^3+t^4.
```

The first off-constant entry has the closed form

```text
A_(n,1)=(n-1)2^n+1.                                   (17)
```

Both coefficient sequences `(A_(n,k))_k` and `([x^k]Q_n(x))_k` are now
Polya-frequency sequences of infinite order.  Thus all their Toeplitz minors
are nonnegative, and in particular they satisfy the full Newton inequalities,
not merely unimodality.  The same is true of the pretorsion event coefficients
because `F_n(y)` has only negative real roots and nonnegative coefficients.

The unit mesh in (4) is substantially stronger than ordinary real-rootedness:
the span from the largest to the smallest root of `Q_n` is at least `n-1`.
It also explains why the negative-integral evaluations in Claims 27--33 are
natural probes of the root geometry, although those evaluations alone saw
only a growing initial window.

No theorem here establishes that `Q_(n-1)` interlaces `Q_n`.  Computations are
consistent with that stronger statement.  Section 5 shows exactly what the
complex stability-preserver does transfer; ordinary alternating roots require
an additional argument beyond that Hurwitz-compatible pencil.

## Canonical implications

- Add the stable two-state transfer (6)--(9), real-rootedness, and strict
  consecutive interlacing (3) of the separated-block matching polynomials.
- Resolve real-rootedness in O8 and strengthen it to the unit-spacing theorem
  (4); add the consecutive-rank Hurwitz-compatible pencil (4a), while
  retaining ordinary consecutive-rank interlacing of `Q_n` as open.
- Record that the pretorsion event polynomial has simple roots below `-1`,
  pairwise at distance at least one, and that its coefficient row is PF of
  infinite order.
