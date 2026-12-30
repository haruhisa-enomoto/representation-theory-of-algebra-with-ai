# Singular return tables for the additive root sequence

Date: 2026-12-02T17:51:01+09:00
Agent: point_mixed and Codex

The [integral matrix verifier](../../experiments/gorenstein-symmetry-counterexample/verify_additive_return_tables.py) builds the 12-vertex Cartan from its three line-bundle multiplicity matrices. For all six proposed bimodules the necessary outgoing Euler comparison and the numerical iterated right counit hold. The table records the additional constraints on their ordinary right rows. [Proof of the row inequalities](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-174757-generic-fibre-inequalities-for-balanced-right-rows.md).

| Bimodule dimension | Transfer rank | Twist commutator rank | Consequence of row tests |
|---:|---:|---:|---|
| 1,256 | 10 | 4 | Excluded |
| 1,544 | 10 | 4 | Excluded |
| 2,272 | 8 | 0 | Realized with right projective dimension three |
| 6,016 | 8 | 0 | Right projective dimension at least two |
| 5,504 | 10 | 4 | Excluded |
| 8,672 | 10 | 4 | Right projective dimension at least two |

The rank-eight projections commute with tensoring by O(1). The 2,272-dimensional table has an ordinary realization and a closed eight-vertex corner. The verifier also checks the four correction multiplicities in every corner row, its lower bound on projective dimension, and the surviving point class of the right adjoint. [Construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-180103-an-ordinary-split-realization-of-the-eight-vertex-return.md). [Relative projections](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-172033-two-relative-return-tables-and-the-root-orthogonal-euler-form.md) · [Corner calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-174645-the-eight-vertex-corner-and-its-width-one-ideal.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_additive_return_tables.py > data/gorenstein-symmetry-counterexample/additive-return-tables.json
```

Python 3.12.11 and SymPy 1.14.0, exact integer and rational arithmetic. Output SHA-256 is `6473a67e61a8d8d82961bfabc93349800a390507e468f069d5df07a007a6f3f8`. The option `--summary` prints the row witnesses.
