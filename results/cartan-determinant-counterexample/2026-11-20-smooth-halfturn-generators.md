# Finite resolutions and vertex corners of the two smooth four-axis generators

Date: 2026-11-20. Relative resolutions and arithmetic by /root, /root/endomorphism and /root/transport, using the graded four-axis models of /root/dg. CPython 3.12.11, qpa-rust 0.2.1, NumPy and SymPy. All ordinary modules in these replays are right modules over GF(2). The sixteen labels and all matrices use Hom sources in rows. All inputs are deterministic; the recorded map indices for the cycle certificates refer to the pinned QPA engine.

Run from the repository root:

    uv run python tools/research_preflight.py --profile qpa
    d=data/cartan-determinant-counterexample
    x=experiments/cartan-determinant-counterexample
    uv run python "$x/smooth_halfturn_generators.py" > "$d/2026-11-20-smooth-halfturn-generators.json"
    uv run python "$x/halfturn_corner_screens.py" > "$d/2026-11-20-halfturn-corner-screens.json"
    uv run python "$x/halfturn_corner_cycles.py" "$d/2026-11-20-halfturn-corner-screens.json" > "$d/2026-11-20-halfturn-corner-cycles.json"
    uv run python "$x/halfturn_pullback_two_deletions.py" > "$d/2026-11-20-halfturn-pullback-two-deletions.json"

The [smooth-host calculation](../../experiments/cartan-determinant-counterexample/smooth_halfturn_generators.py) resolves every simple up to the actual half-turn, always taking the full ordinary kernel. It checks Hom-exactness, split basicness and the exact global dimensions 6 and 8. The output contains both complete Hom matrices and every projective-cover multiplicity and map index. The rational asymmetry traces are −15 and −9. For each host the restrictions have determinant 64 and the reduced characteristic polynomials are irreducible at the indicated primes.

The [corner screen](../../experiments/cartan-determinant-counterexample/halfturn_corner_screens.py) computes all principal minors modulo 1009 of the first Hom matrix, its orbit matrix, and the indicated reduced cubic matrix. Arithmetic necessary conditions retain 253 masks up to the half-turn. QPA computes actual products to test the zeroth Hochschild homology, primitive loops and arrows between orbit partners, leaving 156. The [interval verifier](../../experiments/cartan-determinant-counterexample/halfturn_corner_cycles.py) matches the complete surviving list to its [input morphisms and action matrices](../../experiments/cartan-determinant-counterexample/halfturn_corner_cycles_input.json), which encode binary matrix rows by nonnegative integers. All 99 maps pass the rank, minimality and splitting tests. Exactly 74 closed sequences cover all survivors and 3,200 nonempty masks in total, before conjugation. Of the 156, precisely 122 omit T₃.

The [two-deletion verifier](../../experiments/cartan-determinant-counterexample/halfturn_pullback_two_deletions.py) computes the ordinary and cubic values at all 29 deletions of two vertices meeting the new pullback pair in the second host. The ordinary/cubic necessary conditions leave three half-turn representatives. Two have recurring nonzero minimal syzygy summands. The two physical corners deleting B,W₂ or gB,W₁ have global dimension eight, verified on all fourteen simples. The same file computes the four-by-four relative Schur matrix of Y,gY,W₁,W₂ over their common fourteen vertices. The mixed pairs with ordinary determinant −1 have cubic value 2. Each of the four seventeen-vertex extensions and the full eighteen-vertex extension has ordinary determinant +1 and cubic value 1.

## Integral resolutions and all sixteen branch choices

The [integral verifier](../../experiments/cartan-determinant-counterexample/four_axis_integral_resolutions.py) uses exact rational QPA projective covers and unimodular ranks of integer Hom equations and evaluated differentials. All 324 Hom lattices of the eighteen-module union commute with every field change. Its 32 minimal simple resolutions have 72 and 94 nonzero differentials for the two original smooth hosts. The six further relative resolutions have projective dimensions 3,3,4,4,4,3. The [proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-054032-integral-minimal-resolutions-for-the-four-axis-generators.md) explains the specialization and the exactness at additional evaluation sources. W in the integral output is W₂, and gW is W₁.

    d=data/cartan-determinant-counterexample
    x=experiments/cartan-determinant-counterexample
    uv run python "$x/four_axis_integral_resolutions.py" --host all > "$d/2026-11-20-four-axis-integral-resolutions.json"
    uv run python "$x/four_axis_branch_euler.py" "$d/2026-11-20-four-axis-integral-resolutions.json" > "$d/2026-11-20-four-axis-branch-euler.json"

The [branch calculation](../../experiments/cartan-determinant-counterexample/four_axis_branch_euler.py) gives all sixteen integer determinants, checks the finite primary decomposition for the Euler isometry result at all nine smooth choices, and extracts the surviving projective terms needed for the complete two-sided Tor matrix.

## Complete all-field corner proof

The [all-field proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-055228-cartan-signs-on-all-65535-corners-over-every-field.md) uses the same 253 necessary arithmetic candidates. The [Ext-word test](../../experiments/cartan-determinant-counterexample/four_axis_corner_ext_words.py) excludes 119 orbits using only the integral Betti numbers. The [simple-return verifier](../../experiments/cartan-determinant-counterexample/four_axis_corner_simple_returns.py) checks 61 [fixed profiles](../../experiments/cartan-determinant-counterexample/four_axis_corner_simple_returns_input.json). These give 95 degree-two and 12 degree-three recurrences in the complement of the 119 cases. Rational commutator ranks give positive radical HH₀ in every characteristic on the remaining 27. The [last verifier](../../experiments/cartan-determinant-counterexample/four_axis_all_field_corner_traces.py) checks equality with the original full list. Use the integral-host and corner-screen inputs from the preceding commands.

    d=data/cartan-determinant-counterexample
    x=experiments/cartan-determinant-counterexample
    uv run python "$x/four_axis_corner_ext_words.py" "$d/2026-11-20-four-axis-integral-resolutions.json" "$d/2026-11-20-halfturn-corner-screens.json" > "$d/2026-11-20-four-axis-corner-ext-words.json"
    uv run python "$x/four_axis_corner_simple_returns.py" > "$d/2026-11-20-four-axis-corner-simple-returns.json"
    uv run python "$x/four_axis_all_field_corner_traces.py" "$d/2026-11-20-halfturn-corner-screens.json" "$d/2026-11-20-four-axis-corner-ext-words.json" "$d/2026-11-20-four-axis-corner-simple-returns.json" > "$d/2026-11-20-four-axis-all-field-corner-traces.json"

## Joint extension and lines crossing the cubic weights

The [joint branch extension](../../experiments/cartan-determinant-counterexample/four_axis_joint_branch_extension.py) constructs Z=K/J²K. Its conjugate branches have the specified integral Hom deficits and the reduced cubic evaluation is 10. The [line calculation](../../experiments/cartan-determinant-counterexample/four_axis_cross_weight_lines.py) checks all eight previously absent GF(2) orbits of line modules and the two sequences starting with ordinary determinant −1. The [integral three-step verifier](../../experiments/cartan-determinant-counterexample/four_axis_integral_three_step_return.py) checks the sign and split third syzygy of the mask-7 nineteen-module generator in all characteristics. It obtains ordinary kernel dimensions 20,11,35 and a split trivial coordinate in the last kernel. All module operations use qpa-rust 0.2.1.

    d=data/cartan-determinant-counterexample
    x=experiments/cartan-determinant-counterexample
    uv run python "$x/four_axis_joint_branch_extension.py" > "$d/2026-11-20-four-axis-joint-branch-extension.json"
    uv run python "$x/four_axis_cross_weight_lines.py" > "$d/2026-11-20-four-axis-cross-weight-lines.json"
    uv run python "$x/four_axis_integral_three_step_return.py" > "$d/2026-11-20-four-axis-integral-three-step-return.json"

For the two smooth exceptional-pullback deletions the positive corner's fourteen projective dimensions are 2,7,6,5,8,8,8,6,6,6,3,3,7,7 in every characteristic. The [all-field deletion argument](../../threads/cartan-determinant-counterexample/notes/2026-11-20-055319-the-two-smooth-pullback-deletions-in-every-characteristic.md) combines the two integral restricted-projective resolutions with permanent Ext words for the remaining singular cases.

    uv run python experiments/cartan-determinant-counterexample/four_axis_integral_resolutions.py --host W-corner > data/cartan-determinant-counterexample/2026-11-20-four-axis-integral-pullback-corner.json
