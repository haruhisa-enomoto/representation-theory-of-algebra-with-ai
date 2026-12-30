# The relabeled negative-unit profile and its seventh cyclic comparison

Date: 2026-11-19T22:57:09+09:00
Agent: /root/dg, /root/endomorphism, /root
Status: verified-computationally for the finite incidence ranks, counts and integer determinants stated below.

The [physical profile](../../experiments/cartan-determinant-counterexample/relabeled_single_reverse_profile.json) gives the 27 changes relative to the crossed 165-site incidence, the old connector matrix, and the 76 additional sink exits beyond the existing 71 copies. A crossing change lists the old source and target, the old left leaf and its physical copy, and the new right label (−1 for the unchanged right brick). All indices are zero-based. The private single reverse and its two degree-four compensations are specified in the [construction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-224007-a-single-reverse-quotient-and-two-degree-four-operations.md). The determinant uses equality of their summed signed Euler contributions with the former private incidence.

From the repository root, with CPython 3.12.11, run

    uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --relabeled
    uv run python experiments/cartan-determinant-counterexample/verify_terminal_exchange_165.py --relabeled-unit
    uv run python experiments/cartan-determinant-counterexample/verify_regular_upper_triangles.py
    uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --terminal-triangles

1. The orbit-normalized incoming matrices over GF(256) (modulus 0x11b, stored coefficient order, seed 1) have ranks 340, 1270 and 5680, followed by 17,591 on 18,510 columns and 19,747 target rows. The scalar and first-marked old reciprocal counts include 45 transposed crossed pairs and 1880 first-marked coordinates including the diagonals. The following target has 2156 rows. Incoming matrices and counts
2. Exact integer determinants of orders 30, 45, 80 and 95 all equal −1. The larger matrices retain the fifty private columns before elimination, and the order-45 and order-95 versions retain the diagonal packet. They use the corrected sixth-leaf Euler pairing. Integer determinant output
3. The scalar comparison with one retained regular upper and three lowers has 12,987 columns. Its signed rank over GF(1009) is 5415 on all 5415 regular-regular scalar triangles. The verifier enumerates the lower quiver and the physical regular positions directly. Unique-middle product coefficients are one; all other physical product coefficients use the deterministic hashed integers in the code. Signed scalar matrix output
4. The 99 ordinary leaf terminals and 152 ordinary source terminals occur in 1347 and 1551 scalar triangles respectively. The left-leaf contribution counts physical copies with their old label and is unchanged by the editing of their right factors. Ordinary terminal census

The [rational comparison and the eighth-degree kernel](../../threads/cartan-determinant-counterexample/notes/2026-11-19-225709-a-negative-unit-with-vanishing-relative-seventh-cyclic-homology.md) use the finite minors together with the Yoneda identifications, the outgoing fillings and the upper-count filtration.
