# The fourth self-extension test for every nonzero paired source

Date: 2026-11-18T12:14:33+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The quartic relation, the endpoint functional and the rank-one bar argument](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

Over ℚ take the [paired source](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md) with the five-vertex base Γ, its old ideal J, attachment M and a nonzero reverse product β:M⊗ₖD M→J. On each side at least one old regular evaluation cone contains the fifth shift of the new source simple. If Ext⁴_Γ(M,M)≠0, both regular injective dimensions are infinite, independently of β. In particular a finite side requires eventual death of its source simple and vanishing of the fourth old self-extension.

Write T'=D(e₄J) and B₀=Je₀. A further necessary condition for either finite side is simultaneous vanishing of Hom(T',M) and Hom(M,B₀). These Hom conditions are attainable with an actual nonzero product and graded determinant one. A construction of dimension 810 below meets both, but has at least 3822 independent fourth self-extensions.

## Generation of the dual ideal

The right socle of each e_iJ lies at vertex four. We prove this from the [old right-projective presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Use the exterior space W=span(e,f,h,z), volume ω=efhz, coefficient space U=k² and matrices D_x of that presentation. The map W→End(U) sending x to D_x is an isomorphism and D_z=I. In E=Λ(W)⊕Λ(W)s put L(u)=δ(ω)u. The derivation identity applied to ωx=0 gives

    L(u)x=−ω D_x u                  (x∈W).

The first row e₀J is U⊗e₀Γ modulo the relations L(u)s at vertex four. No element in columns zero through two of any row can be in the socle, since in these columns and the next column the presentation is free. In E-degree at most two, writing elements with s on the left shows that multiplication on the right by the four exterior forms has zero common kernel.

In column three of row zero write an element α+γs with coefficients in U. If it is in the socle, its product with s gives α=L(u). Its product with z has pure exterior component αz=−ωu; the relation space has only an s component. Hence u=0. The s components of its products with the exterior generators now give γx∈L(U) for all x∈W. A vector of L(U) divisible by z must be zero, again because L(u)z=−ωu. Thus γz=0 and γ is divisible by z. Each γx is then divisible by z and hence zero. Since γ is of exterior degree two, this forces γ=0.

For i≥1 put a=4−i. In column three one may write an element as w_iΦ(p)+b_iq, with p∈E_a⊗U, q∈E_{a−1}⊗U and Φ(p) given by φ on the first factor with its coefficient action. Negative degrees are zero. At column four the relation eliminates the w component. Multiplication by x∈W then gives, in the surviving b component,

    (Δ(p)+q)x + (−1)^a Φ((1⊗D_x)p),

where Δ denotes δ with the same coefficient convention. This is the derivation formula for δ(px). The source presentation makes Φ invertible and φ(z)=zI, so Φ and its inverse preserve right divisibility by z. If all products are zero, the equation at z makes p divisible by z. Reducing the other equations modulo z now makes Δ(p)+q annihilated on the right by e,f,h in E/(z). Its degree is a−1≤2. In the left normal form over the three-generator exterior algebra the common annihilator starts in degree three. Hence Δ(p)+q is divisible by z. The equation at z forces p=0, and then all four exterior products of q vanish, forcing q=0. This proves the socle assertion.

Consequently D J is generated as a left Γ-module at four. By [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md), each left column J e_i has socle supported at zero.

## Detecting a fourth extension from T'

For every old module Y we claim that

    Hom(Y,Je₄)≠0  implies  Ext⁴(T',Y)≠0.

It suffices to detect a nonzero bottom vector of the image of Y→Je₄. By reflection view the bottom of Je₄ as column four of e₀J. It is

    (Λ⁴W⊗U) ⊕ ((Λ³W⊗U)/L(U))s.

For every x∈W with rank D_x=1 consider multiplication on the right by x from column three. If a vector with s coefficient η lies in the image, then ηx belongs to ω·im D_x. Indeed the s coefficient of a product with x is an exterior multiple of x, and the relations L(u)s change ηx by −ωD_xu. If this holds for all rank-one D_x, the linear map T:End(U)→U determined by ηx=ω T(D_x) satisfies T(A)∈im A on every rank-one A. For fixed row q the linear map p↦T(pq) sends every column p into its own span, hence is scalar. This scalar is linear in q, so T(A)=Au₀ for a fixed u₀. The exterior top pairing identifies η with −L(u₀). Its class modulo L(U) is therefore zero. The common image of all these exterior multiplications can only contain pure volume vectors. Right multiplication by s has zero pure volume component, even modulo the relations. Adding this last image makes the intersection zero.

The same intersection conclusion holds if the rank-one directions are restricted to a nonempty Zariski open subset of the rank-one locus. The image condition for T on rank-one matrices is polynomial, and the rational rank-one matrices in such an open subset are dense by the parametrization A=pq. Under reflection the last arrow s becomes 2z−s. On T' the matrix of each exterior arrow is D_x up to transpose and the fixed identifications by z. The arrow s acts as 2z. This follows directly from the row-four relations w₄x=b₄D_x, w₄φ(s)=0 and ΣD_x C_x=−2I.

Choose a nonzero image vector at vertex zero. The intersection just proved supplies an arrow x from the rank-one exterior directions or x=s−2z for which this vector does not lie in x(Je₄)₁. A functional on (Je₄)₀ separating the vector from that image pulls back to a nonzero ℓ on Y₀ with ℓx=0. Also choose nonzero u∈T'₄ with xu=0. Both kinds of arrow have x²=0 in E. The relative bar complex over the five vertex idempotents for Tor₄(DY,T') now has the nonzero cycle

    ℓ ⊗ x ⊗ x ⊗ x ⊗ x ⊗ u,

with the successive copies of x on the four successive edges. Adjacent products and both endpoint actions vanish. There is no degree-five chain, since radical paths strictly descend along the five vertices. Field duality proves the Ext claim.

If there is also a nonzero map T'→Y, let K be its kernel on the top space. For a dense open set of rank-one directions the line ker(x:T'₄→T'₃) is outside K, since these lines run through all lines in U and T' is generated at four. The arrow s−2z kills the entire top. Using this open set in the preceding intersection argument, the image in Y₄ of u can be taken nonzero. The same cycle then proves Ext⁴(Y,Y)≠0.

## Consequences for every reverse product

Put N=(DJ)M. The [action description](2026-11-18-120212-reverse-source-pairings-are-modules-over-a-tensor-square-zero-dual-ideal.md) makes N a quotient of a finite sum of copies of DJ. Each copy has old injective dimension at most one. Right exactness of fourth Ext in its second argument therefore gives Ext⁴(Y,N)=0 for every Y. Also N is generated at four. Nonzero β implies N₄≠0, so e₄(DJ)⊗_Γ M≠0. Its dual is Hom(M,Je₄), which must be nonzero.

The preceding bar cycle gives Ext⁴(T',M)≠0. Since the second arm of β factors through D N, the [field comparison and regular evaluation](2026-11-18-121239-fourth-extensions-force-both-infinite-sides-for-every-attachment-with-the-two-endpoint-modules.md) put S[5] in the cone at right old vertex four. The same argument in the opposite algebra gives the analogous summand at left old vertex zero. A finite regular side must therefore kill its source simple under sufficiently many derived tensors. If Ext⁴(M,M)≠0, the comparison with Ext⁴(M,N)=0 puts S[5] in FS itself. Old fourth self-Ext is invariant under dualizing and reflecting M, so both sides are infinite. The bar calculation shows this happens whenever Hom(T',M)≠0. By reflection its counterpart is Hom(M,B₀)≠0. This proves both necessary Hom vanishings.

## A replacement at the middle vertex

Let P=Γe₂, Z=D(e₂J), and let W' be semisimple of vector (0,42,75,39,0). Take M=P⊕Z⊕W' and use the natural isomorphism DJ⊗P→Z as the entire action, with image the indicated summand. This defines a nonzero reverse product. All of Hom(T',M) and Hom(M,B₀) vanish. Indeed T' is generated at four, and B₀ has socle only at zero. Hom(T',Z) is identified under duality and reflection with Hom(Je₂,B₀), which vanishes because Je₂ is generated at two and three. The remaining terms Hom(T',P) and Hom(Z,B₀) vanish by the old injective-to-projective Ext bound, and P has no map to B₀.

The vectors of P and Z are (10,5,1,0,0) and (0,2,12,30,20). Thus m=(10,49,88,69,20)=a−11b+20v in the [balanced Cartan calculation](2026-11-18-120853-a-balanced-indecomposable-source-attachment-and-its-220-self-extensions.md). The algebra has dimension 810 and graded determinant one, with a projective-injective source on both sides. Its old self-extensions include Ext⁴(Z,P). The Euler characteristic χ(Z,P)=3822 is the middle entry of GᵀG⁻¹J_cᵀ. Since id Z≤1 and P is projective, Extʲ(Z,P)=0 for j=0,1,2 by the old vanishing theorem. Hence dim Ext⁴(Z,P)=3822+dim Ext³(Z,P)≥3822. The regular dimensions of this actual algebra are both infinite.

## Canonical implications

For the entire paired-source construction, any nonzero reverse product inserts a shift of the source simple into a distinguished regular cone on both sides. To obtain a finite side here it is necessary to kill that source by derived tensor, to eliminate fourth self-extensions of M, and to pass both old endpoint Hom tests. A nonzero middle-vertex pairing can satisfy the two Hom vanishings and the determinant condition simultaneously. Its failure is measured by a fourth extension between the actual image and the module on which it acts.
