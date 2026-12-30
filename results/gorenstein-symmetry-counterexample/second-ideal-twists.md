# The second ideal twist in the threefold construction

For the marks O(−3), O(−2), O(−1), k, K, I_p and I_p(t), finite_gluing computed the determinant for every nonzero integer t by exact interpolation of the bounded-degree polynomial on each twist chamber. The 85 rational evaluations (17 twists and five return values) leave just t=−3 and t=−1 as reciprocal possibilities. For t=−3 and the specific cyclic return diag(1,−1,2,−2), a further involution grading on the double cover gives determinant 1−4z. The determinants of the full matrices at 2 and 1/2 are −7 and −1. The comparison at 2 fails on both sheets at every new preferred primitive except the point and every new opposite primitive. These results do not determine t=−3 at every cyclic return.

The deterministic verifiers use SymPy 1.14.0 and Python 3.12.11 on Linux x86_64. They were run on December 2, 2026. The [twist calculation](../../experiments/gorenstein-symmetry-counterexample/verify_second_ideal_twists.py) and [character calculation](../../experiments/gorenstein-symmetry-counterexample/verify_antipodal_two_ideals.py) generate the interpolation output and the character output.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_second_ideal_twists.py > data/gorenstein-symmetry-counterexample/second-ideal-twists.txt
    uv run python experiments/gorenstein-symmetry-counterexample/verify_antipodal_two_ideals.py > data/gorenstein-symmetry-counterexample/antipodal-two-ideals.txt
