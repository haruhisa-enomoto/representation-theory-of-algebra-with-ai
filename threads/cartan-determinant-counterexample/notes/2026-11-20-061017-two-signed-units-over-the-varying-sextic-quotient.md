# Signed-unit socle extensions of the ordered sextic family

Date: 2026-11-20T06:10:17+09:00
Agent: /root/transport

The varying sextic quotient has a graded socle extension of dimension 103 whose ordinary Cartan determinant is +1 and whose fixed and anti-invariant determinants are −1. The family is flat and exchange-stable over every field, with its two marked fibers still quotients of the two ordered 2,503-dimensional algebras. Its four fixed-vertex returning directions force exponential simple Tor, even for arbitrary inhomogeneous extensions supported in the same Peirce slots. A second unit-preserving extension of dimension 115 kills those four directions exactly. Different returning arrows still force infinite global dimension there.

Status: proved/agent with exact word and matrix computation, unaudited. Use the arrow numbering and parameter convention of [the varying sextic construction](2026-11-20-061017-varying-quartic-and-sextic-quotients-of-the-ordered-points.md). Write s=1−t; reflection applies g to arrows and interchanges t and s. Parentheses denote a pure dual path coordinate. Adjoining a row at degree n means enlarging the n-th dual output space. All previously specified rows remain included. A new degree-n row whose contractions are already present gives an annihilated socle in the kernel of the map to the previous algebra, provided all later-degree rows are held fixed. The operations below can thus be made by successive socle extensions, adjoining degree-two rows before the degree-three ones that use them.

## First unit

Add three degree-two rows from 0 to 1 and their reflections:

    (18,29),   (37,3),   s(6,10)+t(18,14).

Then add (0,18,29) and (0,37,3) at degree three from 3 to 1, together with their reflections. The source-row Cartan matrix H and its restriction to vectors constant on the exchanged leaves are

    [ 4  5 2  9]           [ 9 2  9]
    [ 5  4 2  9]           [10 1  8]
    [ 5  5 1  8]           [22 3 19].
    [11 11 3 19]

The anti-invariant eigenvalue is 4−5=−1 and the fixed determinant is −1. The layer dimensions are 4,35,28,20,10,4,2.

## The fixed-vertex return and its necessary cost

In the sextic base all four aᵢ=25,26,27,28 from 2 to 3 and b=32 from 3 to 2 are primitive. None occurs in a positive product in its dual word description, so aᵢb=baᵢ=0. Consider any augmented nilpotent extension onto a fiber of this base with the same vertices, allowing arbitrary or iterated socle actions. Write dⱼ for the dimension of the kernel in the (j,j) Peirce space. Lifts of these arrows to the radical can be chosen independently. For U=span(a₁,…,a₄) the two linear product maps

    U → kernel(2,2) ⊕ kernel(3,3),     a ↦ (ab,ba)

have a common kernel of dimension at least 4−d₂−d₃. The notation ab and ba here uses the chosen lifts. Their images in the sextic quotient vanish. The surviving arrow directions stay linearly independent modulo the radical square since this is already true in the quotient.

If the common kernel has dimension h>0, choose a basis c₁,…,cₕ. Repeating the two-letter blocks [cᵢ|b] yields hⁿ cycles of degree 2n in the normalized simple bar from 2 to 2. All adjacent products vanish. The quotient by the radical square has zero normalized bar differential; the images of these tensors there are independent. Thus the cycles give hⁿ independent actual homology classes. In the 103-dimensional family there are no added fixed diagonal dimensions. This gives Tor dimension at least 4ⁿ even for every inhomogeneous extension on its indicated slots. At least four fixed diagonal dimensions are necessary to kill this entire return.

## Four fixed-vertex products suffice for that return

To the 103-dimensional family add the four individual degree-two rows (aᵢ,32) at (2,2). In the folded Cartan matrix the (2,2) cofactor, with 2 the second folded vertex, is −27, so these alone would change its determinant from −1 to −109. Make the following further additions. Each bracket gives a row, and the paired leaf rows carry their indicated reflections.

| Degree | Source and target | New rows |
|---|---|---|
| 2 | 0→0 and reflection | (17,20) |
| 2 | 0→1 and reflection | s(37,2)+t(17,14) |
| 3 | 0→3 and reflection | (18,29,35) |
| 2 | 2→3 | (21,37)+(4,38) |
| 2 | 3→3 | (0,30)+(2,35) |

The final two sums are fixed by exchange. The four leaf diagonal/cross-leaf coordinates together contribute two to the first folded diagonal and leave the anti-invariant eigenvalue −1. The full and folded matrices become

    [ 5  6 2 10]           [11 2 10]
    [ 6  5 2 10]           [10 5  9]
    [ 5  5 5  9]           [22 3 20].
    [11 11 3 20]

Thus the second family has the same three determinants (+1,−1,−1). It has dimension 115. The four critical products are independent new socle vectors; the only positive rows in which any aᵢ or b occurs are the corresponding single words (aᵢ,b). Consequently the subalgebra on these arrows at 2,3 is the two-vertex path algebra with relations baᵢ=0. Projection killing all other radical generators and retaining the two vertex factors gives a retraction, or one may keep the two isolated leaf identities. The right projective at 2 has radical equal to four copies of the projective at 3, and the projective at 3 has radical equal to the simple at 2. Its two simple projective dimensions are one and two. Thus the alternating subcomplex belonging to this retract has no simple Tor in degrees three and higher. This repairs the entire specified return.

## What the repair still needs

The action on a different rank-four star gives a uniform obstruction even if the second extension is varied without a compatible grading. The unused primitive 31 from 0 to 3 and the four reciprocal 3→0 arrows have zero composites in both directions in the sextic base. The entire extension to dimension 115 adds just one diagonal line at leaf 0 and one at vertex 3. As above, the common kernel on the four arrow space has dimension at least two. Repeating blocks starting with 31 gives at least 2ⁿ independent simple Tor classes at leaf 0 in degree 2n. Reflect for leaf 1. For the particular displayed laws the arrows 11 and 31 (and their reflections 34 and 36) occur in no positive row, which the replay checks. At a leaf one can freely use either unused arrow, to 2 or 3, and any of its four reciprocal arrows to return. The intervening products with the next unused arrow vanish too. This gives 8ⁿ classes for the explicit second family at either leaf. The lower bound 2ⁿ concerns arbitrary extension products with the fixed dimensions.

More generally, write a=d₀=d₁, x=d₂ and y=d₃ for diagonal dimensions added over the sextic family. The unused arrows 11 from 0 to 2 and 31 from 0 to 3, their reflections, and the fixed-vertex return each impose a necessary inequality:

    a+x ≥ 4,     a+y ≥ 4,     x+y ≥ 4.

In particular a finite extension needs at least 2a+x+y ≥ 8 physical diagonal additions before taking any off-diagonal sign corrections into account. This is a necessary condition only.

## Why a homogeneous tuning cannot finish the construction

For any finite-dimensional split basic nonnegatively graded algebra with vertex algebra in degree zero and every radical generator of positive degree, finite global dimension would give a polynomial inverse for its graded Cartan matrix H(z). Indeed graded minimal resolutions of vertex simples are finite: a homogeneous projective cover becomes the ordinary minimal cover on forgetting degree, and syzygies of projectives split homogeneously by taking the degree-zero component of the splitting. Resolution coefficients have nonnegative degrees. If H(z) commutes with an exchange, its inverse also preserves the fixed lattice over the integer polynomials. Both determinants restricted to this lattice are units; H(0)=I forces its restricted determinant to be identically 1. This argument uses only degree-wise numerical invariance and applies to every fiber of a fixed graded Peirce profile. More generally, when the nonnegative degree-zero algebra has radical, the sign of this sector agrees with that of its degree-zero matrix under the same finiteness hypothesis by the same evaluation (the simple resolutions can still be generated in nonnegative degrees). A homogeneous construction with a directed degree-zero algebra therefore has the same obstruction.

The two unit profiles above cannot themselves acquire finite global dimension while keeping their positive exchange-invariant grading. The bar bounds give the specified stronger failures for ungraded replacements. They leave open larger mixed-degree extensions intervening simultaneously at the necessary diagonal sites.

## Replay

Run [the standalone verifier](../../../experiments/cartan-determinant-counterexample/ordered_graded_socle_families.py) with uv run python. The verifier reconstructs the ordered endpoint languages and the derivative rows of the sextic family, then applies both tunings. It checks closure under contraction, normality at each special fiber and exchange stability. For each row it finds a word coordinate unique to that row and nonzero, in turn on t=0, t=1 and the complement. The resulting diagonal minors are units at every field point in every characteristic. This verifies flatness and independence without a characteristic assumption and makes the annihilator quotients actual quotients of the ordered endpoints. The [computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-deformation-families.md) gives both full and folded matrices.
