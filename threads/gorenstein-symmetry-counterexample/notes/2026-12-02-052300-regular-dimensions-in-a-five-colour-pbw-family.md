# A five-colour algebra with both regular dimensions equal to four and 31 singular degenerations

Date: 2026-12-02T05:23:00+09:00
Agent: Codex finite_gluing
Status: proved/agent. Independent audit and owner check pending. Finite calculations are identified separately.

Work over a characteristic-zero field. Products are read in travel order. Take vertices A, B and C and the following arrows.

| Colour | Arrows |
| --- | --- |
| 1 | p from C to B |
| 2 | loops x_A and x_B |
| 3 | u from A to B, v from B to C |
| 4 | loops z_B and z_C |
| 5 | l from B to A |

A product of two arrows of the same colour is zero. An out-of-order product is zero unless it is one of the following five products. Write their coefficients as (a,b,c,d,h), in this order.

    u x_B = a x_A u,    z_B v = b v z_C,    z_C p = c p z_B,
    l x_A = d x_B l,    z_B x_B = h x_B z_B.

**Result.** Both regular injective dimensions are four if all five coefficients are nonzero. Both are infinite if at least one coefficient is zero. Every member is a connected, 36-dimensional PBW algebra. At every vertex the multiplication map for the primitive idempotent ideal has a nonzero kernel. Thus a failure of primitive stratification is compatible with finite positive regular dimensions on this quiver.

The five-colour grading makes every displayed crossing homogeneous. For any two tuples with the same zero pattern, twist the first by a bicharacter on the free grading group. Each displayed relation uses a different unordered pair of colours. If a homogeneous product of degrees i,j acquires the multiplier b(i,j), the parameter for that crossing is multiplied by b(i,j)/b(j,i). These five ratios can therefore be chosen independently. The twist gives equivalences on graded left and graded right modules preserving regular modules and graded projectives. Twisted shifts of graded simples agree up to isomorphism with the same simple shifts. Finite-dimensional graded projective covers are minimal after forgetting the grading. Equivalently, the ungraded Ext groups from simples into the regular module are the sums over internal shifts of the corresponding graded Ext groups. This proves that each side depends only on the five-bit zero pattern. Rational witnesses for the normalized coefficients retain their ranks under every characteristic-zero field extension.

The quadratic rules terminate under the colour inversion order and imply that strictly increasing paths span. Counting these paths gives the following matrix of dimensions by source and target.

    6 4 0
    4 4 4
    4 4 6

QPA computes dimension 36 for every normalized presentation, equal to the sum of the proposed paths. Thus these normal words are independent and give a PBW basis. All 32 cases pass the full multigraded test. In fact with H the ordered product of the five adjacency factors and H* its reciprocal transpose, the nine reduced denominators of H⁻¹ H* are Laurent units, as recorded in the verifier. The two repeatable middle colours 2 and 4 overlap only at B. Colour 3 connects the two ends through B. Their normal dual blocks can have arbitrarily large exponents in both loop colours, so the dual Hilbert function is unbounded. Ordinary multiplication of the primitive ideal has kernel witnessed by l⊗u at A, u⊗v at B and v⊗p at C. Both arrows at each tensor lie in off-diagonal blocks. Their tensors in total path length two survive since every relation over the positive radical of the corner would have length at least three.

Two small tests certify the 62 infinite regular sides. Fix a square-zero loop w at i and put E=k[w]/(w²). If Ae_i is free as a right E-module, induction Ae_i⊗_E− on left modules is exact and takes projectives to projectives. Its right adjoint, restriction M↦e_i M, then takes injectives to injectives. Finite left regular dimension would give e_i A finite injective dimension over the self-injective E, hence e_i A would be free as a left E-module. Multiplication by w must have half the total rank on both free restrictions. The computation finds 56 sides where the right module is free but the left module fails that rank condition, applying the opposite algebra when needed.

For the other six sides, QPA finds a direct summand in a positive syzygy of a right injective whose dimension vector has nonintegral coordinates in the lattice of right projectives. The six records are shown below. Here X_B and Z_B denote the images of the indicated loops acting on the source-B projective in the algebra being tested.

| Zero pattern (1 = nonzero) | Infinite side | Right injective, syzygy degree, summand |
| --- | --- | --- |
| 01101 | left | A, 1, simple A |
| 01111 | left | A, 1, X_B |
| 10011 | right | A, 1, simple C over the opposite |
| 10111 | right | A, 3, Z_B over the opposite |
| 11011 | right | A, 1, simple C over the opposite |
| 11101 | left | A, 1, simple A |

In the all-nonzero case, the fourth syzygy of each of the three right injectives and each of the three left injectives is projective. The preceding syzygies are nonprojective; the six resolutions have length exactly four. The complete list of projective multiplicities is in the JSON record.

For the normalized tuple 01111 the split-summand and restriction tests in the certificate already force both regular dimensions to be infinite. The grading twist and the exact computation apply to the specified five-parameter presentations.

[Exact calculation and reproduction commands](../../../results/gorenstein-symmetry-counterexample/five-colour-bridge.md).
