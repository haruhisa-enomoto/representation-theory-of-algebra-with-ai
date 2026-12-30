# Mixed-side runs: the ride table and the letter-change dichotomy

Date: 2026-07-28T06:06:50+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-060012-canonical-bridge-closes-letter-changing-exits.md`.
Scratch: inline mixed-walk probes over `verify_conjbridge5.py`'s
skeleton.

Residue item (i) — mixed-side excursion segments — is now mapped.
The canonical-bridge calculus extends verbatim: prepend the crossing
letter on ONE side (the "ride") and transport availability through
the companion relation.  A segment is a trade path from one crossing
to the next through non-simple interior (anchors = simple-value
visits; segments between anchors are the units).

## 1. The ride table

Ride the `x`-side deletion (`z = r_gamma . p`, `l(z) = l(p) + 1`):
for a trade with letter `s` at value `gamma`, `gamma' = s.gamma`,
`p`-level definedness reduces to a value condition on `E`'s own deep
element:

| trade | `<alpha_s, gamma>` | need on `z` | status |
|---|---|---|---|
| `x>y` (strip `x`) | `-1` (climb) | `gamma' in N(z)` | closedness: free |
| `x>y` | `0` (flat) | `alpha_s in N(z)` | `E`'s strip datum: free |
| `x>y` | `+1` (descent) | `gamma' notin N(z)` | value-absence lemma |
| `y>x` (advance `x`) | `-1` | `gamma' notin N(z)` | absence, advance-step: OPEN |
| `y>x` | `0` | `alpha_s notin N(z)` | `E`'s advance definedness: free |
| `y>x` | `+1` | `gamma' in N(z)` | coclosure: free |

The `y`-ride has the mirrored table (absences at `x>y`/`-1` and
`y>x`/`+1` on the `y`-deep element).  Four of six cases per ride are
one-line; each ride carries exactly two absence obligations.  For
all-`x>y` segments the `x`-ride needs only the proved value-absence
lemma (the canonical-bridge case); the massive `y`-climb violations
measured earlier are exactly the `y`-ride's absence failing there —
the table explains the earlier asymmetry.

The pullback proof extends to mixed walks except for two new
phenomena at ADVANCE steps (`N(z_j) = {alpha_{s_j}} cup s_j
N(z_{j-1})`): the pullback can STOP at `xi = alpha_{s_j}`, and the
walk word is no longer reduced, so the terminal root `nu` can change
sign (the height contradiction needs `<nu', alpha_t> = +1` with
`nu' > 0`).

## 2. The letter-change dichotomy (measured)

Mixed segments (both trade sides occur, interior leaves simpleness),
`maxlen 7`, all states, exact within the 200,000-instance caps:

- **Letter-changing (`t' != t`): a pure ride ALWAYS works.**
  paw 98,126/98,126, C4 109,920/109,920, bull 114,144/114,144,
  C5 127,281/127,281 — 449,471 walks, zero NEITHER.
- **Same-letter (`t' = t`): both rides can fail**, but only on the
  triangle-bearing/cycle graphs (paw 304, C4 1,636; bull and C5
  zero), and every decoded NEITHER instance is local: either the
  segment is a LOOP (returns to its own crossing — empty bridge,
  `D`-equality vacuous), or the end realizations are joined by one
  orthogonal trade, one fiber jump pair, or two jump pairs — all
  proved moves.

So mixed segments split: letter-changing segments are canonical-ride
bridges (like residue (iii)); same-letter NEITHER segments are
near-loops closed by the local repertoire (orthogonal transport,
fiber jumps, persistence) — the machinery that closed conjugated
collisions.

## 3. Remaining obligations for residue (i)

1. **Mixed-walk value-absence lemma**: extend the pullback argument
   through advance steps — handle the `xi = alpha_s` stop case and
   the sign of `nu`.  Expected to interact with the ride-selection
   rule: the ride that works should be the one whose absence
   pullbacks stay clean.
2. **Ride selection for letter-changing segments**: prove some ride's
   two absence families hold whenever `t' != t` (the measured
   dichotomy).
3. **Same-letter NEITHER segments**: prove the near-loop structure —
   the segment's endpoint crossing differs from the start by
   orthogonal trades and fiber jumps only (the decoded pattern), so
   the local moves close it.

All three stay inside the established toolkit: companion relation,
closedness/coclosure, inversion-set pullbacks, and the proved local
move family.
