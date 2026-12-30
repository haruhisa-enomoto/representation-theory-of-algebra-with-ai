# Hochschild rigidity of the four-line 2-canonical algebra in every characteristic

Date: 2026-12-03T04:21:46+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let k be any field, p₁,…,p₄≥2, and A the 2-canonical algebra of four general-position weighted lines in P² over k. Then HH¹(A)=HH²(A)=0. In particular there is no exceptional characteristic, even when all weights are divisible by char k. This includes every tubular four-line case, in particular the 81-simple canonical algebra for (4,4,4,4) over characteristic two.

Normalize the four linear forms so that their sole linear relation has all four coefficients nonzero. Thus the GL homogeneous coordinate algebra is R=k[z₁,z₂,z₃,z₄]/(f), f=Σ a_i z_i^{p_i}, with all a_i nonzero. Its grading group L has generators x_i,c and relations p_i x_i=c, with deg z_i=x_i. Write t_i=a_i z_i^{p_i} in R_c; they span W=R_c with sole relation Σt_i=0. The algebra is the graded category restricted to the interval I=[0,2c]: its morphisms from x to y are R_{y−x}. An opposite convention does not change Hochschild cohomology. Four labelled general-position lines form a projective frame in the dual plane, so the entire algebra has a model over the prime field and an integral model with all a_i units (for example ±1) after changing the coordinates and the representatives of the four linear forms in the standard GL construction over an algebraically closed field. The computation of HH itself uses only nonvanishing of the a_i. See Herschend–Iyama–Minamoto–Oppermann, arXiv:1409.0668v3, 6Dcanonical.tex lines 19–53, for the tilting algebra and matrix convention.

## A bimodule resolution and its homogeneous interval

For the graded hypersurface diagonal, form the exterior algebra on degree-one symbols e_i of L-degree x_i over R⊗R, with divided powers of a degree-two symbol T of L-degree c. Write z_i^L,z_i^R for multiplication on the two sides. The differential is

    d e_i = z_i^L−z_i^R,
    d T^{(r)} = v T^{(r−1)}       for r≥1,
    v = Σ_i a_i Σ_{s=0}^{p_i−1} (z_i^L)^s (z_i^R)^{p_i−1−s} e_i.

This is a free diagonal resolution in every characteristic. Indeed over S=R_right[z_i^L] the elements z_i^L−z_i^R form a regular polynomial-parameter sequence, so their Koszul complex resolves the diagonal R. Passing to S/(f(z^L))=R⊗R gives Koszul homology R in degrees zero and one only: f(z^L) is a nonzerodivisor (a unit-leading polynomial in any one variable) and it acts by zero on R. The degree-one generator is the cycle v, since its lifted differential is f(z^L)−f(z^R)=f(z^L). Filter the displayed divided-power complex by the divided-power exponent. On the Koszul-homology page each R T^{(r)} for r>0 maps isomorphically to Rv T^{(r−1)}, leaving only R in degree zero. The filtration is finite in each total degree. In particular this is not a divided ordinary derivative argument at the bad primes.

Replace each homogeneous free symbol of displacement d in this resolution by the sum over x,x+d∈I of the elementary projective A-bimodules associated with that pair. The two multiplication factors in each differential compose on the corresponding ends. For any idempotent pair a,b∈I the resulting evaluated complex is exactly the L-homogeneous (b−a)-piece of the preceding R⊗R resolution. Indeed a decomposition of a homogeneous coefficient into degrees l,r with nonzero R_l and R_r has nonnegative l,r and a+r, a+r+d between a and b, hence all intermediate vertices lie in I. This proves termwise projectivity and exactness of the interval resolution through every degree.

A cochain on a projective symbol starting at x simply chooses a value in R_d. The full unit-arrow graph and its square faces have the following description. Its vertices 0,c,2c are joined by four paths of p_i unit i-arrows between each successive pair. For each i<j fill one p_i by p_j rectangle; paths around its boundary are the first i-path followed by the second j-path, and the first j-path followed by the second i-path. Distinct rectangles meet only along these boundary paths or vertices. Their strictly interior vertices have precisely the two positive residual exponents i,j, and rank-two normal form in [0,2c] permits no third positive residual exponent. All vertices and unit arrows are present in this description, including the collinear path of 2p_i successive i-arrows. No three-direction unit cube fits: 2c−x_i−x_j−x_l has negative normal c-coefficient if i,j,l are distinct.

Consequently degree-one cochains assign a scalar to each unit arrow, using its basis z_i. Degree-two cochains consist of scalar face values s on each independently oriented unit square (using z_i z_j) and a vector h_x∈W for every x with x+c∈I, equivalently each x in the first layer [0,c]. The degree-three symbols in this interval are e_j T only, one for each j-arrow from x to x+x_j in that first layer. Their targets R_{c+x_j}=z_j W identify with W: both spaces have dimension three by the usual normal form over k[t₁,t₂,t₃], or directly from the homogeneous presentation and the one relation in degree c. Multiplication by z_j is a bijection between the indicated homogeneous pieces even if R is not reduced.

## The cochain differentials

For a scalar arrow cochain b, its degree-two coboundary has ordinary oriented scalar circulation on each square, and T-component at x given by

    Σ_i t_i (sum of b along the p_i successive i-steps from x).

For a degree-two cocycle (s,h), the differential on e_j T gives, with compatible oriented-face convention,

    h_{x+x_j}−h_x = Σ_i t_i S_{ji}(x),

where S_{ji}(x) is the oriented sum of the p_i unit (j,i)-faces along the i-strip starting at x and S_{jj}=0. Indeed the two linear terms of d(e_j T) give z_j(h_{x+x_j}−h_x), and each summand in e_j v contributes a_i z_j z_i^{p_i} times precisely the face coefficient at the corresponding i-offset. The divided difference enumerates each offset once. Reversing all face orientations reverses the common sign without affecting the argument.

Run along the complete first j-path, from 0 to c. Writing Z_{ji} for the total oriented curvature in the (j,i)-rectangle gives

    h_c−h_0 = Σ_i t_i Z_{ji}        for every j,
    Z_{ij}=−Z_{ji},              Z_{jj}=0.

Since every row has the same image in W=k⁴/k(1,1,1,1), there are scalars b_i,d_j with Z_{ji}=b_i+d_j. The zero diagonal forces d_j=−b_j, hence Z_{ji}=b_i−b_j. This works unchanged in characteristic two.

The whole face cochain s is a scalar arrow coboundary. First prescribe arrow values on the eight boundary paths to give these full rectangle circulations: setting the four first path sums to zero and the second path sums to b_i gives b_i−b_j when travelling first in direction j; reverse the sign if using the reverse boundary orientation. These sums are arbitrary even if char k divides p_i, since one can use a single arrow on each path. Subtract that coboundary. On each remaining rectangle the total face sum is zero, so it is the coboundary of an arrow cochain vanishing on the boundary. To see this last assertion, an interior edge contributes an elementary difference of the two adjacent face cochains. The dual face-adjacency graph of a rectangle is connected; such differences span exactly the vectors of total sum zero over every field. Distinct rectangles have disjoint interiors, so make the corrections simultaneously.

After subtracting both these arrow coboundaries the faces vanish and all h_x are equal by the strip identities and connectedness of the first layer. Any constant H∈W is also a coboundary with zero face part. Write H=Σ_i t_i q_i. Give an i-arrow weight q_i if the initial vertex has i-th residual exponent zero in normal form modulo p_i, and zero otherwise. The weight is unchanged by a step in j≠i, so all square circulations vanish. Every complete p_i-path encounters residue zero exactly once, independent of its start, so the T-component is constantly H. This proves HH²(A)=0.

For HH¹ a cocycle has zero face circulation, and its T-component condition at 0 says the four first-path sums are the same. At c it says the four second-path sums are the same. Choose a potential at 0 and integrate along all eight paths: the potential agrees wherever those paths end. In each rectangle the edge cochain is closed and a rectangular grid is simply connected, so integration extends the potential uniquely to its interior and agrees with the prescribed boundary. This produces a global vertex potential, proving the arrow cocycle is its coboundary. Thus HH¹(A)=0 as well.

## Use in kernel lifting

Over an algebraically closed field k of positive characteristic the normalized four-line algebra is the special fiber of the split integral four-line algebra over W(k), a complete DVR. A two-sided invertible perfect kernel P has Ext^{1,2}(P,P)=HH^{1,2}(A)=0, so its terms and differentials lift, as does an isomorphism to any other lift of its own special fiber. Lift an inverse and the resulting comparisons to the diagonal; this gives an autoequivalence on the characteristic-zero generic fiber. Multiplicities on numerical K₀ are unchanged, by constancy of Euler dimensions against the lifted standard projectives. For a semilinear F with coefficient automorphism σ, strip off the canonical coefficient action on the normalized prime-field model, lift the linear kernel and compose with Witt σ. The lifted semilinear kernel has the same integral numerical action. Ext¹=0 also lifts any given individual power relation whose two sides have already been constructed. To transfer a finite numerical isometry group it suffices to lift representatives individually: the induced matrices generate exactly the old finite group, without an assertion that all categorical associators of an actual group action lift. One may if needed descend the finitely many representatives, inverse kernels, and comparisons involved in the geometric calculation to characteristic-zero fields of finite transcendence degree and embed in C. On an arbitrary algebraically closed characteristic-zero common coefficient field the four-line orientation proof applies equally by the algebraic Mukai orientation theorem and the same étale-local K3 cover construction. Alternatively scalar automorphisms of a fixed characteristic-zero field extend individually to an algebraic closure, which again suffices for finite numerical groups. For actual ground forms the separate flat-order argument of /root applies directly to the four-line rigidity just proved.

Combining with the K3-cover sign theorem for the characteristic-zero four-line categories eliminates wild tubular four-line GL planes as sources through their finite semilinear numerical actions, including all finite orders. There are no tubular GL planes with fewer than four lines because each summand (1−1/p_i) is strictly less than one. This conclusion does not address wild tubular systems with five or six lines.
