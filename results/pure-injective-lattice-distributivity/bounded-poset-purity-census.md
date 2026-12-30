# Computation: exact purity census of bounded posets

Date: 2026-08-06T10:30:19+09:00
Agent: Claude (Fable 5)
Status: verified-computationally (`n <= 7` classification complete)

## Result

For every bounded poset with at most 7 elements (89 isomorphism classes:
1, 1, 1, 2, 5, 16, 63 for n = 1..7), the incidence algebra over `GF(2)`
with right modules was analyzed exactly: Auslander regularity,
diagonality, perfection of simples and injectives, and purity of the
minimal injective coresolution of the regular module. Combined with the
degree-zero theorem (thread claim 4), which closes all posets with an
unbounded component without computation, this decides purity for every
finite poset with at most 7 elements up to the bounded classification
scope.

Findings, exact over the stratum:

- 13 of 89 are pure; all 13 are distributive cover-monotone lattices
  (the ideal lattices of upward-linear posets), so no pure non-lattice
  exists with at most 7 elements.
- Purity implies Auslander regularity: no pure non-Auslander-regular
  poset. All 64 non-Auslander-regular posets are impure.
- Every impure poset fails first in degree 1 or degree 2; combined with
  the always-pure `I^0`, every purity depth is 0, 1, or infinity,
  matching the lattice trichotomy (thread claim 3).
- Every Auslander regular impure poset fails first exactly at `I^2`,
  matching claim 6 (`AR => I^1 pure`).
- Every decided degree-1 failure (49 posets) has a combinatorial exit
  certificate in the sense of claim 5 / Theorem 4; one lattice needed an
  interior (non-summand) submodule witness computationally, and its
  certificate exists as predicted.
- The two-sided pure posets are exactly the 9 divisor lattices with at
  most 7 elements, unconditionally extending the
  Gottesman--Klász--Kleinau--Marczinzik corollary.
- The two seven-element `K(2,3)`-type posets left foggy by the automated
  witness search are proved by hand to have `I^0, I^1` pure without
  Auslander regularity (claim 7); their overall impurity (failure at
  `I^2`) is part of this census.

Lattice sanity checks passed wholesale: all 78 lattices in the stratum
obey the proved trichotomy (nondistributive: impure with certificate;
distributive non-cover-monotone: Auslander regular, first failure exactly
at 2; cover-monotone: pure).

## Method

- Script:
  [`experiments/pure-injective-lattice-distributivity/poset-purity-census.py`](../../experiments/pure-injective-lattice-distributivity/poset-purity-census.py);
  poset generation validated against OEIS A000112
  (1, 2, 5, 16, 63, 318, 2045 posets on 1..7 unlabeled points; bounded
  posets on n elements = posets on n-2 elements plus bottom and top).
- Engine: `qpa` Python binding of the Rust QPA port, commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; field `GF(2)`; right
  modules; incidence algebras presented on the Hasse quiver with all
  parallel-path commutativity relations.
- For Auslander regular algebras, purity per degree is decided exactly by
  the indecomposable summand grades (Auslander condition plus the Björk
  criterion, arXiv:2511.03385v2 TeX lines 391--396); the equivalence with
  the Gottesman--Klász--Kleinau--Marczinzik diagonality-and-perfection
  criterion was asserted programmatically on every Auslander regular
  poset.
- For non-Auslander-regular algebras, impurity witnesses were found in
  stages: summand grades, then combinatorial exit certificates (claim 5),
  then capped submodule enumerations. `first_impure` in the data is exact
  for Auslander regular rows and an upper bound otherwise.
- Lemma 3 of claim 5 was validated against QPA on all 1867 intervals of
  the 89 bounded posets; the higher-vanishing Theorem 3'' on 571 triples
  (n <= 6).

## Data

- `data/pure-injective-lattice-distributivity/census-n7.json` (89 rows;
  `data/` is ignored by Git, regenerate with
  `uv run python experiments/pure-injective-lattice-distributivity/poset-purity-census.py census --nmax 7 --out ...`).
- A full `n <= 8` purity classification was stopped because broad submodule
  enumeration concentrated excessive work in a few module lattices. The
  sharper interval computations in
  [`terminal-grade-intervals-n8.md`](terminal-grade-intervals-n8.md) and
  [`higher-grade-interval-obstructions-n9.md`](higher-grade-interval-obstructions-n9.md)
  exactly prove the implication `pure => Auslander regular` through nine
  elements over `GF(2)`, but do not classify all pure posets in the new
  strata.
