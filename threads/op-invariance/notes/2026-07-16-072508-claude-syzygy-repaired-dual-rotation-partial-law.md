Date: 2026-07-16T07:25:08+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: faithful-endpoint, boundary-signed-cancellation

# Syzygy-repaired dual rotation: a partial normalization law

## Outcome

First concrete implementation of the O13 normalization candidate, with a
genuinely new ingredient discovered en route.  For a quotient-closed `E`,
the componentwise dual of the minimal contravariant presentation of `B_E`
gives the two-term data

    Tr-part:      coker( X-hat -> t_E(X)-hat ),  X notin E,
    stalks:       X-hat for X in E (rotated boundary)
                  and X in Eperp = {X notin E : Hom(add E, X)=0}.

The tested normalization law: (1) **syzygy repair** — every
relation-connectivity block of the Tr module with projective dimension two
is replaced by the presentation of its first syzygy (one step suffices,
global dimension two); (2) **zero-kill selection** — a candidate
submodule-closed `F` with `|F|=|E|` is accepted when the rotated module
`M_rot(E,F) = repaired-Tr + stalk projectives off F` already vanishes on
`F` (no cotorsion correction needed) and passes the faithful-endpoint
acceptance: generator count `n-|F|`, `pd_Gamma M <= 1`, and faithfulness
over `Gamma/(F)`.

The syzygy repair was forced by the smallest control: on `A2`, for
`E={S_2}`, the Tr piece is the simple right module at the vertex `S_2`
with projective dimension two, and its first syzygy is exactly the
coordinate piece the endpoint needs (`Omega(S_(S_2)) = S_(P_1) =
P_1-hat/[S_1]`).  This is a genuine mutation — the complex
`(P_1-hat -> S_2-hat)` is replaced by `(S_1-hat -> P_1-hat)` — not a
splitting.

## Results (exact, GF(2), stated controls)

| control | #L_Q | unique zero-kill image | none | multi | law status |
|---|---:|---:|---:|---:|---|
| A2 | 6 | 6 | 0 | 0 | complete size-preserving bijection |
| linear A3 | 24 | 14 | 7 | 3 | partial |
| inward A3 | 24 | 16 | 6 | 2 | partial |
| lollipop r3 | 20 | 2 | 18 | 0 | collapses |

On `A2` the induced map is the unique size-preserving bijection
(`{S_1} -> {S_2}`, `{S_2} -> {S_1}` via repair, `{P_1,S_1} -> {P_1,S_2}`,
endpoints fixed), and every accepted endpoint is even coordinate.

Failure taxonomy (the concrete surplus-toggle demand):

1. **Faithfulness loss after repair.**  Some repaired blocks drop support
   (e.g. linear A3, `E={S_3}`: both size-matched candidates fail only
   faithfulness).  The repair `T -> Omega T` discards the cover
   projective; the A2 success suggests the correct mutation keeps a
   complement (Bongartz-style) that the current implementation only
   inherits accidentally from the boundary stalks.
2. **Ambiguity pairs.**  Distinct `E` can share the same accepted option
   set (linear A3: `{0,3,4}` and `{3,4,5}` both accept exactly
   `{0,1,2}` and `{1,2,5}`), so the local tests cannot select an owner;
   a globally consistent matching exists but is not locally forced —
   the standing ownership obstruction in a new, sharply localized form.
3. **Loop collapse.**  On lollipop the law fails almost everywhere (2/20),
   so nontrivial endomorphisms/loops break the naive repair; the loop
   controls are again the decisive stress case.

## Infrastructure

The Auslander-category machinery is promoted to
`lib/python/subcat/auslander_category.py` (with unit tests
`test_auslander_category.py`);
`experiments/op-invariance/auslander_coordinate_two_kernel_probe.py` now
imports it (rerun: identical results, only the date field changed).

## Next discriminators

1. Replace the bare syzygy repair by mutation-with-complement: exchange the
   pd-two piece along its cover triangle, keeping the cover projective in
   the module part; retest lollipop first (its total collapse makes it the
   sharpest signal).
2. For ambiguity pairs, test chain-level selectors (rejective-chain data of
   `E`, route G5) and the double-annihilator marked data (`_new6`
   section 6 identity-block provenance) as owner-selecting refinements.
3. If a refined law reaches uniqueness on all four controls, attempt the
   general statement: dual-rotation with mutation normalization realizes a
   canonical size-preserving bijection `L_Q -> L_S` — target-strength, but
   now with a concrete construction to prove or refute.

## Reproduction

- Script: `experiments/op-invariance/two_term_dual_rotation_matching.py`
- Command:
  `uv run python experiments/op-invariance/two_term_dual_rotation_matching.py`
- Certificate: `data/op-invariance/two_term_dual_rotation_matching.json`
- Summary: `results/op-invariance/two_term_dual_rotation_matching.md`
- Scope: A2, linear A3, inward A3, lollipop r3 over GF(2); acceptance
  tests as stated (summand count via top dimension, a proxy recorded as
  such).

## Proposed ledger changes

1. Record under O13 progress: the syzygy-repaired dual-rotation law is
   complete on A2, partial on the A3 controls with the exact failure
   taxonomy above, and collapses on lollipop
   (`verified-computationally`, stated scope).
2. Keep O13 open with the three next discriminators above; no claim-status
   changes.
