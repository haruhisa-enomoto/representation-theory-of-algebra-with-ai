# Trace-ideal calibration on GF(2) Loewy-4 Gorenstein anchors

Date: 2026-07-29
Thread: gorenstein-symmetry-proof (stratum P-25)
Status: verified-computationally (exact closed scope below)

## What was computed

For every certified Gorenstein algebra with left injective dimension `≥ 2`
in the sibling counterexample-thread GF(2) Loewy-4 two-vertex data, the
trace ideal `𝔷 = tr_{E(A_A)}(A)` of claim 31, its right annihilator
`r(𝔷)`, the projective-injective vertices, `domdim(A_A)`, the
top-multiplicity table of the minimal projective resolution of `DA_A`,
and the derived vertex sets `V_soc`, `V_dead`, `W_+` of claim 32 — with
the four claim-32 theory checks as runtime assertions.

## Exact scope

142 algebras: all certified Gorenstein rows with `id(_A A) ≥ 2` from

- `data/gorenstein-symmetry-counterexample/stratum1-quiver-L-three-arrow-loewy4-gf2.json` (0)
- `data/gorenstein-symmetry-counterexample/stratum1-quiver-T-three-arrow-loewy4-gf2.json` (2)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-LL-quadratic-loewy4-gf2.json` (6)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-LT-quadratic-loewy4-gf2.json` (3)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-DD-quadratic-loewy4-gf2.json` (106)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-3T-quadratic-loewy4-gf2.json` (25)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-2L-main-dim-le21-quadratic-loewy4-gf2.json` (0)
- `data/gorenstein-symmetry-counterexample/stratum2-quiver-2L-tail-dim22plus-quadratic-loewy4-gf2.json` (0)

## Command and provenance

```
uv run python experiments/gorenstein-symmetry-proof/calibrate-trace-ideal-gorenstein-anchors.py
```

Engine: QPA rust port via Python binding (`import qpa`), port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` (also recorded in the data
file's `engine` field). Field GF(2); right modules; `A` basic;
`id(_A A) = pd(DA_A)` recomputed per algebra. Elapsed 4.4 s.

Machine-readable output (gitignored):
`data/gorenstein-symmetry-proof/trace-ideal-calibration-gf2-loewy4.json`
(schema: per-row `key`, dimensions, `m_table`, vertex sets, `checks`).

## Results

All four theory checks pass on all 142 rows (0 failures):
`𝔷+rad` top support = proj-injective vertices (claim 32 II1);
no proj-injective ⟹ `r(𝔷) ≠ 0` (II1(4)); `V_dead = ∅` on Gorenstein
algebras (claim 29 FF3(5)); `𝔷 ≠ A` on non-selfinjective algebras.

Exhaustive profile:

| class | id | count | domdim(A_A) | proj-inj | 𝔷 | r(𝔷) |
|---|---|---|---|---|---|---|
| T, DD, 3T | 3 | 133 | 0 | none | `Hom(E(A_A),A) = 0`, `𝔷 = 0` | `= A` |
| LL, LT | 2 | 5 | 0 | none | `0 ≠ 𝔷 ⊆ rad` (dim 4–5 of 10) | dim 8–9 |
| LL | 2 | 4 | 2 | yes | `𝔷 ⊄ rad` | `= 0` |

Headline: on this set `r(𝔷) = 0 ⟺ domdim(A_A) ≥ 1 ⟺ ∃ proj-injective`
(exactly the 4 LL algebras); all `id = 3` anchors have `Hom(E(A_A), A) = 0`;
`(supp T_0, W_+)` always partitions the two vertices (81 / 61 split).

## Interpretation

See the stratum note
`threads/gorenstein-symmetry-proof/notes/2026-07-29-095843-dominant-dimension-annihilator-and-trace-calibration.md`:
the calibration accompanies Theorem II5 (`domdim(A_A) ≥ 1 ⟹ r(𝔷) = 0`,
hence horn (A*) requires `domdim(A_A) = 0`) and closes frontier item 1 of
the P-24 note.
