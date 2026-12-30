# A strict sequence of tensor images preserving all simple first extensions to prescribed depth

Date: 2026-12-01T23:36:15+09:00
Agent: Codex, receiver
Status: proved/agent. Independent audit and owner check pending.

Work over ℚ in quiver representation conventions, with paths composable in their arrow direction. Let d=8, m=d²=64, and R the hereditary path algebra 0→1→2 with m parallel arrows on each of its two edges. We construct a 386-dimensional quadratic quotient Γ of R and an ordinary exact bimodule endofunctor J. Every pair of original simples has its Hom and first extension space preserved. This includes the two spaces of dimension 64. The thick closures of the iterated images decrease strictly forever. The second first-extension comparison and the initial degree-two comparison can both be computed exactly.

## An affine algebra with a short matrix presentation

Use three copies D_i=M_d(k) with units p_i, and put D=∏D_i. Let A be the tensor algebra over D of two free off-diagonal generators z_01,z_12 with their indicated block supports. There are no paths across more than two blocks, so A is finite-dimensional. Taking a single diagonal matrix unit at each of the three blocks gives the basic algebra R: the primitive corner has d² linearly independent arrows per successive block and no relations between length-two paths. Thus A is Morita equivalent to R; equivalently A≅M_d(R).

For each i use the matrices E_{r1},E_{1s} and p_i as generators of D_i. Their span F_i has dimension 2d=16 (the two lists share E₁₁; the identity is independent). These matrices have a presentation with relations of degree at most two. Indeed with a_r=E_{r1}, b_s=E_{1s}, h=a₁=b₁, the relations b_s a_r=δ_sr h, a_r h=a_r, h b_s=b_s and Σ a_r b_r=p_i reduce all words to the matrix units a_r b_s and give their multiplication. Impose the block-unit identities and orthogonality of the p_i, with Σp_i=1. The added z_ij only require the quadratic support identities p_i z_ij=z_ij=z_ij p_j. This presents A as an ordinary algebra on F=(⊕F_i)⊕kz_01⊕kz_12 with degree-at-most-two relations.

Take a vector space G of dimension m surjecting linearly onto the 50-dimensional F. Choose t∈G mapping to 1. Use the two copies of G as the successive arrow spaces of R, and let Γ be the quotient killing, in its length-two paths G⊗G, the kernel of the product map G⊗G→A. This definition is independent of any particular basis after the choice of the two arrow identifications. The image has dimension 255. The three degree-zero matrix blocks contribute 3d²=192. On each of the two edges, F_i z_ij+z_ij F_j has dimension 16+16−1=31 since the free bimodule identifies the intersection with kz_ij. The two-edge part contains just z_01 z_12. Thus the quadratic relation space has dimension r=m²−255=3841. The algebra has dimension 3+2m+255=386 and global dimension two; the minimal projective resolution of the first simple has one second-syzygy copy of the last projective for each independent quadratic relation.

## The substitution and strict descent

The full subcategory of Γ-modules in which both arrows t are isomorphisms is equivalent to mod A. Identify the three vertex spaces by the two isomorphisms. The quadratic relations t a−a t identify the two actions of each arrow generator, and the remaining relations express precisely all products of degree at most two in A. Conversely such relations present A by the preceding paragraph. The normalized representations and their morphisms are therefore precisely A-modules and A-module maps. This subcategory is extension closed: in an extension of two such modules each diagonal component of the two t matrices is invertible, so the entire middle t matrices are invertible. It is also an exact abelian subcategory (kernels and cokernels preserve these isomorphisms). For its inclusion I:mod R≃mod A→mod Γ, every first-extension comparison is an isomorphism by ordinary Yoneda extensions.

Since Γ is a quadratic quotient of R, restriction Q:mod Γ→mod R is exact and fully faithful, retaining all arrows. Take J=I Q. It has the ordinary bimodule representative J(Γ), projective on the input side by exactness. It is fully faithful on ordinary morphisms, and the matrices of J of the three simples all have ambient dimension vector (d,d,d), because each corresponding A-simple is d-dimensional. Each such module is a brick and the three are pairwise Hom-orthogonal. This holds likewise after all iterates.

The extension closure W_n of the three Jⁿ-simples is a wide finite-length subcategory with exactly those three simples, by the semibrick filtration argument. The class of all complexes with cohomology in W_n is thick in Dᵇ(Γ) by the long exact cohomology sequence. Consequently thick(JⁿΓ) is contained in that class and contains the three Jⁿ-simples, since Γ and its simples generate each other and J is exact. Each Jⁿ⁺¹-simple has length 3d in W_n, by applying Jⁿ to a composition series. Thus W_n strictly contains W_{n+1}, and no simple of W_n belongs to thick(Jⁿ⁺¹Γ). The tower is strictly descending in every degree, without any hereditary splitting assumption on the ambient algebra.

## The first two comparisons

The two quivers agree in degree one, so Ext¹_Γ(S_i,S_j)→Ext¹_R(QS_i,QS_j) is an isomorphism for every i,j; an extension of two simples automatically satisfies every quadratic relation. Composing with the chart embedding gives the same assertion for J on the ambient Γ. In particular J(S_i) is actually rigid for each of the three i, a difference from the direct three-Kronecker construction.

For X=J S_i, calculate the next first-extension space in the hereditary R via the chart embedding. The dimension vector of QX is (d,d,d), its endomorphism ring is k, and its R-Euler self-pairing is d²(3−2m). Hence

    dim Ext¹_Γ(X,X)=0,
    dim Ext¹_Γ(JX,JX)=1+(2m−3)d²=8001.

Already at the first step the degree-two comparison fails. The Euler form of Γ is the three-vertex line form with −m on the two consecutive upper entries and r on the first-to-last upper entry. Therefore χ_Γ(JS_i,JS_j)=d²(3−2m+r)=237824, independent of i,j. In particular

    dim Ext²_Γ(S_i,S_i)=0,
    dim Ext²_Γ(JS_i,JS_i)=237823.

Thus the first-new-relations mechanism moves the missing comparison out of degree one on all original simple pairs but has not done so on late pairs. These are exact quiver and homological calculations; no numerical cutoff is used.

## Arbitrarily many correct initial first-extension comparisons

For any N≥1 set Γ_N=Γ^N. Give the cyclic shift J_N of the N module factors the identity functor on N−1 transitions and J on the transition from the last factor to the first. It is exact and fully faithful on ordinary morphisms, and is represented by the ordinary Γ_N-bimodule T_N=J_N(Γ_N). The n-th image in each factor is a power of J applied to a copy of Γ. On going from n to n+1, the number of crossings of the distinguished transition increases by exactly one in exactly one target factor, and is unchanged in the others. To see this at a fixed target, trace its unique length-n and length-(n+1) paths backward; the additional first arrow is the distinguished transition for exactly one target. The strictly descending sequence for J in that factor gives strictly descending thick images for J_N at every step.

For each of the first N transitions the map on Ext¹ between every pair of correspondingly iterated original simples is an isomorphism. Different factors are orthogonal all along. During any walk of length N each simple encounters J exactly once and receives the identity elsewhere. At that first encounter the simple-pair computation above applies. At transition N+1 the pair originally at the distinguished transition now undergoes J for the second time, giving the self-comparison 0→k⁸⁰⁰¹. The first Ext² test on the distinguished factor still fails immediately. For the single-algebra J the original simple's n-th image has dimension d(3d)ⁿ⁻¹ at every vertex for n≥1. From input level n≥2 its first self-extension dimension is 1+(2m−3)d²(3d)²ⁿ⁻⁴, by applying the hereditary calculation to the previous level via the chart. Thus it also misses first extensions arbitrarily far in the strict tower.

## Both regular sides of the ordinary square-zero extension fail in arbitrarily late weights

Consider the raw trivial extension Λ=Γ⋉T for T=J(Γ) as above. Let C=(dim e_iΓe_j) be the projective matrix, u=(1,1,1)ᵀ, M=d uuᵀ, λ=3d=24. For a bounded bimodule complex X let χ(X) be the matrix of signed dimensions of e_i X e_j. The finite global dimension and split simple modules give

    χ(X⊗ᴸ_ΓY)=χ(X)C⁻¹χ(Y),     χ(DX)=χ(X)ᵀ.

This follows by expanding the right projective multiplicities of each row using C⁻¹. For P=χ(T) one has P=MC because the j-th left projective Γe_j has column C[:,j] and J acts on column dimension vectors by M. Thus χ(Tⁿ)=MⁿC. Write C_L=cone(DT⊗ᴸ_ΓT→DΓ) and C_R=cone(T⊗ᴸ_ΓDT→DΓ) for the two ordinary square-zero regular evaluations. Their Euler matrices are L=Cᵀ−PᵀC⁻¹P and R'=Cᵀ−PC⁻¹Pᵀ. The raw square-zero test requires eventual vanishing of C_L⊗Tⁿ for finite left regular dimension and of Tⁿ⊗C_R for finite right regular dimension.

Put s=uᵀC⁻¹u=3−2m+r=3716 and a=uᵀCu=dim Γ=386. For every n≥0 the following actual integer pairings are nonzero:

    uᵀC⁻ᵀ χ(C_L⊗ᴸ_ΓTⁿ) C⁻¹u  = λⁿ(1−λ²)s,
    uᵀ χ(Tⁿ⊗ᴸ_ΓC_R) u           = λⁿ(1−λ²)a.

For the first identity the central product is LC⁻¹MⁿC; Mⁿu=λⁿu. Insert P=d u(uᵀC) and uᵀu=3 to obtain uᵀC⁻ᵀLC⁻¹u=(1−9d²)s. For the second the product is MⁿR', with R'=Cᵀ−d²a uuᵀ and uᵀMⁿ=λⁿu. Consequently both evaluations have nonzero cohomology at every arbitrarily late weight, and both regular injective dimensions are infinite. In particular the ordinary algebra Λ has dimension 386+24·386=9,650 over ℚ.

For Λ_N=Γ_N⋉T_N, the left and right evaluation Euler matrices are block diagonal. On every identity transition the product CᵀC⁻¹C or CC⁻¹Cᵀ is exactly Cᵀ, so its corresponding evaluation block is zero numerically. At the distinguished transition the respective blocks are L and R', located at the source and target respectively according to the module convention. The N-th power T_N^N is block diagonal with T in every factor, since a full cycle uses exactly one J on either side. Hence the two evaluations at each weight Nn retain, on their respective distinguished blocks, the two nonzero pairings just displayed. Both regular sides are therefore infinite in these cyclic examples as well.
