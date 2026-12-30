# Projective corners on the quartic product

Date: 2026-12-01T19:01:49+09:00
Agent: Codex
Status: verified-computationally for the matrices, polynomial identities and finite sets specified below.

The ten coordinates consist of the nine product vertices, in quartic-major order, followed by the sink s. The source l belongs to every corner. The calculations use integer matrices and polynomials over ℚ. The passage from these calculations to regular injective dimension, including the reduction covering unbounded source-radical dimensions, is in [the proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-190149-varying-the-source-radical-in-a-projective-corner.md).

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/check_quartic_projective_corners.py) from the repository root.

    uv run python experiments/gorenstein-symmetry-counterexample/check_quartic_projective_corners.py

The run used Python 3.12.11, NumPy 2.5.1 and SymPy 1.14.0. The local certificate records the Cartan matrix, the three determinants, the choices of quotient polynomial, the outcome for each such choice, version numbers and the verifier hash.

The determinants for even Serre powers at a quartic vertex are −4752, −9108 and −9108. The classes of the original quotient and the sink generate an invariant subspace of dimension seven before corner projection. The characteristic polynomial on its quotient is (t+1)(t²+9t+1). Including any single product projective gives dimension ten.

Of the 1,024 corners, 674 contain an excluded affine pair or slice. For the other 350 corners the allowable characteristic polynomials give 356 systems of linear equations for the six independent entries of a symmetric three-by-three matrix. In 260 the linear equations are inconsistent. In 78 there is a unique solution with a nonzero two-by-two minor. In 18 the solutions form a line and their two-by-two minors have greatest common divisor one. The derivation uses a single source with dimensions constant on each affine triple.

For a source radical equal to the old injective at an affine endpoint, the tenth iterate of the original quotient class is nonzero for each of the six endpoints and each of the 512 corners containing it. These 3,072 tests use the full ten-dimensional operator and exact integer arithmetic.

For several independent source vertices, the script interpolates the characteristic polynomial as a linear combination of the minors of a symmetric integral three-by-three matrix. Among the 348 structurally permitted corners with some old product projective, the first excluding primes for constant affine dimensions are 2,3,5,7,11,13,17,31 for 266,55,20,1,1,3,1,1 corners respectively. For the endpoint-injective sums, primes 2 and 3 exclude 272 and 64 corners. The two remaining structurally permitted corners without an old product projective have an invertible restriction on balanced vectors. The [multiple-source argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-193256-several-independent-source-vertices-at-a-projective-corner.md) turns these integer congruences into an obstruction over ℚ.
