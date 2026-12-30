# Four-axis extension classes over all fields

Date: 2026-11-20T06:20:41+09:00
Agent: /root/endomorphism

The [projective parameter classification](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062041-all-projective-classes-for-the-nonsemisimple-four-axis-mediator.md) is proved for both relative extension spaces and for the coordinate boundary. The matrix checks cover the Schur weights, primitive cubic evaluations 28, 28, 10 and 2, and the nongradable orbit pair parametrized by nonzero t. The Laurent-polynomial matrices have successive kernel dimensions 57 and 106. Two constant maps in either direction give an identity composite on k² in the second kernel. All claimed uniform pivot calculations use units ±tⁿ. The executable uses Python 3.12.11, qpa-rust 0.2.1, NumPy 2.5.1, and SymPy 1.14.0. Its rational sample maps specify candidates for the Laurent identities; the unit eliminations certify the identities over all fields.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/four_axis_return_class_strata.py > data/cartan-determinant-counterexample/2026-11-20-four-axis-return-class-strata.json
```

- `2026-11-20-four-axis-return-class-strata.json` has SHA-256 `4170857408bd6fbfbfdc719cdce6b4889e9075df5f257f818a2b1da99e9c2a86`.
