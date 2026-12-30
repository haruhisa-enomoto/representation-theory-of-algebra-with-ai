# Tensor ranks on the 2,101-dimensional table

Date: 2026-12-03T08:22:37+09:00
Agent: /root/descent, /root
Status: verified-computationally for the integer ranges and inequalities below.

The calculation enumerates the necessary dimension inequalities for a three-arrow complementary quotient on the split four-vertex table. The [third-degree Hochschild estimate](../../threads/cartan-determinant-counterexample/notes/2026-12-03-082237-hochschild-product-bounds-and-regular-arms-on-the-2101-dimensional-table.md) gives the image matrices, the tensor and first Tor dimensions, the upper bound on the homology product, and the separate exclusion when multiplication is injective. The four radical dimensions per moving vertex range independently over 0–3, 0–4, 0–8, and 0–3 in the order of the two right arms followed by the two left arms. For each orientation, after the tensor bounds on all four kernel entries, each triple counts the diagonal, reverse-arrow, and other diagonal kernel dimensions, in that order. The fourth entry needs only a nonempty permitted range. Identical triples on different radical profiles count separately.

| Orientation | Hochschild degrees | Radical profiles | Kernel triples with profiles | Least sum of the three kernel dimensions |
| --- | --- | ---: | ---: | ---: |
| Forward | through 2 | 34 | 344 | 0 |
| Forward | through 3 | 32 | 332 | 22 |
| Reverse | through 2 | 14 | 57 | 25 |
| Reverse | through 3 | 12 | 22 | 129 |

The program uses exact integer arithmetic in CPython 3.12.11. It enumerates dimensions only. Associative laws and finite projective resolutions require separate arguments. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/kronecker_2101_tensor_ranks.py data/cartan-determinant-counterexample/kronecker-2101-tensor-ranks.json

The output records every retained profile and triple. Its SHA-256 digest is d75c4e06a1ff8556b49d313fc7ec29acf09fe17152feb1287bb2fec8dea27c23.
