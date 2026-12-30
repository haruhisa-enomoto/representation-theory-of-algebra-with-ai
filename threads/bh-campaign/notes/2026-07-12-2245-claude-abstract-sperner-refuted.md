Date: 2026-07-12 22:45 JST
Agent: claude
Type: counterexample

# Strongly Sperner fails for abstract convex geometries — even plain Sperner, even distributive — so Conjecture S is genuinely representation-theoretic

First result of the pivot (`2026-07-12-2210-claude-pivot-abstract-sperner.md`).
This closes the explicit gap in ledger row 3 ("S was never tested
abstractly") in the decisive direction, and aligns Conjecture S with BH and
unimodality: all three fail for abstract convex geometries and hold on all
module data.

## 1. The counterexamples

Distributive lattices are convex geometries (ideal lattices, graded by
ideal size). For the 7-element poset `P` with strict relations

```text
0 < 1,3,4,5,6;  1 < 4,5,6;  3 < 4,5,6;  4 < 5,6
```

(transitively closed), `J(P)` has 18 ideals with level sizes
`[1,2,3,3,2,3,3,1]` — maximum level 3 — but contains the 4-antichain of
ideals `{0,1,2}, {0,2,3}, {0,1,3,4,5}, {0,1,3,4,6}` (bitmasks
`7, 13, 59, 91`), verified by brute force independently of the
Greene–Kleitman flow code. So **plain Sperner (k = 1) fails**. Companion
witnesses: an 18-ideal example failing at `k = 2` (p = 6) and a 36-ideal
example failing at `k = 5` (p = 8); a seeded random hunt finds failures in
about 5% of random ideal lattices at this size. Certificates and
re-verification: `data/bh-campaign/abstract_sperner_failures_v1.json`,
`experiments/bh-campaign/jp_sperner_hunt.py`,
`results/bh-campaign/abstract_convex_sperner_v1.md`.

## 2. The small-size boundary

Exhaustively, EVERY convex geometry on a ground set of ≤ 4 points IS
strongly Sperner (3 + 22 + 485 geometries, zero failures) — including the
64 BH-failing and 6 non-unimodal ones. (The enumerator reproduces the
row-6 census counts exactly.) So the abstract failures begin somewhere on
ground sets 5–7; the witnesses above have ground sets 6–8.

## 3. Consequences for the program

1. **Any proof of Conjecture S must use module structure** — convex
   geometry axioms (even distributivity) do not suffice. This
   quantitatively reinforces the campaign's parking diagnosis ("every
   local/inductive technique leaks out of the true region").
2. The distributive corner is instructive: by Gottwald (row 8/9),
   module-realizable distributive `L_Q` are exactly products of
   grid-ideal lattices, which are Peck — the witness `J(P)`'s are
   distributive but NOT grid products, hence already excluded from the
   module class by the known firewall. Conjecture S for distributive
   module algebras is therefore safe, and the interesting frontier is
   what excludes the non-distributive abstract failures.
3. Literature caveat: non-Sperner distributive lattices may well be
   classical (this note claims no novelty for §1 as pure combinatorics —
   targeted literature check pending); the new content is the
   convex-geometry framing against Conjecture S, the ≤ 4-point boundary,
   and the small explicit witnesses.

## 4. Proposed next steps

1. Targeted literature check (non-Sperner distributive lattices;
   Sperner property of meet-distributive lattices).
2. Minimality: is 18 the minimum lattice size (or 6 the minimum ground
   set) for an abstract failure? The gap 4 < m < 6 (5-point geometries)
   is enumerable with a smarter generator.
3. The module-side mechanism question is now sharp: which
   representation-theoretic exclusion law kills the Sperner-breaking
   configurations? Candidate first probe: test whether the p = 7 witness
   pattern (two long levels tied under a thin waist) is excluded by the
   common-top principle / junction structure the way V-posets are.

## Proposed ledger changes

None without owner instruction. If recorded:

1. Row 3 (Conjecture S) annotation: "S was never tested abstractly" is
   resolved — strongly Sperner (even Sperner, k = 1) FAILS for abstract
   convex geometries, already distributive ones (witnesses + certificates,
   this note); all ≤ 4-point geometries pass (exhaustive). Conjecture S is
   genuinely representation-theoretic; status of the module-side
   conjecture unchanged (`open`).
2. Row 6 extension: the abstract-failure list now includes strongly
   Sperner alongside BH and unimodality.
