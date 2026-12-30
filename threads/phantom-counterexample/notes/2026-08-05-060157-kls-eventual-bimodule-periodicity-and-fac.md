# KLS is eventually bimodule-periodic and satisfies FAC

Date: 2026-08-05T06:01:57+09:00
Agent: codex

## Status and conclusion

The results below are `proved/agent` from P13 and exact literature theorems.
For the original KLS algebra `A`, the regular bimodule has a first periodic
syzygy of exact period two.  If

```text
r=per.dim_(A^e)(A)<infinity
```

is its bimodule periodic dimension, then `A` is `(r,2)`-eventually periodic
and, on both module sides,

```text
Ext_A^i(M,N) ~= Ext_A^(i+2)(M,N)       for every i>r.   (1)
```

Consequently every eventually-zero finite Ext pair vanishes above the single
bound `r`.  Thus the exact KLS algebra satisfies the uniform Auslander
condition, both fixed-algebra sides of the Finitistic Auslander Conjecture,
and the Derived Delooping Level Conjecture.  These are positive target
decisions, not a campaign completion.

The word *eventually* is essential.  A periodic algebra means that the
regular bimodule itself is periodic from syzygy zero; such a finite-dimensional
algebra is selfinjective.  P7 proves that `A` is not selfinjective, so here
`r>0`.

## 1. The even Laurent class is a diagonal periodicity unit

P13 computes the Hochschild cohomology of the dg singularity category

```text
D_sg,dg(A) ~= Perf(P tensor C[t,t^-1]),       |t|=1.
```

In particular,

```text
z=1_P tensor t^2 in HH^2(D_sg,dg(A))          (2)
```

is invertible, with inverse `1_P tensor t^-2`.  Keller's canonical map

```text
Phi: HH_sg^*(A) -> HH^*(D_sg,dg(A))            (3)
```

is an isomorphism of graded algebras for a finite-dimensional algebra over
`C`: the semisimple quotient is separable, so the required bounded derived dg
category is smooth.  Therefore `Phi^-1(z)` is an invertible degree-two class
in

```text
HH_sg^*(A)=Hom_(D_sg(A^e))(A,A[*]),
```

the Tate--Hochschild cohomology ring of the regular bimodule.  Keller's and
Usui's left/right `A^e` conventions are interchanged, but the factor-swap
isomorphism `(A^e)^op~=A^e` carries the regular bimodule and the unit across.

The diagonal has infinite projective dimension.  Indeed, a finite
`A^e`-projective resolution of length `d`, tensored with any finite
one-sided `A`-module, would give it an `A`-projective resolution of length at
most `d`.  That would force `gldim(A)<infinity`, contrary to the nonzero KLS
singularity category.

Usui's Tate criterion now applies: an invertible positive-degree class for a
module of infinite projective dimension is equivalent, over an Artin algebra,
to eventual periodicity of its minimal resolution.  Applied to (2)--(3), it
gives a periodic diagonal syzygy whose period divides two.

The period cannot be one.  Tate--Hochschild cohomology is graded-commutative
over a field.  Over `C`, an odd homogeneous element `x` satisfies
`x^2=-x^2`, hence `x^2=0`, so it cannot be a unit.  Conversely, a
period-one diagonal syzygy would supply an invertible degree-one Tate class
by Usui's theorem.  Therefore the minimal period of the first periodic
diagonal syzygy is exactly two:

```text
Omega_(A^e)^(r+2)(A) ~= Omega_(A^e)^r(A).       (4)
```

This also explains why the categorical odd unit `t` did not by itself give
an ordinary diagonal period: `t` is not a graded-central Hochschild unit,
whereas `t^2` is.

## 2. Uniform module consequences

Usui proves that an `(r,p)`-eventually periodic diagonal induces, on both
stable module categories,

```text
Omega_A^(r+p) ~= Omega_A^r,
Omega_(A^op)^(r+p) ~= Omega_(A^op)^r.            (5)
```

Taking `p=2` and dimension shifting yields (1), and the same formula for
`A^op`.  If `Ext_A^i(M,N)=0` for all sufficiently large `i`, then for any
fixed `i>r`, repeated use of (1) carries it into the vanishing tail.  Hence

```text
Ext_A^i(M,N)=0 for every i>r.                    (6)
```

Wei's global Auslander bound is the least uniform cutoff for all finite
eventually-zero Ext pairs.  Equation (6) therefore gives

```text
gAb(A)<=r,             gAb(A^op)<=r.             (7)
```

For an Artin algebra the two global bounds agree by duality, and each bounds
the corresponding finitistic left and right Auslander bounds.  Thus

```text
flAb(A)<=r,            frAb(A)<=r.               (8)
```

In particular the fixed algebra `A` satisfies lFAC and rFAC.  This proves
nothing about the universal FAC assertion for all Artin algebras.

Usui's same stable-syzygy theorem also gives

```text
Findim(A)<=r,           Findim(A^op)<=r,          (9)
```

recovering P23's two-sided Big Finitistic Dimension conclusion with a
conceptual uniform bound.

Finally, (5) controls delooping.  For every finite module `M`,
`Omega_A^r(M)` is stably isomorphic, hence is a stable retract, of

```text
Omega_A^(r+2)(M)=Omega_A^(r+1)(Omega_A M).
```

Taking `N=Omega_A M` in the definition gives `dell_A(M)<=r`; the same holds
oppositely.  Since an algebra's delooping level is the supremum over its
finitely many simples, and `ddell<=dell`,

```text
ddell(A)<=dell(A)<=r,
ddell(A^op)<=dell(A^op)<=r.                       (10)
```

Thus neither the Delooping nor the Derived Delooping Level Conjecture can
fail on the original KLS algebra.

## 3. Sources and exact scope

- Keller, arXiv:1809.05121v10, `arxiv-source.tex` lines 280--288 and
  322--342: singular Hochschild definition and the canonical graded-algebra
  isomorphism under the smoothness hypothesis.
- Usui, arXiv:2110.06626v2, `manuscript.tex` lines 401--407, 555--593,
  622--683: graded commutativity, the invertible-class criterion, passage
  from stable to actual eventual periodicity, and the diagonal corollary.
- Usui, arXiv:2301.06242v3, `arXive_2024.tex` lines 1085--1099,
  1493--1509, 1557--1578, and 1600--1621: bimodule periodic dimension,
  two-sided syzygy periodicity, big finitistic bounds, and the eventual-Ext
  consequence.
- Wei, arXiv:0802.1085v3, `arxiv-source.tex` lines 328--380, 659--668,
  and 1087--1139: Auslander bounds, global bounds, and lFAC/rFAC.
- Guo, arXiv:2406.00253v2, `Submission_v3.tex` lines 119--125 and
  158--199: the named derived-delooping conjecture and the inequalities
  `ddell<=dell`.
- P13 supplies the exact class (2), its inverse, and the KLS-side
  Hochschild-cohomology computation.

The abstract argument proves that `r` is finite but does not calculate its
numerical value.  No numerical value is needed for (7)--(10).

## Canonical implications

- Record the original KLS algebra as `(r,2)`-eventually bimodule-periodic of
  exact eventual period two.
- Close FAC, Delooping, Derived Delooping, and the two-sided uniform
  Auslander condition for the exact original algebra.
- Do not transfer this diagonal theorem to the marked enlargements: P6
  identifies a local derived quotient, not their whole dg singularity
  categories or Tate--Hochschild rings.
- Do not call `A` a periodic algebra or infer a period-one diagonal from the
  one-periodic object category.

