# Eight diagonal outputs remove all decomposable reciprocal-arrow returns

Date: 2026-11-20T06:20:41+09:00
Agent: /root/transport

Status: proved/agent with finite normal-word and rank computations, unaudited.

Over every characteristic, there is an irreducible exchange-stable family of 123-dimensional graded algebras extending the [ordered sextic quotient](2026-11-20-061017-varying-quartic-and-sextic-quotients-of-the-ordered-points.md) by successive socle outputs. It adds exactly two diagonal outputs at each of the four vertices. The split Cartan determinant is +1 and its fixed and anti-invariant determinants are −1. Its two marked fibers are quotients of the original ordered algebra A and its translate gA. On a dense open there is no nonzero pair of reciprocal primitive arrows x,y, even after algebraic closure, for which xy=yx=0.

The two marked specializations themselves necessarily retain such a return. More generally the eight corrections do not cure nondecomposable alternating tensors: for this entire Peirce profile, even with inhomogeneous multiplication in the extension, the total simple Tor has exponential limsup growth at least four.

## The missing cross-leaf output

For a unit negative orbit, the anti-invariant eigenvalue is −1. Increasing each leaf diagonal by two in the sextic matrix therefore requires increasing each cross-leaf entry by five. Only four additional quadratic dimensions fit: the sextic already uses two, and both ordered endpoints allow at most six. The ordered length-three cross-leaf paths have zero common rank. There must be a higher-degree output in each direction. A useful additional restriction is that all eight new diagonal dimensions must be available to detect quadratic products to remove even the five previously exhibited arrow families. An additional diagonal row forced to be a prescribed old-arrow contraction can compromise that detection.

Write s=1−t and use the five-term quartic F(t) starting at leaf 0 in the sextic construction. All its terms end in arrow 19. Replace that last arrow by 29 and denote the new quartic by G(t), of endpoints 0→1. Add G(t) and its reflection gG(1−t). They specialize at zero to the normal paths (6,9,12,29) and (38,0,17,19) respectively, and at one to the translated ones. All quadratic contractions of the new quartics are already in the sextic dual spaces. For instance removing the first two arrows gives (12,29) or (17,29), both old constant rows. The new cubic contractions from G are

    s (9,12,29) + t (21,17,29),   (2,12,29),
    (3,12,29) + ts (20,17,29).

Their reflections give three more. The contraction removing the final 29 is an old row. In particular none of the added cubic or quartic contractions requires a new diagonal quadratic row.

## A unit profile with free diagonal product coordinates

In the following list, add each indicated leaf row and its reflection under the old label permutation and t↔s. A word is a pure dual path coordinate.

* At 0→1 add four quadratic rows (18,29), (37,3), s(6,10)+t(18,14), and s(37,2)+t(17,14).
* At 3→1 add the cubic rows (0,18,29) and (0,37,3). At 0→3 add (18,29,35).
* At 0→0 take the two quadratic rows (17,20) and (18,19) and their partners at 1→1. At 2→2 take (25,32) and (26,32). At 3→3 take (0,30)+(2,35) and (1,30)+(3,35).

The final two sums are fixed by exchange. Enlarge each of these last eight diagonal rows independently by ts times an arbitrary quadratic path functional at its own endpoints. This adds no further dimensions. Use the full affine space for the eight coefficient tuples; exchange carries a row and its coefficients to the corresponding other row and permutes the labels within its coefficients. Thus at a given nonspecial parameter, arbitrary bilinear coordinates on specified reciprocal arrow spaces are available. The total parameter space admits the stated symmetry without imposing equality of the paired coefficient choices at that point.

Keep the open locus of constant ranks of the displayed rows; it contains both entire slices t=0,1 since the perturbations vanish there. Before perturbation there are independent coordinate minors on t=0, t=1 and their complement. None of the cubic contractions uses a new diagonal coordinate, so the varying spaces are still closed under contraction. They define flat graded algebras over this invariant irreducible base (equivalently use the row frames on it). Each quadratic addition with higher rows held fixed is a socle extension, followed by the needed cubics and then the two quartics. The normal coordinates at the marked endpoints verify the quotient claim. The [word replay](../../../experiments/cartan-determinant-counterexample/ordered_graded_socle_families.py) checks these facts about the unperturbed rows. Arbitrary perturbations enter only in the free diagonal subspace just described.

The layers have dimensions (4,35,38,28,12,4,2). With source rows the full and folded matrices are

    [ 6  7 2 10]           [13 2 10]
    [ 7  6 2 10]           [12 3  8]
    [ 6  6 3  8]           [26 3 21].
    [13 13 3 21]

The fixed determinant is −1 and the anti-invariant scalar is 6−7=−1. The total added Peirce dimensions over the sextic are (2,5,0,1), (5,2,0,1), (1,1,2,0), (4,4,0,2).

## Exact distinction between endpoints and the generic reciprocal tests

Over an algebraically closed field, regard reciprocal arrows at vertices i,j as a point of the product of the two projective arrow spaces; under the Segre embedding their coefficient tensor has rank one. At ts≠0 the zero-product equations in the sextic base have the following common-zero loci.

* For 0↔2 the base contributes x₆y₂₁=0 on ℙ¹×ℙ³, so the locus has dimension three.
* For 2↔3 there are four arrows in one direction and one in the other, and all products vanish. The locus is ℙ³.
* For 0↔3 use outgoing coordinates x₁₇,x₁₈,x₃₀,x₃₁,x₃₇ and returning coordinates y₀,y₁,y₁₉,y₂₀. In the base x₁₇ multiplies each of the four y coordinates to zero, so x₁₇=0 on the simultaneous zero locus. The remaining equations are x₁₈y₀=x₁₈y₂₀=x₃₇y₀=x₃₀y₁₉=0. Three of these monomials on the two remaining ℙ³ spaces have disjoint variable pairs. Their vanishing imposes at least three coordinate zeros on each irreducible component. The dimension is at most three, with equality seen by keeping only x₃₁ nonzero on the left.

Reflection treats 1↔2 and 1↔3. There are no leaf-leaf primitive arrows and there are no primitive loops. The four added equations for a single reciprocal pair come from the two new diagonal rows at each end. Their restrictions to that Segre are four arbitrary independent bilinear forms in the parameter space: project the four freely chosen functionals onto the four corresponding copies of the pair space. Every fixed projective point imposes four independent linear conditions on the coefficients. The incidence with any of the above loci therefore has dimension at most the parameter dimension minus one. Its image is closed by projectivity. Each pair consequently has a nonempty open where every rank-one pair is detected. Intersect the five opens and the constant-rank open. This proves simultaneous detection over the geometric generic fiber. It also excludes arbitrary radical lifts of such primitive arrows there, by looking at the degree-two term of their products.

At t=0 and t=1 all reverse products (32,a) vanish in the ordered endpoints for a=25,…,28. Only two new diagonal coordinates at 2 can read the four forward products (a,32), so there is a common kernel of dimension at least two. This is unavoidable for this fixed-arrow test on the marked graded quotient fibers. The generic claim is sharper than merely killing the specific coordinate words, but does not state acyclicity of all higher bar tensors.

## Exponential actual Tor on alternating bipartite words

Let E be the vertex algebra. For any augmented nilpotent extension of a sextic fiber with the full added Peirce dimensions above, without a grading assumption, lift the thirty old primitive arrows between the two leaves and the two fixed vertices to the radical. Write V for their E-bimodule span. Exclude arrows between the two fixed vertices in this test. The span maps injectively to the radical modulo its square, by passing to the sextic quotient. On V⊗ₑV write μ for their actual product in the extended radical. Define a quadratic algebra Q on the dual path coordinates with relation space (ker μ)⊥. The degree-n dual of Q is the subspace of V⊗ₑⁿ killed by every adjacent multiplication separately. This is because the annihilator of the sum of all insertions of the quadratic relation space is the intersection of the individual adjacent kernels. These tensors are cycles in the full normalized bar. Projection of the algebra to its radical-square-zero quotient carries them to independent bar tensors there, where the normalized differential vanishes. Consequently the degree-n path dimensions of Q give lower bounds for actual simple Tor.

The number of quadratic relations at any endpoint pair is bounded by the corresponding rank of the old product plus the entire added dimension at that cell. Products of the bipartite arrows have both ends among the leaves or both among the fixed vertices. Between leaves use old ranks bounded by two per cell; add two on each diagonal and five on each cross-leaf cell. On the fixed two vertices the old quadratic ranks are bounded, in order, by (0,2),(2,10); the present additions there are (2,0),(0,2). The full generator count and relation bound are invariant under the leaf exchange even when the individual new maps are not. Their restrictions to vectors constant on the two leaves are

    V̄ = [0 2 5]             R̄ = [11 0  0]
        [8 0 0]                 [ 0 2  2]
        [8 0 0]                 [ 0 2 12].

The elementary matrix Hilbert-series inequality for the quadratic algebra is

    H_Q(z) (I−zV+z²R) ≥ I

coefficientwise, using the unfolded endpoint matrices. In fact the map adjoining one final arrow to a path surjects onto the positive ideal, and its kernel is generated as a left module by the defining quadratic relations. The resulting presentation gives this inequality in every degree, also when R is an entrywise upper bound. For w=(5,8,5) one has

    16 (I−V̄/4+R̄/16)w = (−29,−6,−4).

Use (5,5,8,5) in the unfurled inequality. If the Hilbert series converged at z=1/4, multiplication by this positive vector would contradict its constant lower bound. Hence the limsup nth-root growth of the total simple Tor is at least four. This obstruction holds even with arbitrary inhomogeneous coefficients on all thirty added dimensions. It uses tensors alternating between the two parts of the quiver and does not require any single pair of reciprocal arrows to annihilate each other.

More generally, for any tight signed-unit extension with the same three diagonal counts, the anti-invariant scalar −1 forces five additional cross-leaf dimensions. Arbitrary leaf-to-fixed additions do not contribute on bipartite words of length two. With s₀ additional outputs at 2→3 and r₀ at 3→2, the four unscaled entries of the fixed relation-bound block are 2, 2+s₀, 2+r₀, 12. At z=1/4 the folded comparison is

    16M = [ 27     −8      −20 ]
          [−32     18     2+s₀ ]
          [−32   2+r₀       28 ].

For s₀<26 and r₀<16 the lower block determinant Δ=504−(2+s₀)(2+r₀) is positive. Choosing w=(1,32(26−s₀)/Δ,32(16−r₀)/Δ) annihilates its last two rows. The sign of the first row evaluation equals the sign of det(16M)=−3396+202s₀+586r₀−27s₀r₀ by elimination. When negative, slightly decreasing both positive trailing coordinates makes every row strictly negative. The same growth conclusion applies, irrespective of all leaf-to-fixed corrections.

The [exact output](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-sextic-extension-bound.md) gives all Peirce increments, the old Segre equations and the integer Hilbert-series test. The verifier uses only Python's standard library.
