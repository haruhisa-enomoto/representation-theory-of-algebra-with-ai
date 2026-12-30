Date: 2026-07-12 (sequence ID 2355; wall clock 19:56 JST — earlier IDs in
this program ran ahead of the clock; IDs are ordering keys per repo
convention)
Agent: claude
Type: counterexample

# Minimality: abstract Sperner failures begin exactly at ground set 5; the minimal distributive witness is J(bowtie ⊔ point)

Continuation of `2026-07-12-2245-claude-abstract-sperner-refuted.md`.

## 1. Ground-set minimality

All convex geometries on ≤ 4 points are strongly Sperner (exhaustive,
note 2245). On 5 points, plain Sperner (k = 1) FAILS: random
closure-sampling (11,708 distinct geometries) found 25 failures, and two
are now certified witnesses in
`experiments/bh-campaign/jp_sperner_hunt.py` (dk_flow + independent
brute-force antichains + convex-geometry axiom checks):

1. **Distributive, 14 elements**: `J(P)` for `P` = the 5-element poset
   with minimals `1, 2`, maximals `0, 4`, all four relations (a bowtie /
   complete bipartite `K_{2,2}` order) plus one isolated point `3`.
   Levels `[1,3,3,3,3,1]`, max level 3, but the ideals
   `{0,1,2}, {1,3}, {2,3}, {1,2,4}` form a 4-antichain (hand-checkable).
2. **Non-distributive, 13 elements**: the family with bitmasks
   `[0,4,8,12,16,20,21,22,24,28,29,30,31]` on 5 points — meet-closed,
   accessible, NOT union-closed; levels `[1,3,3,3,2,1]`, 4-antichain
   `{12, 21, 22, 24}`. Smallest known failing convex geometry (13
   elements); whether 13 is optimal is open.

So in ground-set size the threshold is exactly 5; in lattice size the
current record is 13.

## 2. Remarks

- The distributive witness is the ideal lattice of a DISJOINT UNION
  (bowtie ⊔ point), i.e. a PRODUCT of two smaller lattices
  (`J(bowtie) × chain of length 1`) — `J(bowtie)` alone (7 ideals,
  levels `[1,2,1,2,1]`, the known non-unimodal minimum) is Sperner, but
  one free point tips it over: products break Sperner-ness in the
  classical Boolean-lattice-vs-products way. This matches the textbook
  shape ("rank numbers 3,3 with a 4-antichain", MIT 18.212 notes) —
  presumed classical, per the literature-status note 2350.
- Module side: `J(bowtie ⊔ pt)` is distributive but not a product of
  grid-ideal lattices, hence NOT module-realizable (Gottwald firewall).
  The non-distributive 13-element witness is the sharper new test object
  for the module-exclusion question: which representation-theoretic law
  forbids it (and its relatives) from being an `L_Q`?

## Proposed ledger changes

None without owner instruction. If recorded: append to the row 3/6
annotations of note 2245's proposals — minimal ground set 5 (exhaustive
below), minimal known lattice size 13, distributive minimal witness
`J(K_{2,2} ⊔ pt)` with certificates in
`experiments/bh-campaign/jp_sperner_hunt.py` /
`data/bh-campaign/abstract_sperner_failures_v1.json`.
