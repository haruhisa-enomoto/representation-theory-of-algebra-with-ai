# Ride failures live in the start frame: the beta criterion

Date: 2026-07-28T06:13:30+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-060650-mixed-runs-ride-table-letter-change-dichotomy.md`.
Scratch: inline pullback/sign probes.

Sharpening residue (i): the ride table's absence obligations have a
closed-form failure criterion.

## 1. Setup

Mixed segment: walk word `s_1 .. s_L` (element `W_k = s_1..s_k`),
sides (`xy` = strip `x`/advance `y`, `yx` = mirror), values
`gamma_k = W_k^{-1}.alpha_t` all positive, `gamma_0 = alpha_t`,
`gamma_L = alpha_t'`.  Both coordinate walks satisfy
`z_k = s_k z_{k-1}`, `w_k = s_k w_{k-1}` (strip or advance by side).
Gallery walls `nu_k = W_{k-1}.alpha_{s_k}`; reflected walls

```text
beta_k := W_{k-1}.gamma_k = r_{nu_k}.alpha_t
        = alpha_t - <alpha_{s_k}, gamma_{k-1}> nu_k .
```

Side dictionary (from `E`'s own definedness): step `k` is `xy` iff
`z_0^{-1} nu_k < 0` and `w_0^{-1} nu_k > 0`; `yx` iff both signs
flip.

## 2. The failure criterion

The pullback of an offending value through the walk passes strip
steps unconditionally (the freshly stripped letter is never in the
inversion set below) and advance steps unless it equals the advanced
letter (STOP).  Two norm/pairing computations kill stops at advance
steps of pairing `0` and `+1`; stops at pairing `-1` force the
transported old value to equal `+-alpha_{s_k}` (a wall-recross
coincidence).  Measured: stops NEVER occur (paw/C4, all failures
analyzed; zero strip-collapses too, as proved).  In the no-stop
regime:

**Criterion.**  The `x`-ride fails at absence step `k` iff
`beta_k in N(z_0)`; the `y`-ride fails at its absence step `k` iff
`beta_k in N(w_0)`.  (Positivity of `beta_k` — equivalently
`sign(nu_k) = -pairing` — is then automatic; for an all-strip prefix
`beta_k > 0` is impossible at pairing `+1`, which is exactly the
proved value-absence lemma.)

So both failures test the SAME root family `{beta_k}` against the
two starting inversion sets.  Ride selection is a start-frame
question: the `x`-ride works iff no absence-step `beta_k` inverts
`z_0`; the `y`-ride iff none inverts `w_0`.

## 3. Measured status

- Membership level (the real criterion): letter-changing mixed
  segments ALWAYS have a working ride (449,471 walks, 4 graphs, zero
  NEITHER); same-letter NEITHER segments are loops or close by
  orthogonal trades and at most two fiber jump pairs.
- Sign level alone (necessary, not sufficient): many letter-changing
  walks are sign-dirty for both rides (paw 24,346/62,732), so the
  dichotomy genuinely uses the start-frame memberships, not just the
  gallery-wall signs.  (C5: zero sign-dirty walks at `maxlen 7` —
  large-girth graphs are sign-clean outright.)

## 4. Open

1. Prove the letter-change dichotomy from the criterion: if some
   absence step has `beta_{k_1} in N(z_0)` AND some has
   `beta_{k_2} in N(w_0)`, then `t' = t` (and the segment closes by
   the local repertoire).  Inputs available: the side dictionary
   pins `nu_k`-memberships in `N(z_0)`/`N(w_0)` per side;
   `alpha_t` lies in both; closedness/coclosure relate
   `beta_k = alpha_t -+ nu_k` memberships to `nu_k`'s.
2. Rule out stops in general (or absorb the wall-recross coincidence
   into case 1's same-letter branch).
3. Same-letter NEITHER segments: prove the near-loop structure.

The failed-step geometry has one more suggestive fact recorded here:
at a failed `x`-ride step the blocked strip means exactly
`alpha_{s_k} notin N(p_{k-1})`, so the `p`-walk can ADVANCE by
`s_k`, and the companion relation survives with the depth gap
FLIPPED (`p` becomes one deeper than `z` across the value wall).
The flip move pairs two advances (not a trade), so it leaves the
trade graph — but it suggests the failed ride continues as an
anti-realization walk, worth formalizing when attacking case 1.
