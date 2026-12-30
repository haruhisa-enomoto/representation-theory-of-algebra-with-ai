# Ruling sheaves with two point-ideal twists and one ambient line

For the two geometric lists in the recurrence note, finite_side computed both normalized return-graded Cartan comparisons over ℚ. One uses three smooth ruling sheaves, the point, and its punctual universal fibre. The other uses all four smooth ruling sheaves, the point, its embedded extension on the smallest ruling, and the fibre of the three second-extension generators of that extension. Both lists also contain I_p(−1), I_p and O(1). In both calculations the constant proper block has determinant 1. The four-dimensional residual matrix has rank three and fourth power zero in each orientation. The full comparisons are therefore integral Laurent matrices.

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_rank_three_ideals.py) constructs the mixed Hom entries, the Euler coordinates and the two residual matrices. The local output gives the matrices and ranks. The December 2, 2026 calculation used SymPy 1.14.0 on Python 3.12.11, Linux x86_64.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_rank_three_ideals.py --output data/gorenstein-symmetry-counterexample/rank-three-ideals.json
