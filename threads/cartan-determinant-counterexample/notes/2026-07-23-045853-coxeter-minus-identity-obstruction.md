# Coxeter `-I` does not exclude the symmetric rank-two frontiers

Date: 2026-07-23T04:58:53+09:00
Agent: codex
Status: proved/literature for the cited class statements; proved/agent for the target-matrix deductions

## Outcome

The proposed wholesale exclusion does **not** follow from the Coxeter
transformation.  The matrix calculation is correct, but it is too coarse:
every invertible symmetric Cartan matrix has Coxeter transformation `-I`,
irrespective of the sign of its determinant.  Happel's Fibonacci family gives
connected, nonsemisimple, two-simple algebras of finite global dimension with
symmetric Cartan matrix and hence Coxeter transformation `-I`.

What does survive is a useful conditional exclusion.  Over an algebraically
closed field, Ladkani's theorem says that a finite-dimensional piecewise
hereditary algebra with periodic Coxeter transformation has nonnegative Euler
form.  The two target Euler forms are indefinite.  Therefore neither target
can occur in that piecewise-hereditary class.  Ladkani also supplies
finite-global-dimension incidence algebras with
periodic Coxeter transformation and indefinite Euler form, so the piecewise
hereditary hypothesis cannot simply be dropped.

Thus dimensions 12 and 16 are **not removed**.  Any further exclusion must use
information beyond the numerical Coxeter action (and beyond its trace).

## 1. Exact matrix calculation and conventions

For the two symmetric candidates,

```text
C12 = [[2,3],[3,4]],       det(C12) = -1,
C16 = [[3,4],[4,5]],       det(C16) = -1.
```

With the repository convention `Chi=C^(-T)`, symmetry gives

```text
Chi12 = C12^(-1) = [[-4,3],[3,-2]],
Chi16 = C16^(-1) = [[-5,4],[4,-3]].
```

Both Euler forms have determinant `-1`, hence signature `(1,1)`; explicitly,

```text
q12(x,y) = -4x^2 + 6xy - 2y^2,
q16(x,y) = -5x^2 + 8xy - 3y^2,
```

and in both cases `q(1,1)=0` while `q(1,0)<0`.

Two common column-vector conventions write the Coxeter matrix as either
`-C^(-1) C^T` for a Cartan matrix or a transpose/conjugate variant such as
`-C^(-T) C`.  Equivalently, if `E` is the Euler matrix, Ladkani defines `Phi`
by

```text
<x,y> = -<y,Phi x>,        Phi = -E^(-1) E^T.
```

For symmetric `C` (and hence symmetric `E`) every such convention gives
`Phi=-I`.  Consequently no convention choice affects this audit.

The key loss of information is already visible algebraically:

```text
C symmetric and invertible  ==>  Phi(C)=-I,
```

so `Phi` cannot see whether `det C` is `+1` or `-1`, nor whether the Euler
form is positive definite or indefinite.

## 2. A connected finite-global-dimension counterexample to the proposed inference

Dieter Happel's algebras `A_n` have exactly two simple modules and
`gldim(A_n)=n`.  For even index `2m` with `m>=1`, his Cartan formula is

```text
C(A_{2m}) = [[F_{2m+1}, F_{2m}],
             [F_{2m},   F_{2m-1}]],
det C(A_n)=1.
```

In particular,

```text
C(A_2) = [[2,1],[1,1]],    gldim(A_2)=2,
C(A_4) = [[5,3],[3,2]],    gldim(A_4)=4.
```

Both matrices are symmetric, so both Coxeter transformations are `-I`.
The off-diagonal entries show that these basic two-simple algebras are
connected, and `C != I` shows that they are nonsemisimple.  Happel also
identifies `A_2` as the Auslander algebra of the dual numbers.  Thus even the
strengthened implication

```text
connected + nonsemisimple + two simples + finite gldim + Phi=-I
    ==> contradiction
```

is false.

Membrillo-Hernandez independently recalls `gldim(A_n)=n`, uses the symmetry of
the even Fibonacci Cartan/Euler forms explicitly, and proves that `A_n` is not
derived equivalent to a quasi-hereditary algebra for `n>=3`.  In particular,
the finite-global-dimension `A_4` example is not confined to the easiest
quasi-hereditary setting.

Exact locators:

- Happel, *A family of algebras with two simple modules and Fibonacci
  numbers*, Arch. Math. 57 (1991), 133--139:
  `references/derived/text/happel-two-simple-fibonacci-1991.txt`, lines 9--20
  (two simples, dimensions, setup), 29--34 (`A_2`), 49--68 (Cartan/Euler
  conventions), 100--135 (bound quivers and the Cartan/Fibonacci lemma), and
  216--223 (`gldim A_n=n`).
- F. H. Membrillo-Hernandez, *Quasi-hereditary algebras with two simple
  modules and Fibonacci numbers*, Comm. Algebra 22 (1994), 4499--4509:
  `references/derived/text/membrillohernandez-quasi-hereditary-two-simple-fibonacci.txt`,
  lines 34--58, 119--127, 315--341, and 353--361.

## 3. Why the Serre-functor lift fails

For finite global dimension, the Coxeter transformation is the action on
`K_0` of the Auslander--Reiten translation

```text
tau = S[-1],
```

where `S` is the Serre functor.  Since `[1]` acts as `-I` on `K_0`, the
identity `[tau]=-I` implies only

```text
[S]=I on K_0.
```

It does **not** imply `S ~= Id` as a functor.  Indeed, if `S ~= Id`, then on
the regular projective one would have

```text
DA = S(A) ~= A.
```

Hence `A` would be self-injective.  A finite-dimensional self-injective
algebra of finite global dimension is semisimple: any nonprojective module
has infinite projective dimension because syzygy is an autoequivalence of the
stable category.  This contradicts Happel's connected nonsemisimple `A_2` (or
`A_4`).  Therefore these examples have numerically trivial Serre action but a
nontrivial Serre functor.

So an exclusion would follow from the much stronger functorial assertion
`tau ~= [-1]` (equivalently `S ~= Id`), but `Phi=-I` supplies no such lift.

## 4. The Hochschild trace supplies no contradiction

Happel's trace theorem states, for a finite-dimensional algebra of finite
global dimension,

```text
sum_i (-1)^i dim_k HH^i(A) = -tr(Phi_A).
```

For either rank-two target, `Phi=-I_2`, hence the theorem says only

```text
chi(HH^*(A)) = 2.
```

There is no contradiction with connectedness: a connected algebra can have a
center of dimension greater than one, and higher Hochschild groups can
contribute with alternating signs.  The Happel examples have the same
rank-two Coxeter matrix and necessarily satisfy the same equality.  Thus the
trace formula forgets exactly the same determinant/signature information as
the Coxeter matrix itself.

Exact locator: Happel, *The trace of the Coxeter matrix and Hochschild
cohomology*, Linear Algebra Appl. 258 (1997), 169--177,
`references/derived/text/happel-trace-coxeter-hochschild.txt`, lines 49--95
(conventions) and 260--266 (Theorem 2.2).

## 5. What periodic-Coxeter theory does prove

Ladkani proves:

> If a finite-dimensional algebra over an algebraically closed field is
> piecewise hereditary and its Coxeter transformation is periodic, then its
> Euler form is nonnegative.

This is Theorem 3.4.  Since each target has `Phi=-I` but an indefinite Euler
form, a finite-global-dimension realization of either target would therefore
have to be **non-piecewise-hereditary**.

The qualification is essential.  Ladkani's incidence algebras of posets are
finite-dimensional and of finite global dimension.  Example 4.3 has
`Phi^6=I` but a vector `v` with `q(v)=-1`.  Example 4.4 has periodic Coxeter
matrix of order 12, an indefinite Euler form, and even an actual functorial
relation `tau^e ~= [d]` for some positive `d,e`.  Thus periodic numerical
action does not force nonnegativity outside the piecewise hereditary class,
even for triangular algebras; a fractional Serre/AR periodicity statement in
a higher power does not rescue that implication either.

Exact locator: S. Ladkani, *On the periodicity of Coxeter transformations and
the non-negativity of their Euler forms*, Linear Algebra Appl. 428 (2008),
742--753,
`references/derived/text/ladkani-periodicity-coxeter-nonnegative-euler.txt`,
lines 13--24 and 39--72 (scope and failure without piecewise heredity),
440--458 (Theorem 3.4), 466--481 (finite global dimension of incidence
algebras), and 564--589 (Examples 4.3--4.4).

## 6. Precise remaining obstruction

The conjunction still unaddressed is very specific:

```text
two simples + finite global dimension
+ symmetric unimodular Cartan matrix of determinant -1
```

Happel shows that symmetry and `Phi=-I` are compatible with finite global
dimension on the determinant-`+1` side.  Ladkani shows that periodicity and an
indefinite Euler form are compatible with finite global dimension outside the
piecewise hereditary class.  Neither result constructs the determinant-`-1`
rank-two conjunction; doing so would itself produce a Cartan-determinant
counterexample.

A valid wholesale exclusion would therefore require additional algebraic
input, for example a theorem ruling out **indefinite symmetric Euler forms in
rank two** for finite-global-dimension algebras, or a nonnumerical constraint
on the Serre bimodule.  No such theorem was found in the checked local catalog
or the targeted Benson papers.  It cannot be replaced by K0 periodicity,
Coxeter spectrum, Coxeter trace, or Happel's Hochschild Euler characteristic.

## Benson provenance

The local source catalog did not contain the needed older papers.  Following
the literature workflow, the Benson originals were used immediately and were
not modified:

- `[local literature archive: ha/happel/a-family-of-algebras-with-two-simple-modules-and-Fibonacci-numbers.pdf]`
  (SHA-256 `8c3584930c59979ff4eb2f624e43218ac5ba3d13c3a8635a55013736e9c01030`).
- `[local literature archive: ha/happel/the-trace-of-the-Coxeter-matrix-and-Hochschild-cohomology.pdf]`
  (SHA-256 `22f8cfa402dd408990c96b510ee772be5413489612fbcb09d8f7323ddadc9b92`).
- `[local literature archive: ma/membrillohernandez/quasi-hereditary-algebras-with-two-simple-modules-and-Fibonacci-numbers.pdf]`
  (SHA-256 `48164009f3b4abbefb21bc5789a36da06c30573b987d3ac0a0ec364d02dcd0eb`).
- `[local literature archive: la/ladkani/on-the-periodicity-of-Coxeter-transformations-and-the-non-negativity-of-their-Euler-forms.pdf]`
  (SHA-256 `26cc762b67b9f174dc452e99a0dc3f73766587869014550fc37eece5ef50d6be`).

The page-delimited derivatives and provenance metadata are under
`references/derived/text/` with slugs `happel-two-simple-fibonacci-1991`,
`happel-trace-coxeter-hochschild`,
`membrillohernandez-quasi-hereditary-two-simple-fibonacci`, and
`ladkani-periodicity-coxeter-nonnegative-euler`.

## Canonical implications

- Coxeter transformation `-I` is not an unconditional obstruction to finite global dimension, even for connected nonsemisimple two-simple algebras.
- Over an algebraically closed field, any finite-global-dimension realization of either symmetric rank-two target Cartan matrix must be non-piecewise-hereditary.
- The dimension-12 and dimension-16 target matrices remain in the campaign frontier.
