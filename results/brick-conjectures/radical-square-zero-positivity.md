# Radical-square-zero positivity: verification and finite search

Date: 2026-09-11T20:24:39+09:00
Agent: /root
Status: exact finite calculations supporting the linked proved/agent theorem

The [proof](../../threads/brick-conjectures/notes/2026-09-11-202124-radical-square-zero-gamma-positivity.md)
establishes gamma nonnegativity for every tau-tilting finite algebra with
radical square zero over an algebraically closed field. Its edge expansion
also proves gamma monotonicity under arrow and vertex deletion. The finite
search does not prove h-log-concavity in general.

## Commands and software

From the repository root:

```bash
uv run python experiments/brick-conjectures/screen_radical_square_zero_positivity.py --mode weights
uv run --with networkx==3.6.1 python experiments/brick-conjectures/screen_radical_square_zero_positivity.py --mode trees --ranks 2 3 4 5 6 7 8 9 10 11 12
uv run python experiments/brick-conjectures/screen_radical_square_zero_positivity.py --mode pairs
uv run python experiments/brick-conjectures/screen_radical_square_zero_positivity.py --mode decorated
uv run python experiments/brick-conjectures/screen_radical_square_zero_positivity.py --mode summary
```

Python 3.12.11, SymPy 1.14.0, and NetworkX 3.6.1 were used. NetworkX is
needed only for the nonisomorphic undirected tree generator; `uv --with`
supplies this one-off dependency without changing the repository manifest.
All arithmetic is exact integer or rational arithmetic. No random choices
or time limits enter these finite commands. A command error exits loudly;
each finished rank is saved separately, and rerunning the command retries
the requested work without treating a partial rank as complete.

The polynomial inputs are the source-checked Dynkin Narayana formulas and
the proved zero-node identity. These are combinatorial polynomial
calculations, not host-language replacements for module algorithms.

The initial discovery used matching scripts under
`.research-scratch/brick-conjectures/positivity-attack/`:

```bash
uv run --with networkx python .research-scratch/brick-conjectures/positivity-attack/trees.py 4 5 6 7 8 9 10 11
uv run --with networkx python .research-scratch/brick-conjectures/positivity-attack/trees.py 12
uv run --with networkx python .research-scratch/brick-conjectures/positivity-attack/pair_gluing.py
uv run --with networkx python .research-scratch/brick-conjectures/positivity-attack/decorated_paths.py
```

Those completed outputs were copied to the durable data directory. The
single maintained experiment command above consolidates the same logic;
ranks 2 and 3 and the exact weight verification were run from that command.
The successful broad searches were not repeated merely to reproduce bytes.

## Finite Dynkin weights

`--mode weights` checks the formal rational identity underlying the entire
D-series proof, and enumerates all edge subsets for the exceptional trees:

| Type | Edge subsets | Edge inclusion–exclusion weight |
|---|---:|---|
| E6 | 32 | 7z+33z²+10z³ |
| E7 | 64 | 16z+119z²+98z³ |
| E8 | 128 | 44z+472z²+731z³+103z⁴ |

It also checks A2–A10 and D4–D12 as finite sanity checks. The proof of the
unbounded A and D families is the formal generating-series argument in
the note, not extrapolation from these values.

## Oriented-tree scope

The census covers every orientation of every simple undirected tree in
the stated rank, modulo directed graph isomorphism and global opposite.
Fixing one edge orientation loses no opposite class. Canonical rooted-tree
encodings at the center identify duplicates, and disconnection factors
the polynomial. At a mixed vertex the zero-node recurrence reduces the
arrow set. Its source/sink leaves are hereditary Dynkin forests exactly
in the finite cases. An infinite hereditary quotient rejects its parent.

| Rank | All classes | Tau-tilting finite | Rejected infinite | Distinct finite h-polynomials |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 | 1 |
| 3 | 2 | 2 | 0 | 2 |
| 4 | 5 | 5 | 0 | 5 |
| 5 | 15 | 14 | 1 | 13 |
| 6 | 49 | 44 | 5 | 43 |
| 7 | 180 | 156 | 24 | 150 |
| 8 | 701 | 581 | 120 | 568 |
| 9 | 2,891 | 2,293 | 598 | 2,201 |
| 10 | 12,371 | 9,343 | 3,028 | 9,106 |
| 11 | 54,564 | 39,196 | 15,368 | 38,508 |
| 12 | 246,319 | 167,876 | 78,443 | 165,960 |

All 219,511 finite cases pass strict h-log-concavity and gamma
nonnegativity. The saved row for each distinct polynomial contains a
representative arrow list, h-vector, gamma-vector, and smallest exact
ratio h_i²/(h_(i−1)h_(i+1)). Ranks at least 13 and quivers with other
underlying graphs are outside this census.

## Other completed families

The pair screen includes all roots of bipartite A2–A20, D4–D20 and E6–E8,
with source/sink orientation chosen at the identified root. It deduplicates
the pair (whole h-polynomial, root-deletion h-polynomial), giving 314
rooted inputs and 49,454 distinct gluing polynomials. All pass both tests.
These algebras have rank at most 39. The minimum ordinary log-concavity
ratio is about 1.2000, at the central-root D20–D20 gluing.

The decorated-path screen uses every distinct rooted polynomial gadget
from A2–A8, D4–D8 and E6–E8, attached at every vertex of a bipartite A_n
path in the opposite source/sink role. There are 62 gadgets and 30 path
lengths, hence 1,860 specified cases. All pass both tests. Their ranks
are at most 240; this is not an exhaustive rank-240 census. The smallest
ordinary log-concavity ratio is approximately 1.02856.

## The auxiliary gamma-log-concavity counterexample

An additional QPA screen outside radical square zero is reproducible by

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/screen_cyclic_nakayama_positivity.py --ranks 2 3 4 5 6 7 8 9 10
```

It covers all capped cyclic Kupisch series with 2≤c_i≤n and
c_(i+1)≥c_i−1, modulo rotation. Capping projective lengths at n preserves
all bricks and their Hom spaces, by the uniserial argument in the note.
Thus the finite screen represents all connected cyclic Nakayama
C-algebras in these ranks at the level of the tested polynomials.
QPA 0.1.0 computes rational Hom spaces among the n² universal interval
modules. All 66,009 cases pass strict h-log-concavity and gamma
nonnegativity. Counts by rank are

```text
n:      2  3   4   5    6    7     8      9     10
cases:  1  4  15  52  210  796  3175  12468  49288.
```

The successful discovery commands were
`uv run python .research-scratch/brick-conjectures/positivity-attack/nakayama.py 3 4 5 6 7 8 9`
and the same command with `2 10`. Their outputs were preserved when the
script was promoted. The field extension to C is justified by the
complete integral uniserial representatives, not by sampling fields.

For the twelve-vertex auxiliary counterexample:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonlogconcave_gamma.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_nonlogconcave_gamma.py
```

The qpa profile passed before the QPA work. The engine is the Python binding
to the source-faithful Rust QPA port, distribution `qpa-rust` 0.1.0.
The field is Q; modules are right modules with row-vector matrices along
the displayed arrows. All paths of length two are zero.

The 23-dimensional algebra has arrows

```text
1→0, 1→2, 1→4, 0→5, 8→0, 0→10, 0→11,
3→2, 5→6, 7→6, 8→9.
```

The generator uses QPA inverse Auslander–Reiten translation to construct
the E7, D4 and A3 pieces. Their supports meet only at the two zero nodes.
The note proves completeness: 63+12+6−2=79 indecomposables. The verifier
reconstructs all 79 rational matrix modules, checks all 6,241 Hom dimensions,
and counts semibricks by ordered clique enumeration, distinct from the
generator's deletion recursion. Both use the same exact Hom table.

The verified outputs are

```text
h=(1,79,1221,8168,29011,60177,76386,60177,29011,8168,1221,79,1),
gamma=(1,67,485,1053,578,48,4),
gamma_5²−gamma_4 gamma_6=−8.
```

The verifier checks the gamma expansion and strict h-log-concavity.
Extension to C is proved in the note by rational Hom kernels and Dynkin
completeness. No finite-field assertion or owner checking is claimed.

## Local data outputs

All files below are intentionally ignored and can be regenerated by the
commands above:

* `data/brick-conjectures/radical-square-zero-positivity/trees-2.json`
  through `trees-12.json`: census counts and polynomial representatives.
* `data/brick-conjectures/radical-square-zero-positivity/pair-gluing.json`.
* `data/brick-conjectures/radical-square-zero-positivity/decorated-paths.json`.
* `data/brick-conjectures/radical-square-zero-positivity/weights.json`.
* `data/brick-conjectures/radical-square-zero-positivity/summary.json`.
* `data/brick-conjectures/nonlogconcave-gamma.json`: explicit rational
  module certificate and full Hom table.
* `data/brick-conjectures/nonlogconcave-gamma.verification.json`.
* `data/brick-conjectures/cyclic-nakayama-positivity/nakayama-2.json`
  through `nakayama-10.json`.

No computation remains running. The two general owner-selected assertions
remain unresolved; the positive theorem removes radical-square-zero
algebras from the search for negative gamma coefficients.
