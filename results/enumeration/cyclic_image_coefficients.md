# Cyclic image polynomial coefficients

Date: 2026-12-31T17:49:25+09:00
Agent: Codex
Status: verified-computationally

For n=2,3 and each 0≤r<n, evaluate the integer row
e_empty V_r (U−I)^s 1 for 0≤s<2n of
[the decreasing-length proof](../../threads/enumeration/notes/2026-12-31-174925-cyclic-image-quasipolynomials-and-permutation-cells.md).
Endpoint sets use bit positions 0 through n−1. The calculation uses
only integer arithmetic on finite subsets after the mathematical reduction.

Run from the root with Python 3.12.11, standard library, deterministic.

    uv run python experiments/enumeration/cyclic_image_coefficients.py

The file `data/enumeration/cyclic_image_coefficients.json` contains the
following rows in order of increasing n and r.

    1 12 28 16
    4 24 36 16
    1 177 1932 5712 6336 2376
    8 477 3276 7560 7128 2376
    45 1065 5148 9672 7920 2376

The program also checks zero at the next vector and the two expanded
formulas at m=0,...,2n−1 in each residue. The note proves the degree
bound independently for all n.
