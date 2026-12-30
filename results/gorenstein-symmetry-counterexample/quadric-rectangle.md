# Integral graded Cartan comparisons on the split quadric

On December 2, 2026, finite_side and Codex calculated the marked columns for the four ruling bundles O(a,b), a,b ∈ {−1,0}, on the invariant quadric in the rational four-periodic threefold construction. The last two unshifted marks are the point and the fibre of its universal second extension. In this order all six columns pass on both sides. With the extra point shifted by three, the six original columns pass on the right and the last fails. On the opposite side only the last column passes.

With three extra point shifts in the order −2, −1, 3, the right columns passing are the unshifted point, its fibre, and the point shifted by −2. The opposite columns passing are the unshifted point, its fibre, and the point shifted by 3. The old sixteen disk primitives are already finite. These tests use the full matrix of old and new rows. Even when the coefficients at proper labels are constant, poles in old rows obstruct finiteness.

The deterministic [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_quadric_rectangle.py) uses SymPy 1.14.0 in Python 3.12.11 on Linux x86_64. It constructs both comparisons over the rationals and tests the exact polynomial residual. The projective lattice is integral in the passing columns because the two constant diagonal matrices are unimodular. The output can be regenerated from the repository root with

    uv run python experiments/gorenstein-symmetry-counterexample/verify_quadric_rectangle.py --output data/gorenstein-symmetry-counterexample/quadric-rectangle.json
