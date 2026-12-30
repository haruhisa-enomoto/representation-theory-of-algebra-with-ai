# A quadratic outgoing test detects every balanced interval and passes the residues

Date: 2026-11-19T19:25:52+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let V be the four last arrows of the rational elliptic graph algebra, L=V* and S=Sym L. Let J be the [quadratic evaluation module](2026-11-19-191605-quadratic-evaluations-force-a-small-last-cut-submodule-in-the-outgoing-generator.md) on the last cut with sink S₂* and middle the kernel of contraction L⊗S₂*→S₁*. Coinduce J from the last cut to a native module N. This leaves its middle and sink unchanged and takes all first-arrow tuples into that middle satisfying the native relations as source. Thus maps W→N are precisely the last-cut maps from W to J.

The module N has dimensions **(24,36,10)**. All good two-length residue bricks pass N, for every source gluing. On a balanced characteristic-zero n-site interval, dim Hom(W,N)=1 for every n and every gluing. On m copies with arbitrary gluing it is m. On the high interval with n X sites and both exterior Y sites retained it is zero, also with any number of short summands. This realizes the outgoing obstruction in the [balanced-interval calculation](2026-11-19-191447-an-exterior-square-detects-the-end-of-a-balanced-elliptic-interval.md#placement-of-the-full-high-intervals-in-a-prospective-failure). The finite short witnesses remain.

### A commutative graded module on the last arrows

For any last cut H with middle H₁ and sink T, take

    C(H) = (S⊗T) / S·image(H₁→L⊗T).

Then Hom(H,J) is dual to C(H)₂. A sink map T→S₂* determines a middle map uniquely if it exists. Its condition is precisely that the corresponding functional on S₂⊗T kill every product of a linear form and a middle tuple. For each colour the old part of the native source projective has two middle and two sink coordinates; its arrow matrix evaluated on a variable v∈V is the generic two-by-two matrix C_i(v). Its two degree-one relations are independent over S by the nonzero determinant. The degree-two dimension of this graded cokernel is 2·10−2·4=12. Taking the two colours gives the asserted dimension of the coinduced source.

### Degree two on a matched line block

Write X and U for the degree-two target and input line bundles on the elliptic curve, with ruling coordinates x and y. In X degree j the matched block H has T=H⁰(P¹_x,O(j)), with j=2 or d+2. We prove C(H)₂=0, also on the fixed short block in characteristic zero.

First use only the X first slots as degree-one relations. The quadric Q in P(V) of rank-one X matrices is P¹_x×P¹, where at x the X target section vanishes. Linear forms on V restrict to H⁰(Q,O(1,1)). Modulo the X relations the degree-two space identifies with

    H⁰(Q,O(j+2,2)),        h(v)⊗t ↦ h(v)t(x).

For a verification on P¹_x, the two X slot columns give the subbundle K=O(−1)² of the trivial L-bundle. In a matrix-unit basis these are the two copies of the tautological binary line, and L/K=O(1)². The degree-two Koszul sequence for a vector subbundle is

    0 → ∧²K → K⊗L → Sym²L⊗O → Sym²(L/K) → 0.

After tensoring by O(j), the first two terms have zero first cohomology for j≥1. The kernel on global sections is exactly the multiples of the two X slot families with coefficients in H⁰(O(j−1)). This proves the identification. In degree one the analogous identification gives H⁰(Q,O(j+1,1)).

On Q the Y determinant cuts out the elliptic curve β(E) of fibre planes v_p. Indeed the two factorizations put β(E) on both determinant quadrics. The pullback L′=β*O(1) has degree four and its complete linear system is supplied by L, so β embeds the curve. The two distinct smooth quadrics have intersection of degree four, or equivalently this elliptic quartic has type (2,2) on Q. Put C=α*A_Y, where α fixes x and A_Y is the Y target bundle. Then L′=U C with C a degree-two pencil distinct from U. These statements hold on the good fibres under consideration. [The fibre-plane embedding and the evaluation of a middle vector](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#the-pullback-controlling-a-tensor-of-rank-one)

On β(E) the residual degree-one middle relations are exactly the pulled-back binary sections H⁰(P¹_y,O(j+2)), under the isomorphism XʲL′≅U^(j+2). This is the fibre-plane evaluation formula for the quotient of the middle by its X first slots. Their products with L span every section of Xʲ(L′)² on β(E). In fact π_(U,*)C is a trivial rank-two bundle with frame H⁰(C), since C restricts isomorphically on sections to every length-two U fibre (C/U is nontrivial of degree zero). Therefore multiplication in question is binary multiplication in degrees j+2 and one tensored with H⁰(C), which is onto.

The part of H⁰(Q,O(j+2,2)) vanishing on β(E) is det C_Y times H⁰(Q,O(j,0)). It too is killed by the native relations. Before taking the X quotient the Y slots give, for each Y input b, the two linear relations expressed by the row of its two Y corner values times C_Y(v). Multiplying by the adjugate yields det C_Y times each of those corner values. The combined Y corner values span T on every matched line block by the [trace calculation](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-y-corner-pencil-on-an-isomorphic-line-block). Together with surjectivity on the curve this proves C(H)₂=0. Since C(H) is generated in degree zero, all greater degrees vanish as well. In particular every nonzero last arrow of each such H is surjective: a nonzero sink functional annihilating H(v) for v≠0 would give a nonzero degree-two functional by evaluation at v.

### The finite intervals and compatibility

Use the notation of the [cut interval](2026-11-19-191447-an-exterior-square-detects-the-end-of-a-balanced-elliptic-interval.md#cutting-the-translating-high-block). A sink map into J assigns a symmetric bilinear form z_i∈S₂* to each X site. The X columns require its contractions by all of L_i to vanish, so z_i is a symmetric form on L/L_i. All remaining contractions at i take values in L_i^⊥⊂V. At an interior Y site the sum of one contraction from each of two adjacent X sites must vanish. Their ranges are disjoint because L_i^⊥ and L_(i+1)^⊥ are disjoint. Thus each contribution must vanish separately, also at a Y site with only one neighbour. At each X site with two incident Y sites the two contractions correspond to the basis w_i,w′_i of L/L_i and force z_i=0. In the balanced interval the last X site has only one incident Y site, leaving exactly one symmetric form up to scalar. Retaining both exterior Y sites gives two independent contractions at every X site. This proves the finite formulas because the short summands contribute zero and coinduction makes source gluing immaterial.

For a compatible incoming module take the source and middle simples and the trace-zero last-cut module of dimensions (15,4). The first two do not map into N: the source of N is its space of allowed tuples and its last cut has zero middle socle. The third has zero Hom into J by the [linear and quadratic evaluation calculation](2026-11-19-191605-quadratic-evaluations-force-a-small-last-cut-submodule-in-the-outgoing-generator.md#quadratic-degree-can-be-necessary-on-the-actual-residue-family). These tests pass the actual residue bricks by sink cogeneration and the [trace-zero test](2026-11-19-181647-fibre-lines-exclude-a-last-cut-preinjective.md). Their outgoing generator contains all ordinary fibre testers: their last three-planes embed in J by quadratic evaluation, and coinduction of this inclusion is a monomorphism. The fixed short last cut with zero source already gives a common finite witness of dimensions (0,9,3). In particular this pair excludes every balanced gluing while passing both the mixed residues and the characteristic-zero infinite chart. A counterexample retaining this outgoing summand would still have to remove the short witnesses and the other finite families.

### The least common witness for this pair

The minimum total dimension is seven, attained over ℚ in dimensions (0,5,2). Take a basis e₁,…,e₄ of L. Inside L⊕L use the middle spanned by

    (e₁,0), (e₂,e₁), (e₃,e₂), (e₄,e₃), (0,e₄).

Projection along any sink line maps this five-plane onto L, by the rank-four shifted binary matrix. Hence it contains no whole L⊗line. Any nonzero sink map from the trace-zero module would have rank at most two and take its middle onto L tensored with its entire sink image: in the kernel of the sink map there is a nonzero vector, so one can adjust any tensor lift to have trace zero. Thus the incoming test vanishes.

A map to J is a pair of symmetric forms z,w on L. Its contractions obey z(e₁,−)=w(e₄,−)=0 and z(e_(i+1),−)=−w(e_i,−) for 1≤i≤3. Symmetry gives z_(i+1,j)=z_(i,j+1) for 1≤i,j≤3. The first row and the last column of z vanish, the latter by the equations and symmetry of w. Each antidiagonal therefore vanishes, giving z=w=0.

For the lower bound, a common witness has nonzero last cut, embedded at its middle by the simple tests. Coinduction means that its last cut with zero source is also common. With sink one, any proper middle subspace of L embeds in a three-plane and gives a map to J, while middle L receives a map from the trace-zero module. With sink dimension t≥2 and middle b, outgoing vanishing requires S₁⊗kᵇ→S₂⊗kᵗ to be onto. Thus 4b≥10t and b+t≥7. This establishes the minimum.

### Removing all witnesses with zero source

One can keep all the residue and balanced-interval conclusions while ruling out every witness missing a vertex. Write D for the trace-zero last-cut module and I for the last-cut sink injective (4,1). Add to the outgoing test the module D′ supported on the last cut given by the kernel of D⁴→I using a basis of Hom(D,I). This Hom space is the full dual of the four-dimensional sink of D. Every nonzero member is onto by the trace adjustment above. Also End D consists of scalars, since a sink endomorphism preserving the trace-zero middle must preserve the trace functional up to scalar. Hence D′ has dimensions (56,15) and Hom(D,D′)=0 by the kernel sequence. This submodule of D⁴ has zero middle socle and the enlarged pair remains compatible. Source generation of the residues kills their Hom to D′.

If a nonzero last-cut W of dimensions (b,t) passes D, then 15b≤56t by the four-arrow Euler bound. If t=0 this forces W=0. Otherwise its Euler pairing into D′ is 15t−4b≥t/15>0, so it fails the enlarged outgoing test. The original simple tests already exclude nonzero common witnesses with zero middle or sink. Thus every finite witness for the enlargement uses all three vertices.

There is still a rational witness of dimensions **(2,7,2)**. Take two X sites, the adjacent three Y sites, and retain both exterior Y edges. Use rational points on the translating orbit avoiding the finitely many exceptional sites for this length; the infinite-order rational point supplies such a choice. The last cut has middle seven and sink two. Its joint map is injective and it passes J by the interval calculation. To check Hom(D,H)=0, write the sink map as (F₁,F₂) with F_i∈V*. The shared Y site requires its two coordinate evaluations on the trace-zero middle to agree. Thus c₁⊗F₁−a₂⊗F₂ is a scalar multiple of the identity in V⊗V*, with the dual edge covectors of the balanced-interval calculation. The left side has rank at most two, so it is zero. The two covectors lie in disjoint X planes, hence F₁=F₂=0.

Use a two-dimensional source with an isomorphism to the two high X coefficients and a general two-plane B in the three Y coefficients. In the quotient of the middle by the four X first slots, the two Y first arrows give B and zB, where z has the three distinct ruling values on its diagonal. A general B satisfies B+zB=k³. Thus the source generates the middle and the X corners span the sink. It has zero source socle and is orthogonal to D′ by generation. This removes the seven-dimensional example and leaves a specific unbalanced finite witness to exclude in any further construction.
