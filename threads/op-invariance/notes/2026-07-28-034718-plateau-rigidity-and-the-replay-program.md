# Plateau rigidity and the master replay program for Lemma 9

Date: 2026-07-28T03:47:18+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-034115-collision-persistence-closes-conjugated-collisions.md`.
Scratch: bull pilots in
`.research-scratch/op-invariance/zero-hecke-reversal-20260727/`.

## 1. Scope check

Bull (rank 5) has 236 states, small roots up to height 4, and 2,274
sections whose values reach height 4; 108 of its 5,812 multi-crossing
sections need long excursions (minimal witnesses are all height-3
conjugated collisions, but height-4 landscapes exist).  The
completeness induction must therefore handle arbitrary heights; it
cannot stop at the census maximum.

## 2. Interior move classification (all proved)

At an interior member with value `gamma` (height >= 2), a trade by
letter `u` has `p = <alpha_u^v, gamma>` and:

- `p <= -2`: impossible (the -2 block).
- `p = -1`: climb to `gamma + alpha_u` (small by B1).
- `p = 0`: flat, `u.gamma = gamma`, value constant.  Either
  `u orth supp(gamma)` (kind i) or `u` meets the support
  (kind ii, e.g. the middle of a chain tower).
- `p = +1`: descend to `gamma - alpha_u` (small by B3); interior only
  if height stays >= 2, else it is the resumption.

Kind-(i) flats are letter-orthogonal to every support letter, hence
slide out of any plateau by the slide theorem (their pairing with the
neighbouring values stays 0), and eventually out of the excursion.

## 3. Plateau rigidity (new)

Let `T` be a maximal-height plateau value (`H >= 3`), entered by climb
`u` from `gamma = T - alpha_u` and exited by descend `u'`.

**Rigidity.**  `u' adj u` is impossible: `<alpha_{u'}^v, gamma> =
<u', T> - <u', alpha_u> = 1 + 1 = 2` forces `gamma = alpha_{u'}`
(norm-2 rigidity in simply-laced), i.e. `H = 2`.  So at `H >= 3` the
climb and descend letters of a plateau are always orthogonal —
regardless of any flats between them, since flats fix `T`.

**Staircase reroute (general height).**  With `u orth u'` and no
intervening kind-(ii) flats, the slide square swaps the pair: descend
first (`<u', gamma> = 1`), climb after; the rerouted values stay at
heights `H-1, H-2`.  If `H = 3` the midpoint is simple and the
excursion splits at an interior crossing; if `H >= 4` the maximal
height count drops.  Either way the induction measure decreases.
This generalizes the C4 staircase to every height.

**Same-letter re-entry (`u' = u`).**  Either the member path
backtracks (delete the spur) or it is a `u`-fiber collision at height
`H` — the collision-persistence unwinding applies (Section 5).

## 4. Flats are transparent to the shadow (transfer law, case 0)

Word-level deletion transfer: if the occurrence has root `gamma` from
the cut, then for any letter `f`,

```text
alpha_f in N(full side)  <=>  r_gamma(alpha_f) in N(deleted side)
```

(with sign conventions as in the fiber-collision note).  For
`(gamma, alpha_f) = 0` this is EXACT membership transfer — including
kind-(ii) flats, whose letters are adjacent to the support but pair to
zero with the value.  So every flat trade replays verbatim on the
deletion shadow; flats are never obstructions.  (State-level
formalization pending: L-flat below.)

## 5. The master replay program

Maintain along an excursion the deletion shadow with its burial word.
Then:

- flats replay exactly (case 0);
- climbs/descends replay unless the letter pairs +-1 against the
  value with the burial in the way (the census `y-only`/`x-only`
  asymmetry: one side obstructs, the mirror side replays);
- fiber jumps are collisions: the persistence theorem reroutes
  (drop/deep), iterated down the conjugation stack.

Remaining formal lemmas, in order of attack:

1. **L-flat**: state-level exact transfer at value-pairing 0
   (generalize the slide-square membership argument from
   letter-orthogonal to value-orthogonal).
2. **L-side**: at a +-1 obstruction the mirror shadow replays, via
   forced tower memberships (prime decomposition) and the side swap.
3. **L-coll (iterated persistence / WP)**: a state pair colliding
   under a word `w`, conjugated by a letter `s` (both transitions
   defined), collides under `w` or `w.s`.  Depth 1 is the proved
   collision persistence theorem; the general case is the engine for
   unwinding nested collisions.
4. **L-end**: endpoint bookkeeping — when the burial empties at the
   final crossing, the shadow is a deletion realization there.

With these four, Lemma 9 closes for all excursions on every
simply-laced graph, and with Lemmas 6-8 the link-graph edge set is
complete.
