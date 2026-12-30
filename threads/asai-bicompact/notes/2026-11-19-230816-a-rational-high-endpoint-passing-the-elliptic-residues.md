# A rational high endpoint passing the elliptic residues

Date: 2026-11-19T23:08:16+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph algebra there are compatible finite modules M,N which pass a general two-length residue brick at every sufficiently good prime, with an incoming endpoint quotient (1,4) and an outgoing endpoint submodule (401,150). In particular 3·401>8·150. The pair has the required full and mixed point placements and its least common witness sink dimension is two. Here “pass” means Hom(M,W)=Hom(W,N)=0. The construction replaces the proposed (49,66,18) summand; the two equations for that particular size remain open.

### One equation on the X slots

Use the [two middle normals](2026-11-19-225053-a-high-endpoint-partner-and-its-two-residue-equations.md#two-middle-equations) on a sink of dimension six, indexed by (a,k) with a=0,1 and 0≤k≤2. Write J for this last-cut module and J⁺ for the native module with all admissible source slots, nine X and eight Y. On a matched block H of degree j let C be the binary forms of degree j−1 on the V line, T those of degree j there, and B the binary forms of degree j+1 on the U line. Here V=A_X, U=B_Y. The pencil isomorphism φ identifies A_Y U^(j+1) with V^(j+2). We use the [ruling projection tr](2026-11-19-160723-testing-an-elliptic-bundle-isomorphism-by-one-ordinary-arrow.md) to the quotient of the direct image by the pulled-back line, which lowers V degree by two.

There is a single rational X source functional A on J⁺ for which evaluating the X source map gives an isomorphism

    Hom_last(H,J) → C*.

It works for both j=2 and j=d+2 on all sufficiently good fibres of translation order d. To prove this, write f_(a,k)∈T* for the coordinates of a sink map. In matrix units v_(a,h)=x_a b_h for bases of the X corner and complementary pencils, the X first vectors give Σ_a (m_(x_a))* f_(a,k)=0 for each k. Here m is binary multiplication. The dual binary pencil sequence writes these coordinates uniquely as

    f_(0,k)=(m_(x₁))*F_k,       f_(1,k)=−(m_(x₀))*F_k,

where F_k is dual to the binary forms of V degree j+1. Let Z=V A_Y/U. On expanding x₁⊗(x₀ b_h)−x₀⊗(x₁ b_h) in Y coordinates, its two coefficients are (u₁,−u₀) times σ_h, for a basis σ₀,σ₁ of H⁰(Z) and a basis u₀,u₁ of H⁰(U). This is the [pencil-sequence identity](2026-11-19-213818-the-degree-one-universal-brick-bounds-every-outgoing-endpoint.md#coefficients-in-the-two-tensor-presentations). Substitution into the two normal equations on the Y first vectors tests each equation against the products of B with all linear U forms. These span the binary forms of degree j+2. Thus (F₀,F₁,F₂) is exactly the annihilator of triples given by the coefficients in t of

    tr(φ (σ₀+tσ₁)(b₀+t b₁)),

where b₀,b₁ are arbitrary binary U forms of degree j+2, pulled back to E. The X and Y first vectors span H's middle. These formulas also follow by pairing each Y first vector for h with Σ_a f_(a,k) H(v_(a,i)) and contracting the displayed pencil-sequence identity by h.

In the space of coefficient triples of V degree j+1 consider the subspace G(t,x)c(x), for c∈C. Here G is the norm of the pencil section σ₀+tσ₁ for the double cover to the V line. It has bidegree (2,2) in x,t: its zeros over a general x are the two roots on the two sheets, and the norm line of Z has degree deg Z=2. Fix a rational identification of that line with O(2). This subspace meets the preceding trace image only in zero. Indeed at a general p, specialize t to the root belonging to the other point αp above x. The two roots are distinct since Z and V are distinct degree-two pencils. The trace kills the diagonal and is nonzero on each summand over an unramified fibre. Equality would give b₀(y(p))+t(αp)b₁(y(p))=0. The function t(αp) does not lie in the U-rational field: its pencil has class −4P whereas U has class −P, so a factorization between their degree-two maps would identify two distinct pencils. Hence both b's vanish, and then so does c. These class distinctions hold after excluding finitely many primes.

The trace map just used has trivial kernel by the same argument with c=0. Its domain has dimension 2j+6; the triple space has dimension 3j+6. Consequently the norm multiples of dimension j complement its image. Writing G=g₀(x)+t g₁(x)+t²g₂(x), the dual isomorphism is

    A(f)(c)=Σ_k F_k(g_k c).

This is an actual X source functional. A sink coordinate of f on an X corner of c evaluates F_k on c times a product of two binary linear forms. These products span all quadrics independently at each k. More precisely choose two fixed sink covectors λ₀,λ₁ on the six-space with

    A(f)(c) = (λ₀ f)(x₀ c) + (λ₁ f)(x₁ c).

To see this, write each g_k=x₀ l_(0,k)+x₁ l_(1,k) with linear l. The displayed coordinates of f realize these two triples of linear forms by sink covectors. All choices can be made over ℚ.

### Four equations on five copies

Take five copies of J⁺. For i=1,…,4 use A on copy i plus a Y functional on copy five. Use in turn the four Y functionals that evaluate a Y corner s on λ_h, with s in a basis of H⁰(A_Y) and h=0,1. Call these four source rows R. On the direct sum of the matched old blocks, the X evaluation A remains an isomorphism to the dual of the sum of the X coefficient spaces. Let g be the residue source quotient from the sum of B's onto that sum of C's. For general g, the two Y corners applied to ker g span the entire sink, including both lengths. This open meets the brick open. [The spanning calculation](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-free-choice-of-the-source-quotient)

A morphism to the restricted module consists of five old maps f_i, with their uniquely induced source components in the full slots. Evaluate the four rows on ker g. They give λ₀ f₅=λ₁ f₅=0 by the spanning property, so A(f₅)=0 and f₅=0. The remaining equations are A(f_i)g=0. Surjectivity of g and the norm isomorphism kill all four maps. This proves uniform residue vanishing for these rational rows.

There also exist four independent rational rows S on the same five copies whose kernel receives no morphism from any full geometric elliptic point P(p). On one copy its possible sink maps form one line and its two source images on that line are independent. For five copies the nonzero multiplicities range over projective four-space. At a fixed p and multiplicity each of four rows must kill two independent vectors, imposing eight conditions. The incidence parameters have dimension five. The parameter space of sites and multiplicities is proper, so its image excludes a nonempty open of row choices. This is the [full-point incidence calculation](2026-11-19-225053-a-high-endpoint-partner-and-its-two-residue-equations.md#two-middle-equations). Choose S in this open so that the eight rows of R,S together are independent; R already has independent X components.

### Combining the two choices over ℚ

Use homogeneous variables z,w. Tensor the five old copies with the space of binary quartics in z,w. In their full source impose the four polynomial equations

    (zR+wS) q(z,w)=0.

This defines one finite rational module N₀. Its middle and sink dimensions are 550 and 150. Its source dimension is 401: the map from the 85·5 source coefficients onto four spaces of binary quintics is surjective. The independence of the eight rows permits independent specification of the R and S quartics; z and w times quartics span the quintics. These dimensions and identifications spread after finitely many exclusions.

For any test W, a morphism W→N₀ is a polynomial of degree four of morphisms into the five unrestricted copies whose induced source map satisfies these equations. If the source restriction at one [z:w] has zero Hom from W, it has zero Hom on a nonempty open of the parameter line by matrix rank. Evaluation there kills the polynomial identically, over the geometric field. Use [1:0] for each residue brick with the preceding general g, and [0:1] in characteristic zero for each full point separately. Thus the same fixed N₀ passes both tests. This avoids any choice of a scalar specialization common to infinitely many primes.

The [incoming section construction](2026-11-19-225053-a-high-endpoint-partner-and-its-two-residue-equations.md#an-incoming-partner-from-sections-of-the-full-point-family) now applies to N₀. Take the source and middle simples, the coinduced endpoint source projective, and sufficiently high sections of the full point family as M. Take N₀, the incidence module (24,44,12), and the last-cut injective (0,4,1) as the summands of N. Tensor copies of J have no full middle fibre, so N₀ is compatible with the coinduced incoming summand. The sections surject onto the full points and have zero Hom into all outgoing summands. The incidence module contains all mixed cyclic points. The cited proof gives zero common orthogonals with sink dimension at most one. Its rational (2,7,2) hyperplane module has no map even to one old copy of J, hence none to N₀, and the proof of incoming vanishing uses only the pure X sections and the absence of a full middle fibre. It therefore still witnesses this pair.
