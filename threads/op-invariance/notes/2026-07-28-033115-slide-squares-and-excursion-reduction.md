# Slide squares and the excursion reduction: Lemma 9 down to one shape

Date: 2026-07-28T03:31:15+09:00
Agent: claude
Thread: op-invariance
Depends on: `notes/2026-07-28-025228-lemma-8-closed.md`,
`notes/2026-07-28-023710-fiber-collision-projection.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`excursion_probe.py`, `decode_excursion.py`, `replay_probe.py`,
`decode_neither.py`, `verify_conjcoll.py`, `decode_conjcoll_hard.py`).

## 1. The slide theorem (orthogonal trades form commuting squares)

**Theorem.**  Let `u orth s` be orthogonal letters.  If a member `n` is
obtained from `n'` by a `u`-trade and `n` admits an `s`-trade (either
side), then `n'` admits an `s`-trade of the same letter and side, and
the square closes: the two `s`-results are joined by a `u`-trade, with
aligned preimage choices.

Proof.  All four availability conditions are memberships of `alpha_s`
(resp. `alpha_u`) in the four coordinates, and for `u orth s` these are
invariant under `u`-transitions: `alpha_s in z.u = {alpha_u} cup
(u.z cap Sigma) <=> u.alpha_s = alpha_s in z`.  For the closing edge,
if the `s`-trade at `n` used preimage `j` (`j.s = i`), choose at `n'`
the preimage `j.u` — defined because `alpha_u notin j <=> alpha_u
notin i` (same transfer), and `(j.u).s = (j.s).u = i.u` since
transitions of orthogonal letters commute:
`z.s.u = {alpha_u, alpha_s} cup (us.z cap Sigma) = z.u.s`.  QED

Values transport consistently (orthogonal reflections commute), so
slides act on section paths.

## 2. Consequences: two excursion families close

**Flat excursions (E2).**  Suspend by `s`, any number of middle trades
with letters orthogonal to both `t` and `s` (value pinned at
`tau = alpha_t + alpha_s`), resume by `s` or `t`.  The resumption
slides past the last middle trade (Section 1); after the slide the
early-resumed member has a simple value, hence IS a crossing (any
member with `alpha_t in x cap y` has both `t`-preimages, so both
in-crossing edges exist), and the leftover trade is an orthogonal
crossing move with equal source (proved earlier).  Induction on the
number of middles reduces to the one-step suspension (proved).  E2 is
closed, both mirrors.

**Staircases.**  C4 exhibits excursions `(s, x>y)(v, y>x)(s, y>x)
(v, x>y)` with `s orth v`, both adjacent to `t` (value path
`alpha_t -> tau_s -> alpha_t+alpha_s+alpha_v -> tau_v -> alpha_t`).
One slide on the middle pair rewrites this to
`(s,x>y)(s,y>x)(v,y>x)(v,x>y)`, whose midpoint has value `alpha_t` —
an interior crossing.  The excursion splits into two height-2 pieces
(fiber collision / one-step, both proved).  All 1,256 C4 non-replay
pairs are staircases; C4 closes.

## 3. The replay phenomenon (census, exact scope)

For every pair of crossings of one section joined by a crossing-free
interior path, replay the path's letter/side word starting from the
deletion realizations of one end (all preimage choices):

```text
graph      pairs    both   y-only  x-only  NEITHER   max height
affineA2      78      54       12      12        0        2
paw        7,064   5,900      578     578        8        3
diamond    3,426   2,902      262     262        0        3
C4       125,616  73,255   25,645  25,460    1,256        3
```

So on the census, the deleted pair replays the excursion verbatim on
at least one side in every case except the C4 staircases (Section 2)
and 8 paw pairs.  Maximal excursion height is 3 on all four graphs.

## 4. The one irreducible shape: conjugated collisions

The 8 paw pairs are `s`-conjugated `v`-fiber collisions (`s` adj `t`,
`v` adj `s`, `v orth t` — the letters are adjacent, so no slide):

```text
M0=(A,B) -s-> N=(A.s,Bh) -v-> H -v-> N'=(A.s,Bt) -s-> M1=(A,B')
value:  alpha_t -> tau -> T3 = alpha_t+alpha_s+alpha_v -> tau -> alpha_t
```

with `Bh != Bt` in one `v`-fiber (the collision).  The decoded bridge
in the source class is the collision with the conjugation dropped: the
`t`-deleted coordinates collide in the `v`-fiber one level down,
`(A, B0) -v-> (*, B0.v) -v-> (A, B0')`, length 2.

Facts verified over all 36 paw shape instances (0 failures each):

- **F1** `alpha_v in A`.  Proved in general: the upstairs `v`-preimage
  of `A.s` forces `tau_vs = alpha_v + alpha_s in A`; base readability
  gives `alpha_s notin A`; prime decomposition yields `alpha_v in A`.
- **F2** `tau_vs notin Bh` and `notin Bt` (equivalently `alpha_v notin
  B, B'`), so the deleted `v`-transitions are defined.  General proof
  pending.
- **F5** the two deletion realizations always lie in one class.

The literal collision target `B.v = B'.v` (F3/F4) holds in 24/36
instances; in the other 12 the same crossing pair is also joined by
other routes (all 8 REALIZED needy pairs on paw bridge short), so the
general lemma should be stated as a disjunction: either the dropped
collision closes at the deleted level, or the excursion decomposes.
Distinguishing invariant not yet identified.

## 5. Lemma 9 ledger after this note

Proved moves: orthogonal crossing transport; one-step suspensions
(both mirrors); height-2 fiber collisions; slide squares; flat
excursions E2; staircase splitting.  Open residue, in order:

1. the conjugated-collision bridge in general (F2 membership proof
   plus the F3/F4 disjunction);
2. completeness: every excursion reduces by slides/splits to the
   proved shapes plus conjugated collisions — true with height <= 3 on
   the entire census, needs the general induction (expected: induction
   on maximal value height, peeling collisions via the projection
   principle, prime decomposition supplying the memberships).

Then Lemma 9 closes, and with Lemmas 6-8 the link-graph edge set is
fully proved; the consistency half of O2 would rest only on the
link-graph connectivity induction.
