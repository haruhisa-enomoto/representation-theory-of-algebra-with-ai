# The zigzag ride: height-<=2 segments close; the depth formula

Date: 2026-07-28T06:53:09+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-060650-mixed-runs-ride-table-letter-change-dichotomy.md`,
`notes/2026-07-28-061746-both-failures-are-climb-climb.md`.
Scratch: inline probes over `verify_conjbridge5.py`'s skeleton.

**Theorem.  Every mixed segment whose interior values stay at height
<= 2 satisfies `D(c_0) = D(c_1)`, on every simply-laced graph.**  The
proof needs no ride-selection rule, no start-frame criterion, no
pullbacks, and no stop exclusions: all three obligations of the
climb-climb note die at this height.  The mechanism (the "zigzag") and
its supporting lemmas are recorded here; only the height->=3 layer
remains for residue (i).

## 1. The zigzag reframing

The two rides have complementary hard steps: the `x`-ride's absence
obligations sit at `(xy,+1)` and `(yx,-1)`, the `y`-ride's at
`(xy,-1)` and `(yx,+1)`, and flats are free for both.  So instead of
proving that one ride survives the whole segment (the letter-change
dichotomy), hold ONE side's deletion and SWITCH sides when it dies.
Each death sits at a hard step of the held side, which is a free step
of the other side; a switch is a short trade path between the two
one-sided deletions of the current member.  The path assembles:
c_0-realization, ride, switch, ride, ..., arriving at a `t'`-deletion
of `c_1` on whichever side is held (Lemma 5 identifies the two
one-sided deletions there).

## 2. The depth formula

For any element `v` and any root `gamma in N(v)` (left inversions,
`N(v) = {beta > 0 : v^{-1} beta < 0}`):

```text
l(v) - l(r_gamma v) = 2 |N(v) cap Phi_gamma| - l(r_gamma) ,
Phi_gamma := N(r_gamma) .
```

*Proof.*  The left reflection cocycle `T_L(uw) = T_L(u) DELTA
u T_L(w) u^{-1}` with `u = r_gamma`, plus `r_gamma`-conjugation
preserving `T_L(r_gamma)` (since `r_gamma Phi_gamma = -Phi_gamma`),
gives `l(r_gamma v) = l(r_gamma) + l(v) - 2|Phi_gamma cap N(v)|`.  QED

Write `l(r_gamma) = 2H - 1`.  Define the occurrence depth
`d(gamma, v) = |N(v) cap Phi_gamma| - (H - 1)`; the deletion
`p = r_gamma v` with `l(p) = l(v) - 1` exists iff `d = 1`.  For the
one-level-UP element (`l(r_gamma p) = l(p) + 1`) the same formula
forces `|N(p) cap Phi_gamma| = H - 1`.

For squarefree small `gamma`, `Phi_gamma` is the set of sub-roots of
`gamma` (e.g. height 2, `gamma = alpha_a + alpha_b`:
`Phi = {alpha_a, alpha_b, gamma}`, `H = 2`).  So at height 2, with
`gamma in N(v)`: **depth 1 iff exactly one child of `gamma` lies in
`N(v)`** ("letter(v)" := that child); both children in means depth 2;
no children is impossible (coclosure).  For the up-side element `p`
(count `H - 1 = 1`, `gamma notin N(p)`): again exactly one child —
and `z^{-1} alpha_a = -p^{-1} alpha_b` (from `z = r_gamma p`) gives
**letter(p) = letter(z)**.

## 3. Height-<=2 segments close

A segment with interior heights <= 2 has a forced shape: from the
anchor, a pairing-`-1` step climbs to height 2, pairing-`0` steps keep
the value, pairing-`+1` steps return to height 1 and end the segment.
So: ONE climb, flats, ONE descent.  (Length-1 segments — an
orthogonal trade or a `t`-trade at the anchor — are the proved local
moves.)  Ride the held side's deletion through it:

- **Climb, stripped side**: free by closedness (`gamma`, `alpha_s in
  N(z)` sum to `gamma'`).
- **Flats**: `<u, gamma> = 0` at height 2 forces `u` orthogonal to
  both children, so `r_u` fixes every root in play; both sides free
  (E's own strip/advance data), and all four child-memberships,
  depths, and letters are preserved.
- **Descent, stripped side, held at depth 1 — the new lemma**: the
  strip letter `s` has `<s, gamma> = +1`, so `s` is a child of
  `gamma`; E's strip datum `alpha_s in N(z)` plus exactly-one forces
  `s = letter(z)`; the failure root is `gamma' = gamma - alpha_s` =
  the OTHER child, and the criterion `gamma' in N(z)` contradicts
  exactly-one.  **A depth-1 held side cannot die on a descent.**
- **Descent, advanced side**: `(yx,+1)`/`(xy,+1)` on the non-strip
  side is free by coclosure (ride table).

Hence the ONLY possible death is the advanced side at the climb —
step 1, where the pre-member is the crossing `c_0` itself.  If the
held side is the one that dies there, swap to the other one-sided
deletion of `c_0` (Lemma 5, one `t`-trade) and hold the stripped
side, which crosses the climb free and survives everything after.
Arrival: the held deletion at the end anchor is `r_{alpha_t'} z_L =
t'.z_L`, a `t'`-deletion realizing `c_1`.  QED

Consequences: the height-<=2 letter-change dichotomy, the same-letter
NEITHER/near-loop closure, and the stop analysis (obligations 1-3 of
the climb-climb note) are all subsumed — deaths are switched, not
refuted.  The 84 both-pure-ride-failure walks close by one swap.

## 4. The mid-walk switch lemma at height 2 (for the ht->=3 layer)

On walks that visit height >= 3, deaths can occur mid-walk at height-2
members; there the switch is a 3-trade bridge, proved as follows.  At
a member `(x, y)` with value `gamma = alpha_a + alpha_b`, both
occurrences depth 1, and `letter(x) != letter(y)` (write `c =
letter(y)`, `d = letter(x)`): the trade word `(c, d, c)` — advance
`x` by `c` / strip `y` by `c`, advance `x` by `d` / strip `y` by `d`,
strip `x` by `c` / advance `y` by `c` — runs at the element level
from `(p, w)` to `(z, q)`: the `x`-side pattern is (up, up, down)
with end `(cdc) p = r_gamma p = z` (step 1 by `letter(p) = d != c`;
step 2 automatic from `gamma notin N(p)`; step 3 by `alpha_d in
N(p)`), and the `y`-side pattern is the complementary (down, down,
up) with end `r_gamma w = q` (step 1 by `letter(w) = c`; step 2 by
value-in-deep `gamma in N(w)`; step 3 by `alpha_d notin N(w)`).
Every step is a readable T1-trade, so the two deletion pairs lie in
one class.  It works IFF the letters differ: same letters break both
words.  (General height: a switch word spelling `r_gamma` needs `H`
ups and `H-1` downs on the `x`-side and the exact complement on the
`y`-side — trade-compatibility is precisely pattern complementarity;
`2H - 1` trades, matching the measured `2 ht - 1`.)

Letter assignment is transported by the walk:

- **Climb entry** (value `alpha_a -> gamma = alpha_a + alpha_s`):
  the STRIPPED side lands at depth 1 with letter `a`,
  unconditionally (fresh strip kills `alpha_s`; value-in-deep plus
  coclosure forces `alpha_a`).  The ADVANCED side lands at depth 1
  with letter `s` iff its criterion passed (`gamma notin N(w)`),
  else at depth 2 (both children).  So whenever both sides are depth
  1 at a climb-entered member, **letters differ automatically**.
- **Flats** preserve depths and letters (Section 3).
- Descent entries (3 -> 2) belong to the height-3 layer: open.

Depth-2 occurrences are genuine zigzag terminals: trades conserve the
level sum, so a depth-2 deletion (3 levels down) is unreachable from
depth-1 pairs.  A death at a member whose other side is depth 2 is
STUCK — and by Section 3 this needs a height->=3 excursion.

## 5. Machine evidence (exact scopes)

- Switch distance at chain deaths = `2 ht(gamma) - 1` with no
  exception: paw 800 deaths (666 at ht 1 dist 1, 134 at ht 2 dist 3),
  C4 800 (505/295).  Witness paths decode as Section 4's word.
- Height-2 member census (maxlen 6, all anchors): depth pattern
  `(2,2)` NEVER occurs (paw 174,504 member visits, C4 1,449,008);
  at every `(1,1)` member the letters differ (150,688 / 1,084,896).
- Zigzag simulation (both starting sides, per segment): paw maxlen 7:
  letter-changing 216,336 and same-letter 342,688 verdicts all close,
  ZERO stuck completions at ht <= 2 (478,440 ht-3-interior verdicts
  out of scope); C4 maxlen 6: 161,056 + 290,304, zero stuck; bull
  maxlen 5: 1,477,992 + 3,477,360, zero stuck.  This is now
  explained by the Section-3 theorem.
- Stuck events (all climb into height 3, as Section 3 predicts):
  completions of their subtrees are ALWAYS same-letter: paw 16
  configs, 616 completions, zero letter-changing; C4 128 configs,
  9,632 completions, zero letter-changing.  Evidence for the
  height-3 dichotomy: **stuck implies `t' = t`**.

## 6. Supersessions and residue

The beta-criterion start-frame program and the both-failure membership
table are off the critical path: the zigzag switches at deaths instead
of refuting them.  The value-absence lemma remains in use by the
canonical bridge (residue (iii)); the ride table's free cases are the
zigzag's engine.

Residue (i) is now exactly the height->=3 layer:

1. Deaths at height-2 members of height->=3 walks: the Section-4
   switch applies; open piece: letter assignment at DESCENT-entered
   (3 -> 2) members.
2. Height->=3 members: depth test `|N cap Phi_gamma| = H` (Section
   2); switch-word existence via pattern complementarity; entry
   analysis.
3. Stuck deaths (other side depth 2): prove `t' = t` and close those
   same-letter segments by the local repertoire (Section-5 evidence:
   universal).
