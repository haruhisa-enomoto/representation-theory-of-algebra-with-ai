# Affine boundary of a representation-finite algebra

Date: 2026-11-11T08:15:29+09:00
Agent: OpenAI Codex
Status: exact computation over Q; characteristic-zero extension and
all-parameter family proved in the linked note

The [proof and complete input](../../threads/brick-semibrick-bicompact/notes/2026-11-11-081529-representation-finite-algebras-can-have-affine-boundary-hearts.md)
describe a 26-dimensional algebra with 68 indecomposable modules and a
faithful canonical boundary whose endomorphism algebra has affine type
A-tilde_9. The pair has A in F and d_k A in T; its double centralizer is A.

Run from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_affine_boundary_of_repfinite_algebra.py --write
```

Backend: qpa-rust 0.2.1, Python 3.12.11, exact Q coefficients. Modules
are right modules, matrices act on rows, and paths multiply in traversal
order. The deterministic verifier has no search seed or module-length cap.

Expected checks:

- Dimension of A: 26.
- All 68 admissible strings: counts 10,10,10,12,10,8,8 in dimensions 1--7.
- T has 37 indecomposables and F has 31; their lists partition the census.
- Ten relative Ext-projectives and ten relative Ext-injectives recover
  the five lower and five upper labels through their trace quotients
  and common kernels.
- All labels are rigid bricks; lower-to-upper Hom and Ext^1 vanish.
- G is faithful; A lies in F; d_k A lies in T.
- The cross-Hom matrix is the bipartite ten-cycle in the note.
- Natural boundary dimension vector: (3,6,6,3,3;7,5,5,2,2).
- Natural boundary self-Ext^1 is zero, and its endomorphism space has dimension 26.
- At lambda=1,2,3, the displayed cone has kernel S_0 and cokernel S_1.
- Ext^2_A(S_1,S_0) has dimension two.

The local, untracked certificate is
`data/brick-semibrick-bicompact/affine-boundary-of-repfinite-algebra.json`.
It includes every string, the relative approximation objects, the label
supports, Hom matrix, and sample cohomology vectors. A fresh clone can
regenerate it from the checked-in verifier alone.

Completeness uses the string-and-band classification and the proof that
every admissible walk avoids vertex repetition. The finite sample of
cone parameters is not evidence for the all-parameter assertion; the
note proves that assertion by the displayed matrices. All finite module
checks extend from Q to every algebraically closed characteristic-zero
field as explained there. This is an auxiliary obstruction, not a
counterexample to a campaign conjecture.
