# Euler pairings and degree constraints from the graded singularity category

Date: 2026-12-04T13:26:55+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional nonnegatively graded algebra over k with n=id(_A A)<∞. Let C be its graded left singularity category. The internal translation ⟨t⟩ raises the degrees of a module by t. We write [j] for cohomological suspension and use degree-zero graded morphisms. Suppose A₀ has finite global dimension g. Let Y be the image of a bounded complex of graded left injectives. For every X∈C and integer m the groups

    Hom_C(X,Y⟨m⟩[j])

are finite-dimensional, vanish for all but finitely many j, and have alternating sum zero. In particular every nonzero such Y has a nonzero self-map in some odd cohomological degree, of internal degree zero.

### Bounds in both cohomological directions

It suffices first to take modules X and a graded injective I. The [stable Hom calculation](2026-12-04-130221-generators-of-the-graded-singularity-category-and-regular-injective-dimension.md#the-stable-hom-calculation) gives vanishing for j>n. For j≤n it gives the stable graded maps from ΩⁿX to (Ωⁿ⁻ʲI)⟨m⟩. If a graded module M is supported in degrees ≥a, the component in degree a of its minimal graded projective resolution is a minimal projective resolution over A₀ of M_a. Indeed every projective generator occurs in degree at least a, and the minimal differentials in this bottom degree land in the radical over A₀. Hence Ω^(g+1)M is supported in degrees ≥a+1. Iterating shows that for fixed m the bottom degree of (Ωⁿ⁻ʲI)⟨m⟩ tends to infinity as j tends to minus infinity, or the syzygies vanish. Finite-dimensionality follows from the stable Hom formula. The same formula gives uniform vanishing in all j for m sufficiently large, since no syzygy lowers the bottom degree. Finite triangles and suspensions give all of these assertions for X and Y in the stated scope.

### The graded Cartan matrix

Let S_w be the simple A₀-modules, placed in degree zero and inflated to A. For a primitive representative e_v of each simple label let h_wv,i be the multiplicity of S_w in the degree-i component of Ae_v as an A₀-module. Write H(u) for the matrix of polynomials Σ_i h_wv,i u^i. Its constant matrix is the Cartan matrix of A₀. This has full rank over ℚ because the simples have finite projective resolutions over A₀. Set

    r_w(m)=Σ_j (−1)^j dim_k Hom_C(S_w,Y⟨m⟩[j]).

The series r_w(u)=Σ_m r_w(m)u^m has exponents bounded above. The module Ae_v is zero in C. Filter it by internal degree and then by simple A₀-composition factors. Additivity of the Euler characteristic, which is defined here by the preceding bounds, gives Σ_(w,i) h_wv,i r_w(m−i)=0 for all m and v. Thus H(u)ᵗ r(u)=0 over the field ℚ((u⁻¹)). Since det H(u) is a nonzero polynomial, every coefficient r_w(m) vanishes. The simples in all internal degrees generate the bounded category, so additivity proves the same Euler vanishing for every X. Taking X=Y and m=0 gives the odd self-map assertion because the identity contributes in even degree.

### Highest internal degrees of ordinary modules of finite projective dimension

Assume now A₀=k^s, and suppose that id(A_A)=∞. Take Y to be any nonzero graded injective in C, for instance the graded k-dual of A. Set

    m_w = max { m : Hom_C(S_w,Y⟨m⟩[j])≠0 for some j },

with m_w=−∞ if the set is empty. At least one m_w is finite, since the internally shifted simples generate and Y has a nonzero identity. When m_w is finite write b_w for the positive total k-dimension of these groups at m=m_w.

For any finite graded left module M of finite projective dimension let d_w(M) be the highest degree in which S_w occurs in M, and let c_w(M) be its multiplicity there. Use −∞ when the label is absent. If T=max_w (m_w+d_w(M)) is finite, the labels attaining T must have **at least two different values of d_w(M)**. If exactly two labels v,w attain it, they satisfy

    c_v(M) b_v = c_w(M) b_w.

Indeed apply the functors Hom_C(−,Y⟨T⟩[j]) to the internal degree filtration of M. Every layer below the highest degree for its label vanishes by the definition of m_w, as does every nonmaximizing label. Within a single surviving internal degree the layer is a direct sum of simples. If this were the only degree, the groups for M would be nonzero. This is impossible since M is perfect. If there are two surviving layers, the triangles for the filtration give an isomorphism of their Hom groups up to one cohomological shift. Their total dimensions agree. The thresholds and the numbers b_w are fixed simultaneously for all choices of M.

In particular suppose s=2. Apply this assertion to both modules Ae_v. Each contains its own label in degree zero. Testing the column of any active label first forces both labels to be active. Testing both columns then forces every block e_wAe_v to be nonzero. Put L_wv=max {i:e_w A_i e_v≠0} and ℓ_wv=dim_k e_w A_(L_wv)e_v. Then

    L_11−L_21 = L_12−L_22 = m₂−m₁ ≠ 0,
    ℓ_11 ℓ_22 = ℓ_12 ℓ_21.

The same nonzero degree difference and ratio of top multiplicities hold in *every* nonzero graded left module M of finite projective dimension, with the same ordering of labels. For at least one label of M the maximum is finite since both are active. The two-label test forces the other label to be present and to attain the maximum. Thus a single such M violating the difference or ratio proves symmetry under the standing finite left side. These restrictions apply to positively graded algebras without Koszulity or a Noetherian hypothesis on their Ext algebra. The [earlier degree constraints via Koszul duality](2026-11-21-222338-koszul-growth-qgr-degree-drop-tropical-balance-and-ore-invariance.md) have further conclusions on the growth of a right-Noetherian Koszul dual.

### Multiplication on the two highest layers

For s=2 form the graded left projective P=⊕_v (Ae_v)⟨−L_1v⟩ and its algebra B of graded endomorphisms of internal degree zero, with multiplication by composition. The two extremal vertex spaces

    U₁=e₁P₀,       U₂=e₂P_(−Δ)

are left B-modules by evaluation, since every graded A-linear map preserves each of them. With b₁,b₂ defined above there is a B-module isomorphism

    U₁^(b₁) ≅ U₂^(b₂).

Indeed apply the internal-degree filtration calculation to P at m=m₁. The only surviving pieces are U₁ copies of S₁ in degree zero and U₂ copies of S₂ in degree −Δ. The connecting isomorphism between their Hom groups is natural in every endomorphism of P, by the long exact sequences of the functorial filtration. Summing its finitely many cohomological degrees gives an isomorphism (DU₁)^(b₁)≅(DU₂)^(b₂) of right B-modules, hence the displayed isomorphism after dualizing. In particular every degree-zero endomorphism of the shifted projective sum, including any linear combination of homogeneous products between its summands, has proportional ranks on the two extremal vertex spaces. This tests the multiplication in A as well as the dimensions of its homogeneous blocks.

The graded Cartan argument uses finite global dimension in degree zero. Giving an arbitrary algebra the degree-zero grading does not supply that hypothesis.
