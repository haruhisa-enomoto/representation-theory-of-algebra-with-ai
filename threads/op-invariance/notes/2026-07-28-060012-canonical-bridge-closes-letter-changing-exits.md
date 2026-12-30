# The canonical bridge: prepending the excursion closes letter-changing exits

Date: 2026-07-28T06:00:12+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-054009-legorder-bridge-persistence-monodromy.md`,
`notes/2026-07-28-051311-pairing-invariant-unconditional-prepend.md`,
`notes/2026-07-28-023203-suspend-resume-preserves-the-source.md`,
`notes/2026-07-28-022349-occurrence-sections-and-the-braid-bridge.md`.
Scratch: `verify_conjbridge5.py` + inline canonical/absence probes.

**Residue item (iii) of Lemma 9 — letter-changing exits with jumps —
is CLOSED, at every height, on every simply-laced graph.**  The
bridge is not a new species and needs no spelling search, no
persistence tracking, and no monodromy count: it is the excursion
itself, executed one level down through the `t`-fiber.

## 1. The canonical bridge

Setting as before: all-`x>y` excursion `E` climbs `f_1..f_m` (values
`gamma_0 = alpha_t`, `gamma_i = gamma_{i-1} + alpha_{f_i}`, tower
`T`), jumps a kind-(ii) flat word `j_1..j_r`, descends `g_1..g_m`
(values `gamma_{k} = gamma_{k-1} - alpha_{g_k}` down to `alpha_t'`),
`t' != t`.  Crossings `c_0` (value `alpha_t`) and `c_1` (value
`alpha_t'`).

**Theorem.**  Execute `E`'s own move word from the `x`-side
realization `(P_0, Y_0)` of `c_0`: strip `f_1..f_m`, do the `r` jump
pairs, strip `g_1..g_m`, with the `y`-side running `E`'s own `y`-walk
verbatim (same branch switches).  For a compatible choice of `P_0`
this run is defined and ends at `(P_end, Y_end)` with
`P_end in preim[t'][X_end]` — a realization of `c_1`.

*Element bookkeeping.*  Realize `E`'s deepest `x`-state and advance
up, so the elements `z_i` realize `E`'s own `x`-walk states; set
`p_0 = t.z_0` and `P_0 = state(p_0)`.  The companion relation

```text
z_i = r_{gamma_i} . p_i ,     l(z_i) = l(p_i) + 1
```

holds throughout (`z_0 = t.p_0`; a strip by `s` maps it to
`z' = r_{s.gamma}.p'`; jump pairs cancel on the element level).  It
gives `p_i^{-1} = z_i^{-1} r_{gamma_i}`, so for any simple `alpha_s`:

```text
alpha_s in N(p_i)  <=>  z_i^{-1}(alpha_s - <alpha_s, gamma_i> gamma_i) < 0 .
```

Also `gamma_i in N(z_i)` and `gamma_i notin N(p_i)` transport along
the walk from the base (`alpha_t in X`, `alpha_t notin P_0`).

## 2. The three transports

Every `x`-side strip availability at the `P`-level reduces by the
displayed equivalence to a value condition on `E`'s own deep walk:

- **Climb** (`<alpha_f, gamma_i> = -1`): `alpha_f in N(p_i) <=>
  gamma_{i+1} in N(z_i)`.  Both `gamma_i` and `alpha_f` lie in
  `N(z_i)` (value-in-deep; `E`'s strip datum), and `gamma_{i+1}` is
  their sum: **closedness of inversion sets**.  One line.
- **Flats** (`<alpha_u, T> = 0`): `r_T` fixes `alpha_u`, so
  `alpha_u in N(p_m) <=> alpha_u in N(z_m)` — `E`'s jump datum.  The
  advance back is trivially defined.  One line.
- **Descent** (`<alpha_g, gamma_{k-1}> = +1`): `alpha_g in N(p_{k-1})
  <=> gamma_k notin N(z_{k-1})` — the value-absence lemma below.

**Value-absence lemma.**  Let `z_0` be any element, `s_1, s_2, ...` a
successive strip walk (`z_{j-1} = s_j . z_j`, length dropping by one
each step), and `gamma_j = s_j . gamma_{j-1}` the transported value
chain with `gamma_0 = alpha_t` simple and all `gamma_j` positive.
Then at every step with `<alpha_{s_k}, gamma_{k-1}> = +1`:
`gamma_k notin N(z_{k-1})`.

*Proof.*  Suppose `gamma_k in N(z_{k-1})`.  Pull it back:
`xi^{(k-1)} = gamma_k`, `xi^{(j-1)} = s_j . xi^{(j)}`.  Since
`N(z_{j-1}) = {alpha_{s_j}} cup s_j N(z_j)`, each pullback stays in
`N(z_{j-1})` and stays positive — the only collapse `xi^{(j)} =
alpha_{s_j}` is impossible because the freshly stripped letter
satisfies `alpha_{s_j} notin N(z_j)`.  At the start,

```text
xi^{(0)} = (s_1..s_{k-1}) . gamma_k = r_{nu_k} . alpha_t
         = alpha_t - <alpha_{s_k}, gamma_{k-1}> nu_k = alpha_t - nu_k ,
```

where `nu_k = (s_1..s_{k-1}).alpha_{s_k}` is the `k`-th inversion
root of the (reduced) strip word, positive.  So `alpha_t - nu_k` is a
positive root and `nu_k + (alpha_t - nu_k) = alpha_t` writes a simple
root as a sum of two positive roots — height contradiction.  QED

No smallness, no jumps, no tree hypotheses: pure inversion-set
bookkeeping.  (At climb steps the pairing is `-1` and the lemma
claims nothing — there closedness gives the needed PRESENCE; the two
signs are exactly complementary.  The state-level analogue without
the walk hypotheses is FALSE — probe below — so the strip-walk
context is essential.)

*Endpoint.*  `z_end = r_{alpha_t'} p_end = t'.p_end` with
`l(z_end) = l(p_end) + 1`, so `state(p_end) in preim[t'][X_end]`, and
the `y`-side ends at `Y_end` because it IS `E`'s `y`-walk.  QED

## 3. Assembly: sources are trade classes

By the occurrence-sections definitions, the source of a crossing is
the class of its deleted pair (`D = class[(deleted x-side, y)]`),
Lemma 5 makes the two one-sided deletions and all preimage branches
one class, and `class` is connectivity under readable T1-trades.  The
canonical bridge is a sequence of readable trades on deleted pairs:
each leg step is an `x>y` trade (strip availability proved in Section
2; `y`-advance is `E`'s own), and each jump pair is one `x>y` trade
followed by one `y>x` trade (the branch switch).  Hence
`(P_0, Y_0)` and `(P_end, Y_end)` lie in one class:

```text
D(c_0) = class[(P_0, Y_0)] = class[(P_end, Y_end)] = D(c_1) .
```

No suspension induction, no move-count induction.  **Residue (iii)
is closed.**

## 4. Machine evidence (exact scopes)

- Canonical plan (jumps exactly at position `m`, `E`'s own letters,
  `x`-start realizations only): paw 84/84, C4 576/576, bull
  6800/6800, C5 25,000/25,000, C6 6,000/6,000 — 38,460/38,460, zero
  failures.
- Descent value-absence along `E`'s `x`-walks, all branches all
  steps: jumped stratum 43,680+ walks (paw 24, C4 96, bull 360, C5
  3,200, C6 40,000), zero violations; jump-free letter-changing
  46,431 walks on six graphs, zero violations.
- Isolated state-level version (drop the walk context): FALSE —
  violations on every graph (paw 54/136, C6 68,064/181,320),
  confirming the walk hypotheses are the content.
- The v5 minimal-jump varieties (C5 letter-`1` family, mid-word
  `t`-jumps) are search-order artifacts: the canonical plan covers
  every instance uniformly.

## 5. What this supersedes, and the new residue

Superseded: the exchange-template ladder, the reordered-spelling/heap
availability program, the persistence-monodromy reduction, and the
jump-scheduling question — the entire normal-form obligation list of
the two previous notes.  The Prepend Lemma's role is also simplified
for this application: the closedness/orthogonality/value-absence
transports above are self-contained.

Lemma 9 residue now:

1. Mixed-side runs and mid-excursion anchoring (residue (i)).  The
   same calculus should extend: `P`-level definedness at each trade
   reduces via the companion relation to value presence/absence on
   `E`'s deep walk; presence by closedness, absence by the pullback
   argument.  New case: pullbacks through ADVANCE steps
   (`N(z_j) = {alpha_s} cup s N(z_{j-1})`) can stop at
   `xi = alpha_s` — the stop case needs handling.
2. The link-graph connectivity assembly (residue (iv)).
