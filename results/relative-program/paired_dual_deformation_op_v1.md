# Paired dual deformation cubes for relative OP

Date: `2026-07-12 11:05:16 JST`

## Scope and result

The computation uses the present-indecomposable grading and compares `R_def(E_D(A);q)` with `R_def(E_{D^vee}(A^op);q)`, where every wall ending at `Z` is transported to the opposite wall ending at `D_k(tau Z)`. Labels are never reused without this transport.

- Field: `GF(2)`.
- Paired vertex comparisons: `50`.
- Graded relative-OP failures: `0`.
- Weak relative-OP failures: `0`.
- Unimodality failures among all compared profiles: `0`.
- Bottom-heaviness failures among all compared profiles: `0`.
- Palindromic profiles among all compared profiles: `56` of `100`.

Thus every tested vertex satisfies graded, hence weak, relative OP. This is a complete-cube statement for the listed examples, not a claim for arbitrary exact categories.
The type-A list is symmetry-reduced: the displayed opposite cubes are the other A2 orientation and the two missing A3 orientations, so the result covers every orientation of A2 and A3.

## Recomputed data, imported wall labels, and anchors

For a source set `C`, QPA computes generation of a target and the factorization of every map from each inactive AR end through `add C`. The resulting closure is the trace-defect deflation closure. Every cube was checked at the Boolean split vertex, for coefficientwise monotonicity under refinement, for the top-coefficient identity `[q^(n-1)] = n-|D|`, and for the convex-geometry axioms.
The Hom bases, image spaces, composite spaces, closed families, and all rank profiles on both sides are newly recomputed by this command. Only the AR wall sets and tau transport labels are imported: the type-A rows come from `data/exact_structure_interpolation_small.json` (SHA-256 `4e3e1969d088aa0f1fbc7ceeccd5df5ab1cfdfda5eb95aff7dcf0b915f61bffe`), and the lollipop rows from the separate certificate below. No live `DTr`, almost-split-sequence, or projectivity call is used by this verifier.
Bottom-heavy uses the repository convention `a_k >= a_(n-k)` below the middle. An earlier unrecorded draft had this sign reversed; it was corrected before the JSON and Markdown artifacts were generated.

The lollipop is genuinely chiral: its Gabriel quiver has a unique looped vertex, so every quiver automorphism fixes both vertices, while opposition reverses the unique nonloop arrow. Its wall map comes from the separately generated QPA AR certificate `data/faithful-coefficient/faithful_defect_hypergraph.json` (SHA-256 `74171c239c13264e9d8d527e741511d85d2f3e24b6d31c01e038cc6e6db258ab`), validated against all explicit original/dual module metadata and both tau maps before use.

## Case tables

### A2-R

Source: `kQ with Q: 1->2`. Opposite: `kQ with Q: 2->1`.

Wall transport:

- `M[1,1]` has tau-source `M[2,2]` and is sent to `D(M[2,2])`.

| D | D^vee | common rank profile | unimodal | bottom-heavy | palindromic |
|---|---|---|---:|---:|---:|
| `∅` | `∅` | `[1, 3, 3, 1]` | True | True | True |
| `{M[1,1]}` | `{D(M[2,2])}` | `[1, 2, 2, 1]` | True | True | True |

### A3-RR

Source: `kQ with Q: 1->2, 2->3`. Opposite: `kQ with Q: 2->1, 3->2`.

Wall transport:

- `M[1,1]` has tau-source `M[2,2]` and is sent to `D(M[2,2])`.
- `M[1,2]` has tau-source `M[2,3]` and is sent to `D(M[2,3])`.
- `M[2,2]` has tau-source `M[3,3]` and is sent to `D(M[3,3])`.

| D | D^vee | common rank profile | unimodal | bottom-heavy | palindromic |
|---|---|---|---:|---:|---:|
| `∅` | `∅` | `[1, 6, 15, 20, 15, 6, 1]` | True | True | True |
| `{M[1,1]}` | `{D(M[2,2])}` | `[1, 5, 11, 14, 11, 5, 1]` | True | True | True |
| `{M[1,2]}` | `{D(M[2,3])}` | `[1, 6, 14, 17, 12, 5, 1]` | True | True | False |
| `{M[2,2]}` | `{D(M[3,3])}` | `[1, 5, 11, 14, 11, 5, 1]` | True | True | True |
| `{M[1,1], M[1,2]}` | `{D(M[2,2]), D(M[2,3])}` | `[1, 4, 8, 10, 8, 4, 1]` | True | True | True |
| `{M[1,1], M[2,2]}` | `{D(M[2,2]), D(M[3,3])}` | `[1, 4, 8, 10, 8, 4, 1]` | True | True | True |
| `{M[1,2], M[2,2]}` | `{D(M[2,3]), D(M[3,3])}` | `[1, 4, 8, 10, 8, 4, 1]` | True | True | True |
| `{M[1,1], M[1,2], M[2,2]}` | `{D(M[2,2]), D(M[2,3]), D(M[3,3])}` | `[1, 3, 5, 6, 5, 3, 1]` | True | True | True |

### A3-RL

Source: `kQ with Q: 1->2, 3->2`. Opposite: `kQ with Q: 2->1, 2->3`.

Wall transport:

- `M[1,1]` has tau-source `M[2,3]` and is sent to `D(M[2,3])`.
- `M[1,3]` has tau-source `M[2,2]` and is sent to `D(M[2,2])`.
- `M[3,3]` has tau-source `M[1,2]` and is sent to `D(M[1,2])`.

| D | D^vee | common rank profile | unimodal | bottom-heavy | palindromic |
|---|---|---|---:|---:|---:|
| `∅` | `∅` | `[1, 6, 15, 20, 15, 6, 1]` | True | True | True |
| `{M[1,1]}` | `{D(M[2,3])}` | `[1, 5, 11, 14, 11, 5, 1]` | True | True | True |
| `{M[1,3]}` | `{D(M[2,2])}` | `[1, 6, 14, 17, 12, 5, 1]` | True | True | False |
| `{M[3,3]}` | `{D(M[1,2])}` | `[1, 5, 11, 14, 11, 5, 1]` | True | True | True |
| `{M[1,1], M[1,3]}` | `{D(M[2,2]), D(M[2,3])}` | `[1, 4, 8, 10, 8, 4, 1]` | True | True | True |
| `{M[1,1], M[3,3]}` | `{D(M[1,2]), D(M[2,3])}` | `[1, 5, 10, 11, 8, 4, 1]` | True | True | False |
| `{M[1,3], M[3,3]}` | `{D(M[1,2]), D(M[2,2])}` | `[1, 4, 8, 10, 8, 4, 1]` | True | True | True |
| `{M[1,1], M[1,3], M[3,3]}` | `{D(M[1,2]), D(M[2,2]), D(M[2,3])}` | `[1, 3, 5, 6, 5, 3, 1]` | True | True | True |

### lollipop-in-r3

Source: `k(1 -a-> 2, x:2->2)/(a*x, x^3)`. Opposite: `opposite of (k(1 -a-> 2, x:2->2)/(a*x, x^3))`.

Wall transport:

- `U1` has tau-source `W1` and is sent to `D(W1)`.
- `U2` has tau-source `W2` and is sent to `D(W2)`.
- `W0` has tau-source `U3` and is sent to `D(U3)`.
- `W2` has tau-source `U1` and is sent to `D(U1)`.
- `W3` has tau-source `U2` and is sent to `D(U2)`.

| D | D^vee | common rank profile | unimodal | bottom-heavy | palindromic |
|---|---|---|---:|---:|---:|
| `∅` | `∅` | `[1, 7, 21, 35, 35, 21, 7, 1]` | True | True | True |
| `{U1}` | `{D(W1)}` | `[1, 6, 16, 25, 25, 16, 6, 1]` | True | True | True |
| `{U2}` | `{D(W2)}` | `[1, 7, 20, 31, 29, 17, 6, 1]` | True | True | False |
| `{W0}` | `{D(U3)}` | `[1, 6, 16, 25, 25, 16, 6, 1]` | True | True | True |
| `{W2}` | `{D(U1)}` | `[1, 7, 20, 31, 29, 17, 6, 1]` | True | True | False |
| `{W3}` | `{D(U2)}` | `[1, 7, 20, 31, 29, 17, 6, 1]` | True | True | False |
| `{U1, U2}` | `{D(W1), D(W2)}` | `[1, 5, 12, 18, 18, 12, 5, 1]` | True | True | True |
| `{U1, W0}` | `{D(U3), D(W1)}` | `[1, 5, 12, 18, 18, 12, 5, 1]` | True | True | True |
| `{U1, W2}` | `{D(U1), D(W1)}` | `[1, 5, 12, 18, 18, 12, 5, 1]` | True | True | True |
| `{U1, W3}` | `{D(U2), D(W1)}` | `[1, 6, 16, 24, 22, 13, 5, 1]` | True | True | False |
| `{U2, W0}` | `{D(U3), D(W2)}` | `[1, 6, 16, 24, 22, 13, 5, 1]` | True | True | False |
| `{U2, W2}` | `{D(U1), D(W2)}` | `[1, 7, 18, 25, 22, 13, 5, 1]` | True | True | False |
| `{U2, W3}` | `{D(U2), D(W2)}` | `[1, 7, 18, 25, 22, 13, 5, 1]` | True | True | False |
| `{W0, W2}` | `{D(U1), D(U3)}` | `[1, 6, 15, 22, 21, 13, 5, 1]` | True | True | False |
| `{W0, W3}` | `{D(U2), D(U3)}` | `[1, 5, 12, 18, 18, 12, 5, 1]` | True | True | True |
| `{W2, W3}` | `{D(U1), D(U2)}` | `[1, 7, 18, 25, 22, 13, 5, 1]` | True | True | False |
| `{U1, U2, W0}` | `{D(U3), D(W1), D(W2)}` | `[1, 5, 11, 15, 14, 9, 4, 1]` | True | True | False |
| `{U1, U2, W2}` | `{D(U1), D(W1), D(W2)}` | `[1, 4, 8, 11, 11, 8, 4, 1]` | True | True | True |
| `{U1, U2, W3}` | `{D(U2), D(W1), D(W2)}` | `[1, 5, 11, 15, 14, 9, 4, 1]` | True | True | False |
| `{U1, W0, W2}` | `{D(U1), D(U3), D(W1)}` | `[1, 4, 9, 13, 13, 9, 4, 1]` | True | True | True |
| `{U1, W0, W3}` | `{D(U2), D(U3), D(W1)}` | `[1, 5, 11, 15, 14, 9, 4, 1]` | True | True | False |
| `{U1, W2, W3}` | `{D(U1), D(U2), D(W1)}` | `[1, 5, 11, 15, 14, 9, 4, 1]` | True | True | False |
| `{U2, W0, W2}` | `{D(U1), D(U3), D(W2)}` | `[1, 6, 15, 20, 17, 10, 4, 1]` | True | True | False |
| `{U2, W0, W3}` | `{D(U2), D(U3), D(W2)}` | `[1, 5, 11, 15, 14, 9, 4, 1]` | True | True | False |
| `{U2, W2, W3}` | `{D(U1), D(U2), D(W2)}` | `[1, 7, 15, 18, 15, 9, 4, 1]` | True | True | False |
| `{W0, W2, W3}` | `{D(U1), D(U2), D(U3)}` | `[1, 4, 9, 13, 13, 9, 4, 1]` | True | True | True |
| `{U1, U2, W0, W2}` | `{D(U1), D(U3), D(W1), D(W2)}` | `[1, 4, 8, 10, 9, 6, 3, 1]` | True | True | False |
| `{U1, U2, W0, W3}` | `{D(U2), D(U3), D(W1), D(W2)}` | `[1, 5, 9, 10, 9, 6, 3, 1]` | True | True | False |
| `{U1, U2, W2, W3}` | `{D(U1), D(U2), D(W1), D(W2)}` | `[1, 3, 5, 7, 7, 5, 3, 1]` | True | True | True |
| `{U1, W0, W2, W3}` | `{D(U1), D(U2), D(U3), D(W1)}` | `[1, 3, 6, 8, 8, 6, 3, 1]` | True | True | True |
| `{U2, W0, W2, W3}` | `{D(U1), D(U2), D(U3), D(W2)}` | `[1, 4, 8, 10, 9, 6, 3, 1]` | True | True | False |
| `{U1, U2, W0, W2, W3}` | `{D(U1), D(U2), D(U3), D(W1), D(W2)}` | `[1, 2, 3, 4, 4, 3, 2, 1]` | True | True | True |

## Reproduction

```text
bash tools/uv-run experiments/relative-program/paired_dual_deformation_op.py
```

The machine-readable certificate is `data/relative-program/paired_dual_deformation_op_v1.json`.
