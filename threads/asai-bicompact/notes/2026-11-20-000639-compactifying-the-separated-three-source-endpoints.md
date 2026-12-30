# Compactifying the separated three-source endpoints

Date: 2026-11-20T00:06:39+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Over the rational elliptic graph one finite outgoing summand in each orientation removes the separated mixed two-sink witnesses with three sources and middle dimension at most six. The [hyperplane tests](2026-11-19-235855-hyperplane-tests-in-arbitrary-sink-dimension.md), the earlier fixed summands and the general two-length residue bricks on every sufficiently good geometric fibre are compatible with these choices. Here separated means the actual source is a sum of its pure-colour source subspaces.

### Extending the family across the missing ruling

Use X for the colour with two sources. Put B₀=A_Y and let P be the tautological two-plane on Gr(2,A_X*⊗B₀). The Y slot is the identity on B₀. The X slots span the sink except on the smooth curve P=A_X*⊗b for lines b⊂B₀. Blow up this curve and denote its exceptional divisor by E. On the blowup replace the constant sink by the bundle

    B′ = (ker(B₀*⊗O → b*|_E))* .

The dual elementary transformation j:B₀⊗O→B′ kills b along E and is an isomorphism elsewhere. The source bundle is P(E)⊕O. The Y corners are j; the X corners of P followed by j vanish along E and so extend to P(E).

In a Grassmannian chart near the centre the plane is the graph x↦x⊗b₀+(Ax)⊗c. The centre consists of scalar A. Absorb its scalar part in b₀ by replacing b₀ by b₀+(tr A)c/2, and write the traceless part as τD for a local exceptional equation τ. The nonscalar matrix D at τ=0 represents the exceptional direction. In the new sink frame d=b₀/τ,c (with b₀ now the adjusted vector), the X tuples there are

    x⊗d+(Dx)⊗c,       x∈A_X* .

The Y slot has rank one with image L=kc. The two X slots span the sink and none lies over L. Off E no line supports two slots: the Y slot is invertible, and both X slots over one line would give a centre point. On E at most one slot lies over any line: over L it must be pure Y; over another line it must be pure X and both X slots cannot occur there.

Choose every six-dimensional middle containing the first images in W*⊗B′, by a closed incidence in a relative Grassmannian. The first span has dimension at most six. Under every nonzero sink functional its image has dimension at least three. If the Y slot has nonzero projection, both colours have nonzero projected slots, and a first ruling plane of one colour cannot equal one of the other (the two determinant quadrics in the dual presentation share no line). If the Y projection vanishes, we are on E and the X slots project onto the entire X row space, giving all four first directions. Therefore the kernel of any scalar projection on a chosen six-plane has dimension at most three. No full middle fibre occurs. Every fibre is sink-cogenerated. The full elliptic points need two slots on one line, the coinduced projective needs a source over a full fibre, and the incoming hyperplane families admit no map to any such six-dimensional middle by the rank argument in the linked proof. The incoming simples also have zero Hom.

### One outgoing module for all the residues

Write x₀,x₁,y₀,y₁ for the four corner maps. Form T₁ as the span of y₀a,y₁a,y₁b for all source pairs satisfying y₁a=y₀b. Let S₁ consist of the sources whose four values lie in T₁ and take Φ=x₀S₁+x₁S₁. These sums, kernels and projections give a single path-linear system. Off E the two Y values of its one Y slot are independent, so T₁=0. On E it is contained in L, over which the source is pure Y, so again Φ=0.

On the residues the Y pencil consists of preinjectives I₃ and a preprojective P_(d−4) with d≥6. The syzygy spans each sink: on I₃ both arrows are onto and on P_n with n≥2 the three degree-two monomials times degree-(n−2) monomials span the degree-n binary forms. Thus T₁ is the entire sink, as is Φ by X spanning. Interchanging the colours works as well: the X pencil is pulled back by a surjection from a sum of P_j with j≥2, so its syzygies lift, and the Y corners span. [The pencils on the residues](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md)

Apply the [uniform high-section criterion](2026-11-19-233641-a-uniform-outgoing-test-from-a-projective-family.md) at the sink. Choose the incoming twists first, uniformly on the projective families as in the hyperplane construction, then the outgoing twists. The resulting two finite rational summands contain the corresponding fibres and have zero Hom from the general residue bricks uniformly in their order.

### Which modules this detects

Consider a common candidate with three separated sources, two pure X and one pure Y. If the two X slots lie over one line, their four first images give a full fibre and the coinduced projective maps in. Otherwise they span the sink. An invertible Y slot identifies the candidate with a source restriction as above, and one can enlarge its middle to a six-plane. A noninvertible Y slot has rank one, with image L. An X slot over L would give a pure X and a pure Y slot on that line. Their first planes there either span four dimensions, giving the coinduced test, or span three. In the latter case their common normal lies on both determinant quadrics and the full elliptic point maps in. Thus the X slots project isomorphically onto A_X*⊗(B/L). They have graph form x⊗d+(Ax)⊗c. The matrix is nonscalar by sink spanning; shifting d absorbs its scalar part. At the centre point b=ker(Y slot) its traceless part is the required exceptional direction, up to the free scale of d. The identification c=j(B₀) can be chosen to match the specified Y map, with d scaled to match the graph. This realizes the endpoint on E, and again a six-plane containing the original middle exists. The two pure preinjective tests already treat the single-colour alternatives. This proves the stated exclusion in both orientations.
