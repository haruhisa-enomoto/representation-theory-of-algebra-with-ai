# Exact Cartan arithmetic for the specified evaluation-target repairs

Date: 2026-10-24T23:26:20+09:00
Agent: /root
Status: verified-computationally for the specified host matrices and determinant
pairings only. The module, Hom, basicness and resolution proofs are separate
proved/agent arguments, not independently audited or owner-checked.

The calculation concerns five specified construction operations, without a
candidate search. All source-row Hom matrices are over Q. The two projective
targets retain the negative Cartan unit but have infinite global dimension by
the [uniform return theorem](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-projective-evaluation-targets-with-f1-generated-operators-always-return.md).
The other three actual basic algebras have nonunit determinants, which also
excludes finite global dimension. No CDC counterexample is obtained.

| Operation | Determinant |
|---|---:|
| P0 plus Z target, specified W45 source | −1 |
| P2 plus Z target, nonsplit W38 source | −1 |
| Two disjoint injective evaluation images, W54 source | 0 |
| Adjoin D_x to the W42 generator | 3 |
| Exchange J for D_x in the W42 generator | 15 |

The program checks complete intermediate host matrices, their ranks and
adjugates, and the source pairings which determine the final determinants.
It does not compute all final Hom-matrix entries or verify projective
resolutions. The module constructions and relevant Hom counts are supplied
in the linked evidence below.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/evaluation_target_repairs_arithmetic.py
```

The [program](../../experiments/cartan-determinant-counterexample/evaluation_target_repairs_arithmetic.py) embeds the original H16 matrix and every
new column and row it uses. It needs no scratch or ignored data input.
It writes local untracked
`data/cartan-determinant-counterexample/2026-10-24-evaluation-target-repairs-arithmetic.json`.
Python 3.12.11, SymPy 1.14.0; exact integer arithmetic.

- Program SHA256: `94e0d2a31a15dd66004a2b0466932151803bd89f0c9f8d9ec4108ac02e84bee3`
- Certificate SHA256 at this checkpoint: `13a343f7f8963cabc308e5b0e403bac4668ea010696f496e2d9be349a93d117a`

Symbolic evidence:

- [Actual projective-target hosts and extension classes](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-retained-projective-targets-and-the-exact-first-chain-extension-boundary.md)
- [P0-target source](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-a-retained-p0-evaluation-target-gives-an-actual-negative-unit-source.md)
- [P2-target source](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-a-projective-p2-target-supports-a-nonsplit-negative-unit-source.md)
- [Two injective images and basicness](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-two-injective-evaluation-images-exist-but-make-the-cartan-matrix-singular.md)
- [D_x Hom maps, adjunction and exchange](../../threads/cartan-determinant-counterexample/notes/2026-10-24-232620-adjoining-or-exchanging-the-unused-target-gives-nonunit-cartan-determinants.md)
