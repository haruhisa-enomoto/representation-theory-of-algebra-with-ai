# Smooth ordered algebras with negative determinant on a numerical vertex orbit

Date: 2026-11-20T04:14:39+09:00
Agent: /root

Status: proved/agent, unaudited. Matrices count paths in source rows. We seek a strict or semilinear action on the multiplication or on a family containing a smooth ordinary fiber. An integral permutation of a Cartan matrix alone gives neither action. Here smooth ordinary means finite global dimension for a split basic algebra.

## Descent from a component

Fix split vertices E and a finite-dimensional E-bimodule J with a basis on each Peirce space. The radical laws on E⊕J are the associative E-bilinear products J⊗_E J→J for which J is nilpotent. These form an affine algebraic set, since a uniform nilpotence bound comes from the dimension. Suppose a finite group G permutes the vertices and carries the chosen Peirce spaces isomorphically into one another, with a genuine action on their direct sum. It acts on the algebraic set by transport of structure.

If a G-stable geometrically irreducible subvariety contains a finite-global-dimension point and the common Cartan matrix has negative determinant on orbit sums, a Cartan determinant counterexample exists. Indeed, if the point has global dimension at most d, the normalized E-relative bar complex for the vertex simples has zero homology in degree d+1 there. In each specified degree its chain spaces have constant dimension and the ranks of its differentials are lower semicontinuous. The same vanishing holds at the generic point; minimal projective resolutions then give global dimension at most d. At the function field the universal algebra carries the vertex permutations semilinearly. If the action on the field has kernel, adjoin independent variables permuted regularly by G. The resulting field L is finite Galois over L^G with group G. Taking invariants descends the split algebra and its finite global dimension by separable faithfully flat descent. The coordinate sums of the vertex idempotents give one primitive per orbit downstairs: the descended semisimple quotient has field L^H on an orbit with stabilizer H. After extending scalars that primitive and its simple split with multiplicity one at the orbit members. The normalized Cartan determinant is the orbit determinant. This argument works in modular characteristic. It requires no fixed finite-global-dimension point over the original field. The group-stable subvariety hypothesis cannot be replaced by the existence of arbitrarily relabeled smooth points with the same dimensions.

## A simultaneous restriction on all simple resolutions

Consider a point and its translate by a vertex involution g in such an irreducible family. Write b_m(i,j) for the simple Betti numbers at the point, c_m=b_m(gi,gj), and h_m for the common generic Betti number at these two pairs. The generic bar differential to degree m gains a rank r_m≥0 relative to the point, and gains s_m≥0 relative to its translate. Put r_{−1}=s_{−1}=0. Rank-nullity gives

    b_m−h_m = r_{m−1}+r_m,       c_m−h_m = s_{m−1}+s_m.

Define δ_{−1}=0, δ_m=b_m−c_m−δ_{m−1}. Necessarily r_m−s_m=δ_m. The largest possible common value allowed by these equations alone is

    H_m=b_m−max(δ_{m−1},0)−max(δ_m,0).

The two expressions obtained by swapping b and c coincide. A negative entry rules out the family. Conversely if these numbers are all nonnegative and δ returns to zero at the end of the finite resolutions, choosing the two boundary gains as the positive and negative parts realizes the equations in all degrees at once. This is feasibility of dimensions only. It does not produce associative multiplication or differentials. The same test in each finite range applies to idempotent corners of the family, even singular ones, comparing a corner with its translate when needed. Separately, the quiver of the generic fiber must be supported on the intersection of the quivers at the two points. Every nonzero off-diagonal Peirce space requires a directed path there.

For a path-graded quadratic finite-global-dimension point, a negative invariant determinant on a stable component forces the generic fiber to lose primitive arrows. Indeed, if no arrows are lost then the fixed-radical-rank result of [proof Claim 102](../../cartan-determinant-proof/notes/2026-10-24-081411-quadratic-fixed-rank-deformations-and-monomial-profile-changes.md) gives a multiplicative filtration of the generic algebra with the special path-length profile. Its first step is J. Thus every J^m is contained in a filtration step of the special dimension. Lower semicontinuity of the ranks of the length-m product maps gives the reverse dimension inequality. All radical-layer dimensions agree with the path-graded point. The generic semilinear action makes these dimensions invariant. But the path-graded point has finite graded simple resolutions, so its graded Cartan matrix has a polynomial inverse and value I at zero. Its determinant on every invariant orbit-sum sector is therefore one at t=1. This contradicts the prescribed negative sign. This argument only needs the generic filtration on the specified rank locus.

## Ordered arrows and the sign

A word w is a finite list of arrows with distinct labels, in a total order. Take the quiver algebra in which every composable descending pair vanishes. The normal paths have strictly increasing indices; no arrows below are loops. With E_ij the matrix unit and s,t the endpoints of a letter, the Cartan matrix is the ordered product of I+E_st. The degree-m Betti matrix is the degree-m coefficient in the product of I+tE_st in reverse order. Indeed the radical of a vertex projective is the direct sum of its first-arrow right ideals, and the kernel of the cover of such an ideal is the direct sum of ideals starting with its forbidden successors. Thus the resolution counts strictly decreasing chains. This proves finiteness in every characteristic.

Use vertices 0,1,2, and let g exchange 0,1. Write ij for the arrow i→j and an exponent for a run of separately labeled copies. The seed is

    W = 21² 02 10² 21² 02.

Its path matrix has rows (1,2,2), (2,1,2), (4,4,5), and its right simple projective dimensions are (5,3,4). Its orbit matrix has rows (3,2),(8,5) with determinant −1. Its quiver and its translate have no common arrows. In fact the [scalar-leaf argument](2026-11-20-041439-no-exchange-on-the-twenty-three-dimensional-scalar-leaf-profile.md) excludes an actual linear or semilinear exchange for *any* finite-global-dimension algebra of these Peirce dimensions.

To match even the arrow spaces, adjoin a vertex 3 fixed by g. For distinct i,j,k, factor interchanges use the integer identity

    (I+E_ik)(I+E_kj) = (I+E_kj)(I+E_ij)(I+E_ik).

This inserts a desired shortcut into the quiver without changing the path matrix. It may be applied to an individual sheet of a packet of arrows. The following three packets and their concatenation give one choice:

    X = 13² 31 01² 03² 30,
    Z = 30 20⁴ 23⁴ 31,
    Y = 03² 32 12² 13²,
    W' = W X Z Y.

Before the interchanges the respective packets are (13² 03²)(31 30), (23⁴)(30 31), and (03² 13²)(32). Each factor in parentheses has an invariant unipotent Cartan matrix, hence the original orbit sign is preserved. The new quiver is invariant. The 1,149-dimensional algebra has path matrix

    [21 22 102 100]
    [22 21 102 100]
    [56 56 265 260]
    [ 2  2   9   9].

The maximal common simple Betti dimensions summed in degrees zero through nine are 4,33,120,288,500,600,416,192,0,0. In particular the entire simple resolution passes simultaneous cancellation in every degree. This algebra is path-graded and its second radical layer is asymmetric, so the displayed multiplication cannot carry the exchange.

## Removing all primitive arrows between the exchanged vertices

Prefix W' by 30² 31² and append 03 13, obtaining W''. Write b_(j,u):3→j for the two early arrows at each j=0,1, and a_i:i→3 for the final arrow at each i=0,1. For the two old arrows x_(ij,u):i→j for each opposite pair i,j of leaves replace the four previously zero products by

    a_i b_(j,u) = λ x_(ij,u).

Keep every other forbidden product zero. These four length-two left sides have no overlaps with any other forbidden pair: a later arrow cannot end at i before an a_i and an earlier arrow cannot start at j after a b_(j,u) in a descending chain. Over k[λ] all critical triples of leading words reduce to zero and the indicated reductions strictly decrease length. Thus the increasing paths are a free basis of the entire family.

There is an explicit right simple resolution over each fiber. Use the decreasing chains of W'' as free projective labels, with the usual differential removing the final letter by left multiplication on the projective coefficient. In degree two subtract the term λ times the single-arrow generator x_(ij,u) on the four modified pairs (with the usual choice of signs). The composites from degree two now vanish by the defining relations. In degree three none of its chains ends or starts in a modified pair, so the next composite still vanishes. All higher composites are unchanged. Filter each resolution by chain length plus the length filtration on the coefficients. Its associated graded is the exact ordered monomial resolution at λ=0. Finite filtered exactness proves the assertion. On tensoring with the top, the only surviving differential has rank four, canceling two labels at each opposite leaf pair in degrees one and two. At λ=1 elimination of the four x gives a monomial presentation on the smaller quiver. Giving each x weight two before elimination and each other letter weight one computes its intrinsic radical layers from the same normal words.

At λ=1 the path matrix and orbit matrix are respectively

    [21 22 102 143]       [ 43 102 143]
    [22 21 102 143]       [112 265 372]
    [56 56 265 372]       [176 417 585]
    [88 88 417 585].

Their determinants are +1 and −1. The 2,503-dimensional algebra has right simple projective dimensions (9,9,7,8), invariant quiver dimensions, no arrows between orbit partners, and positive answers to the all-degree numerical cancellation test. Every nonempty proper vertex corner has infinite global dimension: its principal Cartan minor has absolute value greater than one, as seen directly from the displayed full matrix. The second radical layers at (0,0),(1,1) have dimensions 12 and 4. An action on this fiber's multiplication is therefore excluded. A stable irreducible family through such a finite-global-dimension point, or an alternative multiplication with the same sign and the exchange, remains open.

The [computational record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-orbit-hosts.md) contains independent QPA path counts for the three algebras over GF(2), together with the integer resolution counts and the deformed presentation.
