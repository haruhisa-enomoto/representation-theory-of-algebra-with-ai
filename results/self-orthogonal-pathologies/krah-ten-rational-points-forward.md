# The forward cohomology calculation at ten rational points

Date: 2026-12-05T17:50:08+09:00
Agent: Codex
Status: verified-computationally for the 32 maximal minors specified below over the prime field of order 1,009.

Use the [ten rational points and the Taylor-coefficient convention of the square interpolation calculation](krah-ten-rational-points.md). In five families of plane forms, the kernel dimensions below give the forward second extensions of the exceptional line bundles. All the forward first extensions vanish by Riemann–Roch. This is the additional geometric input used in [the calculation for projected rational points](../../threads/self-orthogonal-pathologies/notes/2026-12-05-175008-projected-rational-points-in-the-perpendicular-of-the-ordinary-full-basis-module.md).

| Degree | Rows × columns | Kernel dimension | Determinants of maximal minors modulo 1,009 |
|---:|---:|---:|---|
| 3 | 9 × 10 | 1 | 159, 367, 804, 863, 44, 351, 151, 745, 899, 740 |
| 10 | 64 × 66 | 2 | 792, 654, 350, 306, 861, 729, 175, 927, 17, 760 |
| 16 | 150 × 153 | 3 | 291 |
| 29 | 460 × 465 | 5 | 279, 225, 747, 625, 943, 461, 140, 975, 705, 296 |
| 35 | 660 × 666 | 6 | 258 |

The multiplicities in the ordered five rows are respectively all one except one zero, all three except one four, all five, all nine except one ten, and all eleven. Each distinguished point runs through the published list of ten in order. For each matrix choose the lexicographically earliest set of linearly independent columns over the prime field. The JSON certificate records the complementary column indices, numbered from zero, and the determinant of the chosen square matrix in the displayed monomial order. Its nonzero residue proves full row rank over ℚ and ℂ. SageMath 9.5 computed all sizes, pivots and residues. A second implementation built the Taylor coefficients by multiplying successively by the affine linear polynomial and used integer row elimination in NumPy 2.5.1 on the selected columns. It agreed on all 32 residues.

Run `uv run sage -python experiments/self-orthogonal-pathologies/verify_krah_rational_points.py --forward` from the repository root. [Verifier](../../experiments/self-orthogonal-pathologies/verify_krah_rational_points.py) · [Mattoo, projected skyscraper sheaves, TeX lines 350–422](https://arxiv.org/abs/2510.26107v1)
