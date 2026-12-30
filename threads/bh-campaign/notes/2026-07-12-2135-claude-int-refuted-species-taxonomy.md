Date: 2026-07-12 21:35 JST
Agent: claude
Type: counterexample

# v2_bislack refutes the global INT-law and the epi dichotomy; the species taxonomy of internal chains

Conventions and strata of `2026-07-12-2000-claude-chain-transport-bijection.md`
and `2026-07-12-2050-claude-pp-law-and-assembly.md`. Run record:
`results/bh-campaign/extended_mesh_battery_v1.md`.

## 1. The counterexample

`v2_bislack`: quiver with vertices `1, 2`, arrows `x : 1→1`, `a : 1→2`,
`b : 2→2`; relations `x² = 0`, `b² = 0`, `xa = ab`. Basic, rep-finite
(engine-verified over GF(2); `n = 9`), `v = 2`, `|Q_1| = 3`.
`rad P_1 = span{x, a, xa}` is indecomposable NON-local (top `S_1 ⊕ S_2`,
simple socle `xa`), so `a(A) = 2` and the level-2 slack is 1.

Measured strata: `B = 1`, `Ch_pp = 0`, `Ch_int = 3` (2 epi + 1 mono);
budgets `dyp = 0`, `inp = 1`, `U_3 = 0`.

- **Conjecture INT of the 2050 note (`Ch_int ≤ U_3 + 2(|Q_1|−a(A))`) is
  REFUTED**: `3 > 0 + 2`.
- **The epi↔U_3 dichotomy is refuted**: 2 epi internal chains with
  `U_3 = 0` — both at the NON-local summand `u = rad P_1` (targets of
  length 1), so non-local summands shed epi chains as well as mono ones
  (comm_square/posets shed mono ones).
- The third chain is MONO at a SIMPLE summand (`u = S_2 = rad P_2 ↪ m`,
  `len m = 3`) and is funded by the in-pair at vertex 2 — a species
  invisible in the first battery.

**BH is NOT threatened**: the full profile passes BH and `Δ₃ = 0` exactly —
the first `v = 2`-with-slack data point (the assembly's residual case), and
every budget slot is exactly consumed.

Counterexample artifacts: this note; certificate
`data/bh-campaign/extended_mesh_battery_v1.json` (config, mesh, strata,
profiles); re-verification script
`experiments/bh-campaign/extended_mesh_battery.py`.

## 2. What the extended battery confirms

1. **Theorem PP survives unchanged** (now 22/22), including the designed
   stress case d4_sink: one radical summand shared by THREE projectives
   gives `Ch_pp = 6 = dyp(3) + inp(3)` — equality exactly as the
   orientation-splitting proof predicts.
2. The branching prediction: a4_branch (quiver `1→2, 1→3, 3→4`) has its
   uniserial `[1/3/4]` (a quotient of `P_1` killing the other radical
   branch) matched by exactly one epi chain — the W-map construction
   behaves as designed at a branching vertex.
3. **The non-local law is now 4/4 and exact**: every non-local radical
   summand `u` carries exactly `2(ℓ(top u) − 1)` internal chains
   (comm_square, poset_n5_a, poset_n5_b: mono pairs; v2_bislack: epi pair).

## 3. Revised species conjectures (replacing Conjecture INT)

For `(P, u)` with `u` a noninjective summand of `rad P`:

- **(S1) non-local species.** If `u` is non-local:
  `#internal chains at (P,u) ≤ 2·(ℓ(top u) − 1)` — 4/4 witnesses, all with
  equality. These are funded by the level-2 slack slots that `u` itself
  creates.
- **(S2) local length ≥ 2 species.** If `u` is local with `rad u ≠ 0`,
  every internal chain at `(P,u)` is epi-type and they are counted by
  uniserial length-3 modules `W = [S_{x(P)}/S_{top u}/S_l]`,
  `S_l | top(rad u)`: the W-modules exist unconditionally (explicit
  quotients of `P`: kill the other radical summands and cut `u` below one
  second-layer vertex — this is why relations cannot obstruct them), and
  `(x, top u)` determines `(P, u)`. Missing for a proof: the matching
  (Hall) condition pairing distinct targets `m` with distinct `l`, and
  exclusion of mono chains at such `u`.
- **(S3) simple species.** If `u = S_l` is simple, internal chains at
  `(P,u)` are mono-type and are funded by in-pairs at `l`: the arrow
  `x(P) → l` is one member, and the non-split extension `u ↪ m` should
  force a second arrow into `l` (v2_bislack realizes this; proof missing;
  collision bookkeeping against Theorem PP's in-pair usage required —
  in v2_bislack PP uses none, and the total consumption is exactly tight).

Assembly plan (updating 2050 §3): Theorem PP + (S1) + (S2) + (S3) with a
global no-double-booking argument for in-pairs would give `Δ₃ ≥ 0` for
`v ≥ 3` via `Σ_u 2(ℓ(top u)−1) ≤ 2·slack ≤ slack·(v−1)`, and the `v ≤ 2`
case would need the exact-consumption pattern (all four `v = 2` data
points, slack or not, have `Δ₃ = 0`; plausible sub-conjecture: `v ≤ 2 ⟹
a_3 = a_{n−3}`).

## Proposed ledger changes

None without owner instruction. If recorded:

1. Mark the 2050 note's Conjecture INT `refuted` (this note §1;
   certificate/script as above); Theorem PP and the assembly identity are
   unaffected.
2. Record the species conjectures (S1)–(S3) as the open level-3 targets,
   with the non-local law (S1) `verified-computationally` at equality on
   its 4-witness scope, and (S2)'s W-module existence as `proved/agent`
   (explicit quotient construction).
3. New sub-question: does `v ≤ 2` force `a_3 = a_{n−3}`?
