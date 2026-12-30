# The interpolation tests at ten rational points for Krah's collection

Date: 2026-12-05T17:14:25+09:00
Agent: Codex
Status: verified-computationally for all 32 specified matrices over the prime field of order 1,009.

The blow-up of the projective plane at the following ten points, written in affine coordinates, satisfies the cohomology vanishings used in Krah's proof that thirteen line bundles form a nonfull exceptional collection. The computation certifies an explicit configuration over ℚ and over ℂ. [Krah, TeX lines 459–502](https://arxiv.org/abs/2304.01269v2) · [The resulting 130-simple module example](../../threads/self-orthogonal-pathologies/notes/2026-12-05-171141-a-faithful-nontilting-module-whose-classes-form-an-integral-basis.md)

    (16,13), (8,25), (23,21), (25,14), (20,14),
    (0,11), (7,18), (10,7), (10,21), (30,16).

For degree d, the column for xᵃyᵇ ranges over a+b≤d, ordered first by total degree and then by a, both increasing. For a point (x₀,y₀) of multiplicity m, take one row for each i+j<m, ordered by total degree then i. Its entry is the coefficient of uⁱvʲ in (x₀+u)ᵃ(y₀+v)ᵇ. This Taylor-coefficient matrix has kernel exactly the plane forms of degree d with the specified multiplicities, on homogenizing in the affine chart. For three of the rows below the exceptional multiplicity is taken at each of the ten points in the order printed above.

| Degree | Multiplicities | Matrix order | Determinants modulo 1,009 |
|---:|---|---:|---|
| 6 | 2 except one 1 | 28 | 81, 902, 428, 658, 605, 706, 639, 810, 269, 242 |
| 13 | 4 except one 5 | 105 | 712, 181, 213, 624, 569, 958, 844, 820, 218, 374 |
| 19 | All 6 | 210 | 722 |
| 32 | 10 except one 11 | 561 | 532, 64, 3, 453, 895, 370, 543, 662, 98, 83 |
| 38 | All 12 | 780 | 127 |

Every determinant is a nonzero integer because its residue is nonzero. These are exactly the five types of positive-degree divisors requiring interpolation in Krah's proof. The other vanishings used there follow from a negative degree on the plane or from the difference of two distinct exceptional divisors. The certificate establishes the 32 ranks; the nonfull collection and the ordinary module conclusions follow by the geometric and representation-theoretic arguments in the linked note.

Run `uv run sage -python experiments/self-orthogonal-pathologies/verify_krah_rational_points.py` from the repository root. The [verifier](../../experiments/self-orthogonal-pathologies/verify_krah_rational_points.py) used SageMath 9.5 on x86-64. Its deterministic output is the local certificate, which records every multiplicity, order and residue. An independent elimination routine over the same prime using NumPy 2.5.1 with signed 64-bit integer arithmetic agreed on all 32 residues. Field reduction was applied after each pivot operation, keeping every intermediate product below 1,009².
