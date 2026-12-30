# Defect annihilator and reachability on the Gorenstein id-2 anchors (GF(2), Loewy 4)

Date: 2026-07-29T11:04:49+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

## Scope (exact)

All 9 certified Gorenstein `id = 2` anchors of the GF(2) Loewy-4
two-vertex strata: 6 from quiver LL, 3 from quiver LT. Input anchor
list: `data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json`
(P-30 probe output; class + key per anchor).

## Command

```
PYTHONPATH=<qpa-python> python3 experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py
```

Engine: qpa rust port (Python binding), PORT_GIT_COMMIT
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, field GF(2).
Output data: `data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json`
(9 rows; data/ is not tracked by git).

## Results

| profile | count | dim Ext²(DA,A) | dim 𝔞 | dim 𝔷' | true lock | dim R (of 10) |
|---|---|---|---|---|---|---|
| LL, domdim 2 | 4 | 2 | 8 | 8 | 0 | 10 = DA |
| LL, domdim 0 | 2 | 9 | 5 | 5 | 4 (full socle) | 2 ⊊ DA |
| LT, domdim 0 | 3 | 7 | 9 | 4 | 0 | 10 = DA |

Headline: on 2 certified Gorenstein anchors the claim-23 reachable
part `R` is a proper submodule of `DA` and the full lock space
`soc(_A A) ∩ l(𝔞)` is the whole socle — the reachability criterion
`R = DA` is strictly sufficient and the γ²-locked-line conditions
have no separating power (claim 40). On those anchors `𝔞 = 𝔷'` and
`R = (l(𝔷'))^⊥` exactly; on the LT domdim-0 anchors `𝔞 ⊋ 𝔷'`
(dim 9 vs 4) and `R = DA`. Both headline anchors were independently
re-verified `id(A_A) = id(_A A) = 2`.

Per-anchor guards: `DA` isomorphic to the sum of indecomposable
injectives; `dim End(DA) = dim A` with `a ↦ a⋆` full rank;
`pd DA = 2`; both commuting squares of every lifted chain map;
per-vertex `Ext²` dims equal via the independent `B = A^op`
syzygy-count route; `𝒫₀` and socle dims match the P-30 output.

Full analysis:
`threads/gorenstein-symmetry-proof/notes/2026-07-29-110449-reachability-criterion-not-necessary-full-strength-fake-locks.md`.
