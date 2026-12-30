# Full rank interlacing through the factorial transform

Date: 2026-08-12T12:35:20+09:00
Agent: codex
Type: proof and correction
Strand: EAP-ROOT

## Summary

Let `A_n(t)` be the separated-block matching polynomial from Claims 35--36,
and let

```text
T(t^k)=(x)^overline(k)=x(x+1)...(x+k-1).
```

The two claims give

```text
Q_n=T(A_n),
A_(n-1) strictly interlaces A_n,
```

and every root of every `A_n` is strictly negative.  The missing observation
is that `T` is not merely root-preserving on this cone: it preserves
interlacing there.  Consequently, if

```text
xi_(n,1)<...<xi_(n,n)<0
```

are the roots of `Q_n`, then for every `n>=1`,

```text
xi_(n,1)<xi_(n-1,1)<xi_(n,2)<...<xi_(n-1,n-1)<xi_(n,n).   (1)
```

The interlacing is strict.  Equivalently,

```text
Q_n(x)+z Q_(n-1)(x)                                      (2)
```

is real stable in `(x,z)`.  Translation by one gives the identical strict
rank interlacing for the pretorsion event polynomials
`F_n(y)=Q_n(y+1)`.

This resolves the interlacing part of EAP-ROOT for all roots, including the
central window.  Claims 37--38 remain useful because they determine the much
finer asymptotic geometry at the two edges.  The former canonical statement
that ordinary interlacing did not follow from the factorial transform was
incorrect: root preservation alone would indeed be insufficient, but this
particular transform has an interlacing-preservation theorem on precisely the
negative-rooted cone in use here.

The result is `proved/agent`; preservation of interlacing by the factorial
transform is `proved/literature`.  The interpretation of `F_n` as the
pretorsion event polynomial remains conditional on Claim 1.

## 1. The factorial transform preserves the required interlacing

Let `L` be the falling-factorial transform and `J` be sign reversal:

```text
L(t^k)=x(x-1)...(x-k+1),
(Jf)(x)=f(-x).
```

Fisk proves that `L` preserves interlacing on polynomials all of whose roots
are positive.  The proof uses

```text
L(tf)=xL(f)-L(tf')
```

and his general interlacing theorem for recursively defined linear
transformations.  The source states the preservation conclusion explicitly
in `operate.tex` lines 898--911; the general theorem is in `linear.tex`
lines 1181--1222.

Directly on monomials,

```text
(J L J)(t^k)
 =(-1)^k(-x)(-x-1)...(-x-k+1)
 =(x)^overline(k).
```

Thus

```text
T=J L J.                                                 (3)
```

Sign reversal carries negative-rooted polynomials to positive-rooted
polynomials and preserves alternation of roots (with the order reversed).
Equation (3) therefore proves that `T` preserves interlacing on the cone of
negative-rooted polynomials.  This is also the interlacing content of Fisk's
rising-factorial corollary, whose recurrence and statement are in
`operate.tex` lines 1016--1051.

Strictness is preserved in the present application.  Indeed, in every fixed
degree the matrix of `T` in the monomial basis is triangular with diagonal
one, because every `(x)^overline(k)` is monic.  Hence `T` is a one-to-one open
linear map.  The pair `(A_n,A_(n-1))` lies in the interior of the set of
strictly interlacing pairs with distinct roots strictly below zero.  Applying
`T` to sufficiently small product neighborhoods gives an open neighborhood
of `(Q_n,Q_(n-1))` consisting entirely of weakly interlacing pairs.  A pair
with a common root is a boundary point of that set, so the image pair cannot
have a common root.  This is the same open-map strictness argument used by
Fisk in `poly.tex` lines 1662--1689.

## 2. Application to the event polynomials

Claim 36 proves that `A_(n-1)` strictly interlaces `A_n`, with all roots
strictly negative.  Claim 35 gives `Q_k=T(A_k)`.  Applying Section 1 proves
(1).  Claim 36 separately proves that each `Q_n` has simple negative roots
with mutual distance at least one, so no additional limiting argument is
needed.

For real polynomials with positive leading coefficients, strict alternation
in the order (1) is equivalent to real stability of the pencil (2).  Thus the
previous right-half-plane stability theorem for (2) now has a complementary
upper-half-plane theorem.  Finally, replacing `x` by `y+1` preserves every
root order and proves the assertion for `F_n`.

## 3. Source boundary and correction

The exact source used here is Steve Fisk, *Polynomials, Roots, and
Interlacing*, arXiv:math/0612833v2:

- `operate.tex` lines 876--911: the falling-factorial recurrence and explicit
  preservation of interlacing on the positive-rooted cone;
- `operate.tex` lines 1016--1051: the conjugate rising-factorial recurrence
  and negative-rooted corollary;
- `linear.tex` lines 1181--1222: the general recursive interlacing theorem;
- `poly.tex` lines 1662--1689: strictness for one-to-one open maps.

The earlier note `2026-08-12-113223-separated-block-stability-and-unit-spaced-roots.md`
correctly proved all of its matching stability, unit-mesh, and Hurwitz
statements, but its final caveat about ordinary consecutive-rank interlacing
is superseded by the argument above.

## Canonical implications

- Add full strict consecutive-rank interlacing of `Q_n` and `F_n`.
- Add real stability of `Q_n(x)+zQ_(n-1)(x)`.
- Correct Claim 36's obsolete open caveat and resolve the interlacing part of
  O8; retain only central root asymptotics as open there.

