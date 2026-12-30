# Finite inputs for the 60,896-dimensional Tachikawa construction

Date: 2026-10-09T09:59:09+09:00
Agent: /root
Status: verified-computationally for the core Cartan matrix and the specified injective envelopes

The [construction note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-095909-bounded-tachikawa-algebras.md)
proves, using the earlier all-degree argument, a symmetric Tachikawa II
example of dimension 60896 and a Tachikawa I example of dimension at most
71193 over Q. This computation checks small ingredients and arithmetic;
it does not construct the final algebras or certify their all-degree Ext
statements by computation.

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_tachikawa_dimension_bound.py`.
- Input: `data/auslander-reiten-counterexample/tensor-first-core.json`,
  from the [verified core presentation](tensor-first-core.md).
- Local output: `data/auslander-reiten-counterexample/tachikawa-dimension-bound.json`,
  ignored by Git. It includes the input's SHA-256 hash for provenance.
- Exact invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_tachikawa_dimension_bound.py --output data/auslander-reiten-counterexample/tachikawa-dimension-bound.json
  ```

- If the local input is unavailable, regenerate it first:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_tensor_first_core.py --output data/auslander-reiten-counterexample/tensor-first-core.json
  ```

- Backend: Python QPA binding, `qpa-rust` 0.1.0; Python 3.12.11.
- Run date: 2026-10-09; elapsed 24.97 seconds for the calculation and
  in-memory certificate construction.
- Python QPA preflight passed in this session. No GAP call was used.
- Field: Q, exact rational coefficients, deterministic input.
- Conventions: traversal-order paths; QPA right matrix modules, including
  right modules over the opposite algebra to check the left-module data.

## What is computed

The program reconstructs the 200-dimensional quotient from the predecessor
certificate's quiver and relations, using a restricted input decoder and
QPA for all products and quotient reduction. It verifies the Cartan matrix

    [[32,16,16,8],
     [16,16, 8,8],
     [16, 8,16,8],
     [ 8, 8, 8,8]].

On both sides it computes the first two injective embeddings of the ff-simple
and checks that:

1. The first injective has dimension 32 and socle multiplicities (0,0,0,1).
2. Its quotient by the simple has dimension vector (8,8,8,7).
3. The second injective has dimension 96 and socle multiplicities (0,1,1,0).
4. Both embeddings are injective and both target modules are injective and
   projective.

The output retains all four target-module action matrices, both simple
modules, the two quotient modules, and the vertex matrices of all embeddings.
Tensoring the two resolutions gives the R=E^e injective term dimensions
1024 and 6144; this is an arithmetic consequence, not a materialized
R-resolution.

## Arithmetic consequences of the proof

The construction also uses the earlier
[minimal seed bimodule prefix](minimal-seed-bimodule-prefix.md), whose
computed scope remains degrees 0 through 6. Given that prefix and the
homology argument in the construction note, the present program checks
the following dimension formulas by integer arithmetic:

| Quantity | Value |
|---|---:|
| Three controlled cosyzygies after V_0 of dimension 66864 | 52752, 39664, 29648 |
| Connecting bimodule F | 30048 |
| Triangular algebra Lambda | 30448 |
| Symmetric algebra A_II | 60896 |
| Triangular module Z before deleting projective summands | 164 |
| Induced module M_raw before deleting projective summands | 4736 |
| Upper bound for dim End_(A_II)(M_raw) | 825 |
| Upper bound for dim A_I | 71193 |

It additionally records the full corner-dimension matrix of F and its
left-projective multiplicity matrix, from the proof's formulas. These are
not action matrices of F. The dimensions 60896 and 71193 concern final
algebras in the mathematical construction, but no final algebra, connecting
bimodule or final module was materialized by this run. The constructing-agent
proof remains unaudited and does not establish a minimum.
