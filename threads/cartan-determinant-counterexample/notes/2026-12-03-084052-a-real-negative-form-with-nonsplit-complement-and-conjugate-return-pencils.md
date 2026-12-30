# Matched Auslander arms and nonsplit products on the 887-dimensional table

Date: 2026-12-03T08:40:52+09:00
Agent: /root/dg

Status: proved/agent. The (s,t)=(1,2) profile of [the necessary matched-arm theorem](2026-12-03-084052-matched-kronecker-arms-are-necessary-over-the-auslander-quotient.md) occurs in an associative multiplication on the full table. Its two orientation middle tensors both have nonzero images, I² is nonzero, and the complementary extension by I has no algebra section. The law has a semilinear involution over ℂ/ℝ, and no ℂ-linear automorphism induces the same label exchange. The multiplication is singular, independently of the absence of a linear lift.

Use the path order and notation of [the ordinary coefficient computation](2026-12-03-082914-embedded-kernels-over-the-dual-numbers-auslander-quotient.md). The scalar site in D is x₁, so a:1→2 and b:2→1 generate the Auslander algebra with ab=0. Use P_i[d], L_i[d] for its right and left uniserials with top i and length d respectively. The old exchanged corner R is radical-square-zero with two arrows each way.

## Arms and kernel

On both y-branches take the part of the right R-arm annihilated by rad R to have the following left D-module direct summands U⁰. Similarly take W⁰ as right D-modules in the semisimple-over-R part of the left arm:

    U⁰ = 4 L₂[3] ⊕ 2 L₂[2] ⊕ L₁[2] ⊕ 3 L₁[1] ⊕ 4 L₂[1],
    W⁰ = 3 P₁[1] ⊕ 8 P₂[1] ⊕ P₂[2] ⊕ P₁[2].

Their dimension vectors are (10,15) and (5,10). Complete the arms by one matched Kronecker block in each orientation: on U at x₂ place the (2,1) block whose two arrows evaluate the two independent coordinates of its top into its one-dimensional radical; on W at x₁ place the left projective (1,2) block, with the two arrow images a basis of its radical. The left D-action on the former and right D-action on the latter factor through S₂ and S₁, respectively. In particular these are commuting bimodule structures. This gives U₁,U₂ per-site dimensions 10,18, and W₁,W₂ per-site dimensions 8,10. The top widths are 10,17 and 6,10. The balanced common middle in U₂⊗_R W₁ is one-dimensional per orientation: tensoring the right module with that projective left block evaluates it at one vertex, and the images of its two independent arrow contractions generate the one-dimensional radical there. Equivalently use the matched-pencil equations of the arm theorem.

Put F⁰=U⊗_R W. Choose K inside the R-semisimple-arm part (U⁰⊗W⁰) in both branches. Its indecomposable external D-bimodule summands, with total multiplicities, are

     6 L₂[3]⊗P₁[1],     8 L₂[2]⊗P₁[1],     6 L₁[1]⊗P₂[2],
     5 L₂[1]⊗P₁[2],    12 L₁[2]⊗P₂[1],     2 L₂[1]⊗P₁[1].

The available multiplicities are at least the required ones term by term (24,12,6,8,16,24). Since the ambient blocks occur in exchanged pairs, choose paired multiplicity lines, with one additional diagonal line for the odd multiplicity five. All choices can be made over ℝ. The resulting K matrix is (20,18;27,17), F⁰ is (120,200;206,340), and I=F⁰/K has dimensions (100,182;179,323). Thus the fixed block D⊕I has precisely the required dimensions (101,183;180,325). The two independent orientation middle lines at (2,1) survive modulo K since neither lies in the simple-arm tensor part.

For these six types the contribution to HH₀(D,K) is zero: the ordinary coefficient homology of an external tensor is the corresponding right-left Tor, and the tops of the two factors differ with at least one factor simple. The first five also have zero first Tor as calculated in the cited ordinary coefficient note. For the last type ΩP₁[1]=P₂[1] tensors to dimension one with L₂[1], and its map to e₁L₂[1]=0 vanishes. Therefore dim HH₁(D,K)=2, within the necessary bound four.

## Multiplication and the nonsplit relation

Define the D-balanced, R-bilinear pairing μ:W⊗_D U→rad R using opposite y-sites only and annihilating all summands except simple copies at x₂. Take it surjective to both colors in each orientation as specified below. Bilinearity over R holds since the pairing annihilates the R-radicals. Use the quotient ν:U⊗_R W→I for the reverse composition. Define the products in I by contraction

    [u⊗w][u′⊗w′] = [u μ(w,u′)⊗w′],

and its actions on the arms by the same contraction with the available endpoint. This is well-defined: every chosen kernel tensor has both R-arms semisimple, so its left and right actions on the arms, and the resulting products with I, vanish. Associativity follows by applying R-balancing at each contraction, with the balanced D-actions providing the initial action on I. Products through I have length at most two since two adjacent old radical elements multiply to zero. Here I² is precisely the span of the two matched middle lines: since μ surjects onto rad R, I² is the image of U(rad R)⊗_R W, and the only nonzero such corners are the two matched middle contributions at (2,1). Thus their images are actual nonzero products of two elements of I.

First use the algebra on D⊕I given by the stated D-actions and the multiplication on I. In I₁₁ choose a nonzero vector z equal to the sum of two translated unused L₁[1]⊗P₁[1] tensors in U⁰⊗W⁰. No summand of this type was placed in K. These two sub-bimodules survive as direct summands of I as a D-bimodule. The element z is killed on both sides by rad D, by I, and in every available multiplication against either arm (by their R-semisimplicity). Change the product of the lifted arrows to ab=z, keeping the old value of ba and all other products of radical basis elements of D. This adds to the product a normalized 2-cocycle supported on the pair (a,b). In its Hochschild coboundary the end terms vanish because rad D kills z; the internal terms vanish because a product of radical elements in D is never a primitive arrow. The additional terms in associativity involving I or the arms vanish by their annihilation of z. This proves associativity of the modified full Peirce algebra. The surjection of its fixed corner onto D has no algebra section. After conjugating by a unit congruent to one modulo the nilpotent I, a hypothetical section would use the chosen idempotents. For lifts a+i and b+j, projecting their product to the chosen simple bimodule pair in I₁₁ gives z. Indeed the projection kills aI₂₁ and I₁₂b by D-linearity, and kills I₁₂I₂₁=0 as I² is supported at (2,1). Thus no pair of lifts satisfies the zero relation in D.

## Semilinearity without a linear label exchange

Work over ℂ with conjugation. In μ use all four simple L₂[1] copies on one side and four of the eight simple P₂[1] copies on the other. At one orientation take the diagonal pencil of size four whose four linear entries vanish respectively at

    0, 1, ∞, 4+i

in the projective line of color functionals. The dual description is that each diagonal pair of matched basis vectors maps to its specified vector in the two-dimensional old arrow space; unmatched pairs map to zero. The four distinct zeros in particular imply surjectivity onto the two colors. On the exchanged orientation take the conjugate pencil, and nowhere else assign a nonzero pairing. All four simple coordinates are genuine D-module summands, so μ is D-balanced. The paired data above and the invariant z now give a strict semilinear involution.

There is no complex-linear label exchange. The x₂ site is distinguished from x₁ by their dimensions. The bilinear products y_h A x₂ ⊗ x₂ A y_j → y_h A y_j for j=1−h are intrinsic once the primitive idempotents have been aligned; any label permutation can be adjusted by inner conjugation to align them. Quotienting the two source factors of each pairing by their common left and right annihilators gives exactly the two displayed square pencils. Equivalence under a linear label swap would identify their degeneracy divisors by a projective linear change of color coordinates, since invertible row and column changes only scale the determinant. The two four-point sets are inequivalent: 4−i is outside the six cross-ratio transforms of 4+i. Indeed the transforms 4+i and 1−(4+i) already differ from 4−i, and the other four have absolute value strictly less than 2. Hence none can give 4−i.

Finally the algebra has infinite global dimension. Give a,b and the tops of all D-uniserial arm summands degree one, continuing their D-layers by path length. Give the matched Kronecker tops degree one and their radicals degree three, and the old R crossings degree two. Give I the tensor degrees from U⊗_R W. All kernel summands are homogeneous with the chosen multiplicity subspaces; the only nonzero return pairings μ are between degree-one simples. The modified relation ab=z is homogeneous of degree two. Degree zero is the split vertex algebra. The graded dimension matrix commutes with the sheet swap, even though the multiplication is only semilinearly symmetric. Its eigenvalue on the moving difference line is 1−2t², which vanishes at t=1/√2, contradicting the Laurent-polynomial inverse required by finite graded projective resolutions of the simples. Over ℝ the descended form has determinant −1 as prescribed by the table, and separable scalar extension detects the same singularity.

Thus associativity, nonzero back products, nonsplitting, and the first two ordinary coefficient bounds do not by themselves exclude the matched arm profile, even in the absence of a geometric linear exchange. Existence at finite global dimension for arbitrary other multiplications with this profile remains open.
