# Four interval tests determine the old fibres of Ext in every degree

Date: 2026-12-02T02:54:51+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner check pending.

Let R=Γ⋉J be the 336-dimensional algebra over ℚ in the [left-module convention](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Let A be a split basic enlargement with eAe=R. Write N_j for the left lowering modules of projective dimension 2j+4. Suppose that, among all additional primitive right projectives, all except one have restrictions to R whose Tor with N_j vanishes above a common bound independent of j. Write f for the exceptional idempotent and S_f for its left simple module. If the left regular injective dimension of A is finite, then for every n the right Γ-module

    E_n = Extⁿ_A(S_f,Ae)

has dimension vector h_n(1,4,6,4,1) for some nonnegative integer h_n. More precisely it has a five-term linear projective resolution with h_n copies of e_iΓ at each vertex i, and the matrix coefficient of s on each adjacent differential is invertible when h_n>0.

If additionally fAe is the right simple S₄, the highest nonzero Ext degree from S_f to the whole regular module A is exactly four. Its value as a right A-module is

    Ext⁴_A(S_f,A) ≅ Ext⁴_Γ(N₀,Γ) ⊗_Γ eA.

In particular h₄=3 on the old corner. These conclusions apply to arbitrary associative connecting maps. They constrain a proposed finite side before its complete resolution is known.

## Four perfect complexes orthogonal to the lowering modules

Let T_i be the left s-interval at i and i−1, 1≤i≤4. Put Q=J⊗ᴸ_Γ− and write i₀ for inflation from Γ to R. We have RHom_Γ(N_j,T_i)=0 for all j and i by the [two adjacent coefficient spaces](2026-12-02-024003-four-intervals-generate-the-point-complexes-but-cannot-resolve-them.md). This also holds with QT_i as target. For i≤3 use the two-term right projective bimodule presentation of J in the cited construction, equations (E6)–(E9). Its relation term tensored with T_i vanishes because e₄T_i=0. In its generator term the b summands form a submodule isomorphic to T_i². The w summands in the quotient give T_{i+1}², with a harmless sign on s. Indeed the exterior letters act by zero on each of the two factors and the s coefficient is the identity up to sign. For i=4 choose any rational returning point P. Both QP and P are right orthogonal to the N_j over Γ by the [return triangle and the exterior contraction](2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md). The four-step filtration of P has one quotient T₄ and all its other factors among T₁,T₂,T₃. Applying Q and the long exact sequence proves the fourth vanishing.

Set B_i=R⊗ᴸ_ΓT_i. Filter B_i by its ideal term i₀QT_i and quotient i₀T_i. Each return weight of the bar calculation from N_j tests a shift of QᵃN_j against these Γ targets. The source is built from shifts of N_{j−a} or is zero. Hence RHom_R(N_j,B_i)=0 for all four i.

Assume finite left regular dimension. The right A-complex C_i=D(Ae⊗ᴸ_ΓT_i) has a bounded minimal projective representative. Its old restriction is DB_i. Restricting a bounded projective resolution of D(Ae) to R and tensoring with N_j shows that the last nonzero degree of Torᴿ(fAe,N_j) tends to infinity, since Torᴿ_{2j+4}(DR,N_j)≠0. If fA were to occur in the representative of C_i, the socle of the highest Tor at its last occurrence would survive the hyper-Tor spectral sequence. The other new types and the old projectives have uniformly bounded Tor. This contradicts DB_i⊗ᴸ_R N_j=0. This is the [single exceptional type argument](2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md).

## From the omitted term to individual Ext groups

Let H=RHom_A(S_f,Ae), viewed as a right Γ-complex. It is bounded under the finiteness hypothesis. As Γ has global dimension four, it admits a bounded minimal right Γ-projective representative. Since the projective representative of C_i omits fA, duality gives RHom_A(S_f,Ae⊗ᴸ_ΓT_i)=0. This is H⊗ᴸ_Γ T_i by derived tensor–Hom evaluation: first check the isomorphism on Γe_r and then pass to a bounded projective complex. Thus H⊗ᴸ_ΓT_i is acyclic for every i.

Consider any bounded minimal right Γ-projective complex with this property. In degree n let m_{i,n} be the multiplicity of e_iΓ. Tensoring with T_i leaves just two vertex types; the only nonzero entries of the differential are the s coefficients going from type i to i−1 in the next degree. Minimality excludes scalar entries, and every other positive path acts by zero. This is a direct sum of two-term complexes. Acyclicity forces each matrix from m_{i,n} to m_{i−1,n+1} to be invertible. Put r=n+i. The multiplicity along each such diagonal is constant, say h_r.

Filter the representative by n+i≤r. An entry of length l≥1 sends type i in degree n to type i−l in degree n+1, so the filtration is preserved. On its associated graded only linear maps remain. Each diagonal is a five-term complex with h_r copies at each vertex, ending in e₀Γ in degree r. Normalize the four s coefficients to identity by changes of basis. This complex is exact except in degree r. To see this, at each old vertex t one has the spaces E_{t−i}⊗k^{h_r}, where E_a=ΛᵃW⊕sΛᵃ⁻¹W in the exterior-plus-s word algebra and E_a=0 for a<0. On pure exterior inputs the s component of each linear differential is injective, of rank binom(4,t−i)h_r. The lower bounds at two adjacent differentials sum to the dimension of their common space, since dim E_a=binom(5,a) and the differential squares to zero. This gives exactness at all interior terms, and injectivity at the initial nonzero term. The cokernel in degree r has the claimed vector. This proves the asserted minimal linear resolution for that diagonal's sole cohomology.

Each earlier filtration quotient has cohomology only in a strictly lower degree. The long exact sequences in cohomology therefore identify Hⁿ(H) with the cokernel on the diagonal r=n as an actual Γ-module. In particular the conclusion applies individually in every degree, even for complexes with entries of path length greater than one.

## The fourth Ext as a right module over the enlargement

Assume fAe=S₄ and let X_j=Ae⊗ᴸ_R N_j. Above a fixed homological degree all its homology is supported at f alone and is a sum of S_f. Indeed the old part of X_j is N_j and every other new row has bounded positive Tor. On the exceptional row the radical of fAf acts by zero on the simple right R-module fAe, hence also on its Tor. The highest such degree is 2j, with a single S_f there. This is the [last ordinary Tor calculation](2026-12-02-022131-extremal-tor-multiplicities-and-a-two-point-extension.md).

Let p be the last degree with Extᵖ_A(S_f,A)≠0. Such a degree exists: otherwise the minimal right projective resolution of DA would omit fA altogether, in contradiction to the unbounded Tor of its summand D(Ae) upon restriction. Under the finite-left assumption p and id(_A A) are finite. In the hyper-Ext spectral sequence from X_j into A, the unique term in highest total degree 2j+p for j large is Extᵖ_A(S_f,A). It survives. An incoming differential would have to start above the highest homology degree, and an outgoing differential would need Ext above p of a sum of S_f. Rows in the fixed low range cannot intervene once 2j exceeds that range by more than id(_A A)+1. These assertions use the cohomology spectral sequence Extᵃ_A(H⁻ᵇX_j,A) ⇒ Extᵃ⁺ᵇ_A(X_j,A) and its differentials of bidegree (r,1−r).

Adjunction identifies the abutment with Ext*_R(N_j,eA) as a right A-module. It vanishes above 2j+4 and is nonzero there because eA contains R as a left R-summand. Thus p=4, and the natural edge isomorphism identifies the two modules in degree 2j+4. The top Ext of N_j with arbitrary coefficients Y agrees with Ext⁴_R(N₀,Y). Indeed in the induction triangle the induced term has projective length four and the preceding return has N_{j−1} in degrees −1 and 0. The upper degree bound pd N_{j−1}=2j+2 identifies the extreme group with Ext²ʲ⁺²_R(N_{j−1},Y) by truncation, including j=1. Iteration proves the statement naturally in Y. The module N₀ is induced in the derived sense from Γ because QN₀=0. The last cokernel in its finite Γ-projective resolution gives Ext⁴_Γ(N₀,Y)=Ext⁴_Γ(N₀,Γ)⊗_Γ Y. Taking Y=eA proves the formula. On restriction to e the right Γ-module has dimension vector 3(1,4,6,4,1), by reflection of the [regular top Ext computation](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md).

## Cartan test for candidate algebras

For C with entries dim e_v A e_u in row u and column v, vector columns give classes of right projectives. Write h=(1,4,6,4,1). If C is nonsingular the f row of C⁻¹Cᵀ on the five old columns must be an integral multiple of h. Indeed its ith entry is the alternating sum of the multiplicities of fA in the minimal resolution of D(Ae_i), namely Σ_n(−1)ⁿ dim Extⁿ_A(S_f,Ae_i). Equivalently it kills all four projective Euler columns of the intervals, namely the columns of

    −4   10  −20   35
     1   −4   10  −20
     0    1   −4   10
     0    0    1   −4
     0    0    0    1.

For singular C, the classes of the four dual induced complexes must each be an integral combination of projective columns other than f. This weaker numerical formulation follows directly from the omitted projective in their resolutions.
