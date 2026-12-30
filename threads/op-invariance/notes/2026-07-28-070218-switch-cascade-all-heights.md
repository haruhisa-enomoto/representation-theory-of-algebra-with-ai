# The switch cascade: deletion transfer at every height

Date: 2026-07-28T07:02:18+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-065740-polarizations-no-descent-death-all-heights.md`.
Scratch: inline ht-3 probe over `verify_conjbridge5.py`'s skeleton.

**Theorem.**  Let `(x, y)` be a member with value `gamma` of depth
`H`, both occurrences at depth 1, with opposite polarizations (which
is automatic at live members).  Then the two one-sided deletion pairs
`(P, y)` and `(x, Q)` are joined by exactly `2H - 1` readable
T1-trades.  With the polarization note this removes the last general
obstacle to the zigzag: **a segment closes unless a climb-death
happens while the other side is deep.**

## 1. The cascade

Write the shallow/deep elements on the two sides as `(p, w)`:
`gamma notin N(p)`, `gamma in N(w)`, both depth 1, polarizations
`eps` and its opposite.  Recurse on `H`:

- **Base `H = 1`** (`gamma = alpha_t` simple): the Lemma-5 swap —
  one trade, strip the deep side by `t`, advance the shallow side
  (`alpha_t in N(w)`, `alpha_t notin N(p)`).
- **Step.**  Pick any descent letter `u` of `gamma` (`<u, gamma> =
  +1`; exists for any positive non-simple root).  Then `alpha_u in
  Phi_gamma` with pair partner `gamma' = gamma - alpha_u`.  Exactly
  one side's polarization selects `alpha_u`; THAT side strips `u`,
  the other advances — both trade conditions are literally the two
  selections, so legality is free.  The new pair `(u p, u w)`
  carries the value `gamma' = u.gamma`: shallow stays shallow, deep
  stays deep (direct computation), depths stay 1 and polarizations
  stay opposite (the pair transport of the polarization note; the
  exceptional letter never interferes since `<u, gamma'> = -1` puts
  `alpha_u outside Phi_gamma'`).  Apply the recursion to get a
  `2H - 3`-trade cascade at `gamma'`, then close with the MIRROR
  `u`-trade: writing `r_gamma = u r_gamma' u`, the endpoint elements
  satisfy `z = u (r_gamma' u p)` and `q = u (r_gamma' u w)`, and the
  length ledger (`l(z) = l(p) + 1`, `l(q) = l(w) - 1`, with the
  cascade output one level in between) forces the mirror trade's
  strip/advance data on both coordinates, in both orientation cases
  (shallow-line strips first or deep-line strips first).

Total: `1 + (2H - 3) + 1 = 2H - 1` trades, ending at `(z, q) =
(r_gamma p, r_gamma w)` — the `x`-side deep element and the `y`-side
deletion.  QED

The cascade is the all-heights form of the Lemma-5 swap: descend the
value to simple along polarization-selected letters, swap at the
bottom, re-ascend.  At `H = 2` it is the `(c, d, c)` switch of the
zigzag note.

## 2. The zigzag at all heights (assembly)

Combining the last three notes: deaths happen only at advanced-side
climbs (no-descent-death); at a death member the held side is depth 1
and, if the other side is alive, it is depth 1 with the opposite
polarization (full opposition), so the cascade transfers the deletion
and the new held side crosses the killing climb as its strip side
(closedness).  Each death consumes a climb; segments are finite; the
arrival deletion at the end anchor is a `t'`-deletion of `c_1`.

**Corollary.  `D(c_0) = D(c_1)` for every mixed segment in which no
climb-death occurs while the other side is deep.**  Residue (i) is
now exactly the STUCK case: two overlapping deep intervals (each side
fails a climb, the second failure inside the first side's deep
interval) — empirically always `t' = t` with near-loop endpoints.

## 3. Machine evidence

Height-3 members with both occurrences depth 1 and live deletion
chains (paw 150, C4 150, maxlen 8): polarizations opposite in ALL
300; deletion-pair BFS distance 5 in 294 cases and 4 in 6 cases (a
state-coincidence shortcut — element-level paths have odd length by
level parity, so 4 < 5 only through state identifications), never
more than `2H - 1 = 5`.

## 4. Remaining for residue (i)

1. **The stuck theorem**: if side `A` fails a climb at `k_1` and the
   held side `B` fails a climb at `k_2` with `A` still deep, prove
   `t' = t` and that the endpoint crossing differs from the start
   crossing by the proved local moves.  Tools: the double-pair
   bookkeeping (`A`'s pair `{alpha_{s_1}, gamma_{k_1 - 1}}`
   double-selected, transported forward, shed only at the undoing
   descent), and the end condition that a simple value has no pairs.
   Evidence: stuck-subtree completions are 100% same-letter
   (paw 616, C4 9,632).
2. The local closure of stuck same-letter segments (measured:
   loops, orthogonal trades, at most two jump pairs).
