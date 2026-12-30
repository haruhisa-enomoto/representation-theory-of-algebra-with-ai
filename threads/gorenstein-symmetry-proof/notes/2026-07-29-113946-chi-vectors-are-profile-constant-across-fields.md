# Stratum P-35: chi-vectors are profile-constant across fields

Date: 2026-07-29T11:39:46+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Extends the claim-42 Euler computation from the 9 GF(2) anchors to
the 26 GF(3) Gorenstein id-2 anchors of census stratum GS-6
(18 LL, 8 LT, all of algebra dimension 10) — the first contact of
the P-25..P-34 anchor-calibrated theory with a second field.

## Computation (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/compute-euler-chi-vectors-id2-gf3-anchors.py`
(engine: qpa rust port, GF(3); algebras rebuilt through the census's
own `build_algebra_f3` code path). Scope: ALL 26 stratum-GS-6 rows
with status gorenstein and id 2. Per anchor, asserted: dimension 10;
both-side id = 2 re-certified (minimal resolutions of `DA` over `A`
and over `B = A^op` have `P₃ = 0`, `P₂ ≠ 0`); `χ` by two independent
routes (Betti numbers of the `DA_A` resolution; `Ext^*_B(S, B_B)`
via syzygies) plus the claim-42 Cartan assertion; the mirror `χ'`
(right modules against `A_A`, defined since `id(A_A) = 2`) by the
mirrored two routes and mirrored Cartan assertion. Data:
`data/gorenstein-symmetry-proof/euler-chi-vectors-id2-gf3-loewy4.json`.

| profile | count | `χ` | mirror `χ'` | socle mult. (L = R) |
|---|---|---|---|---|
| LL, GF(3) | 18/18 | (1, 1) | (1, 1) | (2,0), (4,0), (0,2) or (0,4) |
| LT, GF(3) | 8/8 | (3, −7) | (−3, 7) | (4, 0) |

## Headline

- Profile-universality: on all 35 known id-2 anchors (9 GF(2) + 26
  GF(3)), `χ` depends only on the quiver class, not on the field or
  the ideal: LL always `(1, 1)`, LT always `(3, −7)`. The Betti
  vectors DO vary across LL anchors (two families), yet `χ` is
  constant — the Euler data of the id-2 locus looks like a
  quiver-class invariant.
- The (B*)-horn is numerically dead on the ENTIRE LL id-2 locus over
  both fields, in both orientations (`χ = χ' = (1, 1)`).
- On the LT locus both orientations are mixed-sign, and the observed
  identity `χ' = −χ` holds on every LT anchor (`χ' = χ` on LL). No
  theory claim; recorded as an open regularity.
- Left and right socle multiplicity vectors agree on every anchor
  and are concentrated at ONE vertex. Consequence for the
  socle-support route (claim 30(c)): a `𝒯`-module has top avoiding
  socle-support vertices, which on these profiles leaves a full
  vertex free — the socle argument alone never kills (B*) here; on
  the LT profile the combined pin is: top supported only at the
  non-socle vertex AND composition vector `∝ (7, 3)`.

## Canonical implications

- Claim 43 (new): the GF(3) extension and profile-constancy.

## Frontier

1. Explain profile-constancy: is `χ(S)` constant on the id-2 locus
   of a fixed quiver class in general (Cartan rigidity under the
   id-2 constraint)? A proof would make `χ` a per-class precomputable
   sieve for all future candidate strata.
2. The `χ' = ±χ` regularity: is `χ'` determined by `χ` at id 2?
3. Carried: horn kills (A*)/(C*); `𝔞 = 𝔷'` dichotomy; (B*) via II3.
