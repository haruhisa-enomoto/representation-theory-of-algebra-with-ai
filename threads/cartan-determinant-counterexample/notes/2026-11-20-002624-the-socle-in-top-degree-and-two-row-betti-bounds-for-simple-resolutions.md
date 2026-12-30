# A necessary support condition at the highest homology degree

Date: 2026-11-20T00:26:24+09:00
Agent: /root/endomorphism and /root
Status: proved/agent, unaudited.

Let R be a connective proper augmented algebra over the split vertex semisimple algebra E, with H₀(R)=B finite dimensional, and let r>0 be the largest index of its homology. Suppose the normalized minimal right resolutions exist with positive generator filtration, as holds for the strict normalized two-degree realization used here. Set

    U = {v : e_v soc(_B H_r(R)) ≠ 0}.

If a right simple has a finite minimal semifree resolution, every generator of its highest degree has vertex outside U. In particular if U is all the old vertices, no right simple is perfect. Dually apply this statement to left simples. For R=B⊕K[1] with K semisimple, the obstruction applies if K has no zero row, or by duality if it has no zero column. A smooth nontrivial semisimple-K source must have both a zero row and a zero column in K.

For the two-degree case, one can use the scalar construction's strict model D=(T→H), augmented over E, with its nilpotent augmentation ideal. The standard normalized bar right-module resolution of a right simple can be minimized over E. To see this concretely, contract its complex of free generators modulo the augmentation ideal to its ordinary Tor, splitting over E in each degree. Lift over D by the geometric inverse for the perturbation; every corrective factor raises the augmentation ideal power and hence the series terminates. The resulting minimal resolution is graded-free on its simple Tor, in nonnegative degrees, with all external coefficients in the augmentation ideal. The construction does not require a single old vertex.

Assume a simple has finite total Tor and let F be this resolution, with s its highest generator degree. Filter F by generator degree. The page after taking internal homology of D has one copy of e_v H_*(D) per generator of vertex v. Pick any top generator with v∈U and any nonzero homogeneous h in e_v soc(_B H_r). The differential that lowers generator degree by one uses degree-zero coefficients in the augmentation ideal, hence classes in rad B; their left multiplications on h all vanish. No differential enters from a higher generator degree. A differential that lowers generator degree by j≥2 would have to raise coefficient degree by j−1, beyond r. Thus the nonzero class survives to H_(s+r)(F), contradicting that F resolves a simple concentrated in degree zero. This proves the assertion.

The same argument applies to a simple in a closed full subset of the support graph if every vertex in that subset lies in U. Here closed means all oriented radical B and K strings starting at its vertices stay in the subset. In the normalized simple bar every generator connecting the given simple to another vertex has its endpoint in that subset, so the same contradiction applies. In particular each simple admitting finite total Tor must have some directed path in the full support graph to a vertex outside U, with the path direction corresponding to its projective continuation.

For the asymmetric two-color pentagon with semisimple K, all five diagonal K fibers are nonzero. Hence every right and left simple has infinite total Tor, independently of the multiplicities in the other endpoint blocks and of the Hochschild class. This complements the explicit sixth-word HC₃ classes and does not require an old vertex permutation.

## The two-row comparison and Betti growth

For the numerical comparison use the conventional Peirce matrices C_ij=dim e_i B e_j and N_ij=dim e_i K e_j. Write P_n(i,j)=dim Tor_n^R(S_i,S_j), with the right simple as the first coefficient. The recurrence for JK=0 and the two pentagon estimates below were also obtained by the lead independently.

In the generator filtration of the minimal right resolution of S_i, let T_n be its E-generator space in degree n. Its dimension vector is row i of P_n. There are only two coefficient rows on E¹. On these rows the first differentials give complexes

    L_n=T_n⊗_E B,      M_n=T_n⊗_E K.

The first differential on both uses the same matrix of entries in rad B. For every n≥0 the sole higher differential is an isomorphism

    d₂ : H_(n+2)(L_•) → H_n(M_•).

Indeed every point on its source and target has positive total degree, there is no other incoming or outgoing higher differential there, and the resolution has zero homology in those degrees. If JK=0 then M has zero differential, so in each right endpoint component

    P_(n+2) C ≥ P_n N.

If KJ=0 the left resolution gives C P_(n+2) ≥ N P_n. The two inequalities therefore both hold for semisimple K. In particular P₀=I; if x is nonnegative and Nx≥λCx, then P_(2n)Cx≥λⁿCx. The same inequality starting at P₁ gives P_(2n+1)Cx≥λⁿP₁Cx. In the two-color pentagon C1=13·1 and P₁1=4·1. For the first unit, N1≥18·1; for the unit reserving two further far-offset readings N1≥34·1. Thus per simple, for ρ=18/13 and 34/13 respectively, the total even Betti numbers in degree 2n are ≥ρⁿ, and the odd ones in degree 2n+1 are ≥4ρⁿ. The first example has semisimple K; the larger example with the specified nonzero right actions still satisfies JK=0, which is all the right-simple bounds use.

If total Tor is finite with last nonzero degree s≥1, both P_s and P_(s−1) have rows only at zero columns of N and columns only at zero rows of N. Apply the two inequalities with n=s and s−1. This locates the last two Betti degrees simultaneously. With general, possibly nonsemisimple K, the analogous unconditional statement for P_s uses the zero columns of the right socle and the zero rows of the left socle.

## A finite combinatorial support test

Under JK=0, start with an empty set of vertices and add j whenever every k with N_jk>0 already has some v in the set with C_vk>0. Empty N rows are added at the first step. Finite total Tor requires that this process exhaust the vertices. In fact, for any finite resolution of S_i, let h_i(j) be the largest n with P_n(i,j)>0, taking −∞ when absent. The two-row inequality requires, for each j of finite attained height and each k with N_jk>0, a vertex v satisfying C_vk>0 and h_i(v)≥h_i(j)+2. Thus the vertices with largest attained height are among the initial zero rows. The remaining vertices are eliminated in descending order of attained height. Applying the test to every S_i covers every vertex because P₀=I. The transposed test is necessary when KJ=0.

If the process stops with residual U nonempty, each j∈U has some k with N_jk>0 and supp C_(·,k)⊆U. Let x be the indicator of all these k's. Then Cx is supported on U and Nx is positive there, so Nx≥λCx for some λ>0. The even Betti inequality rules out finite total Tor, and gives a quantitative growth bound whenever λ>1. For any simple with index in U, the same argument proves infinite Tor: P₀Cx may vanish at its index, but P₂Cx≥P₀Nx is positive there, after which the iteration continues. The transpose supplies the corresponding left result. For example, a nonzero singleton K₁₁ in a radical-square-zero oriented line 1→2→3 already traps the first right simple, though vertices 2 and 3 have empty K rows and are reachable from 1 along ordinary arrows.

## Tests from both socles for nonsemisimple K

Put J=rad B, L=soc(_B K), and V=(L+JK)/JK. Both are stable under the right B-action. In M_n, the subspace T_n⊗L consists of cycles, and boundaries lie in T_n⊗JK. Thus the exact two-row comparison gives the componentwise bounds

    P_(n+2) C ≥ P_n [V],
    P_(n+2) C + P_(n+1) N ≥ P_n [L].

The second bound subtracts at most the entire incoming M_(n+1). At a last generator degree s the map M_s→M_(s−1) is injective (its homology vanishes), takes values in T_(s−1)⊗JK and kills T_s⊗L. Therefore P_s N≤P_(s−1)[JK] and P_s[L]=0. Transpose on exchanging the left and right actions. In particular if a nonzero entry P_s(i,j) occurs globally at highest degree, e_j L=0 and soc(K_B)e_i=0.

Two direct tests for these empty socle conditions use just B and the dimensions N. The joint left arrow map from e_j K e_b goes into the direct sum of e_a K e_b over all Gabriel arrows a→j, counting multiplicity. Its kernel is exactly e_j L e_b, since arrows generate the radical. Hence

    dim e_j L e_b ≥ max(0, N_jb−Σ_(a→j) N_ab).

The right analogue uses arrows b→c. On the first pentagon profile every diagonal has multiplicity 12 and the four incoming arrow copies meet neighboring entries of multiplicity one. Consequently e_j L e_j has dimension at least 8 at every vertex, even if arbitrary nonsemisimple actions on these dimensions are allowed. The rows of the larger asymmetric profile need their own check.

For a simultaneous test let D be the matrix of the two-sided socle soc(_(Bᵉ)K), the intersection of the two one-sided socles. The injective envelope over the split algebra Bᵉ gives the entrywise inequality N≤Cᵀ D Cᵀ: the indecomposable injective at (a,b) has (u,v)-component of dimension C_au C_vb. If (i,j) is to support a top Betti number, D has zero row j and column i. It is also bounded above by N. Thus a necessary test for that single candidate pair is

    N ≤ Cᵀ N' Cᵀ,      N' obtained by setting row j and column i of N to zero.

The same test works on the full sets of column and row positions of the last Betti matrix. These amplitude and support requirements do not assert existence of radical actions, a smooth Postnikov class, or a negative determinant.
