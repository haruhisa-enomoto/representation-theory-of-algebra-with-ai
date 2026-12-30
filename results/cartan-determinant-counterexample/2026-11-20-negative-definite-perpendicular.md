# A negative-definite perpendicular, rooted fifth cochains, and a tensor-square sign

Date: 2026-11-20. Agents: /root, /root/dg, /root/endomorphism and /root/transport.

The three calculations use CPython 3.12.11 and SymPy 1.14.0. For the quiver quotient the first program uses qpa-rust 0.2.1 over ℚ. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_negative_definite_perpendicular.py > data/cartan-determinant-counterexample/2026-11-20-negative-definite-perpendicular.json
    uv run python experiments/cartan-determinant-counterexample/verify_five_site_rooted_fourth.py > data/cartan-determinant-counterexample/2026-11-20-rooted-fourth.json
    uv run python experiments/cartan-determinant-counterexample/verify_symmetric_square_orientation.py > data/cartan-determinant-counterexample/2026-11-20-symmetric-square-orientation.json

## Exceptional complex

The input is three explicit 3-by-2 integer matrices Aᵢ. There are three arrows xᵢ from the first projective to the second and three yⱼ from the second to the third. In QPA traversal order the four entries of Σᵢⱼ Aⱼᵀ Aᵢ xᵢyⱼ generate the relation ideal. The primitive Hom matrix in source rows is upper triangular with off-diagonal entries 3,5,3 in row order. The quotient has dimension 14. SymPy works over the rationals on the two consecutive maps of the Hom complex. Their product is zero and the ranks are 16 and 20 on terms of dimensions 17,36,20. Evaluation of the original complex at P₁ and P₂ gives ranks 2,7 and 3. Hom from the exceptional complex to the indicated two-term representative has dimensions 5,15,10 and ranks 5,10. The mixed four-path minor is −24. In the order of the two perpendicular basis vectors followed by the exceptional class, the lower row of the Euler matrix is (0,0,1) and the leading block is −I₂. [Construction and mathematical consequences](../../threads/cartan-determinant-counterexample/notes/2026-11-20-021648-a-smooth-negative-definite-perpendicular-and-its-duality.md)

## Cyclic homology on the five-site unit

The second program loads the existing physical five-site verifier and specializes the compatible parameters at seed 1. The signed coefficients are integers. Ranks modulo 65,521 certify rational lower bounds, while the support matching gives an upper bound valid over ℚ. The full comparison has 10,536 rooted cuts. Its obstruction rank is at most 6542, its augmented rank is at least 8377, and the relevant boundary space has dimension at most 1323, leaving at least 512 independent mixed fourth readings. The five one-vertex bounds are 328,294,159,201,278 and the joint bound for vertices 3 and 4 is 329. In the split external part the one-arm fourth count is 3392 and the one-arm fifth count is at least 11,528. With the two-arm counts and the 24 ordinary readings, adding matched high socles in degrees three and four decreases fourth cyclic dimension by exactly 5880. [Exact scope of the attachment](../../threads/cartan-determinant-counterexample/notes/2026-11-20-021648-removing-all-projective-coefficient-fourth-classes-on-the-repaired-five-site-unit.md)

## Symmetric tensor square

The last program uses exact permutation actions and integer determinants. It constructs an order-48 group from quaternion multiplication and four left-coset sets of sizes 24,8,12,4. The certificate includes the resulting signed 48-by-48 Euler target. The entries range from −10 to 2. All 80 subgroup restrictions on orbit-sum lattices have determinant +1. The diagonal action with factor interchange on the tensor square has 59 vertex orbits and its determinant equals −1. The categorical action needed to apply the signed matrix to a smooth source is open. [Integral construction and descent criterion](../../threads/cartan-determinant-counterexample/notes/2026-11-20-021648-a-symmetric-square-detects-negative-orientation-invisible-to-all-subgroups.md)

## Local data

| Filename | SHA-256 |
|---|---|
| 2026-11-20-negative-definite-perpendicular.json | `83000c0ecd9d8081be3cf602f6bc80adb1f19c7dc0169b396784a3fb21e0d388` |
| 2026-11-20-rooted-fourth.json | `456d919474fb64f7ae6ce4d95785ec8595ca6e9f403673783dd0d8bf89557bde` |
| 2026-11-20-symmetric-square-orientation.json | `798a0af202dc76475d7a0391469a71fb939bb8438a7f4a4dc8b22807586d7395` |
