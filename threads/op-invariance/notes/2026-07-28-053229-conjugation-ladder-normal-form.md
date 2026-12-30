# Conjugation-ladder bridges: the normal form for letter-changing exits

Date: 2026-07-28T05:32:29+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-044708-conjugation-bridge-program.md`,
`notes/2026-07-28-051311-pairing-invariant-unconditional-prepend.md`.
Scratch: `verify_conjbridge.py` (naive template), `verify_conjbridge2.py`
(exchange template + mirror), `verify_conjbridge3.py` (spelling
search), `verify_conjbridge4.py` (jump insertion), BFS decoders.

Residue item (iii) — letter-changing exits with jumps at height >= 4 —
is now EMPIRICALLY MAPPED in full on paw, C4, bull, C5, with the
general bridge shape identified.  Setting: all-`x>y` excursion, climbs
`f_1..f_m` (tower `T`), nonempty jump word (kind-(ii) flats of `T`),
descends `g_1..g_m`, crossing values `alpha_t -> alpha_t'`, `t' != t`.
Conjugator `W = (f_1..f_m)(g_1..g_m)` reduced, `W.alpha_t' = alpha_t`,
`t.W = W.t'`.

## 1. The exchange template does NOT generalize verbatim

The height-3 exchange bridge (ladder along the FIXED spelling of
`omega = W^{-1}`, then `t`-strip, then one `y>x` merge trade) fails on
the bull height-4 interval family `t=3, f=(0,1,4), jump 0,
g=(3,0,1), t'=4` (360 + 360 instances, plus the 3<->4 mirror): the
first genuine height-4 test, outside the six-graph census's proved
shapes.  BFS decode: the true bridges are SHORTER — six straight
`x>y` trades.

## 2. The straight-line form: reordered spellings

The decoded bull bridges strip the REORDERED reduced spelling
`sigma = (0,1,3,0,4,1)` of `W` (not the leg-order spelling
`(0,1,4,3,0,1)`): the descent-leg strip `3` slides ahead of the climb
letter `4` because `3 orth 4` transports its availability datum up one
level (step lemma).  The `y`-side advances `sigma` from `Y_0` and
lands EXACTLY on `Y_end`; the endpoint is the far realization with no
merge trade.  In general:

**Straight-line conjugation ladder.**  A run of `l(W)` consecutive
`x>y` trades whose letters spell a reduced word of `W`, x-side
stripping (from either the `x`- or the `y`-side realization of
`c_0`), y-side advancing; it ends on a realization of `c_1`.
Availability of each strip is an excursion datum transported by the
step lemma; the spelling must be chosen so that each datum has
arrived when its letter is stripped.

## 3. Jump insertions: cycle monodromy

On cycle graphs the straight line can fail on the `y`-side (the
advance walk winds around the cycle and misses `Y_end`'s branch).
The correction is that the bridge carries fiber jumps of its own —
strip-advance pairs at one letter, switching the `y`-branch at a
collision, exactly the proved fiber-jump move:

- C4: one `t`-jump (at the end = the exchange template's final two
  trades; the exchange bridge IS the `t`-jump-at-end case);
- C5, family `jump at the near interior`: one `t`-jump mid-word;
- C5, family `t=0, f=(1,2,3), jump 2, g=(0,1,2), t'=3`: one jump at
  letter `1` (not `t`!) after the full spelling.

**Normal form (conjectured, all evidence positive): the bridge is a
strip run of a data-available reduced spelling of `W`, interleaved
with finitely many fiber jumps; jumps are needed only for cycle
monodromy, with letters and positions dictated by the `y`-branch
transport.**  The bridge is a DUAL EXCURSION: same move alphabet as
the excursion family already proved (ladder strips + fiber jumps).

## 4. Machine evidence (exact scopes)

Jumped letter-changing instances, `m <= 3`, jump words length `<= 2`,
all states, both realization sides:

- paw: 84/84 straight-line (no jumps needed);
- C4: 576/576 with at most one `t`-jump (288 straight, 288 `t`-jump);
- bull: 6800/6800 straight-line — including the two height-4 interval
  families where the exchange template fails;
- C5 (25,000-instance closed prefix of the stratum): 21,280 with at
  most one `t`-jump (11,800 straight); the remaining 3,720 all lie in
  the one decoded family and close with the letter-`1` jump appended
  (BFS length 8 = l(W) + 2 exactly);
- claw, diamond, chair: zero jumped letter-changing instances exist
  (finite/near-finite geometry) — the stratum is empty there.

Quantifier note: the straight-line/jump forms hold from SOME `c_0`
realization, which suffices — realizations at one crossing are
already one class (Lemma-5 swaps).  The exchange note's stronger
every-`P*` form is special to height 3.

## 5. Proof obligations for the general theorem

1. **Availability (dictionary) lemma**: both legs' strip data,
   transported by the step lemma along the other leg with the pairing
   invariant and Lemma A (no parallel smalls) controlling exceptions
   and smallness, make SOME reduced spelling of `W` fully available —
   expected via the heap of `W` (slide-equivalent linear extensions).
2. **Monodromy lemma**: the `y`-walk of the straight line differs
   from `Y_end` by a product of collision branch moves; each is
   absorbed by one fiber jump (proved move), and the number needed is
   bounded by the cycle structure (trees and triangle graphs: zero).
3. **Assembly**: bridge-jumps are instances of the proved fiber
   family, so the normal form closes `D(c_0) = D(c_1)` by induction
   on the move count.

This keeps the whole of residue (iii) inside the established move
repertoire; no new bridge species is required.
