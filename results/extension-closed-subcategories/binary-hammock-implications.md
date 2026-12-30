# Binary Hom-hammock implication verification

Date: 2026-09-15T22:24:44.253177+09:00
Agent: /root
Status: verified-computationally

## Question and scope

Construct the implication system from pairs of ladder-computed Hom hammocks,
and compare its iterative closures with preserved extension and closure
certificates. All supports in the following four actual finite AR graphs
are checked.

| Algebra | Source field | Indecomposables | Nontrivial grouped rules | Admitted multiplicity vectors | Supports | Closed supports | Maximum rounds |
|---|---|---:|---:|---:|---:|---:|---:|
| k[x]/(x⁴) | GF(5) | 4 | 6 | 17 | 16 | 3 | 2 |
| 1→2←3 | GF(5) | 6 | 5 | 26 | 64 | 35 | 2 |
| Two-cycle modulo all length-three paths | GF(5) | 6 | 6 | 29 | 64 | 29 | 2 |
| D₄ with three arrows into vertex 2 | GF(2) | 12 | 27 | 108 | 4096 | 361 | 3 |

There are 130 unordered pairs, allowing repetition, and 180 admitted vectors
in total. The empty support is included. No algebra/module operation is
executed in this run; the source fields describe the earlier certificates,
not newly performed field computations.

## Construction and checks

The input consists of the previously certified right mesh and translation
matrices. The maintained integer ladder recursion computes normalized Hom
columns H. The program checks H(I−θ+τ)=I and positivity of the sum of
projective Hom coordinates on every indecomposable.

For each U,V, it enumerates all nonnegative vectors m with Hm≤h_U+h_V
and equality at projectives. Residual Hom coordinates bound each choice;
all accepted vectors and all pair-output rules are stored. Witnesses are
checked separately by direct matrix multiplication, and the split vector
is required for every pair. Every preserved actual extension middle is
required to appear in the corresponding pair's admitted vectors.

For each support, three closures agree: forward chaining with the new rules,
forward chaining with the preserved actual extension table, and intersection
of all previously certified closed supersets. The construction reads neither
the extension table nor the closure decisions; they are used only afterward
for verification. No weight solver or circuit construction is called.

This supports the finite implementation scope. The unrestricted categorical
proof is in the [binary implication note](../../threads/extension-closed-subcategories/notes/2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md).
The earlier extension and weight certificates are shared verification inputs,
not independent new module computations.

## Reproduction manifest

- Program: `experiments/extension-closed-subcategories/binary_hammock_implications.py`.
- Command: `uv run python experiments/extension-closed-subcategories/binary_hammock_implications.py`.
- Backend: Python 3.12.11, integer arithmetic and the maintained
  `lib/finite_ar_reconstruction.py` ladder routine; no additional backend.
- Input: `data/enomoto-questions/eno011-extension-check.json`.
- Input SHA-256: `036b5c39d47c07c4a5226d5cd04ca2dd932b6f68745e844dde656a25d5327877`.
- Input regeneration and mathematical conventions:
  [ENO-011 verification report](../enomoto-questions/eno011-extension-check.md).
- Output: `data/extension-closed-subcategories/binary-hammock-implications.json`.
- Output includes input graphs, dimension-vector labels, H, projective marks,
  every pair and multiplicity witness, and every computed closure.
- Deterministic enumeration; no randomness. The run timestamp varies.
- Expected invariants: every entry of the table above; 4,240 matching closures.
