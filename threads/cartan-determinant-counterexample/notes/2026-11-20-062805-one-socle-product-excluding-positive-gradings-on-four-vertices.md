# A smooth four-vertex socle deformation without a geometric positive grading

Date: 2026-11-20T06:28:05+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Let A be the parameter-one fiber of the [twelve-rule family](2026-11-20-061017-two-isomorphic-leaf-corners-on-a-smooth-deformation.md). Over every field it admits a flat one-parameter deformation on the same 2,503-dimensional Peirce spaces. Every fiber has global dimension at most nine. Away from zero, even after extending scalars to an algebraic closure, the algebra has no nonnegative grading with semisimple degree-zero part. The two 21-dimensional leaf corner algebras retain their entire multiplication tables and every radical power retains its original subspace. Thus the primitive quiver still has the numerical exchange, the ordinary and orbit Cartan determinants are still +1 and −1, and the second radical layers still distinguish the leaves.

## The new product

Read paths left to right, in the physical labels of the twelve-rule construction. Put

    z = (2, 38, 1, 17, 19, 37).

This is a normal path from 3 to 3. All 14 composable one-generator extensions to the left and all 9 to the right are zero. The word (19,17) is a zero relation in A, and 19 and 17 are primitive. Write J for the positive ideal, and write c_a for the coefficient of the arrow a on the normal basis. For a primitive arrow this functional kills J². On J define the product over k[s] by

    u * v = uv + s c_19(u) c_17(v) z.

Keep the four vertex idempotents and their actions. The correction respects endpoints. Both the old product uv and the correction belong to J², and z annihilates J on both sides. Hence both bracketings of three elements of J evaluate to their old triple product. All longer products of elements of J also agree with their old values. In particular z belongs to the square for the new multiplication, since its six-arrow product still represents it. The new and old square spans agree by the multiplication formula, and the powers of degree three and higher agree by the triple-product identity. This proves nilpotence, identifies J with the radical in every fiber, and preserves the two corner multiplications directly because the two coefficient functionals vanish on the leaf corners. Flatness follows from the free fixed normal basis.

Give 25,26,27,28 old degree two, 9,10,22,23 old degree three, and each other old generator degree one. These weights grade A. The added component takes old weight two to old weight six, so filtering the new algebra by old weight at least d gives associated graded A. Apply the induced finite-in-each-chain-degree filtration to the normalized relative bar complex computing Tor of the sum of the four vertex simples with itself. Its associated graded is the corresponding bar complex for A. Since A has global dimension at most nine, Tor vanishes in every degree above nine in each new fiber. Minimal projective resolutions over the finite-dimensional split basic algebra give the same upper bound on global dimension.

## Excluding positive gradings after changing generators

Work over an algebraic closure, and take s nonzero. A signed integral grading of the new algebra gives a fixed one-dimensional torus H of automorphisms. Its weights on the old labels, starting from zero and marking the four deleted labels by stars, are

    -40,-31,37,-12,8,8,-4,*,*,41,-8,5,-14,-4,6,*,*,14,24,-16,
    -4,-22,-24,-14,-12,-8,2,4,14,-14,8,-8,-6,-4,12,-12,-6,-14,8.

Every old rule preserves these weights, as does (19,17) → s z. In the Peirce block of each arrow a occurring in z, the H-character space of that arrow has the following complete normal basis.

| a | Paths of the same weight and endpoints |
|---|---|
| 1 | (1) |
| 2 | (2), (2,38,1,37,2) |
| 17 | (17) |
| 19 | (19) |
| 37 | (37) |
| 38 | (38), (38,1,37,2,38) |

These six spaces and the socle test are verified by the standalone [normal-word calculation](../../../experiments/cartan-determinant-counterexample/ordered_socle_grading_rigidity.py). It reconstructs the 2,499 positive basis paths from the ordered composable subsequences and tests exact integer weight equalities. The calculation uses no rank computation or assumption on the characteristic.

Suppose there is a positive grading with semisimple degree-zero part. Its degree-zero idempotents lift the four simple idempotents. Conjugating by a unit, one can take them to be the four displayed vertices. The grading now gives a torus in the algebraic group of vertex-fixing automorphisms. By conjugacy of maximal tori of its reduced identity component, we may conjugate this grading torus into a maximal torus containing H. Positivity is preserved under conjugation. Its elements commute with H and therefore preserve each of the six displayed character spaces. Every listed arrow is primitive. The additional basis vector in each of the spaces for 2 and 38 lies in J², so the grading torus acts on the primitive line for each a by an integer weight d_a. These six integers are all strictly positive under the supposition.

For an element of the grading torus parametrized by t, the image of s z as the product of 19 and 17 is exactly t^(d_19+d_17) s z, since these two entire H-spaces are lines. Compute the coefficient of z in the image of its normal six-arrow expression. Its value is t^(d_2+d_38+d_1+d_17+d_19+d_37). Indeed the only possible extra terms replace 2 or 38 by a displayed five-letter path. Products of six radical factors agree with the old products, and each replacement increases the old homogeneous degree by four, so contributes zero to the coefficient of z. Comparing the two characters on the torus gives the equality of integers

    d_2 + d_38 + d_1 + d_37 = 0.

This contradicts positivity in every characteristic. The proof uses integer characters of a torus, so exponent differences divisible by the characteristic cause no exception. The assertion concerns positive gradings with semisimple degree zero. For example a nontrivial grading concentrated in nonnegative degrees exists by assigning degree one solely to label 4 and zero to the other labels. The example also has a multiplicative filtration with positively graded associated algebra, as used in the proof of smoothness.

The input weights and the six character spaces are reproduced in [the computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-socle-grading-rigidity.md).
