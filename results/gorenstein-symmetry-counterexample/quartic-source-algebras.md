# Directed source algebras on the quartic product

Date: 2026-12-01T19:31:03+09:00
Agent: Codex
Status: verified-computationally for the three class matrices and finite module checks specified here.

The rational algebras and the passage from finite module calculations to infinite regular resolutions are specified in [the construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-193103-arrows-between-source-vertices-and-cancellation-in-the-regular-resolution.md). Run the [matrix verifier](../../experiments/gorenstein-symmetry-counterexample/check_quartic_source_algebras.py) from the repository root.

    uv run python experiments/gorenstein-symmetry-counterexample/check_quartic_source_algebras.py

It used Python 3.12.11 and SymPy 1.14.0. The local output records the integer weight matrices, old dimension columns, algebra dimensions, ranks of the successive matrix powers and verifier hash. The column order matches the module lists in the proof. The matrices, together with the three-layer quiver rule, specify the algebra even when there are thousands of parallel arrows.

| Rational algebra dimension | Source algebra dimension | Bimodule dimension | Total new projective dimension as a vector space | Ranks of successive adjoint powers |
|---:|---:|---:|---:|---|
| 1,300 | 144 | 32 | 176 | 10, 3, 2, 1, 0 |
| 39,364 | 6,400 | 164 | 6,564 | 10, 5, 4, 3, 2, 1, 0 |

The [quartic module verifier](quartic-transfer.md) checks that the (3,1,0) receiver is right orthogonal to the two marked points, and its Serre image is the shift by two of a module of vector (31,16,9). For both marked points the second Serre image is a shift by four of a module of vector (41,22,13). From those two modules to the third marked point M, the Ext dimensions in degrees zero through two are (0,0,10). To the (3,1,0) receiver they are (0,19,0).

The same matrix verifier checks the [characteristic-zero lifted example](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-203118-a-characteristic-zero-receiver-attains-the-fifth-test.md). The source dimension is 10,214,237,645, the final algebra dimension is 61,285,427,554, and the full integral adjoint has ranks 10,7,6,5,4,3,2,1,0. It also checks S⁴v≡v modulo 3 and the unit determinant in the [general obstruction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-203016-the-marked-two-extension-excludes-all-scalar-source-corners.md).

Run the separate receiver certificate from the repository root.

    uv run python experiments/gorenstein-symmetry-counterexample/check_quartic_lifted_receiver.py

It uses qpa-rust 0.2.1 over the prime residue field at 31, in right-row convention for the opposite of the paper-left algebra, and NumPy 2.5.1 with Python 3.12.11. The output records the matrices, Jacobian minor, Serre dimensions and Ext ranks. The characteristic-zero conclusion uses the lifting proof in the note.
