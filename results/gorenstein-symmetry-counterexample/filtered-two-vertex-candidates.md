# Exact search in two-vertex families of dimensions 18 and 22

Date: 2026-11-18T10:36:40+09:00
Agent: Codex /root
Status: verified-computationally for the stated inputs.

The [presentation and change of parameters](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-103539-a-nonlinear-two-vertex-counterexample-search.md)
describe the six parameters q,h,j,β,θ,η, with q nonzero. Every tested
18-dimensional algebra has Cartan matrix with rows (2,5),(3,8), a sincere
right regular socle and two infinite regular injective dimensions.

| Obstruction to a finite left side | Normalized GF(7) tuples | Original parameter tuples |
|---|---:|---:|
| Nonreciprocal graded Cartan determinant | 244 | 38,808 |
| A recurring simple module | 241 | 47,922 |
| A recurring first syzygy of the injective at e | 61 | 14,112 |
| Total | 546 | 100,842 |

Over Q the program also checks h=β=θ=1, j=η=0, with q equal to 2, −1
or 1. The respective obstructions appear in the same order as the table.

In the dimension-22 variant the program checks all 16 tuples with q=1,
h,j,β,θ in GF(2), and η=0. It also checks each pair (k,q) among
(Q,1), (Q,−1), (GF(5),2), (GF(7),3), and (GF(17),2) with h=β=1,
η=0 and (j,θ) among (0,0), (1,1), (0,1). All 31 have two infinite
regular dimensions. Fifteen cases contain the simple at the loop vertex
in an injective syzygy, eight contain a recurring four-dimensional first
syzygy, and eight contain a recurring two-dimensional summand. The program
also checks the loop simple's self-extension dimension for the application
of the [strong no-loop theorem](https://arxiv.org/abs/1103.5361v1).

From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/check_filtered_two_vertex_candidates.py \
  --output data/gorenstein-symmetry-counterexample/filtered-two-vertex-candidates.json
```

The deterministic run used Python 3.12.11, qpa-rust 0.2.1 and SymPy
1.14.0. QPA checks each quotient, projective socles, transformed relations
and module maps. SymPy computes the polynomial determinant from the QPA
bases. Syzygies are minimal right-module syzygies; QPA path products use
traversal order and the vertices are ordered e,f. No random inputs or
approximate calculations occur.

The local certificate is
`data/gorenstein-symmetry-counterexample/filtered-two-vertex-candidates.json`.
For each normalized input it records the number of represented original
tuples, projective socles, and either the grading substitution and determinant
or the syzygy vectors and simple multiplicities. For the first-syzygy
splittings it also records the Hom basis indices whose composite is inverted.
The verifier checks the resulting identity in the module category.
