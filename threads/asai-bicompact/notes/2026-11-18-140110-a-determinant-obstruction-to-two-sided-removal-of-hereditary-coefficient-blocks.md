# A determinant obstruction to removing blocks of hereditary coefficients

Date: 2026-11-18T14:01:10+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let L be a fixed representation of a finite acyclic quiver. Write B for the space of reversed-arrow tuples b satisfying the moment equations for L, equivalently the dual of Ext¹(L,L). If B=0, all Grassmannians of submodules of powers of L are smooth over a suitable arithmetic base. Suppose m=dim B>0. Form the linear map

    μ : B⊗B → ⊕_{c,p,a} Hom(L_{h(a)},L_{t(c)}),
    μ(b'⊗b) = (b'_c L(p) b_a)_{c,p,a},

where p ranges over all forward paths from t(a) to h(c), including trivial paths. Put R=ker μ. In the affine space B* define the two closed cones

    Zᵣ = {u | R∩(B⊗ker u)≠0},       Zₗ = {u | R∩(ker u⊗B)≠0}.

They are the rank-drop loci for contraction of R with u in the second and first factor, respectively. Work geometrically when testing the following hypotheses.

**Theorem.** Suppose both cones are proper and their intersection has codimension at least two in B*, allowing an empty intersection. Then the Grassmannians of submodules of all powers of L are universally open on one dense arithmetic base. In particular Asai holds over the original field on every algebra geometrically a one-point extension by L of the given hereditary algebra. It suffices that R be zero or that R be a line not spanned by b⊗b for a nonzero b. No bound on m or the number of old vertices is required. Mixed powers of fixed direct summands and the hereditary multiplication-cokernel tests have the same applications as in the [cotangent-space lifting theorem](2026-11-18-135909-cotangent-spaces-of-hereditary-coefficients-and-isotropic-bricks.md).

## A bounded block in an obstruction

Given K⊆L⊗V, we can remove a nonzero subspace W⊆V of dimension at most m whenever A=K∩(L⊗W) satisfies Ext¹(L,(L⊗W)/A)=0. Split off W and project K to a submodule K' in the remaining power. The extensions of K' back to the original configuration are exactly the graphs, modulo A, of arbitrary maps K'→(L⊗W)/A. Heredity gives Ext¹(K',(L⊗W)/A)=0. Hence they form a vector bundle on the product of a family of such K' with the indicated open in the Grassmannian of A. The finitely many possibilities for dim W≤m and the subdimensions of A admit one arithmetic localization for generic flatness. The same procedure on the annihilator Kᵒ⊆L*⊗V*, over the opposite quiver, removes a block from the other side. Taking a vertexwise annihilator is an isomorphism between the two corresponding Grassmannians. Thus any finite sequence of removals from either side, ending where Ext¹(K',(L⊗V')/K')=0, yields a flat parameter space through the original geometric point. Include linear frames for the multiplicity space at each step. The same localization works for every sequence and every multiplicity. The relative smoothness at the terminal point and the graph-bundle construction are as in the [line-removal proof](2026-11-18-135909-cotangent-spaces-of-hereditary-coefficients-and-isotropic-bricks.md#removing-a-line-of-the-multiplicity-space).

Suppose a diagram has nonzero Ext¹(K,(L⊗V)/K) and admits no such removal on either side. Choose any nonzero element γ of the dual extension space. It is a tuple of reversed maps in B⊗End(V) with image in K and vanishing on K. Write F:B*→End(V) for its linear pencil.

Take x∈V and set f_x(u)=F(u)x. If W=im f_x≠0, it has dimension at most m. By the assumption on removals there exists a nonzero element of the dual of Ext¹(L,(L⊗W)/A), with A=K∩(L⊗W). By the arrow complex it is a tuple s∈B⊗W* vanishing on A. The tensor r=(1⊗f_x*)s∈B⊗B is nonzero, since f_x maps onto W. Its image under μ is zero. In fact the reversed maps obtained by applying γ to L⊗x have image in A, all forward paths carry this image into A, and the reversed maps s kill A. These products are precisely the coordinates of μ(r). If F(u)x=0 then f_x(u)=0, so r∈R∩(B⊗ker u).

Let C=⋂_{u∈B*} ker F(u) and I=Σ_{u∈B*} im F(u). The preceding paragraph implies ker F(u)=C whenever u∉Zᵣ. Dually, taking the transpose of γ on L*⊗V* shows im F(u)=I whenever u∉Zₗ. Transposition identifies the moment spaces and reverses the factors of μ together with the path, so the cones really are exchanged by this duality.

## The forced hypersurface

If both cones are proper, choose u outside their union. Then F(u) induces an isomorphism V/C→I of positive rank q, since γ was nonzero. In fixed bases the induced pencil on these spaces has a determinant of degree q on B*. It is a nonzero homogeneous polynomial. At every u outside Zᵣ it is nonzero by injectivity, and at every u outside Zₗ it is nonzero by surjectivity. Its vanishing hypersurface must therefore be contained in Zᵣ∩Zₗ. Over the algebraic closure this contradicts the codimension hypothesis. The argument also covers m=1, measuring codimension in the affine space including its origin.

It follows that every nonsmooth-by-the-extension-test diagram admits a removal from at least one side. Repeat until the terminal extension vanishes or multiplicity reaches zero. After spreading L and keeping the ranks of its moment and product matrices, the two cones are relative determinantal loci. The fibre dimensions of these cones and their intersection are constructible, so their stated dimensions persist over a dense arithmetic open. The parameter spaces described above cover every geometric point there. The arithmetic finite-field witness argument now gives the theorem. [From hereditary Grassmannians to the every-field one-point assertion](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md)

For R=0 both cones are empty. If R is spanned by r≠0, let R₁,R₂⊆B be its smallest left and right supports, so r∈R₁⊗R₂. Then Zᵣ is the annihilator of R₂ and Zₗ that of R₁. Their intersection has codimension dim(R₁+R₂), which is one precisely when r is proportional to b⊗b. This proves the stated special case.

For a possible failure with both cones proper, the hypersurface gives a necessary condition even when the codimension test does not apply. After any fixed number of bounded-block removals the flat graph constructions lift any family through the residual diagram back to the original one. Thus a closed-fibre common orthogonal in a failing one-point test cannot reach an extension-zero diagram by these removals on the uniform base. In a terminal diagram every nonzero element γ of the dual extension space determines a pencil with square, generically invertible induced maps, and every irreducible factor of its determinant defines a common divisorial component of the two fixed contraction loci. This restriction is on the actual diagrams and allows the degree and multiplicities of the factors to grow.
