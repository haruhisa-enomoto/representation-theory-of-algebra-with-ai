# One-way maps between two leaves at a scalar common source

Date: 2026-11-23T09:04:51+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Consider an E-finite rank-three projective orthant with scalar common-source action. Work over an algebraically closed field of arbitrary characteristic. Let H,K be its two coefficient spaces of dimensions d,e≥2. Write F⊆Homₖ(H,K) for the space of effective maps between the leaves in one direction, and suppose all effective maps in the reverse direction vanish. Then in Jordan bases for the two individual local actions the image of F contains every possible projection from the first d−1 positions of H to the last e−1 positions of K. In particular dim F≥(d−1)(e−1).

This implies finite presilting type in the whole orthant when d=e=3. The proof also applies to the exact scalar-source two-leaf problem at a singleton socle endpoint of a quotient silting chamber: integral coverage supplies the same open orbits, and the size reconstruction into the original full chamber is injective. The assertion permits other projective maps whose effective action between these leaves is zero.

## A rectangular projection

The pure faces give uniserial local actions and regular nilpotents J_H,J_K by the [Grassmannian test](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md). In their Jordan bases number positions from zero, denote the prefixes of size a by S_a and the tails beginning at position a by H_a or K_a. Set J=H_{d−1}⊕K₁ inside H⊕K. This is stable under both diagonal local rings. If it is unstable under the joint leaf algebra, some f∈F has nonzero coefficient in row zero, column d−1. The matrices J_Kⁱ f J_Hʲ lie in F for all 0≤i<e, 0≤j<d. Their top-right corner entries in positions (i,d−1−j) are nonzero and their supports are weakly below and to the left of those positions. Triangularity shows that they span the whole rectangle.

Suppose J is stable. At leaf multiplicities m,n choose source size (d−1)m+n. The source bases reduce the injective matrix to its image subspace in Hᵐ⊕Kⁿ. Subspaces complementary to Jᵐ˒ⁿ=H_{d−1}ᵐ⊕K₁ⁿ form an invariant nonempty affine open chart. At every such size there is an open orbit, so the effective two-vertex leaf algebra, its faithful coefficient module H⊕K and the submodule J form an E-finite rank-two Grassmannian system. In its two coordinate classes the rigid objects are the prefixes X_{d−1} at H and Y₁ at K. The pure-cutoff complement chart is transitive by the unipotent-orbit argument in the Grassmannian test. These two objects are indecomposable as each uses its leaf with multiplicity one and has injective input.

For X_a,Y_b represented by coordinate prefixes, the cross degree-one spaces are the cokernels of

    F → Homₖ(S_a(H),K/S_b(K)),       0 → Homₖ(S_b(K),H/S_a(H)).

Indeed ordinary source changes eliminate the target prefix and the rectangular leaf changes induce exactly the restricted maps on its quotient. In the stable chart these cokernels are the first extensions of the associated Grassmannian objects by the [graph-chart description](2026-11-11-124311-hereditary-exact-realization-and-grassmannian-reduction-for-demonet.md). For a=d−1,b=1 the second space has dimension one. The [slope triangularity theorem for two vertices](2026-11-11-162841-unimodular-grassmannian-walls-convex-orthogonals-and-orthant-split-systems.md#3-rank-two-ext1e-triangularity-versus-an-explicit-rank-three-two-cycle) therefore makes the first space zero. This is the required simultaneous surjectivity.

There is a convenient description of the possible quotient of coefficient spaces. Identify the matrix unit in row i, column j with XⁱYᵈ⁻¹⁻ʲ in the commutative ring L=k[X,Y]/(Xᵉ,Yᵈ). Independent left and right Jordan multiplications are multiplication by X and Y, so F is an ideal under this vector-space identification. The proved projection implies that L/F is spanned as a vector space by pure powers of X and pure powers of Y. In particular XY agrees there with p(X)+q(Y), and dim(L/F)≤d+e−1. This is an assertion about the indicated effective matrix-space quotient.

## The six pivots at d=e=3

Call the pure unit complexes X₀,…,X₃ and Y₀,…,Y₃. The one-way projection just proved fills the entire rectangle from the first two H positions to the last two K positions. Thus [X_a,Y_b]¹=0 for a≤2,b≥1, while [Y_b,X_a]¹ has dimension b(3−a). In addition [X₁,Y₀]¹ and [X₃,Y₂]¹ each have dimension at most one by restriction of that same surjection. Within each leaf the adjacent cuts can give only an arrow from the larger cut to the smaller, of dimension at most min(p,2−p) at cuts p,p+1; this is the [adjacent-rectangle bound](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md).

Order the six positions H,K,H,K,H,K. At each leaf multiplicity pair m,n fill them in this order until the cumulative dimension reaches the source size. At the pivot leaf split its copies between the cuts before and after its position, and use the one fixed cutoff at the other leaf. These unit complexes give an integral expression for the desired projective class. For a larger source size its generic kernel splits off. The possible lists and arrows follow directly from the preceding dimensions:

1. X₀,X₁,Y₀ gives an isolated vertex and at most the single X₁→Y₀.
2. Y₀,Y₁,X₁ gives at most the path Y₁⇒X₁→Y₀.
3. X₁,X₂,Y₁ gives Y₁⇒X₁, Y₁→X₂ and at most X₂→X₁. The inclusion X₁→X₂ induces a surjection from [Y₁,X₁]¹ to [Y₁,X₂]¹ by projection onto the smaller high quotient.
4. Y₁,Y₂,X₂ gives Y₂⇒X₂, Y₁→X₂ and at most Y₂→Y₁. The inclusion Y₁→Y₂ induces a surjection from [Y₂,X₂]¹ to [Y₁,X₂]¹ by restriction on the low input.
5. X₂,X₃,Y₂ gives at most the path X₃→Y₂⇒X₂.
6. Y₂,Y₃,X₃ gives an isolated vertex and at most X₃→Y₂.

The two paths with a double edge and the two triangles with a doubled direct edge and the indicated surjection are finite under coverage by [extension bisection](2026-11-18-151103-an-effective-composition-bound-at-a-two-dimensional-projective-spoke.md#the-five-pivot-positions-at-dimensions-three-and-two). The resulting simple triangles use the [rational null-root argument](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md). This proves finiteness in all sizes. In the [singleton endpoint model](2026-11-23-075604-singleton-socle-endpoints-and-commuting-actions-on-a-two-label-brick.md) the fibre equivalence preserves multiplicities, tangent spaces and direct sums. One applies the same subdivision in that matrix system. It requires open orbits only within its starting orthant, and the rational null direction maps to a nonzero rational class in the original quotient chamber. Rank-three local finiteness in the original algebra therefore gives the same conclusion.
