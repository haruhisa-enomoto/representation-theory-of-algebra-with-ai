# Lemma 9 assembly: height-2 base complete, value absence, induction residue

Date: 2026-07-28T04:33:42+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-043018-prepend-lemma-fiber-bridge-all-heights.md`.

## 1. Height-2 base case: COMPLETE on every simply-laced graph

Claim: Lemma 9 holds for every excursion whose interior heights are
at most 2.

Proof.  Interior values are height-2 towers `tau = alpha_t + alpha_s`
(`t adj s`).  (i) Flats at height 2 are kind-(i) only: `<u, tau> = 0`
forces `u orth t, s` (`u` adjacent to exactly one letter pairs `-1`;
adjacent to both pairs `-2`, excluded by the `-2` block; `u in
{t, s}` pairs `+1`).  Kind-(i) flats slide out (slide theorem) and
are absorbed at the crossings as Lemma-6 edges (orthogonal transport
preserves the source class).  (ii) The value path between consecutive
crossings is a SINGLE plateau: any value change from height 2 goes to
height 3 (excluded) or height 1, and every simple-valued member is a
crossing, splitting the excursion.  (iii) After sliding, the segment
is climb `s'` then descend `s''` on `tau`: `s'' != s'` is the
Lemma-8 letter-exchange (proved, all mirrors); `s'' = s'` with the
same partner is a backtrack (delete); with a different partner it is
the fiber-collision shape (proved).  All edges land in the proved
link-graph set {Lemma 6, 7, 8, fiber collisions}.  QED.

## 2. The value-absence invariant (universal kill seed)

**Proposition.**  Along any shadow replay (either side), the current
section value never lies in the shadow's private state:
`gamma_cur notin p_cur`.

Proof.  At the initial crossing `gamma = alpha_t notin P_0`
(`t`-preimage-hood).  Each trade preserves the property, by the step
lemma with `beta = gamma` (never the transition letter: interior
values have height `>= 2`; at crossings the shadow re-anchors):

- climb `f`, private strip: `gamma in p <=> f.gamma = gamma' in p'`;
- climb `f`, private advance: `gamma' in p.f <=> gamma in p`;
- flat `u`: `gamma in p <=> u.gamma = gamma in p'`;
- descend `f`, private advance: `gamma' in p.f <=> f.gamma' =
  gamma in p`;  descend, private strip: mirror of climb.

In every case the (non-)membership transports.  QED.

This is the general form of the Prepend Lemma's kill chain
(`gamma_i notin P_i`): the peel `gamma_j = alpha_{f_j} +
gamma_{j-1}`, kill `gamma_{j-1}`, works at ANY anchored climb run,
not only at ground level.

## 3. Multiple fiber jumps are free

In a standard-sided jump (`x>y` strip then `y>x` advance at a
kind-(ii) flat `u`), the excursion's own private-side state RETURNS:
`X_m -> Xtilde -> Xtilde.u = X_m`.  So consecutive jumps (any
letters, any number, mixed jump sides) each see the same anchor state
`X_m`, and the Prepend flat obligation applies verbatim per jump.
The palindromic fiber bridge therefore covers plateaus with an
arbitrary jump word, and same-letter re-entry WITHOUT flats (the
spike, `u` absent) is the special case with an empty jump word.

## 4. The induction, assembled

Measure: (max interior height `H`, number of max-height members,
length), lexicographic.  For an excursion between consecutive
crossings: interior crossings split it; `H = 2` is Section 1; at
`H >= 3` each maximal plateau has entry `f`, jump word, exit `f'`
with `f' adj f` impossible (plateau rigidity), and:

- `f' = f`: the fiber shape — closed by the Prepend bridge when the
  climb run anchors at a crossing (squarefree run, standard sides);
- `f' orth f`, empty jump word: staircase reroute, measure drops;
- kind-(i) flats: slide out.

Remaining open cases, now sharply delimited:

1. **Mid-excursion anchoring**: a climb run that starts at an
   interior member (value `gamma_foot`, height `>= 2`) instead of a
   crossing.  The run replays iff the climbed values are present in
   the shadow chain; by the corrected obstruction calculus this can
   fail only through a smallness failure of the transported letter
   (a `-2` burial step).  Resolution: side-switching (L-side) and
   persistence bridges.
2. **Letter-changing exits with jumps** (`f' orth f`, nonempty jump
   word whose letter is adjacent to both `f` and `f'`, e.g. the
   chain shape's exit-`a` variant `[climb c, b-jump, descend a]`):
   the reroute is blocked; needs a composite Prepend/Lemma-8 tower
   bridge, ending in a different-letter deletion class.
3. **Mixed-side climb runs** (obligation types flip mid-run): the
   L-side bookkeeping; NEITHER instances resolved by the
   collision-persistence family.
4. **Non-squarefree towers** (coefficient `>= 2`, height `>= 4`,
   branch point required) and the `u = t` stall — multiplicity
   bookkeeping in the Prepend transports.
5. **L-end**: ladder closure when the two crossings do not share
   their private-side coordinate (letter-changing shapes; same-letter
   shapes close automatically, as in the star/chain/fiber bridges).

Everything else about Lemma 9 — the census in full, all fiber shapes
over squarefree towers at every height with crossing-anchored runs,
the base case, rigidity, slides, persistence — is proved.
