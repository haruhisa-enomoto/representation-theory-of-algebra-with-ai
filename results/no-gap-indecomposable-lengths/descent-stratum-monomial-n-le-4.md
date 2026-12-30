# Computation: descent strata over `F_2` (monomial, commutativity, loops; up to five vertices)

Date: 2026-09-02T20:24:00+0900
Agent: claude
Status: verified-computationally

## Question and scope

Search for a gap in the lengths of indecomposables of a non-split
finite-dimensional algebra `A` over `F_2`, presented as the Galois descent
of a split representation-finite algebra `B_0 = F_2 Q / I` along a quiver
automorphism `ρ` (ledger claim 4 of
`threads/no-gap-indecomposable-lengths`). Scope of this record:

- `Q` connected, `n ≤ 5` vertices, no multiple arrows; loops only in the
  loop strata listed below (connectedness of `Q` loses nothing: if `Q` is
  disconnected and `⟨ρ⟩` permutes the components transitively, `A` is the
  restriction of scalars of a split algebra over `F_{2^d}`, covered by
  Bongartz's splitting-field theorem; if not transitive, `A` is a product);
- `ρ` a nontrivial automorphism of `Q` (any order), with `A` the descent
  along the cyclic group `⟨ρ⟩` over `F_{2^d}`, `d = ord ρ`;
- `I = (R) + rad^L` with `R` a `⟨ρ⟩`-stable set of paths of length two;
- `L ∈ {2, 3, 4}` for `n ≤ 3`; `L ∈ {2, 3, 4}` with at most 6 arrows for
  `n = 4`; `L ∈ {2, 3}` with 7 or 8 arrows for `n = 4` (see the separate
  count below);
- candidates identified under relabelling of vertices (conjugating `⟨ρ⟩`
  and transporting `R`).

Only representation-finite `B_0` are analysed. Candidates that QPA's
`IsFiniteTypeAlgebra` decides to be representation-infinite (reasons:
separated quiver not Dynkin, non-distributive, Bongartz criterion) are
recorded and skipped; candidates whose knitting hits the cap are recorded
as undecided.

## Conventions and encoding

- Right modules over `F_2 Q / I` in the Python binding of the Rust QPA port;
  arrow matrices act on row vectors; path products in traversal order.
- `ind B_0` by AR knitting (`lib/ar_knitting_qpa.py`), queue exhaustion as
  the completeness certificate.
- Twist: `(N^ρ)_v = N_{ρ^{-1}v}`, `(N^ρ)_α = N_{ρ^{-1}α}`; orbits found by
  repeated twisting and QPA isomorphism testing.
- Descended length: `Σ_v |⟨ρ⟩_v| [N:S_v] / |⟨ρ⟩_N|` (claim 4). A gap means
  the set of these lengths is not `{1, …, max}`.
- Candidate encoding: vertices `0..n-1`, arrows as `(source, target)`,
  `rho` as the image list, relations as zero paths `(v0, v1, v2)`,
  `level = L`.

## Implementation

- Programs: `experiments/no-gap-indecomposable-lengths/descent_candidates.py`
  (candidate generation, pure Python) and
  `experiments/no-gap-indecomposable-lengths/descent_gap_search.py`
  (QPA analysis, one JSON record per candidate, per-candidate wall-clock
  guard of 20 s in a forked subprocess, knitting cap 100).
- Backend: `qpa` Python binding of the Rust QPA port, port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` (preflight `--profile qpa`
  passed 2026-09-02); Python 3.12.11.
- Commands from repository root:

```text
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 2 --out data/no-gap-indecomposable-lengths/stratum1-n2.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 3 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n3.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 4 --levels 2,3 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n4-arrows6-L23.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 4 --levels 4 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n4-arrows6-L4.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 4 --levels 2,3 --min-arrows 7 --max-arrows 8 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n4-arrows78-L23.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 5 --levels 2,3 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n5-arrows6-L23.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 5 --levels 4 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n5-arrows6-L4.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 6 --rho-first --levels 3 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum1-n6-arrows6-L3.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 2 --loops --max-arrows 4 --budget 20 --out data/no-gap-indecomposable-lengths/stratum3-loops-n2.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 3 --loops --max-arrows 5 --budget 20 --out data/no-gap-indecomposable-lengths/stratum3-loops-n3.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 4 --loops --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum3-loops-n4.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_recheck.py data/no-gap-indecomposable-lengths/stratum3-loops-n4.jsonl --cap 400 --budget 90 --out data/no-gap-indecomposable-lengths/stratum3-loops-n4-recheck.jsonl
```

Loop strata (`--loops`): every candidate has at least one loop; loops are
ordinary arrows for `ρ`, relations, and truncation. The four capped `n = 6` cases were rechecked with cap 400 and 120 s: all
four are representation-finite with 106 indecomposables, no gap. The 14 capped `n = 4`
loop cases were rechecked with `descent_recheck.py` (cap 400, 90 s):
12 are representation-finite (AR quivers of 104, 118, 119, or 194
modules), knitting exhausted, no gap; 2 (both `L = 4`) timed out at 90 s
and were rechecked once more with cap 800 and 600 s: both are
representation-finite with 276 indecomposables, exhausted, no gap. So the
loop `n = 4` row has 349 analysed cases and 0 undecided.

- The `--rho-first` generator enumerates one representative `ρ` per cycle
  type of `S_n` and `⟨ρ⟩`-stable arrow sets; it produces the same candidate
  family (checked: identical canonical-key sets for `n = 4`, 590, and
  `n = 5`, 2663) and is used for `n = 6`.
- Deterministic; no seeds. The `n = 2` run predates the prefilter and the
  guard (all 5 candidates knit to exhaustion).

## Output

Machine-readable: the `.jsonl` files named above under
`data/no-gap-indecomposable-lengths/` (local, untracked). Each record holds
the candidate, `algebra_dimension`, QPA's finite-type decision and reason,
`ind_count`, `exhausted`, the length multiset, `max_length`, `gap`, and
the list of orbits (dimension vector, orbit size, descended length).

## Result

| Stratum | candidates | analysed (knitting exhausted) | skipped as infinite | capped | gaps |
|---|---|---|---|---|---|
| `n = 2`, `L ∈ {2,3,4}` | 5 | 5 | 0 | 0 | 0 |
| `n = 3`, `L ∈ {2,3,4}` | 196 | 28 | 168 | 0 | 0 |
| `n = 4`, `≤ 6` arrows, `L ∈ {2,3}` | 590 | 137 | 447 | 6 | 0 |
| `n = 4`, `≤ 6` arrows, `L = 4` | 544 | 99 | 445 | 0 | 0 |
| `n = 4`, 7–8 arrows, `L ∈ {2,3}` | 4609 | 0 | 4609 | 0 | 0 |
| `n = 5`, `≤ 6` arrows, `L ∈ {2,3}` | 2663 | 636 | 2027 | 0 | 0 |
| `n = 5`, `≤ 6` arrows, `L = 4` | 2499 | 486 | 2013 | 0 | 0 |
| `n = 6`, `≤ 6` arrows, `L = 3` (rho-first generator) | 4680 | 1932 (after recheck) | 2748 | 0 | 0 |
| loops, `n = 2`, `≤ 4` arrows, `L ∈ {2,3,4}` | 33 | 0 | 33 | 0 | 0 |
| loops, `n = 3`, `≤ 5` arrows, `L ∈ {2,3,4}` | 297 | 32 | 265 | 0 | 0 |
| loops, `n = 4`, `≤ 6` arrows, `L ∈ {2,3,4}` | 9169 | 349 (after rechecks) | 8820 | 0 | 0 |

(The 4609 candidates with 7 or 8 arrows are the 5199 candidates with at
most 8 arrows minus the 590 with at most 6; every one of them is decided
representation-infinite by QPA, so this row adds no analysed case.)

Stratum 2 (same pipeline, `--commutations`): `n = 4`, at most 6 arrows,
`L ∈ {3,4}`, ideals generated by a nonempty `⟨ρ⟩`-stable set of
commutativity relations `p - q` between parallel paths of length two, a
disjoint `⟨ρ⟩`-stable set of zero paths of length two, and `rad^L`:

| Stratum | candidates | analysed | skipped as infinite | timeout | gaps |
|---|---|---|---|---|---|
| `n = 4`, `≤ 6` arrows, `L ∈ {3,4}`, commutations | 324 | 80 | 243 | 1 | 0 |
| `n = 5`, `≤ 6` arrows, `L = 3`, commutations | 368 | 126 | 242 | 0 | 0 |

Command:

```text
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 4 --commutations --levels 3,4 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum2-n4-arrows6-L34-comm.jsonl
uv run python -u experiments/no-gap-indecomposable-lengths/descent_gap_search.py 5 --commutations --levels 3 --max-arrows 6 --budget 20 --out data/no-gap-indecomposable-lengths/stratum2-n5-arrows6-L3-comm.jsonl
```

The one timed-out commutativity candidate is `Q` with arrows `0→1, 0→2,
1→0, 1→3, 2→3, 3→2`, `ρ = (0 1)(2 3)`, commutations `0→1→3 = 0→2→3` and
`1→0→2 = 1→3→2`, `rad^4 = 0` (dimension 22). QPA's finite-type decision is
inconclusive; knitting reaches caps 20, 40, and 80 without exhausting
(1.8 s at cap 80) and does not finish at cap 100 within 400 s. It stays
undecided in this record and is presumably representation-infinite.

No gap in any analysed case. Largest descended length observed: 13
(`n = 5`, `L = 4`; `n = 4` with loops). Largest `ind B_0`: 276.

The six capped cases (`n = 4`, six arrows, `L = 3`) were re-knitted with
cap 400 and a 90 s budget (scratch script
`.research-scratch/no-gap-indecomposable-lengths/2026-09-02/recheck.py`):
all six are representation-finite with exactly 104 indecomposables, knitting
exhausted, and no gap. So the `n = 4`, `≤ 6` arrows, `L ∈ {2,3}` row has
143 analysed cases and 0 undecided.

Spot check of the prefilter: 12 randomly chosen skipped candidates
(seed 1) were knitted with cap 150 and a 20 s budget; 10 timed out and 2
hit the cap without exhausting. None knit to a finite AR quiver, consistent
with QPA's infinite-type decisions.

Validation of the pipeline: the hereditary foldings `A_3 → C_2` (lengths
`{1,2,3}`), `D_4 → B_3/C_3` (lengths `{1,…,5}` with multiplicities
`3,2,2,1,1`, the nine positive roots), and the commutative square with the
swap (lengths `{1,2,3}`, 11 indecomposables) agree with hand computation.

## Canonical implications

Negative stratum. Recorded in the thread ledger as a closed finite scope;
no change to the open status of BT0 for artin algebras.
