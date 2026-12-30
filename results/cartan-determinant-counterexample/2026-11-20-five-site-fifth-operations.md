# Physical cyclic comparisons for five-site negative units

Date: 2026-11-20. Agents: /root, /root/dg, /root/endomorphism, /root/transport.

There are 344 ordinary fourth cyclic classes on the two-color pentagon algebra over ℚ. The specified one-reciprocal-arm model reads 312; opening layout 6 with sixteen opposite action images reads 320. At the displayed higher points, 24 fifth cochains take the joint rank from 320 to 344. Each full signed matrix has determinant −1. The [construction](../../threads/cartan-determinant-counterexample/notes/2026-11-20-015147-pentanary-operations-remove-the-entire-ordinary-fourth-projection.md) identifies the meaning of these ranks and the difference between ordinary projections and full cyclic groups.

The Python programs use CPython 3.12.11 and SymPy 1.14.0. Ordinary multiplication is encoded by the signs, colors, and legal bonds of physical pentagon paths. Integer specializations of ternary cochains use the deterministic SHA-256 rule at seed 1. Nonzero minors modulo 65521 certify lower bounds on rational rank. Fifth cochains are obtained by rational linear algebra on rooted matchings; seed 320 orders the search amongst usable rows. All physical word counts use exhaustive integer enumeration. Integer determinants in the allocation census were computed with GCC 11.4.0, C++17 and checked with signed-overflow instrumentation.

## Replay and local data

From the repository root use the following commands; the twelve outputs live in the indicated data directory. The general-cuts JSON contains the three profiles left, mixed and mixed-alternate.

    programs=experiments/cartan-determinant-counterexample
    outputs=data/cartan-determinant-counterexample

    uv run python "$programs"/verify_five_site_rotated_units.py --four-vanishings > "$outputs"/2026-11-20-five-site-four-cyclic-vanishings.json
    uv run python "$programs"/verify_five_site_projective_arm_loops.py > "$outputs"/2026-11-20-five-site-projective-arm-loops.json
    uv run python "$programs"/verify_five_site_rotated_units.py --reciprocal-arm > "$outputs"/2026-11-20-five-site-reciprocal-projective.json
    uv run python "$programs"/verify_five_site_rotated_units.py --opposite-images 16 --layout 6 > "$outputs"/2026-11-20-opposite-actions-negative-unit.json
    uv run python "$programs"/verify_five_site_rotated_units.py --degree-three-socles site-zero > "$outputs"/2026-11-20-degree-three-socles-at-zero.json
    uv run python "$programs"/verify_five_site_rotated_units.py --degree-three-socles nonneighbors > "$outputs"/2026-11-20-degree-three-socles-nonneighbors.json
    uv run python "$programs"/verify_five_site_rotated_units.py --degree-three-socles general-cuts > "$outputs"/2026-11-20-degree-three-socles-general-cuts.json
    uv run python "$programs"/verify_five_site_rotated_units.py --degree-three-socles site-ranks > "$outputs"/2026-11-20-fifth-cochain-site-ranks.json
    uv run python "$programs"/verify_five_site_mixed_arm_census.py > "$outputs"/2026-11-20-mixed-arm-cyclic-bounds.json
    uv run python "$programs"/verify_five_site_bare_fourth.py > "$outputs"/2026-11-20-bare-core-fourth.json
    uv run python "$programs"/verify_five_site_projective_arm_support.py > "$outputs"/2026-11-20-projective-arm-fourth-support.json
    binary=$(mktemp)
    g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined "$programs"/verify_five_site_projective_allocations.cpp -o "$binary"
    "$binary" > "$outputs"/2026-11-20-projective-allocation-census.json

The first two outputs also have [the earlier comparison record](2026-11-20-five-site-four-cyclic-vanishings.md) and [the projective Ext record](2026-11-20-five-site-projective-arm-loops.md). To replay the square ranks and the two support obstructions on opening 15, run the rotated-units program with `--opposite-images 16`, `--opposite-images 24` and `--opposite-images 28` at its default layout. The target and joint ranks on the selected rows are 320/320, 328/326 and 332/326. The obstruction for the last two follows from 226 rows supported in 224 columns, respectively 238 in 232.

## Expected results

- Opening 6 has 1540 reciprocal pairs and balancing rank 1025. Its 515-dimensional square leaves 64 secondary rows. The one-coefficient group contributes 256 more. The complete rank is 320. For the six-simple unit with 126 external projectives the five signed principal minors are −17, 373, 829, 73635 and −1.
- All five signed eight-simple examples have rank 344 at the recorded comparisons. With unrestricted cuts on the five individual sites the certified rank increments are 24,20,4,20,24. All triples give 24, and the only two pairs below 24 are {1,2} and {2,3}, both at 20.
- The fifth and sixth ordinary cyclic dimensions are bounded by 2090 and 7382. Adjacent opposite projectives give 13,912 fourth cycles before the old fifth budget, and nonneighbor opposite projectives give 14,768 fifth cycles before the sixth budget. In the bare core, 3276 top third classes, 888 image second classes and 776 independent supplementary image functionals give a one-coefficient lower bound of 3164. Removing 515 and 2090 leaves 559 fourth classes.
- Two arrows testing the thirteen far tops give 650 ordinary fifth physical necklaces using the prefix alone and 128 after imposing the left-projective cochain equations. The latter comprise 32 of length seven and 96 of length eight. Capacities on the ordered seven slots are 118,126,126,118,126,118,178.
- Across all 20,475 diagonal allocations the capacity box has 1584 signed units with distinct nonneighbor opposite simple endpoints, each involving at least 15 copies of L₁₃. Across the sufficient set of 11,420 fifth-cochain allocations there are 310 such units, all with at least 33 copies. The census tests every allowed support pattern by multilinearity of the determinant and bounded congruences, and checks each accepted matrix directly.

## Output digests

| Local data filename | SHA-256 |
|---|---|
| 2026-11-20-five-site-four-cyclic-vanishings.json | `a8d5c42fea6d8286d9725800233185dff508924ffb6b2c1ffeecb4a48cfe75a9` |
| 2026-11-20-five-site-projective-arm-loops.json | `c37b790441380a463e8f42eaa1f9d6d849d9ecceda46a6fd91c4c34340fc9512` |
| 2026-11-20-five-site-reciprocal-projective.json | `668cc2fe6fb0cb3ea926b428d912aedb607cc4591ac58c1ba7aa7ad33042370f` |
| 2026-11-20-opposite-actions-negative-unit.json | `da7d90ecd723fc7319aa88c502349ae2c358407450ed9c705191e13d4aee02e7` |
| 2026-11-20-degree-three-socles-at-zero.json | `80cce2e8cc9233b76cd2a4907da1f2a15b2dd6010668a0944aa2a3e77f4169d2` |
| 2026-11-20-degree-three-socles-nonneighbors.json | `5a0eb479ea1fe4584353b459b45660c7f47ac18d82321a8cb6fdb6ed17a4b9fb` |
| 2026-11-20-degree-three-socles-general-cuts.json | `79421c85df8874e4ff3187f51f94dfaf88af8e620367260775fd5509b302e3ec` |
| 2026-11-20-fifth-cochain-site-ranks.json | `a580f4e5873883ca766079d5cb8fcef363459667fa71cbcd1ff1e326190cf7c2` |
| 2026-11-20-mixed-arm-cyclic-bounds.json | `272fe95f786d27d81c6a838fb1177815b56cd805c3116597c8b697a269c3a6c0` |
| 2026-11-20-bare-core-fourth.json | `cd7ad3b2ecf4ea8c3b5cf2b428f82bf0402efff0034b836c0cb663864457142a` |
| 2026-11-20-projective-arm-fourth-support.json | `cbfbbf0ba52ccebbe861be1921455013f304c184bcc4357c7adafb5b729a08c2` |
| 2026-11-20-projective-allocation-census.json | `0cabeb5411f05c0271bc4f41aebe0b9edbd51cc67a0461f3ec8ab9adee39817e` |
