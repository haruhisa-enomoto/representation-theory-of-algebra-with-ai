# The sharp slope of all coinduced elliptic residue quotients

Date: 2026-11-20T06:51:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the general two-length residues of the rational elliptic graph, 13/8 is the infimum of the source/sink ratios of nonzero positive-sink coinduced quotients, allowing arbitrary source, middle and sink kernels. Amplifications are allowed and the infimum is taken over unbounded translation orders. For any compatible rational pair M,N passing the general residues at infinitely many good primes of unbounded order, absence of a nonzero finite rational common orthogonal therefore requires a quotient of the four-arrow endpoint of M with x>0 sources and y sinks satisfying **8y>19x**. In particular M maps nontrivially to every coinduction of positive sink and source/sink ratio at least 13/8.

## Independent Y corner pairs on the long block

Work geometrically at a sufficiently good prime where the translation has order d. In the long block the sink T has dimension d+3 and the middle H⊂W*⊗T has dimension 3(d+3), where W is the four-dimensional space of last arrows. Write E for the two-dimensional Y corner space and F for the Y first-dual space, so W=E⊗F. Put n=⌊(d−100)/6⌋ and take d large. We first construct n native Y inputs whose 2n corner values span a space D of dimension 2n with

    dim(H ∩ (W*⊗D)) = 2n.

Fix a general free orbit of the two ruling involutions. It has d X sites and d Y sites, arranged alternately around a cycle. The values at the Y sites of any one long source section are arbitrary, by interpolation in degree d+3. For n source sections let v_i∈kⁿ be their independent lists of values at site i. An element of (W*⊗E)ⁿ specifies a formal linear combination of the Y corners of these inputs with last-dual coefficients. Its image in W*⊗T must satisfy one equation at each Y site in order to belong to H. These are the [cyclic middle equations](2026-11-20-042224-the-exact-second-extension-density-on-an-elliptic-residue.md#orbit-evaluation-on-the-long-block). A row equates, up to nonzero factors, the values at the two incident X sites in the two respective fibre-plane normals. By the [trace formula for the Y corners](2026-11-19-160723-testing-an-elliptic-bundle-isomorphism-by-one-ordinary-arrow.md), each of these two X values uses only the inputs at its two adjacent Y sites. Row i therefore involves v_(i−1), v_i and v_(i+1).

In each W*⊗E=End(E)⊗F* the canonical first images form k·1_E⊗F*: the value of the first vector h at a last arrow s⊗f is f(h) times the corner s. These formal tensors always belong to the kernel of the site equations. The quotient in each slot has dimension six. We need the following fact about the coefficient of v_(i+1) in row i. For any nonzero class in that six-space, this coefficient is nonzero at all but at most six sites.

To verify it, let q be the point over the shared X site belonging to the Y input at i+1. The other point over that X site is αq, with α the X ruling involution. Only this X site contributes v_(i+1) to row i. Its normal is the fibre-plane normal at αq. In the Y presentation it factors as s_q⊗f_(αq), with s_q the Y corner section vanishing at q and f_(αq) the Y first-dual section vanishing at the U-value of αq, where U is the Y input ruling. The trace of a corner from the active input evaluates that corner at q with nonzero weight. Thus the coefficient functional at q is, up to a nonzero scalar,

    (s_q⊗ev_q) ⊗ f_(αq).

Here ev_q acts on E. The rank-one endomorphism s_q⊗ev_q is traceless. In coordinates its projective parametrization on the Y corner line is the complete conic, with coefficients the three binary quadratics. This identifies the dual of the quotient by scalars with the three-dimensional space spanned by the conic. The other factor is linear in the coordinates of the α-pullback of the input ruling. A nonzero class therefore gives a nonzero biform of bidegree (2,1) on the product of these two lines. Their ruling classes on the elliptic curve are 3P and P, respectively. Their involutions differ, so the map to the product is birational onto an integral curve of bidegree (2,2): a general pair of points in one ruling fibre has distinct values in the other. No nonzero (2,1) biform vanishes on this curve. Its pullback is a nonzero section of degree six. The points q in the d rows are distinct, proving the assertion. Frames and all trace factors can be taken nonvanishing at the finitely many sites of a general orbit.

For a fixed nonzero tuple of classes choose a nonzero slot. Vary just the d input values in that slot. Among the d−2 non-wrapping rows, all but at most six have a nonzero coefficient at their rightmost position. Such rows have distinct rightmost positions, so are independent. The conditions on the v_i have rank at least d−8, uniformly in the tuple. The projective parameter of the nonzero tuples has dimension 6n−1<d−8. Its zero incidence misses a general set of input values. Interpolating these values gives source sections for which the kernel of the equations on the formal tensors is exactly the 2n-dimensional space of first images.

The 2n selected corners are independent. A dependence would, after tensoring by any fixed nonzero decomposable member of W*, give a nonzero formal kernel vector with a rank-one endomorphism in some slot, outside the scalar endomorphisms. Thus the formal tensors identify with W*⊗D. All actual middle vectors in this space satisfy the equations, and the 2n first images are actual middle vectors. This proves the intersection formula.

## A full middle after projection

Use the [paired quotient of two short copies](2026-11-20-064459-paired-short-quotients-raise-the-required-incoming-slope.md#a-quotient-of-two-short-copies) on ⌊(d−1)/2⌋ disjoint ordinary short pairs. In each it removes one source, two middle dimensions and two sinks, leaving a full coinduced middle. In the high block use the n sources above and divide its sink by D. Choose a surjective gluing killing all s=⌊(d−1)/2⌋+n selected sources. Their X firsts vanish and their Y firsts vanish after the sink projection. There may be one unpaired ordinary short block. Write ε=0 or 1 for its multiplicity. On the projected high and unpaired blocks put

    t=d+3−2n+3ε,                 m=3(d+3)−2n+9ε

for the remaining sink and middle dimensions. After taking four copies this middle projects isomorphically onto the full middle over m sinks.

Here are the rank estimates on one copy of this remainder. For a fixed line kλ⊂W*, the intersection with kλ⊗kᵗ has dimension at most h=2+4n+ε. Indeed the high middle before projection has fixed-line intersection of dimension at most two by the [rank-one estimate](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#the-pullback-controlling-a-tensor-of-rank-one). Its inverse image of that line after projection has at most 6n additional dimensions from (W*/kλ)⊗D, and the projection itself has kernel of dimension 2n. The short copy adds at most ε. For a fixed two-plane of W* the bound is t+h, by projecting onto one coefficient. For rank three a fixed vanishing last direction costs at least t−1 dimensions, since each nonzero last arrow on the high block has cokernel of dimension at most one and is onto on every short block.

On four copies the affine rank-one locus has dimension at most 4h+3, the rank-two locus at most 4(t+h)+4, and the rank-three locus at most 4(m−t+1)+3. These are at most m, 2m and 3m respectively, by 6n≤d−100. Rank four has the ambient bound 4m. In the Grassmannian of sink kernels of codimension m, containing a specified r-dimensional tensor image costs rm dimensions when possible. Projectivization saves one dimension in each rank bound. Hence a general kernel misses every nonzero middle tensor and the resulting middle map is an isomorphism by dimensions.

All these properties hold for a general gluing. In one copy the chosen s-plane of sources has independent Y corner pairs. Over this open of the Grassmannian of s-planes, impose that the gluing kills the s-plane. On four copies also choose the final sink kernel containing the four copies of its corner span. This is an irreducible incidence, by its successive vector-bundle and Grassmannian descriptions with surjective gluings open. It dominates the space of gluings, since the unrestricted incidence of an s-plane inside a gluing kernel dominates for s≤2d and the independent-corner condition is nonempty open. The preceding example has full projected middle, an open condition, so its image contains a dense open of gluings. Quotienting by the four copies of the selected source plane, the middle kernel and the sink kernel gives a coinduction of dimensions at the endpoints

    (4(5d−s), 12d−2s).

In particular the projection works on general residues passing any fixed tests in the hypotheses. Since s/d tends to 2/3, their endpoint ratios tend to 13/8.

## A second pencil of the general gluing

Let B be the 5d-dimensional native Y source, C₀ its 3d-dimensional X quotient and K the gluing kernel. In the Y first relations the two coefficient maps i₀,i₁:B′→B are the two binary multiplications of the preprojective pencil P₃^(d−1)⊕P_(d+3); here dim B′=4d. For a general gluing g the pencil gi₀,gi₁ into C₀ is exactly I₃^d.

To see this, take the presentation on the binary line

    0 → B′⊗O(−1) → B⊗O → V → 0,     V=O(3)^(d−1)⊕O(d+3).

The pencil into C₀ has kernel bundle isomorphic to the kernel of K⊗O→V, by taking the inverse image of K in the displayed sequence. The latter kernel has no sections at twist three for general K. We give a choice of 2d sections of V for which the multiplication by the binary cubics is an isomorphism onto H⁰(V(3)). Use two columns on each of the d−1 low summands, with entries x³,y³ there, zero on the other low rows, and arbitrary high entries. After tensoring with the cubics the low row is onto all sextics with one relation (y³,−x³). Use the last two columns only on the high summand, with entries x^(d+3),y^(d+3). Their cubic multiples span eight independent high coordinates. Each low-pair relation maps to an arbitrary high polynomial of degree d+6 by choosing its two high entries: every monomial of that degree is divisible by x³ or y³. The high target has dimension d+7. Use the d−1 independent choices to span a complement to those eight coordinates. This proves the isomorphism and also independence of the original columns. It is an open condition on K.

The kernel bundle of I_j for the map from O(−1) to O is O(−j−1). Hence the projected pencil has no preinjectives with j<3. Its dimension vector is (4d,3d). It has at least d preinjectives, since all other indecomposables have no more sources than sinks. Their sink cost is at least 3d. This forces exactly I₃^d. Consequently every subrepresentation of the projected pencil with r sink dimensions has at most 4r/3 source dimensions: a subrepresentation can have no preinjective of index below three by the two-arrow Hom formula. Direct sums preserve this conclusion on any amplification.

## Optimality for arbitrary source kernels

Take an arbitrary coinduced quotient of a copies of a general residue, with s killed sources, k killed sinks, and r the dimension of the X gluing image of its source kernel A. The two Y corners identify two copies of the gluing kernel with the whole sink by [joint spanning and equality of dimensions](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-free-choice-of-the-source-quotient). On the s−r pure Y sources in A this forces k≥2(s−r).

The first images of A span at least 2s+2r/3 middle dimensions. Indeed the X first slots have dimension 2r on A. Modulo all X first slots, the relations among the two Y firsts on A correspond to those v∈(B′)^a for which both i₀v,i₁v belong to A. This is the projected first kernel of the [two-length construction](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md): in each binary block the two adjacent multiplications give the coefficients of the relations on the Y slots, with the usual interchange and sign. The space of such v maps by the two projected arrows into g(A), so has dimension at most 4r/3 by the preceding pencil. Thus the Y firsts contribute at least 2s−4r/3 dimensions in addition to the 2r X firsts. A coinduced quotient has four middle dimensions per remaining sink, giving

    4(4ad−k) ≤ 12ad−2s−2r/3,     k ≥ ad+s/2+r/6.

Add twelve times this last lower bound on k to k≥2(s−r). The r terms cancel, yielding 13k≥12ad+8s. Equivalently any positive-sink coinduced quotient has (5ad−s)/(4ad−k)≥13/8. The quotients constructed above approach equality, proving sharpness for all source kernels.

## The characteristic-zero boundary

Write C for coinduction from the four-arrow endpoint quiver. If N passes the general residues, each of the constructed quotient dimensions gives an outgoing-vanishing open for C in characteristic zero by lifting a full-rank minor in the affine space of free endpoint matrices. This implication also holds at the limiting rational ratio after a finite amplification. Indeed C is an exact additive functor with a finite right adjoint R: at vertex i take Hom(C(P_i),N) for the endpoint projective P_i, with arrows induced from the maps of projectives. The adjunction follows on projectives and then on every endpoint module by a projective presentation and exactness of C. Thus every submodule of RN has nonpositive incoming Euler pairing with the endpoint vectors of our outgoing opens. The inequalities are closed and homogeneous, so they hold at (13,8). The [dual hereditary amplification criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md#a-rectangular-rank-calculation-on-a-kronecker-quiver) gives the outgoing open at some multiple of (13,8).

If every endpoint quotient (x,y) of M satisfied 8y≤19x, its Euler pairing with (13,8) would be nonpositive. The incoming half of the same criterion gives an incoming-vanishing open at some multiple, using Hom(M,C(Z))=Hom(GM,Z) for endpoint restriction G. Direct sums and irreducibility give both opens at one common multiple. A geometric characteristic-zero witness descends by restriction of scalars to a nonzero finite rational common orthogonal. In a failure M is source-generated, so a violating quotient has positive x. The strict inequality 8y>19x gives positive Euler pairing with every positive-sink endpoint of source/sink ratio at least 13/8, proving the last assertion.
