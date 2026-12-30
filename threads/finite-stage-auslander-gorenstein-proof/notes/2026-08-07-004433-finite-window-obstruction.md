# The finite Gorenstein window does not close the high-grade sector

Date: 2026-08-07T00:44:33+09:00
Agent: codex

## Scope

This note records why the current finite-grade, Auslander--Reiten-map, and
dual-finitistic-witness routes do not presently prove `FSAGC_all`.  It is an
obstruction to these routes, not a disproof of the conjecture.

Write `n=4s-2`, and use finitely generated right modules.  For a simple module
`S`, let `I(S)` be its injective envelope and

```text
grade(S)=inf{i>=0 | Ext_A^i(S,A) != 0}.
```

## Exact finite-stage information

Shen's Serre-type criterion for an Artin algebra says that `A` is
`n`-Gorenstein if and only if

```text
grade(S) >= min{n, pd I(S)}
```

for every simple right module `S`; equivalently,

```text
pd I(S) = grade(S)
```

for every simple `S` with `grade(S)<n`.  See Dawei Shen,
*A Serre-type criterion for n-Gorenstein rings and its application to
Nakayama algebras*, arXiv:2607.17497v1, source lines 601--630 and 641--712,
especially lines 673--675 and 691--712.

Consequently, the finite hypothesis controls exactly the low-grade simples.
Every simple outside that controlled sector satisfies

```text
grade(S) >= n  and  pd I(S) >= n,
```

with neither quantity forced to be finite.  This is the same sector in which
the proposed finite partial grade permutation is undefined.

## Why the three routes meet the same wall

The arbitrary-field Auslander--Reiten-map characterization requires the AR
map to be defined on every indecomposable injective, hence in particular
requires every `I(S)` to have finite projective dimension.  Its finite-level
bijection (Auslander--Reiten, Proposition 5.4) matches injectives and
projectives whose dimensions have already been shown to equal a degree
`d<=n`; it supplies no new label for a simple in the high-grade sector.

Dualizing a length-`n` projective-resolution prefix of a high-grade simple
does produce an opposite-side module with large finite projective dimension.
To turn that witness into a contradiction one still needs a uniform
finitistic-dimension bound.  Such a bound is available after Klász's monomial
cut to a Nakayama algebra with at most `2s` simples, but there is no analogous
cut for a general algebra, and the number of simple modules alone does not
bound finitistic dimension.

Iyama--Zhang's minimum-tilting-module formulation packages the same missing
step as stabilization of a tilting chain: `n`-Gorensteinness produces the
canonical minimum tilting object at stage `n`, while the
Auslander--Gorenstein conclusion asks that the chain stabilize with finite
projective dimension.  Its theorem does not bound the stabilization time by
the number of simples.

Thus all three current mechanisms require an additional theorem that forces
the high-grade sector to enter the finite window.  The numerical constant
`4s-2` alone has not supplied that theorem, and continuing to combine the
same finite-level dualities would only restate the missing uniform bound.

## Source locators

- Dawei Shen, arXiv:2607.17497v1, source lines 601--712.
- M. Auslander and I. Reiten, *k-Gorenstein algebras and syzygy modules*,
  J. Pure Appl. Algebra 92 (1994), Proposition 5.4; local page-delimited
  derivative around text line 2700.
- Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, source lines
  197--220 and 363--519.
- Iyama--Zhang, arXiv:1801.04738v3, source lines 669--795.
- Klász, arXiv:2508.06957v1, source lines 2505--2528.

## Campaign consequence

The exact target remains open.  This subcampaign is made inactive while the
umbrella campaign pivots to Keller's singular-Hochschild conjecture.  A return
to `FSAGC_all` should begin with genuinely new control of the high-grade
sector, not another reformulation of the finite AR-map or tilting endpoint.
