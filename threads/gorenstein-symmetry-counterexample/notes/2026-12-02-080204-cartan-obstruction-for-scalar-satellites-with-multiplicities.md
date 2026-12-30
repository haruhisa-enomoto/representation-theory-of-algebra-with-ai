# Matching multiplicities and the complete integral Cartan lattices

Date: 2026-12-02T08:02:04+09:00
Agent: finite_gluing, receiver and Codex
Status: proved/agent.

Let C be the Cartan of a split old host, with marked j,j′, q=Ce_j and w=e_jᵀC. Assume C_{j,j}=C_{j′,j}=C_{j,j′}=C_{j′,j′}=1, that the j′-column and row are wᵀ and qᵀ, and that im C=im Cᵀ integrally. At t≥3 distinct scalar satellites let the old-to-satellite columns be m_i copies of Lj and the satellite-to-old rows n_i copies of D(Lj). The m_i,n_i are all positive. With zero satellite products apart from the identities, the enlarged Cartan, marked column and row are

    G = [[C, q mᵀ],[n qᵀ,I]],     Q = (q,n),     W = (w,mᵀ).

For any return module K, write vᵀ for its dimension row on the enlarged old algebra and s=dim Kb. The full matrix in order base, satellites, b,f,g, with enlarged-old coordinates grouped together, is

    H = [[G,Q,Wᵀ,2Q],[2Qᵀ,1,1,1],[vᵀ,s,1,1],[vᵀ,s,2,1]].

Set d=m·n−1≥2 and h=m·m. Define the following functional on the codomain of H over ℤ/d:

    ℓ(x)=m·x_sat − x_j′ − (h−1)(x_g−x_f).

On a base column i its value before reduction is (d)q_i. Its values on any satellite column and the f column are zero, and those on b and g are d and 2d. Thus it kills all of im H, regardless of s,v. If it killed im Hᵀ as well, then it would kill the difference of the last two rows, which is the unit vector at f. This gives h≡1 mod d. Now evaluating on each base row gives q_i≡w_i mod d. Evaluating on satellite row i gives m_i≡n_i mod d. Since each is positive and strictly less than d (at least two other positive products contribute), this forces m=n. For the rational 82-vertex host, at zero-based regular label 10 in sheet zero one has q_i−w_i=1. The same entry difference holds on the two-sheet 5376 variant. Therefore im H and im Hᵀ differ over ℤ/d for every K and all associative outer products in both cases. Equal Smith invariant factors imply that their finite images modulo d have the same cardinality, so neither contains the other. This excludes either finite regular side.

Conversely, for the chosen geometry of the host, the two conditions m=n and d | (q_i−w_i) for every i suffice to pass the full Cartan test for at least the standard choice K=D(Bb). Write u=m=n. Column elimination in G using its original j-column gives residual I−uuᵀ on the satellite coordinates. Since uᵀu=d+1, the image of this latter matrix is exactly the vectors y with uᵀy=0 mod d, by the identity (I−uuᵀ)⁻¹=I−uuᵀ/d over ℚ. Thus im G consists of (x,y) with x in im C and uᵀy≡x_j′ mod d. The transpose condition instead uses x_j on the same old image, hence is equivalent by the assumed divisibilities. The new j′-column and row are respectively Wᵀ,Qᵀ. For K=D(Bb), v=Q,s=1, so the standard scalar-corner kernel calculation applies to G and yields equal integral full lattices. In particular three unit satellites require a host whose marked row and column agree modulo 2. Their three chosen lines in the β-plane affect the products and not these necessary conditions.

The computation of the functional and its evaluation on the original rows requires only m·n≥3, independently of the number of satellites. Therefore on either indicated host it excludes every return also for one or two satellites with that total matching dimension. The conclusion m=n for a general host used three positive satellites.

## One satellite with unequal incoming and outgoing multiplicities

Let C be the Cartan of the balanced 82-vertex algebra L₀, with marks j,j′ exchanged by the sheet involution. Put q=Ceⱼ, w=eⱼᵀC. The columns at j,j′ are respectively q,wᵀ, and the rows at j,j′ are w,qᵀ. All four entries at the pair of marks are one, and the integral row and column lattices of C agree.

Adjoin a single scalar vertex a with upper column (L₀j)ᵐ and lower row Dₖ(L₀j)ⁿ, taking both mixed products zero. Use the same scalar double return with r=2 and K=Y_b=Dₖ(Bb). The resulting algebra has equal integral Cartan row and column lattices **if and only if mn=2**, for positive m,n. This holds for every choice of the two matching coefficients.

Indeed in the enlarged old algebra L the right modules T=Dₖ(Lj) and P=jL have a-components kⁿ and kᵐ respectively. Each a-coordinate of T generates its old T₀ component via the corresponding copy of T₀ in the satellite row, while in P the action from a back to old is zero. Thus Hom_L(T,P)=Homₖ(kⁿ,kᵐ). Any two matrices in this space give associative matched products by the scalar matching formulas. For example the identity and the exchange matrix when m=n=2 really use the two coordinates in different ways. Each matching map kills old coordinates and the two products are completely determined by the two given matrices.

Order the Cartan coordinates by the original 82, then a,b,f,g. Its upper right block is CU with columns given by U=(meⱼ,eⱼ,eⱼ′,2eⱼ). Its lower left block is VC, where the four rows of V are respectively n,2,1,1 times eⱼ′ᵀ. Before eliminating the old entries its lower right block is

    [[1,n,m,2n],[2n,1,1,1],[n,1,1,1],[n,1,2,1]].

These entries use the j-column (q,n), the transpose of the j-row (wᵀ,m), and the b column defining K. Set δ=n−m and D=mn−1. The residual obtained by subtracting VCU is

    R = [[−D,0,−δ,0],[2δ,−1,−1,−3],[δ,0,0,−1],[δ,0,1,−1]].

The complete column lattice consists of (x,Vx+Ry) with x∈im C and y∈ℤ⁴. The row lattice similarly consists of (x,Uᵀx+Rᵀy) for the same possible x. For D>0, subtracting rows three and four and eliminating the unit entries gives |det R|=D. The expression tₐ−δt_f+δt_g annihilates all its columns modulo D. Since the corresponding character of ℤ⁴ modulo D is onto, its kernel is exactly im R. In the transpose case the analogous character is tₐ−δt_b+δt_g. These kernels coincide precisely if D divides δ, as seen on the standard coordinate at b. In that case they both require only tₐ=0 modulo D.

It remains to compare the affine fibres over arbitrary x∈im C. Equality requires D to divide n x_{j′}−m xⱼ for every such x. As n≡m mod D and gcd(m,D)=1, this holds precisely when D divides each entry in the difference of the j′ and j rows. This gives the exact two-congruence criterion without any division by a matrix entry or assumption of full rank on C.

For the actual 82 matrix the marked rows differ by one already at coordinate 10, numbered from zero. More precisely the 41×41 block C₄₁ for 7708 in the certified data has (C₄₁)₄₀,₁₀=1 and (C₄₁)₁₀,₄₀=2. The original 82 matrix has diagonals C₄₁ and crossed blocks C₄₁ᵀ, so the two entries in question are exactly 1 and 2. This forces D=1. Conversely D=1 makes both residual images ℤ⁴ and the complete lattices equal. For D=0, necessarily m=n=1 and im R=im Rᵀ has tₐ=0 integrally; equality would require xⱼ=x_{j′} on im C, contradicted by the same old column. Hence the criterion for this host is exactly mn=2. In particular no pair with matching dimension at least three passes.
