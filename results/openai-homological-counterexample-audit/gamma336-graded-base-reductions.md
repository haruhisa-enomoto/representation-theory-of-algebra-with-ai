# Graded base reductions of the 336-dimensional algebra

Date: 2026-10-19T18:13:03.979551+09:00
Agent: /root

The [proof and scope](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-181303-graded-base-reduction-obstructions.md)
classify the stated cyclic-graded reductions and coordinate-generated bases
as possible transports of the original family. There is no smaller witness.

```sh
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_graded_base_reductions.py
```

- Field Q; qpa-rust 0.2.1; SymPy 1.14.0.
- Right modules over the opposite PDF algebra; traversal products.
- Input: `data/openai-homological-counterexample-audit/gamma336-verification.json`.
- Input SHA-256: `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
- Output: `data/openai-homological-counterexample-audit/gamma336-graded-base-reductions.json`.
- Output SHA-256: `43f7f3a222d3eb06b170cccd5dc0ad541c17164e0820bb5fe3bae8b798dde3b9`.

Regenerate the source input by the
[original verification manifest](gamma336-verification.md).
The output contains representative grading parameters, all graded Cartan
profiles, the exact nonintegral evaluations or reduced rational functions,
and topological orders for the acyclic survivors. The coordinate-generated
bases are constructed by exact QPA span images, not monomial filtering.
No randomness is used.

Expected complete scope and invariants:

- Moduli 2 through 8; all nonzero pairs (a,b) modulo d; every nonempty subset
  of the nonzero return-weight spaces; dimension below 336.
- 962 distinct graded Cartan profiles: 44 acyclic with global dimension at
  most four, and 918 with a nonpolynomial original-family Euler row.
- 1,222 distinct cyclic-profile/nontrivial-vertex-class slope tests, all
  nonpolynomial; 1,220 decided by nonintegrality at two and two by exact
  rational functions.
- All 31 proper uniform coordinate-generated bases fail the full-family
  test, with dimensions from 261 through 324 after adding all of J.

These counts concern profiles, not isomorphism classes. The proof extends
slope obstructions to all whole weight components of the family using their
affine Hilbert rows. It does not classify arbitrary further summands or
other module families on cyclic profiles. All checks passed in one complete
standalone run; this is constructing-agent evidence, not an independent audit.
