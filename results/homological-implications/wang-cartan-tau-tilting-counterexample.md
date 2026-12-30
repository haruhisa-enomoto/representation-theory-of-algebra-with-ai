# Wang's Cartan conjecture: fixed diamond certificate

Date: 2026-09-27T13:52:37+09:00
Agent: /root, recording the computation by /root/fresh_candidates

## Result and scope

The constructing agent generated and checked an exact certificate over F_3
for two connected nine-dimensional right-module algebras on the diamond

```text
a: 1 → 2,  b: 2 → 4,  c: 1 → 3,  d: 3 → 4.
A = kQ/(ab),       B = kQ/(ab-cd).
```

Paths are multiplied in traversal order. The Cartan convention is
`C_ij=dim Hom(P_i,P_j)`. The matrices coincide. If a_s counts basic support
tau-tilting modules with s indecomposable summands, the exact finite output is:

| Algebra | Indecomposables | a_0 | a_1 | a_2 | a_3 | a_4 |
|---|---:|---:|---:|---:|---:|---:|
| A | 14 | 1 | 4 | 10 | 18 | 23 |
| B | 11 | 1 | 4 | 10 | 16 | 15 |

The finite computation corroborates `a_3(A)=18>16=a_3(B)`. The
[symbolic proof](../../threads/homological-implications/notes/2026-09-27-135001-counterexample-to-wang-cartan-monotonicity.md)
separately establishes the needed result over every field, including the
source's algebraically closed fields of positive characteristic. The finite
certificate itself asserts only its F_3 scope.

## Reproduction

Program:
[`wang_cartan_tau_tilting_counterexample.py`](../../experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py).
Backend: the source-faithful Python QPA binding, package `qpa-rust` 0.1.0.
The constructing agent passed the QPA preflight. Inputs are the two fixed
presentations above, without a random seed or a parameter search.

Generate the local certificate from the repository root:

```bash
uv run python experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py --write data/homological-implications/wang-cartan-tau-tilting-counterexample.json
```

Check the saved certificate:

```bash
uv run python experiments/homological-implications/wang_cartan_tau_tilting_counterexample.py data/homological-implications/wang-cartan-tau-tilting-counterexample.json
```

The checker reconstructs the saved modules, checks indecomposability and
pairwise nonisomorphism, inclusion of all projectives, and closure under
irreducible predecessors and successors. It then recomputes the
`Hom(M_i,tau M_j)` data and the support tau-tilting choices. The constructing
agent reports PASS, with 80 checked irreducible endpoints for A and 56
for B. These are checks within the constructing agent's certificate
workflow; no independent audit or lead mathematical recheck was performed.

Local output:
`data/homological-implications/wang-cartan-tau-tilting-counterexample.json`.
SHA-256:
`4b5ef865b79f5234e92340168de798ed79156dde36ee5e98b33d2eefc28b2d8b`.
The program and this manifest are tracked; the JSON is intentionally local
and untracked.

## Literature-discovery output

The separate local file
`data/homological-implications/wang-cartan-monotonicity/citations.json`
contains the complete provider output from:

```bash
uv run python tools/reference_citations.py arxiv:2010.05206v3 --json
```

Semantic Scholar returned 16 citing records and OpenAlex 15, merged to 17
records, with successful pagination on both providers. The exact source
scope and the subsequent screening are recorded in the proof note. This
file is literature-discovery evidence, not mathematical verification.
