# Computation: directed-path independence-poset echelonmotion counterexample

Date: 2026-08-06T22:22:01+09:00
Agent: codex
Status: verified-computationally

## Question and scope

The computation verifies one exact counterexample to the independence-poset
question in Defant--Jiang--Marczinzik--Segovia--Speyer--Thomas--Williams,
*Rowmotion and Echelonmotion*, arXiv:2507.18230v1, source lines 743--748.

The graph is the directed path

```text
4 -> 3 -> 2 -> 1
```

and the chosen linear extension of `G`-order is `1,2,3,4`.  The resulting
independence poset has eight tight orthogonal pairs.  Only this graph and the
one natural vertebral order induced by that graph linear extension are
verified here; one witness is sufficient to answer the universally quantified
question negatively.

## Conventions and encoding

- A tight orthogonal pair is encoded as `(down, up)` in the conventions of
  Thomas--Williams, arXiv:1805.00815v2.
- Upward covers are flips at the graph vertices in `up`.
- The graph linear extension gives the maximum chain whose cover labels are
  `1,2,3,4`.  The direct analogue of the paper's vertebral word lists the
  upward-cover labels increasingly and appends `5`; lexicographic ordering of
  these words defines the selected vertebral linear extension.
- The Cartan matrix has entry `W[i,j]=1` exactly when the element in row `i` is
  above the element in column `j`.
- The Bruhat permutation is reconstructed over the rationals from all exact
  lower-left submatrix ranks, using the rank criterion in arXiv:2507.18230v1,
  source lines 330--334.  These ranks therefore also have their intended value
  over the complex numbers used in the paper.

## Implementation

- Program: `experiments/paper-conjecture-resolutions/verify-independence-echelon-counterexample.py`
- Backend and version: CPython 3.12.11, standard library only
- Exact arithmetic: `fractions.Fraction`; the Bruhat permutation is recovered
  independently by the paper's lower-left rank criterion and by direct allowed
  upper-triangular row/column elimination.
- Exact command from the repository root:

```text
UV_CACHE_DIR=.research-scratch/paper-conjecture-resolutions/uv-cache uv run --no-sync python experiments/paper-conjecture-resolutions/verify-independence-echelon-counterexample.py
```

- Seed or nondeterminism: none

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/independence-echelon-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-independence-echelon-counterexample.py`
- Expected invariants: 4 graph vertices, 8 tight orthogonal pairs, vertebral
  order `[x0,x3,x5,x1,x6,x2,x4,x7]`, and 1-based Bruhat pivot rows
  `[8,6,7,3,2,5,4,1]`.
- Expected failures:
  `Ech(x4)=x1` while `Row(x4)=x0`, and
  `Ech(x7)=x0` while `Row(x7)=x1`.

The verifier reconstructs the tight orthogonal pairs and labeled flip covers
from the graph; it does not trust those fields merely because they occur in
the certificate.  It then reconstructs both permutations, checks the two
Bruhat algorithms against each other and against the paper's displayed
five-element example, and checks every recorded invariant.

## Result

The certificate verifies successfully.  For this natural vertebral linear
extension of the directed-path independence poset, echelonmotion is not
rowmotion.

## Canonical implications

The paper's independence-poset question has a negative answer under its stated
direct-mimic definition.  The exact finite matrix argument is recorded in the
linked thread note and promoted as `paper-conjecture-resolutions:1`.
