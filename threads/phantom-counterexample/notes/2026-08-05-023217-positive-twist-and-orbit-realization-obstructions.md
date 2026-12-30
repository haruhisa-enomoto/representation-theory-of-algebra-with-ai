# Positive twists do not compile eventual self-Ext vanishing

Date: 2026-08-05T02:32:17+09:00
Agent: codex

## Status

The statements below are `proved/agent`.  They close the ample-line-bundle
version of the proposed selfinjective orbit compiler.  The obstruction has
two independent parts: the desired orbit formula itself forces infinitely
many positive self-extensions, and on the Krah surface the orbit cannot in
any case be induced by an admissible automorphism of the repetitive
category.

## 1. Positivity forces orbit returns

Let `X` be a smooth projective variety of dimension `d`, let `L` be ample,
and let `0 != E in Perf(X)`.  For every sufficiently large `a`, both `L^a`
and `L^a tensor omega_X` are globally generated.  Choose a point in the
support of a nonzero cohomology sheaf of `E` and a global section nonvanishing
there.  Multiplication by that section is nonzero after localization, so

```text
Hom_X(E,E tensor L^a) != 0,
Hom_X(E,E tensor L^a tensor omega_X) != 0.               (1)
```

Serre duality turns the second inequality into

```text
Ext_X^d(E,E tensor L^{-a}) != 0.                         (2)
```

Suppose an ordinary or dg orbit realization has, on the image `X_E`, the
covering formula

```text
Ext_B^n(X_E,X_E)
  ~= direct-sum_(m in Z) Hom_X(E,E tensor L^m[n+qm]).    (3)
```

If `q<0`, the term `m=a` from (1) contributes in degree `n=-qa`; if `q>0`,
the term `m=-a` from (2) contributes in degree `n=qa+d`.  These degrees are
arbitrarily large.  If `q=0`, (1) instead gives infinitely many nonzero
summands in degree zero, contradicting Hom-finiteness.  Thus no nonzero
perfect object in an ample orbit can produce eventual self-Ext vanishing.
Numerical invisibility of the object's class does not affect this argument.

The same point is a useful preliminary gate for weaker positivity.  A
semiample line bundle forces positive-direction returns whenever its induced
map is nonconstant on the support; the dual statement applies in the
negative direction.  This excludes the standard general-type phantom
surfaces whose relevant canonical or anticanonical powers are semiample on
the support.  The Krah ten-point blow-up avoids that blanket positivity
argument, but its explicit known phantom objects are already excluded by
P16.

## 2. What the dg orbit construction gives

Under a tilting equivalence `Perf(Gamma) ~= Perf(X)`, the functor

```text
F=(- tensor L)[q]
```

is represented by a two-sided tilting complex `P_L[q]`.  Keller's dg orbit
construction gives the finite-total-dimensional dg square-zero extension

```text
C_F = Gamma direct-sum P_L[q][-1]                        (4)
```

and identifies the triangulated hull with
`D^b(C_F)/Perf(C_F)`.  This is an exact dg compiler, but generally not an
ordinary algebra concentrated in degree zero, let alone an ordinary
selfinjective algebra.  Taking only the degree-zero endomorphism ring of an
orbit generator can discard the dg information: for a tilting bundle and
`|q|>d`, it can simply recover `Gamma`.

Tensoring by a non-torsion ample line bundle is also not a strict Morita
twist.  An algebra automorphism or invertible ordinary bimodule permutes the
finitely many simple classes and hence acts with finite order on `K_0`, while
tensoring by `L` acts rationally by multiplication with `exp(c_1(L))`, a
nontrivial unipotent transformation of infinite order.

Keller's construction and its square-zero model are in
arXiv:math/0503240v4, `arxiv-source.tex` lines 394--404, 473--552, and
673--714.  The gradability distinction between the raw orbit and its
triangulated hull is at lines 1587--1624 and 1680--1699.

## 3. Repetitive-orbit obstruction on the Krah surface

There is a stronger obstruction to replacing (4) by a standard ordinary
selfinjective repetitive orbit.  Let `Gamma` be connected and write the
objects of its repetitive category as `(m,i)`, with Nakayama translation
`nu_hat(m,i)=(m+1,i)`.  Every automorphism `g` commutes with the Nakayama
permutation and therefore has the form

```text
g(m,i)=(m+a_i,sigma(i)).                                 (5)
```

After a power killing the finite permutation `sigma`, connectedness and the
fact that repetitive morphisms join only equal or adjacent layers force all
layer displacements to agree.  Consequently there are `N>0`, an integer
`r`, and an object-fixing automorphism `h` such that

```text
g^N = nu_hat^r h.                                        (6)
```

Admissibility forces `r!=0`, while `h` acts trivially on `K_0`.  Under
Happel's equivalence, `nu_hat` induces `nu[1]`.  Hence, if the induced
autoequivalence were `(- tensor L)[q]`, comparison of the rank and
degree-two Chern-character terms would give the necessary condition

```text
N c_1(L) = r K_X in NS(X)_Q.                             (7)
```

For the Krah surface, `K_X^2=-1`, whereas an ample class has `L^2>0`.
Squaring (7) is impossible.  Thus no admissible automorphism of the standard
repetitive category realizes an ample-line-bundle orbit on this surface,
including a hypothetical exotic strictly positive automorphism.

The repetitive construction and covering formula are recorded in
Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4, source lines 437--470 and
1489--1498; the Happel shift convention is at lines 497--520.  Rickard's
derived-to-repetitive stable equivalence, which is weaker than an actual
automorphism of the repetitive category, is recalled in arXiv:1601.01390v1,
source lines 255--261.

## Canonical implications

- Close the ample-twist route to eventual self-Ext vanishing before any
  ordinary-realization work: its own orbit formula forces an infinite tail.
- Do not replace Keller's finite-dimensional dg square-zero extension by its
  degree-zero endomorphism algebra or call it an ordinary selfinjective
  realization.
- On the Krah surface, close every standard admissible repetitive lift of an
  ample twist by the numerical condition (7).
