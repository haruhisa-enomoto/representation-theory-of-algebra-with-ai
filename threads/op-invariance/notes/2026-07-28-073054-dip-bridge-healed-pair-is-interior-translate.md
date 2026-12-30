# The dip bridge: the healed pair is the interior-translate of the held pair

Date: 2026-07-28T07:30:54+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-071558-balloon-algebra-boundary-cancellation.md`.
Scratch: two inline probes over `verify_conjbridge5.py` (entry-bridge
BFS; both-deep step census).

Two measurements kill the `nu`-line route and reveal the correct
bridge target for the overlap case; the theory then closes most of
the gap.  One sharp lemma remains.

## 1. Negative result: the entry bridge does not exist

BFS in the readable-trade graph from the `gamma`-deletion sources
`{(x_{k-1}, Q)}` to the `nu`-deletion targets `{(x', y_{k-1})}` at
failed climbs (cap 200,000 state pairs, 400 instances per graph):

- paw: 400 failed climbs probed, `(ht, dist)` census
  `{(1, None): 316, (2, None): 84}` — ALL unreachable;
- C4: 400 probed, `{(1, None): 318, (2, None): 82}` — ALL
  unreachable.

Exact scope: 800/800 unreachable.  The `nu`-deletion pair lies in a
different trade component; tool (a) of the balloon-crossing plan
(the secondary line) is dead at the trade level.  Section 3 shows
this is no loss: the `nu`-pair was the wrong target.

## 2. Both-deep members never climb (measured)

Census of all walk steps taken FROM members where BOTH sides are at
depth >= 2 (skipping members whose `Phi_gamma` leaves the small
roots): paw maxlen 7: 1,392 flats + 1,504 descents + 0 climbs;
C4 maxlen 6: 14,608 flats + 19,216 descents + 0 climbs.  Both-deep
stretches are descent staircases with flats.  (Measured, not yet
proved; the dip bridge below does not need it.)

## 3. The involution identity at every depth

For `beta in Phi_gamma minus {gamma}` and any `v`:

```text
(r_gamma v)^{-1} beta = v^{-1} r_gamma beta = -v^{-1}(gamma - beta),
```

so `beta in N(r_gamma v) iff gamma - beta notin N(v)`, and `gamma in
N(r_gamma v) iff gamma notin N(v)`.  Consequences for the companion
`p' = r_gamma z` at ANY depth of `z`:

- on every SINGLE pair, `p'` selects the SAME member as `z`
  (generalizes the depth-1 companion-polarization identity);
- every DOUBLE pair VANISHES on `p'` (neither member in `N(p')`);
- `gamma in N(p') iff gamma notin N(z)`.

Count check at depth 2: `|N(p') cap Phi_gamma| = H - 2`, matching
the gap `l(z) - l(p') = 3`.

## 4. The healed pair is the interior-translate of the held pair

Let the held side `x` fail its climb `s_{k'}` at `k'` (double pair
`D = {tau, gamma - tau}`, `tau` = transported climb letter) and heal
at the undoing descent `m` (which exists inside the segment by
fold-back).  Boundary cancellation (`s_m = v' s_{k'} v'^{-1}` with
`v' = s_{m-1} .. s_{k'+1}`) gives `s_m .. s_{k'} = v'`, hence

```text
z_m = v' z_{k'-1},   y_m = v' y_{k'-1},
p_m = r_{gamma_m} z_m = v' r_{gamma_{k'-1}} z_{k'-1} = v' p_{k'-1}.
```

**The healed deletion pair `(p_m, y_m)` is exactly the
`v'`-translate of the held pair `(p_{k'-1}, y_{k'-1})`, by the
interior word alone.**  This is the correct bridge target for the
overlap case, replacing the dead `nu`-route.  No condition on the
other side's depth is needed anywhere below, so this construction,
if completed, subsumes overlap and non-overlap alike and removes the
need to switch sides at other-side deaths entirely (riding one side
is free at all other-side steps by the ride table).

## 5. The walk pair traverses the interior as trades

Set `p'_j = r_{gamma_j} z_j` (the ghost line).  At `k'` both
coordinates of `(p'_j, y_j)` move DOWN (the dip: level sum enters
the `-2` stratum); at `m` both move UP (back to `-1`), arriving at
exactly `(p_m, y_m)`.  Every INTERIOR step is a legal trade on
`(p'_j, y_j)`:

- flats are orthogonal to `gamma` and to nothing in `Phi_gamma`, so
  `p'` follows `z` verbatim;
- a shed of a pair single on `x`: the strip/advance data on `p'`
  equals that on `z` by the same-selection rule of Section 3, and
  the `y`-coordinate carries the walk's own data;
- the OTHER side's undoing (its double pair `D_A` sheds while `x`
  stays deep): `x` is single on `D_A` holding the old-value member,
  so `x` advances legally and `p'` follows;
- a successful climb creates an oppositely-selected single pair
  (fold-back Section 1) and both coordinates trade;
- a nested failed climb of `x` opens a nested balloon: recurse.

Interior letters never equal `tau` AS ROOTS: `<tau_j, gamma_j> = +1`
(live pairs sum to the current value) while flats pair `0` and
climbs pair `-1`; a descent by `tau` stripping `x` IS the undoing
(boundary), and `y` cannot strip `tau` (it holds the partner, by
exactly-one at `D`'s birth).

## 6. The remaining lemma (sharp)

The walk path has exactly two non-trade steps (the boundary dips).
The candidate repair is the DIRECT line `ptilde_j = wtilde_j
p_{k'-1}`, `wtilde_j = s_j .. s_{k'+1}` (interior letters only): it
starts at the held pair, ends at the healed pair, and differs from
the walk line by the single reflection `r_{tau_j}` at every interior
position (`p'_j = r_{tau_j} ptilde_j`, and likewise on the `y` and
`z` lines).  Hence every interior letter with `<alpha_s, tau_j> = 0`
acts on the direct pair with the SAME direction and legality as on
the walk pair — a legal trade.  The single open case:

**Interior letters with `<alpha_s, tau_j> != 0`: prove they
transfer, or prove they do not occur.**

Notes toward it: `r_tau alpha_s = alpha_s -+ tau` changes the
membership computation by the `tau`-image, whose sign is known on
both walk coordinates (`tau notin N(p')` by the double-vanishing
rule; `tau notin N(y)`), but root-sign arithmetic alone does not
decide the sum.  The minimal overlap (`abba`) has EMPTY interior —
the bridge is a literal equality there — and all measured stuck
closures were flats/jump pairs, so `tau`-nonorthogonal interior
letters may simply never occur; the interleaved shape (`abab`, the
other side's undoing inside this balloon's interior) is the case to
check first.  Next probe: transport `tau` along balloon interiors
and census `<alpha_s, tau_j>` per interior step.

## 7. Status

- Residue (i) is reduced to the Section-6 lemma: with it, every
  mixed segment closes by riding ONE side and dip-bridging its own
  failed climbs (deaths only at own climbs; fold-back supplies `m`;
  induction on nesting depth handles nested balloons; each death
  consumes a climb, so segments close in finitely many bridges).
- Then residue (iv) (link-graph assembly) completes Lemma 9, giving
  R-connectivity on the census route toward claim 25.
