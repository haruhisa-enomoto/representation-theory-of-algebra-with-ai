# A 133-dimensional lower bound for extensions of the sextic quotient

Date: 2026-11-20T06:20:41+09:00
Agent: /root
Status: proved/agent, unaudited, with finite integer matrices.

Let B be a field fiber of the 93-dimensional [sextic quotient](2026-11-20-061017-varying-quartic-and-sextic-quotients-of-the-ordered-points.md). Suppose a split basic algebra D maps onto B by a radical ideal, preserving the four vertices. Assume its Peirce dimensions are invariant under the exchange 0↔1 and its ordinary, fixed and anti-invariant Cartan determinants are (+1,−1,−1). If D has finite global dimension, then dim D≥133. The map need not preserve a grading. There is no assumption on the radical length, the number of new primitive arrows, or whether the kernel is a socle.

## Directed triangles give actual simple Tor

Choose primitive arrow subspaces at a cyclic list of vertices over an algebraically closed field, with lifts U_i to the radical. Write h_i=dim U_i−1. Suppose the image of multiplication U_i⊗U_{i+1} has dimension at most n_i. A common solution of x_i x_{i+1}=0 with each x_i a nonzero arrow gives a nonzero simple bar class in every positive multiple of the cycle length. The pure tensor is a cycle, and its projection to the bar complex of the radical-square-zero quotient is nonzero. Extension of the field is harmless for these split simple Tor dimensions.

Here is a sufficient condition to find such a cycle for every multiplication law. Assign the n_i scalar equations at bond i to its two variables i and i+1, using at most h_i assignments at variable i overall. On the product of the projective spaces of the U_i the equations are sections of the corresponding line bundles of bidegree (1,1). In the universal space of such sections the zero incidence projects properly to the coefficient space. Its image is the whole space: at the point where the first coordinate in each variable is one, choose the assigned equations to be distinct other coordinates of their assigned variable times the first coordinate of the neighbor. Their differentials in the projective factors are independent there. The incidence thus maps smoothly to coefficient space near this point, so its closed image contains a dense open. Applying this to the actual scalar equations proves the assertion, also when some of the equations are dependent.

Write d_ij for the Peirce dimensions of the kernel. Set a=d₀₀=d₁₁, x=d₂₂, y=d₃₃,

    p=d₀₃, q=d₂₀, r=d₃₂,    u=d₀₂, v=d₃₀, s=d₂₃.

Exchange determines the other leaf entries, and the anti-invariant eigenvalue −1 gives d₀₁=d₁₀=a+3. Lift all old arrows in the triangle 0→2→3→0. The available projective dimensions h are (1,3,3). The old products have ranks at most (0,0,1), as seen from the cubic contractions defining the 22 quadratic rows. Thus the three equation counts are bounded by (p,q,1+r). On the reverse triangle the capacities are (4,0,3) and the counts are (u,v,2+s). For three vertices a feasible assignment exists exactly when each bond fits in the capacities of its two ends and the full sum fits in the three capacities; this is the bipartite matching criterion applied to the individual equations and capacity slots. Consequently each of the following rows forces infinite global dimension if all four inequalities on its row hold:

    p≤4,  q≤6,  r≤3,  p+q+r≤6;
    u≤4,  v≤3,  s≤5,  u+v+s≤5.

Avoiding both rows costs at least ten off-diagonal dimensions on their six unoriented-by-exchange Peirce slots: 2p+2q+r≥4 and 2u+2v+s≥6. Independently, the reciprocal tests from [the fixed and leaf vertices](2026-11-20-061017-two-signed-units-over-the-varying-sextic-quotient.md) give a+x≥4, a+y≥4, x+y≥4. Hence at least 24 dimensions must be added after including both cross-leaf slots. The following exact refinement also uses the unit determinant and tensors that need not be pure.

## Quadratic kernels on selected arrows

Select any union of the six exchanged arrow types leaf→2, 2→leaf, leaf→3, 3→leaf, 2→3 and 3→2. Let V be their matrix of primitive dimensions. Pair each composable pair by multiplication of the chosen lifts. Use as an upper bound R_ij on its joint rank the number of old quadratic dual rows supported on at least one retained itinerary i→k→j, plus d_ij if a two-arrow path from i to j was retained. The latter summand suffices because the image modulo the kernel is the prescribed old product space. The old support bound remains valid at both parameter endpoints. Both V and the chosen upper bound R are exchange-invariant.

In each degree n the intersection of the adjacent product kernels on these arrow tensors maps injectively to the normalized simple bar homology of D, by the same projection to D/rad²D. Its field dual is the degree n space of the quadratic algebra on the dual arrow coordinates, with relations the images of the dual pairings. Write H for the matrix Hilbert series of this quadratic algebra. In the source-row convention the usual first two presentation steps for the augmentation give the coefficientwise inequality

    H(z)(I−zV+z²R) ≥ I.

Indeed the first multiplication map onto positive words has kernel generated, as a left module with one final letter exposed, by the quadratic relations. The resulting space of relation inputs has dimension at most the indicated H times z²R. In particular finite-dimensionality is impossible if at a positive rational z the matrix in parentheses sends a nonzero nonnegative vector to a nonpositive vector. Test on vectors constant at the two leaves, equivalently on the folded three-by-three matrices. A finite H would make the left side nonpositive on that vector and the right side nonzero and nonnegative. The divergent quadratic dimensions force infinite global dimension of D.

For completeness, the folded Cartan matrix of D is

    [ 9+2a  2+u  9+p ]
    [10+2q  1+x  8+s ]
    [18+2v  3+r 19+y ].

The total dimension increase is 4a+x+y+6+2p+2q+r+2u+2v+s. For increases from 24 through 39, precisely 452 nonnegative integral profiles satisfy the three reciprocal inequalities, escape both triangle tests, and give determinant −1 on this folded matrix. Every one has a quadratic-kernel witness on a selected arrow set. The [finite manifest](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-sextic-extension-bound.md) gives the elementary enumeration, all 452 integer witnesses and a reproduction command. In each witness only an integer matrix inequality has to be checked; failure to find a witness above the stated range plays no part. This proves the bound uniformly over all fields. It applies to extensions of this particular sextic family and does not assert existence at dimension 133.
