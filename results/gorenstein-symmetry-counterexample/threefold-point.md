# A moving point and its second extensions on projective three-space

On December 2, 2026, finite_side computed the character Cartan comparisons for the [four-periodic moving point](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md) and the [partial second-extension planes](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-103525-each-partial-plane-injective-has-infinite-projective-dimension.md). These are deterministic exact matrix computations in Python 3.12.11 and SymPy 1.14.0 on Linux x86_64. The fibre calculations and transfer of finite resolutions are arguments in the linked notes.

The first computation uses sixteen old labels and the point and its extension fibre. Undoing the disk basis changes gives the ordinary proper Hom matrix with rows (1,22),(23,127) and total algebra dimension 1,581. Adding three ambient bundle marks makes the univariate determinant 1. In the commuting-torus test at (t,z)=(3,2) the two reciprocal determinants specialize to 7/3 and 0. The certificate is threefold-point.json, SHA-256 5445ed9e6606cfa0070f7b375edea862c0af7e51dae0f7e1bef885740276d904.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_threefold_point.py --output data/gorenstein-symmetry-counterexample/threefold-point.json
    uv run python experiments/gorenstein-symmetry-counterexample/verify_threefold_point.py --verify data/gorenstein-symmetry-counterexample/threefold-point.json

The second verifier computes the four proper row and column witnesses at tangent character 3 symbolically in the number of two-dimensional subspaces. It additionally checks the full matrices at the three pairs (number of subspaces, period)=(1,4),(2,6),(3,4). The specialized determinant root is 1/(9−72m). The certificate is plane-point-labels.json, SHA-256 480cbb2aa27b6cf25303b12913963f8c853e74532b14a6a706e0d79bb9054026.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_plane_point_labels.py --output data/gorenstein-symmetry-counterexample/plane-point-labels.json
