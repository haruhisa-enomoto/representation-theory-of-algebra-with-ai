# Šaroch proves Krause's almost-split finite-presentation conjecture

Date: 2026-08-19T21:47:16+09:00

Agent: Codex (GPT-5)

## Target

Krause, *Morphisms determined by objects and flat covers*,
arXiv:1403.6039v2, TeX lines 829--835, conjectures that if

```text
0 -> X -> Y -> Z -> 0
```

is an almost split sequence in any module category, then `Z` is finitely
presented.  The paper defines an almost split sequence by requiring its first
map to be left almost split and its last map to be right almost split (TeX
lines 779--793).

## Exact later theorem

The current arXiv version of Jan Šaroch, *On the non-existence of right
almost split maps*, is arXiv:1504.01631v4.  Its published version is
*Inventiones Mathematicae* 209 (2017), 463--479,
DOI `10.1007/s00222-016-0712-2`.

Šaroch works over an arbitrary associative ring with enough idempotents and
with unitary right modules (TeX lines 145--149).  His main theorem states:

> A module `C` is the codomain of a right almost split map if and only if
> `C` is finitely presented and `End_R(C)` is local.

This is arXiv:1504.01631v4, TeX lines 435--439.  The introduction explicitly
identifies Krause's statement as the slightly weaker conjecture settled by
the theorem (lines 124--132), and the immediate corollary says directly that
in any almost split sequence the end term is finitely presented (lines
445--450).

## Scope match

The last map in Krause's almost split sequence is a right almost split map,
so Šaroch's theorem applies with `C=Z`.  A unital ring is a ring with enough
idempotents, and a category of left modules over `R` is the category of right
modules over `R^op`; hence the theorem covers either module-side convention
and the full arbitrary-ring scope of Krause's phrase “any module category.”
No finiteness, commutativity, field, or Artin hypothesis is added.

Therefore Krause's conjecture is `proved/literature`.  In fact the cited
theorem is stronger: it characterizes every possible codomain of a right
almost split map, without assuming that the map belongs to a short exact
almost split sequence.

## Canonical implications

- Add the full arbitrary-ring statement as claim 25 with status
  `proved/literature`.
- Enter Krause's conjecture in the exclusion registry as settled and do not
  select it again.
- The full-resolution campaign's terminal condition is met; no new target is
  allocated at this checkpoint.
- The released Stai density conjecture remains open and is unaffected.
