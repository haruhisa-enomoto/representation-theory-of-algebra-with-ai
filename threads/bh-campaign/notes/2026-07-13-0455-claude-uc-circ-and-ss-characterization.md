Date: 2026-07-13 (sequence ID 0455; wall clock 2026-07-13 ~00:45 JST)
Agent: claude
Type: proof

# Theorem UC-CIRC: left-modular = junction-unsplitting; the supersolvability criterion as a junction-precedence digraph

Continues notes 0400 (Theorem UC) and 0430 (Theorem QF). Rooted circuits
of a convex geometry: minimal pairs `(T, W)` with `W ∈ cl(T) ∖ T`; in
`L_Q` these are the minimal jointly-epi teams (`W ∈ Fac(add T)`,
minimal); `|T| = 1` = cones, `|T| ≥ 2` = junctions (bh ledger row 11
conventions).

## 1. Theorem UC-CIRC

> **Theorem.** In a finite convex geometry, a closed set `C` is
> left-modular (equivalently union-compatible, Theorem UC) if and only
> if there is NO rooted circuit `(T, W)` with `W ∉ C`,
> `T ∩ C ≠ ∅` and `T ∖ C ≠ ∅`. Cones never obstruct; only junctions do.

Proof. (⟸ splitting circuit ⟹ not UC): let `(T, W)` be such a circuit
and `D := cl(T ∖ C)`. Minimality of `T` gives `W ∉ cl(T∖C) = D`; but
`W ∈ cl(T) ⊆ cl(C ∪ D)` and `W ∉ C ∪ D`, so `C ∪ D` is not closed.
(⟹ not UC ⟹ splitting circuit): if `W ∈ cl(C ∪ D) ∖ (C ∪ D)` for some
closed `D`, choose a minimal team `T ⊆ C ∪ D` with `W ∈ cl(T)`; then
`(T', W)` for a minimal subset `T' ⊆ T` is a rooted circuit, and
`T' ∩ C ≠ ∅ ≠ T' ∖ C` since `T' ⊆ C` gives `W ∈ C` and `T' ⊆ D` gives
`W ∈ D`. A singleton team cannot be split, so cones are harmless. ∎

Module form: `C ∈ L_Q(A)` is left-modular iff for every minimal
jointly-epi team `T ↠ W` with at least two members and `W ∉ C`, the
team is entirely inside or entirely outside `C`.

## 2. The supersolvability criterion, and the old proxy vindicated

By Theorem UC + McNamara–Thomas, `L_Q(A)` is supersolvable iff some
generation order `M₁, …, M_n` (all prefixes closed) has all prefixes
junction-unsplitting. A prefix chain splits a junction `(T, W)` exactly
at prefixes containing some but not all of `T` without `W`; since such
prefixes exist whenever the first member of `T` arrives before `W`, the
condition is:

> `L_Q(A)` supersolvable ⟺ there is an ordering of `ind A` with every
> prefix quotient-closed in which EVERY JUNCTION ROOT PRECEDES EVERY
> MEMBER OF ITS TEAM.

Necessity is proved by the above; sufficiency is immediate (prefixes of
such an order are closed and unsplitting). This identifies the
"dependency graph" of the recorded lollipop computation
(`results/lollipop_supersolvable_family.md`: acyclic for r = 2, cyclic
for r ≥ 3) as the junction-precedence digraph (edges root → team
member), and upgrades that proxy to a proven criterion — modulo the
compatibility of the precedence digraph with closure orders, which the
order-existence statement above absorbs exactly.

## 3. Consequences and next steps

- The lollipop failure mechanism is now fully structural: its junction
  roots and teams chain into a directed cycle for `r ≥ 3`.
- Combined with Theorem QF: junction-precedence cycles in a quotient
  algebra lift to `A`, re-deriving the descent of non-supersolvability.
- Open: does every non-supersolvable `L_Q` contain a lollipop-like
  quotient witness (conjecture from note 0430), and can the junction
  digraph be read off the AR quiver directly (connecting to the chain
  species theory of the level-3 program — junctions ARE the objects the
  transport bijection counts at corank 3)?

## Proposed ledger changes

None without owner instruction. If recorded: Theorem UC-CIRC and the
supersolvability criterion of §2 as `proved/agent` (general convex
geometries; module forms as stated).
