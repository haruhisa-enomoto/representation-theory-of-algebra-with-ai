# Suspend-resume through one member preserves the source class

Date: 2026-07-28T02:32:03+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-022349-occurrence-sections-and-the-braid-bridge.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`verify_l9_gap.py`).

## 1. The minimal gap of Lemma 9, proved

Setting: member `m = (x.s, y)` of `T` carries a `t`-crossing
(`alpha_t in (x.s) cap y`), `s` adjacent to `t`, base readability
`alpha_s notin x`, `alpha_s notin y`.  Crossing the trade to
`n = (x, y.s)` suspends the section: its value becomes the tower
`tau = alpha_t + alpha_s in x cap (y.s)`.  Suppose a `t`-edge leaves
`n` on the past side: `alpha_t in x`, `x = x''.t`, `y.s` readable by
`t`, leading to `m' = (x'', y.s.t)`.  There the section resumes as an
`s`-crossing: `t.tau = alpha_s in x'' cap (y.s.t)`.

**Lemma (one-step suspension invariance).**  The source of the
`t`-crossing at `m` equals the source of the `s`-crossing at `m'`.

*Proof.*  First, `tau notin y` is forced: `tau in y` would give
`alpha_t = s.tau in y.s`, contradicting the readability of the
resumption edge.  Realize `y = y_0 . t` (`y_0` a `U_t`-preimage,
`alpha_t notin y_0`).  In configuration words the member `m` is
`[a'' t s | t rev(b_0)]` and `m'` is `[a'' | t s t rev(b_0)]`; the
crossing at `m` deletes the future-adjacent `t`, giving
`D_1 = class[(x.s, y_0)] = [a'' t s | rev(b_0)]`, and the crossing at
`m'`, realized on the future side through the braid rewriting
`b_0 t s t = b_0 s t s`, deletes the SAME letter occurrence, giving
`D_2 = class[(x'', state(b_0 s t))] = [a'' | t s rev(b_0)]`.  The two
cuts of the common deleted word `a'' t s rev(b_0)` are joined by two
trades, readable because:

- `alpha_s notin x` (base readability) and `alpha_s notin y_0`
  (otherwise `t.alpha_s = tau in y`, excluded above);
- `alpha_t notin x''` (preimage) and `alpha_t notin y_0.s` (otherwise
  `s.alpha_t = tau in y_0`, whence `t.tau = alpha_s in y`,
  contradicting base readability).

So `D_1 = D_2`.  QED

The mirror statement (suspension on the future side, resumption on the
past side) holds by the past/future swap symmetry of the transport
system.  **Machine check: 25710 instances over the six census graphs
(affine A2, paw, diamond, C4, bull), 0 failures; the nested sub-case
`tau in y` occurs 0 times, as the readability argument predicts.**

## 2. Corrections to the descent-induction bookkeeping

Two corrections to Section 4 of the previous note:

- Lemma 4's case `alpha_s notin x cup y` does NOT move the member: the
  descended root `s.gamma = gamma - alpha_s` lies in the SAME
  intersection (co-convexity on both coordinates plus descent
  closure).  Member moves happen only through the preimage trade
  (`alpha_s` in exactly one coordinate).  The STUCK-A/B census shapes
  must be re-derived against this corrected repertoire before the
  escape analysis is finalized.
- A section resumes simpleness only through letters pairing `+1` with
  its current tower value; for `tau = alpha_t + alpha_s` these are
  exactly `s` and `t`.  Combined with readability this is what forces
  the resumption geometry used above.

## 3. Where Lemma 9 now stands

Proved: source invariance along orthogonal trades (earlier note) and
across one-member suspensions (above).  Open: excursions of length
`>= 2` (the section wanders as a tower, possibly growing, before
resuming).  The proof template — both crossings delete the same letter
occurrence of one configuration word, and the deleted word's cuts are
joined by readable trades — is expected to extend by induction on the
excursion, with the tower-growing steps as the only new case.  On the
census the statement is exact: 0 multi-source sections anywhere.
