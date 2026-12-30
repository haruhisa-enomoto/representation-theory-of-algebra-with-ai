# A principal open orbit on every presilting ray and balanced coefficients

Date: 2026-12-20T04:48:07+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Let A be finite dimensional basic over an algebraically closed field k. Use left modules, and let d:P→Q be a minimal indecomposable two-term presilting complex. Put g=[Q]−[P]. There is no E-finiteness hypothesis. Write Γ=A_d, M=coker d and N=ker νd, where ν is the Nakayama functor. The restriction image W of mod Γ is M^⊥∩{}^⊥N, the category of g-semistable modules. Use finiteness and the semistable category description in the [presilting specialization result](2026-12-07-023644-all-localizations-of-a-covered-class-and-finite-localization-types-on-a-rational-plane.md).

## Detection of the entire orbit

For every integer m≥1, the open orbit of d^m in Hom_A(P^m,Q^m) equals the set where the product of the determinants on the Γ-simples is nonzero. The determinant at a simple Y means det Hom_A(p,Y) for the variable map p between the stated terms, using any bases. In particular the entire complement is divisorial, including at multiplicity one. This refines the [count and high-multiple factorization of divisors](2026-12-07-040347-presilting-presentation-discriminants.md) on rays. The argument does not require primeness of the individual determinants there and does not assert the same statement on higher-dimensional cones.

If either term is zero there is nothing to prove. Otherwise M,N are nonzero by minimality. Write D for the finite-dimensional local algebra of chain endomorphisms of d. Locality also follows by lifting idempotents, since the homotopy ideal is in the radical by minimality. Set J=rad D. By the [one-inverse presentation](2026-12-07-045610-a-linear-presentation-of-a-presilting-localization.md),

    Γ/im A ≅ DₖN ⊗_D M,

where Dₖ denotes vector-space dual and the outer actions are those of A on M and on DₖN. In particular this quotient surjects as a left A-module onto M/JM and as a right module onto DₖN/(DₖN)J. This uses existence of a simple quotient of each nonzero local-algebra module. Each J^i M/J^{i+1}M is an A-quotient of a finite sum of M/JM, by multiplying by a spanning set for J^i. Likewise for DₖN on the right. Hence

    M ∈ Filt Fac Γ,          N ∈ Filt Sub DₖΓ.

More generally, assuming P and Q both nonzero, let p be any map between finite projectives which evaluates invertibly on the simple Γ-modules. It does so throughout W by exactness on projectives. Put M'=coker p and N'=ker νp. Then Hom(M',DₖΓ)=0=Hom(Γ,N'), whence Hom(M',N)=0=Hom(M,N'). Factoring M' by its torsion radical for Fac M gives an object of W, since the quotient has no maps to N. But M' has no maps to W, so M'∈Fac M. Consequently Hom(M',N')=0, precisely two-term presilting for p. The same argument works summand by summand. If p is of the stated shape, it is isomorphic to d^m by uniqueness of an open orbit. This proves the claim.

## A simultaneous balancing over the complex numbers

Write Q=⊕P_i^{p_i}, P=⊕P_j^{q_j}, with positive and negative projective supports disjoint. In each Hom_A(P_j,P_i) choose any basis. Give the space V=Hom_A(P,Q) the Frobenius inner product on the corresponding lists of coefficient matrices, linear in the second variable. Let Y run over all Γ-simples, take arbitrary strictly positive real numbers λ_Y, and put χ_i=Σ_Y λ_Y dim e_i Y. There is a representative l in the orbit of d such that, for every Δ∈V,

    ⟨l,Δ⟩ = Σ_Y λ_Y tr(Hom(l,Y)⁻¹ Hom(Δ,Y)).                          (1)

Indeed maximize exp(−||p||²/2)∏_Y |det Hom(p,Y)|^{λ_Y} over V. It tends to zero at infinity and its maximum is positive, hence attained in the orbit by the first part. Differentiate the real logarithm there along both Δ and iΔ.

Write L_a p=a p and R_b p=p b for a∈End(Q), b∈End(P). Testing (1) on a l−l b gives

    ⟨l,a l−l b⟩ = Σ_i χ_i tr(a₀,i) − Σ_j χ_j tr(b₀,j),                  (2)

with ordinary induced matrices on each simple top. Indeed the radicals of the two projective endomorphism algebras act nilpotently, and on the scalar matrix factors the traces have the indicated multiplicities. In particular the coefficients l_x:k^{q_j}→k^{p_i} satisfy Σ_{j,x} l_x l_x* = χ_i I_{p_i} and Σ_{i,x} l_x* l_x = χ_j I_{q_j}. All infinitesimal radical directions are orthogonal to l simultaneously.

There is also a contraction estimate for all pairs a,b,

    ||(L_a−R_b)* l|| ≤ ||(L_a−R_b)l||,                                 (3)

where the star denotes adjoint as operators on V. To verify this, let F be the local holomorphic logarithm Σ_Y λ_Y log det Hom(p,Y) near l and H its symmetric complex Hessian at l. The maximizing inequality gives |H(Δ,Δ)|≤||Δ||² by changing phase. Polarization on unit vectors and the parallelogram identity give |H(Δ,Z)|≤||Δ||·||Z||. The identity dF_p((L_a−R_b)p)=the right side of (2) is constant near l. Its derivative gives H((L_a−R_b)l,Z)=−⟨l,(L_a−R_b)Z⟩. This proves (3). When (a,b) intertwines l the adjoint therefore annihilates l as well.

Over any algebraically closed field the linear counterpart of (2) holds at the original d. Every scalar weight χ annihilating g gives a unique functional z∈V* with z(a d−d b)=Σ_i χ_i tr(a₀,i)−Σ_j χ_j tr(b₀,j). This follows from surjectivity of the orbit derivative and the fact that chain endomorphisms are scalars plus nilpotents. Equivalently, under projective duality z is a map Q→νP with z d=δ_{χ,P} and (νd) z=δ_{χ,Q}, where δ_{χ} uses χ_i times the canonical top-to-socle map on each projective. The endomorphisms intertwining d also intertwine z by equivariance and uniqueness.
