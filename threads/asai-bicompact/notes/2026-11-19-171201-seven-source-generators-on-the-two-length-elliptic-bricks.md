# Seven source generators exclude short ratios above 27/7

Date: 2026-11-19T17:12:01+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

There is a fixed rational incoming generator M which passes general two-length elliptic residue bricks of every sufficiently good order d≥12, but has nonzero Hom into **every** short module of source ratio greater than 27/7. In particular its maximum quotient ratio a on the six-arrow quiver is at least 15/7, beyond the bound two for [direct sums of source-cyclic tests](2026-11-19-170558-cyclic-incoming-tests-on-the-two-length-elliptic-bricks.md). An explicit compatible outgoing partner has a middle socle and a source vector with zero Y corners and nonzero X corners. The pair still admits a rational common orthogonal of dimensions (3,9,3).

## The relations

Choose seven distinct rational lines in the plane of Y corners, represented by y₁,…,y₇. Choose a complementary Y corner v_i for i=1,…,5. Choose nonzero rational X corners x_i for i=1,…,7 and x,x′, with x′ subject to the low-block choice below. From seven copies of the source projective form the quotient M(t) by seven sink relations, one y_i+t x_i in copy i, and two further sink relations. The claimed module is M=M(1). A map from M(t) into any native module W is a list of seven source vectors b_i satisfying

    W(y_i+t x_i)b_i = 0                     (i=1,…,7),
    W(v₁)b₁ + W(v₂)b₂ + W(v₃)b₃ + W(x)b₆ = 0,
    W(v₄)b₄ + W(v₅)b₅ + W(x′)(b₆+b₇) = 0.

For a short module with source dimension s and multiplicity n the sink has dimension 3n. After the seven individual equations there are at least 7(s−3n) parameters, and the remaining two equations remove at most 6n. Thus the Hom space has dimension at least 7s−27n. The [exact short ratio criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md) yields the claim about a once the residue vanishing is proved.

## Vanishing on the mixed bricks

First take t=0. Use the [bricks of dimensions (5d,12d,4d)](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md), with full Y source and freely varying quotient g to the X coefficients. In a good order-d fibre their Y corner pencil is I₃^(d+1) ⊕ P_(d−4). The d−1 low blocks account for d−1 of the I₃ summands, and the high block accounts for the other two. [Decomposition of the high Y corner pencil](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md)

Let T be the full sink, and T₀⊂T the sum of the target three-spaces of the I₃ summands. Each E_i=ker W(y_i) has dimension d+1. In a shift-matrix frame for I₃ the image of its kernel line under a complementary corner spans the evaluation line in the three-dimensional space of binary quadratics (in dual polynomial coordinates). As the corner direction varies these lines form a nonsingular conic. This follows at once from the kernel vectors (1,t,t²,t³) in an affine parameter and their images proportional to (1,t,t²). On P_(d−4) the kernel is zero. Thus the first three v_i map E₁⊕E₂⊕E₃ isomorphically onto T₀. The next two map E₄⊕E₅ isomorphically onto a subspace T₄₅, of dimension two in each such three-space. On the high block, T₀ has dimension six and T₄₅ has dimension four.

Eliminating the first five vectors reduces the test to injectivity on E₆⊕E₇ of

    (b₆,b₇) ↦ (π₁ j_x g(b₆), π₂ j_x′ g(b₆+b₇)),

where π₁:T→T/T₀ and π₂:T→T/T₄₅ are the quotient maps and j denotes X multiplication. The two kernels E₆,E₇ have zero intersection because the Y corners are jointly injective. Thus g can be prescribed independently on these two spaces.

On each low block π₁j_x is zero. Choose x′ so π₂j_x′ has rank one there. Indeed the X images j_x′(C) are distinct planes of binary quadratics as x′ varies, and at most one can equal the fixed Y plane. This rational choice persists on good fibres. On the high block j_x and j_x′ are each injective on the (d+2)-dimensional coefficient space; quotienting loses at most six or four dimensions respectively. Therefore the first map π₁j_x has rank at least d−4, and the second map π₂j_x′ has rank at least (d−1)+(d−2)=2d−3 on the full coefficient space.

Prescribe g on d−4 basis vectors of E₆ using high X coefficients with independent first images. On the remaining five basis vectors of E₆ use low X coefficients with independent second images and zero first image. This is possible since there are d−1 low blocks. For E₇ choose d+1 coefficient vectors whose second images are independent modulo those five images. The second rank bound suffices because 2d−3≥d+6. Now the first component kills the coefficients of the first d−4 vectors in any kernel element, and the second component kills all remaining coefficients. This proves injectivity at one (0,g).

Injectivity is open in (t,g), so each good geometric fibre admits some t≠0 and some g with the same vanishing. The equations for M(t) at g are equivalent to those for M(1) at tg: keep b₁,…,b₅ and divide b₆,b₇ by t. The individual homogeneous equations are preserved because only the X terms depend on g. In the two shared rows only b₆,b₇ occur with X coefficients. Thus the vanishing open for the fixed rational M(1) is nonempty in every such fibre. It meets the surjection and brick opens in g. No uniform choice of a scalar from infinitely many opens is required.

## A compatible pair and the remaining witness

Take N to be the source projective modulo the two Y first arrows, together with a middle simple summand. Its projective quotient has dimensions (1,2,2), all its Y arrows vanish, and its two X corners send its source basis to a sink basis. The last X actions detect the middle, by the X matrix presentation of the graph algebra. Each individual y_i+x_i is injective on its source. Thus Hom(M,N)=0, including for the middle simple since M is generated at the source. On the mixed bricks the Y corners together span the sink, so a map to the pure X summand is zero at the sink and hence everywhere by sink cogeneration. Generation kills maps to the middle simple as well. This mixed choice of the primary relations matters: for M(0) a source vector killed by both Y corners always defines a morphism using b₁ alone.

Take one short block and a general three-plane in B⊕C. Every y_i+x_i is onto on the full slots because its Y part is onto on B. Thus its restriction to the three-plane is invertible on a nonempty open, simultaneously for all seven corners. The same holds for any one fixed nonzero pure Y corner. The first slots generate the middle on another nonempty open, by the explicit three-plane in the [first-cut calculation](2026-11-19-165859-joint-injectivity-of-the-y-corners-forces-a-short-witness.md#the-weaker-first-arrow-condition). These opens meet over ℚ and give both Hom vanishings in dimensions (3,9,3).

A replacement outgoing generator compatible with this M must have joint corner kernel zero. More precisely, for every submodule U of that generator the nine corner equations must inject seven copies of U_source into nine copies of U_sink, so 7 dim U_source ≤ 9 dim U_sink. Its middle must contribute to an outgoing obstruction if it is to exclude the middle simple, which always passes this incoming test. The exact incoming endpoint between three and 27/7 and the existence of a compatible partner excluding all finite witnesses remain open.
