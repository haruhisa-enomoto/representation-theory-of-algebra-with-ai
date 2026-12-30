# No finite-global-dimension exchange on the 23-dimensional Peirce profile

Date: 2026-11-20T04:14:39+09:00
Agent: /root/transport

Status: proved/agent. /root found the numerical profile and its smooth asymmetric monomial realization. The exclusion for an arbitrary strict or semilinear exchange is due to /root/transport.

**Theorem.** Let A be a split basic algebra over a field k, with three primitive idempotents and the following dimensions of path spaces (source rows), in the order 0,1,z.

    C = [1 2 2]
        [2 1 2]
        [4 4 5].

If A has an algebra automorphism, linear or semilinear over a field automorphism, exchanging 0 and 1 and fixing z, then A has infinite global dimension. The exchange can have any order. It suffices for the exchange to preserve the isomorphism classes of the three projectives in this manner: conjugate the transported complete idempotent system by a unit. In particular no quadratic separable descent on these projective classes can produce a nonsplit finite-global-dimension algebra from this profile. Indeed finite global dimension ascends across a finite separable extension: the induced restriction of any module splits onto that module by the separability idempotent, and induction carries a finite projective resolution to a finite projective resolution.

Write products in the order travelled, x followed by y as xy. Let J be the radical. Supposing the global dimension finite, the Gabriel quiver has no loops, by the no-loop theorem for the split algebra over k. No assertion about no-loop for nonsplit simples is necessary.

There are no arrows between 0 and 1 either. If an arrow in one direction existed, exchange would give a reverse arrow. Choose primitive lifts x,y. Both xy and yx vanish because every radical endomorphism at either of these vertices is zero. All the alternating relative bar words (x|y)^n are cycles in the simple-to-simple bar complex, and their images in the radical-square-zero quotient are nonzero independent tensors with zero differential. Thus the simple Tor is nonzero in unbounded degrees. This argument also applies below to two opposite primitive lifts through z whenever their two products vanish.

It follows that all arrows join a leaf i∈{0,1} to the center z in one of the two directions. Every path revisiting the same leaf vanishes because the intervening positive-length subpath is a radical endomorphism there. In particular J⁵=0, since any five-arrow path visits at least three leaves counted with multiplicity. The only paths of positive length between different leaves have length two. Positive paths from z to z have lengths two and four. The cross spaces involving z and one leaf are spanned in lengths one and three. A quotient presentation on lifts of the Gabriel arrows can therefore fail to be homogeneous for length only in the z→z relations of lengths two and four. In the cross spaces the arrows were chosen independent modulo J², so relations there have no linear part.

A short graded criterion will be used repeatedly. If A admits a positive grading with semisimple degree-zero part and its Hilbert matrix H(t) commutes with the leaf exchange, then finite global dimension is impossible. Minimal graded projective resolutions of its vertex simples have finite length: forgetting weights gives minimal ungraded resolutions, since their differentials lie in J. Taking their Hilbert series gives an inverse matrix to H(t) over ℤ[t], with the row convention arranged accordingly. The orbit-sum lattice for the leaf exchange is preserved by H(t) and its inverse, so the determinant of the induced rank-two matrix must be a constant unit. Its values at zero and one are respectively 1 and det[[3,2],[8,5]]=−1. The grading itself need not be preserved by the exchange provided its Hilbert dimensions are. In particular if A is isomorphic as an ordinary algebra with vertices to gr_J(A), the radical-filtration quotient furnishes exactly the required Hilbert matrix: its dimensions are exchange-invariant even for semilinear maps.

## Reduction to the central fourth radical

Set K=e_zJ⁴e_z. If K=0, all relations on primitive lifts are homogeneous for ordinary path length by the path restrictions above. This case is excluded by the graded criterion. Assume K≠0. For i≠j write D_i for the span of the paths z→i→z→j→z. Then K=D₀+D₁ and both D_i are nonzero by the exchange. The paths i→z→j→z give a nonzero subspace of the two-dimensional i→z fiber, and this fiber has at least one primitive generator since the quiver has to reach z from i. Thus there is exactly one primitive arrow α_i:i→z. Let b be the common number of primitive arrows z→i. The two-dimensional i→j fiber is spanned by α_i followed by a primitive z→j, so b≥2. A nonzero path contributing to D_j has an initial length-three subpath z→j→z→i, so some nonzero element of the four-dimensional z→i fiber has length three. Therefore b≤3.

Let C₂=e_zJ²e_z/K. This is the quadratic part of the central radical, and has dimension 4−dim K. Let H_i⊂C₂ be the span of the classes of the two-arrow returns through i. The H_i sum to C₂. The product C₂⊗C₂→K is well-defined because J⁵=0. One has H_i H_i=0 and H_i H_j=D_i. If H_i were contained in H_j, this latter product would vanish. Hence neither H_i contains the other and dim C₂≥2. It follows that 1≤dim K≤2.

If dim K=1, then D₀=D₁=K. The map

    (z→i paths of length three) → K,      γ ↦ γα_i

is onto, since its image is precisely D_j. Choose a vector-space section C₂→e_zJ²e_z. For every chosen primitive lift β:z→i, adjust β by a length-three γ so that βα_i is exactly the chosen lift of its class in C₂. These independent choices on the primitive bases remove all components in K from all two-arrow central returns. For these adjusted lifts the spaces spanned by length-d paths for d=0,…,4 form a direct sum: in central degree two the chosen section is disjoint from K; for cross fibers degree one is disjoint from their third radical by choice of primitive lifts; and different-leaf positive paths have a single length. They span A and multiplication respects path length, giving A≅gr_J(A). This case is excluded as well.

## The remaining two-dimensional fourth radical

Now dim K=2, dim C₂=2. The two H_i are distinct lines spanning C₂. Both D_i are lines and they are independent since they sum to K. On the primitive z→i space (dimension b), choose lifts and consider multiplication β↦βα_i modulo D_j. Changing the lifts by third-radical terms affects this multiplication only in D_j. Its image in (e_zJ²e_z)/D_j has dimension at most two, because its quadratic part lies in the line H_i and its remaining part in the line K/D_j. If b=3, find a nonzero primitive β whose product lies in D_j. Adjust β by a length-three term to make βα_i zero. Also α_iβ=0 at the scalar vertex. The alternating bar words then contradict finite global dimension as above.

It remains that b=2. Select a primitive basis b_i,c_i:z→i so that u_i=b_iα_i has nonzero class in H_i and c_iα_i has zero quadratic class. We have D_i=k u_i u_j. Adjust the lift of c_i by a length-three element to eliminate the D_j-component, obtaining scalars κ_i∈k with

    c_iα_i=κ_i u_i u_j.                                               (1)

Give α_i and b_i weight one and c_i weight three. The relation (1) is homogeneous of weight four for either value of κ_i, including zero. The scalar-corner relations α_i b_i=α_i c_i=0, every path revisiting a leaf, and every path of length at least five are homogeneous zero relations. These relations give a presentation. To see it, first apply (1) to any internal occurrence of c_iα_i. This eliminates that occurrence, introduces no new c, and leaves zero any word longer than four. For i≠j the remaining path lists in each fiber are

    i→i:  e_i
    i→j:  α_i b_j, α_i c_j
    i→z:  α_i, α_i u_j
    z→i:  b_i, c_i, u_j b_i, u_j c_i
    z→z:  e_z, u₀, u₁, u₀u₁, u₁u₀.

The lists thus span the presented algebra. It maps onto A and the indicated numbers agree with every Peirce dimension of A, so there are no further relations. Its positive Hilbert matrix is

    [ 1               t²+t⁴          t+t³           ]
    [ t²+t⁴           1              t+t³           ]
    [ t+2t³+t⁵        t+2t³+t⁵       1+2t²+2t⁴     ].

It commutes with exchange whatever the scalars in (1) and satisfies the graded criterion. In fact, writing x=t², the determinant on orbit sums is 1+x−x²−2x³. This concludes all cases.

The exchange was used to match the Gabriel multiplicities, assure the path-product spaces D_i are simultaneously nonzero, and preserve radical-layer dimensions for the associated graded cases. The proof makes no analogous exclusion about an arbitrary smooth algebra with the same Peirce dimensions and no symmetry. The asymmetric word realization is consistent with the theorem.
