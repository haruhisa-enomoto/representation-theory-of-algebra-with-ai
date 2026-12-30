# Balloon algebra: the boundary cancels, stuck segments are near-loops

Date: 2026-07-28T07:15:58+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-070657-foldback-double-pairs-shed-by-undoing.md`.
Scratch: none (pure derivations).

Structure theory of deep balloons.  This explains the measured stuck
phenomenology exactly and gives the closing plan for residue (i).

## 1. Every line rides the walk word

Every trade moves BOTH coordinates by its letter (strip and advance
alike), so all lines transport by the full walk word: `z_j = s_j
z_{j-1}`, `w_j = s_j w_{j-1}`, and the current-value deletion lines
`p_j = r_{gamma_j} z_j`, `q_j = r_{gamma_j} w_j` satisfy the same
recursion.  The gap `l(w_j) - l(q_j) = 2 dp(gamma_j, w_j) - 1` is 1
on healthy stretches (a real deletion) and 3 inside a balloon (a
GHOST).  The `(x_j, Q_j)` sequence is a legal trade at every step
where the depth does not change, and fails to be a trade exactly at
the balloon boundaries (both coordinates move the same direction;
the pair's level jumps by 2, leaving the deletion stratum).

## 2. Boundary cancellation: `u = v`

Let the balloon be: failed climb by `s_k` at `k`, interior word
`v = s_{h-1} .. s_{k+1}`, undoing descent at `h`.  The undoing strip
letter is the transported climb letter: `alpha_{s_h} = v .
alpha_{s_k}`, i.e. `s_h = v s_k v^{-1}` as reflections.  Hence the
balloon's net walk element is

```text
u = s_h . v . s_k = (v s_k v^{-1}) v s_k = v .
```

**The boundary climb and its undoing cancel; a balloon contributes
only its interior.**  Consequences:

- A balloon with empty interior (`v = e`) returns the member
  EXACTLY: `z_h = z_{k-1}`, `w_h = w_{k-1}` — the walk is a loop and
  `D`-equality is vacuous.  The minimal overlapping-balloon segment
  (climb `a` fails for one side, climb `b` fails for the other,
  then the two forced undoings; word `a b b a`) is of this type:
  these are the measured 84 both-failure LOOPS.
- A balloon whose interior is flats/jump pairs moves the endpoint by
  exactly those local moves — the measured "one orthogonal trade /
  at most two jump pairs" endpoints.
- Nested balloons telescope: interiors of interiors, recursively.

So stuck segments are near-loops STRUCTURALLY, not accidentally, and
`t' = t` in the fully-stuck case is the transport statement
`gamma_h = v . gamma_{k-1}` with `v` built from local moves.

## 3. Crossing a balloon (plan and tools)

To close residue (i), the deletion class must cross each balloon:
`(x_{k-1}, Q_{k-1}) ~ (x_h, Q_h)` (elements: `q_h = v q_{k-1}`,
`z_h = v z_{k-1}`).

- **Non-overlapping balloon** (the `x`-side stays depth 1 on
  `[k-1, h]`): PROVED — cascade to the `x`-side deletion at `k-1`,
  ride it through (strip-climbs free by closedness, `(yx,+1)` exits
  free by coclosure), cascade back at `h`.  This is the zigzag.
- **Overlap** (`x` dies at `k' in (k, h)`): on the overlap stretch
  no current-value deletion exists on either side.  Two tools:
  (a) the SECONDARY line `q'_j = r_{nu_j} w_j` deleting the fresh
  climb-letter occurrence (`nu_j = ` transported `alpha_{s_k}`):
  it starts AT `w_{k-1}` (`q'_k = w_{k-1}`, gap 1) and rides level
  `-1` through the whole balloon, unaffected by either side's
  death, as long as `nu` stays depth 1; (b) recursion via Section 2:
  the overlap's own interior telescopes to local moves.
- Remaining gaps, in order: (i) the ENTRY BRIDGE connecting the
  `gamma_{k-1}`-deletion `(x_{k-1}, Q_{k-1})` to the `nu`-deletion
  `(x_k, Q'_k)` — a child-occurrence exchange at the climb, not a
  single trade (the `s_k`-trade is blocked by the failed criterion
  on one side and E's datum on the other); expected to be a cascade
  variant; (ii) `nu`-depth persistence through the balloon; (iii)
  the recursion assembly (structural induction on nesting, base
  `v = e`).

## 4. Status of residue (i) and Lemma 9

- PROVED: segments with all balloons non-overlapping close (zigzag +
  cascade + balloon-crossing on the other side).  This includes all
  height-<=2 segments (no second climb available) and, on the
  census, everything letter-changing.
- Overlapping balloons: near-loops by Section 2; the class bridge
  needs gaps (i)-(iii).  Their measured closure (loops, orthogonal
  trades, <= 2 jump pairs) is exactly Section 2's prediction.
- After residue (i): residue (iv) (link-graph assembly), then Lemma
  9 complete; then R-connectivity general case (claim 25), then O2
  termination.
