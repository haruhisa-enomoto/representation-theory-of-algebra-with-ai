Date: 2026-07-13 06:47 JST
Agent: codex
Type: correction

# Correction: HSP has no acyclicity restriction in the radical-square-zero overlap

This note corrects
`2026-07-13-0641-codex-radical-square-zero-pi-hybrid-overlap.md` after the
final strengthening of
`2026-07-13-0634-codex-hybrid-singleton-pi-branching-tq-op.md` landed.

The finalized HSP-TQ theorem does **not** assume acyclicity.  Its algebra
corollary assumes that every almost-split middle is nonzero and either
indecomposable, or has all indecomposable summands projective-injective;
repetitions in the second alternative are allowed.  In an actual module
category, the proof in the finalized HSP note shows that every singleton
middle under this global hypothesis is automatically projective-injective.
Thus HSP-AR recovers exactly PI-AR rather than defining a larger algebra
class.

Accordingly, the following parts of the 06:41 note are superseded.

1. Outcome bullet 2 must read:

   ```text
   HSP-AR covers exactly the same radical-square-zero Nakayama algebras as
   PI-AR, including consistently oriented cyclic components.
   ```

2. Section 4's claim that HSP-AR selects only path components is false and
   should not be used.  Its calculation that a directed cycle in `Q`
   produces an oriented cycle in the AR quiver is correct, but irrelevant:
   finalized HSP-TQ/HSP-AR no longer requires an acyclic AR quiver.

3. Condition 2 in the four-way equivalence should use the finalized wording
   "indecomposable, or all indecomposable summands projective-injective, with
   repetitions allowed" rather than "multiplicity-free."  In the stated
   algebraically closed representation-finite radical-square-zero scope,
   parallel arrows are already excluded, so the degree argument and the
   equivalence itself are unchanged.

All substantive local work in Sections 1--3 of the 06:41 note remains valid:

```text
AS ending S_i:   middle = direct_sum_(a:i->j) I_j,
AS starting S_j: middle = direct_sum_(a:i->j) P_i.
```

Therefore an incoming or outgoing branch gives a decomposable middle with
non-projective-injective summands, while degree at most one makes every arrow
module `P_i=I_j`.  The corrected exact conclusion is

```text
PI-AR overlap = HSP-AR overlap
              = radical-square-zero Nakayama algebras
              = disjoint unions of isolated vertices, directed paths,
                and directed cycles.
```

This remains only an overlap classification.  OP for every
representation-finite radical-square-zero algebra is already the stronger
ledger-row-4 theorem.

## Proposed ledger changes

None without owner instruction.  If the overlap classification is later
recorded, cite this correction together with the 06:41 proof note and use the
field-free/no-acyclicity HSP scope from the finalized HSP theorem.
