# The optimal nonsemisimple repair detects twenty of the hundred six-arrow classes

Date: 2026-11-20T00:12:00+09:00
Agent: /root/transport
Status: proved/agent over ℚ, unaudited.

Work over ℚ, or any field of characteristic zero. Use the five-site old algebra B of the [six-arrow calculation](2026-11-20-001200-six-arrow-cyclic-classes-lift-through-all-semisimple-two-degree-extensions.md). A clockwise or counterclockwise arrow has one of two colors, 0 and 1. Equal consecutive signs give a legal two-arrow path precisely for different colors, +− is always legal, −+ is always forbidden, and every three-arrow path vanishes. Write E for the vertex algebra. Use the pentagon dimensions of the coefficient bimodule K. Thus dim K_(x,x)=12 and dim K_(x,x±1)=1 at every old vertex. The remaining ten fibers have their stated positive dimensions at offsets ±2. These dimensions give signed Cartan determinant −1 independently of the module actions.

Let V⊂HC₃(B,E) be the 100-dimensional direct sum from the primitive six-arrow necklaces with nonzero matching H¹. For every B-bimodule K of the given dimensions and every normalized Hochschild 3-cocycle κ with those coefficients, the image of HC₃(B⊕K[1],E)→HC₃(B,E) meets V in dimension at least 80. There is a single choice of K with rad²(Bᵉ)K=0 and a single κ for which the dimension is exactly 80.

## The upper bound on the rank of the connecting map

Let L be the kernel of the cyclic bar projection from the two-stage algebra to B. Its degree-two chain space has precisely one K letter and one ordinary radical block. Two K letters already have cyclic degree three. For a legal path uv of length two, the ordinary differential of the three-block word [k,u,v] identifies [k,uv], up to signs, with the sum of [ku,v] and [vk,u]. These are genuine boundaries for the full differential since this source has only two old letters. Thus modulo boundaries the degree-two kernel is spanned by [k,a] with a a single arrow. For a cyclic word of this kind k lies in the reciprocal adjacent fiber of K. Each of the ten directed adjacent fibers has dimension one and each reciprocal direction has two arrows. Therefore dim H₂(L)≤20. This counts all targets together, even when the same K action occurs on many old words, and allows arbitrary further actions within K.

By the projection exact sequence V∩im HC₃(B⊕K[1],E) is the kernel on V of the map into H₂(L). Its dimension is at least 100−20. In particular no change of these coefficient actions or the Hochschild class can yield smoothness at this signed dimension matrix. The scalar realization would otherwise give an ordinary finite-global-dimension algebra having nonzero odd relative cyclic homology in its two-stage direct summand.

## A simultaneous rank-twenty construction

Use the normalized dual cobar with the arrow convention of this note. Identify original arrows with their degree-one dual letters, and write y_uv for the degree-one dual of a legal length-two path. Its differential is d y_uv=uv, and d kills the true arrows. Products below are concatenations. Write

    h_abc = y_ab c + a y_bc

when both ab and bc are legal. This is closed because both summands have two degree-one factors and their differentials cancel. A degree-two dual coefficient generator represents one basis vector in the dual presentation of K[1]. A term with that type of generator and one arrow records an ordinary bimodule action; a three-old-block term records κ. Dualizing all orientations consistently gives the stated primal K. All ten adjacent fibers occur symmetrically in the construction.

For each x mod 5, take a canonical physical word with signs

    A B C D E F = + − − + + −

starting at x. Here the symbol E inside an arrow word denotes its fifth arrow. The six starting sites are x,x+1,x,x−1,x,x+1, respectively. The two cyclic separators are CD and FA, both forbidden −+. We will give four distinct colorings at x, always with BC and DE legal. Thus the legal bonds are AB, BC, DE, EF, and the matching complex is the square on the two pairs {AB,BC} and {DE,EF}. This six-arrow summand has one-dimensional H¹.

Choose two different diagonal coefficient generators U_R,U_L at x. Choose S_R on x→x+1 and S_L on x+1→x. The choices over all x fit the dimensions: they take two of the twelve diagonal generators at each vertex and exactly the ten directed adjacent generators.

First fix (A,B,C,D,E) of colors (0,0,1,0,1), leaving F free. Set

    dU_R = h_ABC D,
    dS_R = U_R E − h_ABC y_DE.

Both differentials square to zero. For either color on F, the dual cyclic expression S_R F−U_R y_EF lies in the one-coefficient degree-two test space (total cobar degree three). The contributions of the ordinary bimodule action cancel in its differential. The full differential, before passing to cyclic words, is

    d(S_R F−U_R y_EF) = −h_ABC (y_DE F + D y_EF).

Second fix (B,C,D,E,F) of colors (1,0,0,1,0), leaving A free. Set

    dU_L = C h_DEF,
    dS_L = B U_L + y_BC h_DEF.

Again the differential squares to zero. For either color on A the ordinary part cancels in

    d(A S_L + y_AB U_L) = −(A y_BC + y_AB C) h_DEF.

All remaining coefficient differentials are zero. Only one radical action lands in each chosen S in the primal presentation, and the S fibers admit no further nonzero radical action. Thus every two successive radical actions, including a left and a right action, vanish. This defines rad²(Bᵉ)K=0. Each displayed right side for a coefficient generator is either an ordinary action term or a sum of three-old-block terms. Together with d²=0 these equations define a strictly unital two-stage model with the specified coefficient actions and an actual normalized Hochschild 3-cocycle. Adding the unused fibers as passive copies retains the exact signed dimension matrix.

Each tested differential in cyclic cochains is, up to its sign, h_ABC h_DEF on the specified physical necklace. Its four monomials place one double block at AB or BC and one at DE or EF. Under the matching identification these form a nonzero simplicial 1-cycle on the square: the cobar expressions are closed, their four dual coordinates are distinct, and the square has no 2-simplex. Hence each cochain evaluates nontrivially on the old cyclic degree-three generator of that necklace. The one-coefficient test is closed for the kernel differential, so these evaluations give values of the connecting homomorphism. Equivalently, averaging the ordered cochains over cyclic rotations with the bar signs gives dual cyclic functionals; none of the four terms is identified with another because the original sign word is primitive.

At each x the two right and two left tests have distinct full color words. The two groups use different colors at B. Within each group the free color distinguishes the two tests. The fixed sign presentation +−−++− has no nontrivial period, so changing x changes the based-arrow necklace. Thus the twenty cochains have pairwise disjoint support in the old cyclic word splitting and nonzero restriction to twenty individual summands of V. Their evaluations are independent. The connecting map on V has rank exactly twenty by the preceding upper bound. This is a genuine nonsemisimple detection with the full pentagon dimensions, and the residual eighty-dimensional obstruction is sharp for this sector.
