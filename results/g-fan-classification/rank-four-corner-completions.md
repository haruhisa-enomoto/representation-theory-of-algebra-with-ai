# Exact geometric completions of the first two corner strata

Date: 2026-09-06T08:09:54+09:00
Agent: Codex
Status: verified-computationally

The [completion theorem](../../threads/g-fan-classification/notes/2026-09-06-080954-corner-atlases-and-exact-completion.md)
justifies the finite formulation. This computation exhausts every connected
corner collection whose necessary set of full-support rays has cardinality
at most ten. The interval selects whole collections; no cone, ray, or model
cap truncates a selected case. The resulting fans satisfy the geometric
conditions in that theorem. Their algebraic realization is unresolved.

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --max-interior-rays 5 --out data/g-fan-classification/rank-four-corner-completions-0-5.json
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 6 --max-interior-rays 10 --out data/g-fan-classification/rank-four-corner-completions-6-10.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-0-5.json --out data/g-fan-classification/rank-four-corner-completions-0-5-verification.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-6-10.json --out data/g-fan-classification/rank-four-corner-completions-6-10-verification.json
```

Backend: Python 3.12.11, SymPy 1.14.0, NumPy 2.5.1, Z3 5.0.0. All
geometric arithmetic and constraints are exact. The solver's model order
does not affect the exhausted set. The two input JSON files are
`rank-four-corner-atlases.json` and `rank-four-corner-bound.json` in the
same data directory. Checkpoints record their SHA-256 digests to prevent
reuse against changed large ignored inputs.

| Necessary full-support rays | Collections exhausted | No completion | One completion | More than one |
|---|---:|---:|---:|---:|
| 0–5 | 179 | 54 | 125 | 0 |
| 6–10 | 343 | 241 | 102 | 0 |
| Total | 522 | 295 | 227 | 0 |

The first search ran from 07:55:25 to 07:57:29+09:00 on 2026-09-06;
the second ran from 07:58:18 to 08:08:34+09:00. Every case ended with
UNSAT after all completions were emitted. The outputs contain each case's
candidate counts, flag cuts, elapsed time, exhaustion status, and every
completion's rays and maximal cones.

The verification program checks all emitted fans' exact orthant volumes,
unimodularity, convex supporting inequalities, positive mutation relations,
flagness, and prescribed corner agreement. It checks each pair of cones
in the same orthant by rational linear feasibility, independently of the
enumerator's finite separating-normal masks. It also checks that the case
list equals the selected finite stratum. Search exhaustion itself is
inherited from the complete formulation and recorded final UNSAT results;
the verifier does not produce independent UNSAT proofs.

The first verification checked 125 fans and 22,036 cone pairs, completing
at 08:08:58+09:00. The second checked 102 fans and 48,079 cone pairs,
completing at 08:10:03+09:00.
The 227 fans lie in different corner-collection orbits and hence are
pairwise inequivalent under the campaign's group. These are geometric
candidates, not a classification of 227 realizable g-fans. Another 1,495
connected corner collections remain outside these two closed strata.

All four generated JSON files named in the commands are local ignored
outputs. Repeating a search command resumes any incomplete checkpoint,
retries its current failed case, and refuses mismatched input digests or
selection parameters.
