# Durable claims: commutative Auslander–Reiten conjecture

### 1. Commutative ARC

Status: open

Statement: For every commutative Noetherian ring R and finite R-module M, Ext_R^i(M,M ⊕ R) = 0 for all i > 0 implies that M is projective. The status is the dated literature assessment in the evidence note.

Evidence: [Literature and source checks](notes/2026-10-27-093818-literature-and-status.md).

Dependencies: none.

### 2. Codimension-one criterion

Status: proved/literature

Statement: Let R be a commutative Noetherian ring satisfying S₂. If ARC holds for R_p for every prime p of height at most one, ARC holds for R. In particular every commutative Noetherian normal ring satisfies ARC.

Evidence: [Literature and source checks](notes/2026-10-27-093818-literature-and-status.md).

Dependencies: none.

### 3. Reduced graded Gorenstein case

Status: proved/literature

Statement: Let R be a commutative Noetherian positively graded algebra over a field, with homogeneous maximal ideal, which is reduced and Gorenstein. If a finitely generated graded R-module M satisfies Ext_R^i(M,M ⊕ R) = 0 for all i > 0, then M is free.

Evidence: [Literature and source checks](notes/2026-10-27-093818-literature-and-status.md).

Dependencies: none.

### 4. Regular-element reduction

Status: proved/literature

Statement: Let (R,m) be a commutative Noetherian local ring and x ∈ m a nonzerodivisor on R. ARC for R/xR implies ARC for R. If R is complete, these two ARC conditions are equivalent.

Evidence: [Literature and source checks](notes/2026-10-27-093818-literature-and-status.md).

Dependencies: none.

### 5. Tor-independent quotient realization

Status: proved/agent

Statement: Let A be commutative Artinian local and U,V nonzero finite A-modules with Tor_i^A(U,V)=0 for all i>0. Put B=A⋉U, C=A⋉V and Q=B⊗_A C, with the augmentation quotient maps Q→B,C. Then Q is commutative Artinian local, B⊗_Q C≅A, Tor_i^Q(B,C)=0 for all i>0, and Ext_Q^i(C,B)≅Ext_B^i(A,B) for all i≥0. Interchanging B,C gives the reverse cross-Ext formula.

Evidence: [Construction and proof](notes/2026-10-27-100904-tor-independent-quotient-realization.md). Not independently audited or owner-checked.

Dependencies: none.

### 6. First Ext over an idealization

Status: proved/agent

Statement: Let A be commutative Artinian local, U a nonzero finite A-module, B=A⋉U, and h:A→End_A(U) the homothety map. Then Ext_B^1(A,B)≅Hom_A(U,Ann_A U) ⊕ End_A(U)/h(A). It vanishes exactly when U is faithful and h is an isomorphism. If A is Gorenstein, it vanishes exactly when U≅A.

Evidence: [Formula and proof](notes/2026-10-27-100904-tor-independent-quotient-realization.md). Not independently audited or owner-checked.

Dependencies: none.

### 7. ARC is invariant under multigraded bicharacter twisting

Status: proved/agent

Statement: Let k be any field, B a finite-dimensional Z^r-graded k-algebra and χ:Z^r×Z^r→k× a bicharacter. Give B^χ the multiplication a*b=χ(g,h)ab for homogeneous a∈B_g,b∈B_h. Then B satisfies ARC if and only if B^χ satisfies ARC. Counterexample modules transport over k, allowing finite direct sums during the construction. No Gorenstein hypothesis is required.

Evidence: [Transport theorem, descent and source attribution](notes/2026-10-27-101830-graded-twist-transport.md). Not independently audited or owner-checked.

Dependencies: none.

### 8. Extreme graded pieces detect ordinary Ext

Status: proved/agent

Statement: Let S be a finite-dimensional nonnegatively graded k-algebra, A=S_0, N a graded module supported in degrees 0 through w, and c=max{j:S_j≠0}. For N(d)_i=N_{i+d}, Ext_gr-S^n(N,N(w))≅Ext_A^n(N_0,N_w) and Ext_gr-S^n(N,S(c))≅Ext_A^n(N_0,S_c) for every n≥0. These are direct summands of ordinary Ext_S^n(N,N) and Ext_S^n(N,S), respectively.

Evidence: [Extreme-degree Hom complexes](notes/2026-10-27-102809-folding-and-socle-deformations.md#ext-groups-at-the-extreme-degrees). Not independently audited or owner-checked.

Dependencies: none.

### 9. Socle-valued ideal actions force self-extensions

Status: proved/agent

Statement: Let A be a finite-dimensional commutative local k-algebra with residue field k, F a finite A-module, S=A⋉F, and N a nonzero finite S-module satisfying FN⊆soc_A N⊆(rad A)N. Put r=dim_k F/(rad A)F, t=dim_k N/(rad A)N and s=dim_k soc_A N. Then dim_k Ext_S^1(N,N)≥max(0,rts−t²−s²+1). In particular it is nonzero when r≥2 and t=s.

Evidence: [Square-zero action deformations](notes/2026-10-27-102809-folding-and-socle-deformations.md#a-general-obstruction-when-the-added-ideal-acts-into-the-socle). Not independently audited or owner-checked.

Dependencies: none.

### 10. Generic-point construction from finite vanishing windows

Status: proved/agent

Statement: Let T be a nonempty Noetherian scheme, A a finite locally free O_T-algebra and M a finite locally free O_T-module with A-action. Suppose every fiber A_x is commutative Artinian local and M_x is nonfree. If for every n some fiber satisfies Ext_Ax^i(M_x,M_x ⊕ A_x)=0 for 1≤i≤n, then a generic point of an irreducible component supplies an all-degree ARC counterexample. When T is irreducible, separate fibers with vanishing in each individual positive degree suffice.

Evidence: [Family criterion and fixed-size parameter space](notes/2026-10-27-111719-generic-families-and-vanishing.md). Not independently audited or owner-checked.

Dependencies: none.

### 11. Koszul dg realization of an ordinary witness

Status: proved/agent

Statement: Let R be commutative Artinian local, t₁,…,tₑ∈rad R, and K=K^R(t) in homological degrees 0,…,e. A homologically finite nonperfect dg K-module N with inf H(N)=0, sup H(N)=e and Ext_K^i(N,N ⊕ K)=0 for every i>0 is isomorphic to K⊗_R M for a finite nonfree ordinary ARC witness M over R. Conversely every ordinary witness produces such N. Here Ext^i=H_{−i}RHom. This is an equivalent-strength realization interface.

Evidence: [Lifting, amplitude and Ext comparisons](notes/2026-10-27-111719-koszul-dg-realization.md), using the identified Nasseh–Sather-Wagstaff lifting theorem. Not independently audited or owner-checked.

Dependencies: none.

### 12. Finite vanishing forces the graded Euler identity

Status: proved/agent

Statement: Let A be a finite-dimensional positively graded algebra over a field with A₀=k and A supported in [0,s]. Let finite graded modules M,N be supported in [0,w] and [0,v]. If Ext_A^i(M,N)=0 for 1≤i≤s+w+v, then H_Hom_A(M,N)(t)H_A(t⁻¹)=H_M(t⁻¹)H_N(t). This forces the identity only, not vanishing in higher degrees. In particular self-orthogonality forces dim End_A(M)=(dim M)²/dim A, including initially ungraded modules by rigid gradability after scalar extension.

Evidence: [Euler proof, finite bounds and applications](notes/2026-10-27-111719-graded-euler-bounds.md). Not independently audited or owner-checked.

Dependencies: none.

### 13. Ext gaps and relative canonical modules under flat Artinian thickenings

Status: proved/agent

Statement: Let (D,m,k) be commutative Artinian local, J its last nonzero radical power (J=D for a field), S a finite flat commutative local D-algebra, and M,N finite S-modules flat over D. Put A=S/mS and use bars for reduction modulo m. Fiber Ext vanishing in degree i implies Ext_S^i(M,N)=0. For i≥1, if Ext_A^(i−1)(M_bar,N_bar)=0, then J⊗_k Ext_A^i(M_bar,N_bar) injects into Ext_S^i(M,N). Thus the first positive nonzero degree persists when it is at least two. The relative canonical module omega=Hom_D(S,D) is semidualizing and D-flat; if Ext_A¹(DA,A)=0, omega is an ARC counterexample exactly when DA is one over A, where DA=Hom_k(A,k). For D=k[z]/(z²), the canonical groups E_T^i=Ext_T^i(Hom_k(T,k),T) also satisfy …→E_A^(i−1)→E_A^i→E_S^i→E_A^i→E_A^(i+1)→….

Evidence: [Finite-filtration injection and semidualizing lift](notes/2026-10-27-192642-flat-artinian-thickenings-and-ext-gaps.md); [dual-number long exact sequence](notes/2026-10-27-111719-canonical-deformations-and-thickenings.md). Constructed by /root and /root/canonical_engineering; not independently audited or owner-checked.

Dependencies: none.

### 14. Conormal transgression for a commutative thickening

Status: proved/agent

Statement: Let R→S=R/I be a proper quotient of commutative Artinian local rings and M a nonzero finite S-module. There is an exact sequence 0→Ext_S¹(M,M)→Ext_R¹(M,M)→Hom_S((I/I²)⊗_S M,M)→Ext_S²(M,M)→Ext_R²(M,M). Its conormal Hom term is nonzero. Thus a 2-rigid S-module cannot remain rigid over R; if the two positive groups over R vanish, Ext_S¹ vanishes and the conormal transgression is an isomorphism onto Ext_S².

Evidence: [Transgression, cocycle formula and examples](notes/2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md). Not independently audited or owner-checked.

Dependencies: none.

### 15. A universal extension supplies a rigid degree-two seed

Status: proved/agent

Statement: Let S be a finite-dimensional symmetric algebra and U an indecomposable nonprojective module with Ext_S¹(U,U)=Ext_S²(U,U)=0 and Ext_S⁴(U,U), Ext_S⁵(U,U) nonzero. The fiber of a minimal left add(ΣU)-approximation Ω³U→(ΣU)^d in the stable category has an indecomposable nonprojective representative N₀ satisfying Ext_S¹(N₀,N₀)=0 and Ext_S²(N₀,N₀)≠0. Here Σ=Ω⁻¹. The recorded commutative R₃₀,U₃₁ supplies an input.

Evidence: [Universal extension and indecomposability](notes/2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md), with the existing input provenance retained. Not independently audited or owner-checked.

Dependencies: none.

### 16. Regular-target Ext through a semidualizing kernel

Status: proved/agent

Statement: Let 0→C→R→S→0 be a square-zero extension of commutative Artinian local rings, with C semidualizing as an S-module. Then RHom_R(S,R)≅C in degree zero and Ext_R^i(M,R)≅Ext_S^i(M,C) for every finite S-module M and every i≥0. No splitting is required. For a finite-dimensional local k-algebra S with C=Hom_k(S,k), R is Gorenstein.

Evidence: [Induction and derived adjunction](notes/2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md). Not independently audited or owner-checked.

Dependencies: none.

### 17. A central obstruction to rigid commutative realization

Status: proved/agent

Statement: Let E be a finite-dimensional split local k-algebra with (rad Z(E))²=0. If E≅End_R(M) for a rigid finite module over a commutative finite-dimensional k-algebra R, then E is commutative and (rad E)²=0. In particular the recorded rational E₁₅ and its opposite cannot be the endomorphism ring of a rigid module over any commutative Artinian ring. The known witness Z consequently admits no fully faithful triangle functor thick(Z)→Dᵇ(mod R) for such an R.

Evidence: [Radical-square-zero modules, center and negative Hom](notes/2026-10-27-122659-rigid-endomorphism-realization-obstructions.md); the identified E₁₅ input retains its computational provenance. Not independently audited or owner-checked.

Dependencies: none.

### 18. Canonical covers from a tensor product and socle quotient

Status: proved/agent

Statement: Let k have characteristic two and A be a standard graded commutative Artinian Gorenstein k-algebra with Hilbert function (1,e,e,1), socle generator σ, and S=A/(σ). For l:A₁→k choose u∈A₂ with xu=l(x)σ. In A[ε]/ε² put Cₗ={a+εb:b₀=l(a₁)} and Rₗ=Cₗ/(σ+εu). Then Rₗ is commutative Artinian Gorenstein, has dimension 4e+2 and weighted Hilbert function (1,e,2e,e,1), and fits into 0→DS→Rₗ→S→0 with square-zero kernel. Here D=Hom_k(−,k) and deg ε=1.

Evidence: [Construction and quartic parameter identification](notes/2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md). Not independently audited or owner-checked.

Dependencies: none.

### 19. Trace obstruction for every square-zero coefficient ideal

Status: proved/agent

Statement: Let 0→I→R→S→0 be a square-zero extension of commutative Artinian local rings and M a finite S-module. If Ext_R¹(M,M)=0, then v(tr_S(M)I)=0 for every S-linear v:I→M, where tr_S(M) is the ideal generated by the images of maps M→S. Thus a nonzero free direct summand of I is impossible whenever tr_S(M)M≠0, in particular for faithful nonzero M.

Evidence: [Naturality and the projective factorization ideal](notes/2026-10-27-122659-free-kernel-naturality-obstructions.md). Not independently audited or owner-checked.

Dependencies: 14.

### 20. Relative Frobenius extensions from proper semidualizing kernels

Status: proved/agent

Statement: Let A,B be finite-dimensional commutative local k-algebras with residue field k, S=A⊗_k B and C=DA⊗_k B, where D=Hom_k(−,k). Every commutative B-algebra square-zero extension 0→C→R→S→0 is finite free over B and satisfies R≅Hom_B(R,B) as R-modules. Hence Ext_R^i(M,R)≅Ext_B^i(M,B) for every finite R-module M and i≥0, and type(R)=type(B). If A and B are both non-Gorenstein, C is semidualizing over S and is neither S nor DS.

Evidence: [Relative duality and explicit family](notes/2026-10-27-130220-proper-semidualizing-kernels-and-flat-coupling.md). Not independently audited or owner-checked.

Dependencies: none.

### 21. Flat coupling reflects Ext tails over linear-socle reductions

Status: proved/agent

Statement: Let (D,m,k) be commutative Noetherian local, with a possibly empty regular sequence whose quotient (B,n) has 0≠z∈soc B outside n² and n≠(z). Let R be a finite flat commutative local D-algebra, and M,N finite R-modules free over D. Put A=R/mR and use bars for reduction modulo m. For every q≥0, Ext_R^i(M,N)=0 for all i>q if and only if Ext_A^i(M_bar,N_bar)=0 for all i>q. When these vanishings hold with q=0, Hom_R(M,N) is D-free, its reduction is Hom_A(M_bar,N_bar), and positive Ext stays zero after arbitrary coefficient base change. Also M is R-free exactly when M_bar is A-free.

Evidence: [Linear-socle rank argument and minimal Hom complexes](notes/2026-10-28-015733-linear-socle-complexes-and-frobenius-fiber-reduction.md), constructed by /root, extending the earlier coefficient method of /root/canonical_engineering. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: none.

### 22. No admissible connective realization in an Artinian singularity category

Status: proved/agent

Statement: Let B be a connective dg algebra over a field with nonzero finite-dimensional H⁰(B). For any commutative Artinian ring R, no fully faithful triangle functor per(B)→D_sg(R) admits a left or right adjoint on these categories. No Gorenstein, equicharacteristic or grading assumption on R is required.

Evidence: [Infinite-order class and finite Grothendieck group](notes/2026-10-27-130220-stable-dg-realization-constraints.md). Not independently audited or owner-checked.

Dependencies: none.

### 23. First Ext survives positive filtered deformation

Status: proved/agent

Statement: Let A be a finite-dimensional connected positively graded k-algebra and M≠0 a finite graded module supported in degrees 0,…,w, w≥3. Write Eⁿⱼ=Ext_Aⁿ(M,M)ⱼ for internal degree j. Every filtered pair (B,N) with associated graded pair (A,M), using descending weights and preserving the unit, satisfies dim_k Ext_B¹(N,N)≥max(0, dim_k E¹_(w−2)−∑_(j≤w−3) dim_k E⁰ⱼ+1). Neither commutativity nor Gorensteinness of B is required.

Evidence: [Filtered normalized bar complex and permanent identity](notes/2026-10-27-131022-first-ext-under-filtered-deformations.md). Not independently audited or owner-checked.

Dependencies: none.

### 24. Exterior rank constraint from scalar annihilators

Status: proved/agent

Statement: Let (R,m,k) be commutative Artinian local Gorenstein, M a nonzero finite module with no free summand and Ext_R¹(M,M)=0, and βᵢ the ranks of its minimal complete free resolution, indexed by all integers with M=coker(P₁→P₀). Put J=Ann_R(stableEnd_R(M)) and r=dim_k((J+m²)/m²). There are nonnegative integers cᵢ with βᵢ=∑_(j=0)^r binom(r,j)c_(i−j). In particular r=edim R for a stable brick. No coefficient field is assumed.

Evidence: [Exterior action, contractions and rank consequences](notes/2026-10-27-133202-exterior-rank-constraints-for-rigid-modules.md). Constructed by /root/structural_route with the partial-annihilator generalization by /root; not independently audited or owner-checked.

Dependencies: none.

### 25. All-module ARC reduction through Frobenius coefficient extensions

Status: proved/agent

Statement: Let D satisfy the coefficient hypothesis of claim 21, and R be a finite flat commutative local D-algebra with Gorenstein closed fiber A=R/m_D R. Every finite R-module with all positive Ext_R^i(M,R) zero is D-free; every nonfree ARC witness reduces to one over A. Thus ARC(A) implies ARC(R), including mixed characteristic. If D is complete with a coefficient field, ARC(R) is equivalent to ARC(A), and every finite self-orthogonal A-module has a D-free R-lift. For any complete equicharacteristic Gorenstein local S, nonempty regular-sequence ideal I, T=S/I and m≥2, the m-fold gluing R=S×_T⋯×_T S satisfies ARC(R) iff ARC(S) iff ARC(T). When m_D²=0 and dim_k m_D≥2, Ext_R²(M,R)=0 alone forces D-freeness.

Evidence: [Frobenius adjunction, formal matrix lifting and the multibranch application](notes/2026-10-28-015733-linear-socle-complexes-and-frobenius-fiber-reduction.md), and [regular-sequence gluing of arbitrary complete Gorenstein branches](notes/2026-10-28-020400-regular-sequence-gluing-of-gorenstein-branches.md), constructed by /root, extending the [square-zero coefficient theorem](notes/2026-10-27-133330-nonfree-coefficient-modules-and-frobenius-reduction.md) of /root/canonical_engineering. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 4, 21.

### 26. Duality gluing by tensor exchange

Status: proved/agent

Statement: Let A be a finite-dimensional commutative local Frobenius k-algebra with residue field k, char k≠2, and U,V finite modules with TateTorᵢ^A(U,V)=0 for every integer i. Set T=A⊗_k A, let σ exchange its factors, put B=T^σ and M=U⊗_k DV, where D=Hom_k(−,k). Then B is local commutative Frobenius, Torᵢ^T(M,σ(DM))=0 for all i>0, and Res_B(σ(DM))≅D(Res_B M). If dim_k A>1, T is not flat over B; no Tor vanishing over B is asserted.

Evidence: [Construction and precise invariant-restriction obstruction](notes/2026-10-27-133202-duality-gluing-and-invariant-restriction.md). Not independently audited or owner-checked.

Dependencies: none.

### 27. Nonreflexive coefficient filtrations resist finite free coupling

Status: proved/agent

Statement: Let k contain α of infinite multiplicative order, B=k[v,x,y,z]/(v²,z²,xy,vx+αxz,vy+yz,vx+y²,vy−x²), and L=coker([[v,y],[αx,z]]) in column convention. For every finite free central B-algebra R and every nonzero finite B-module N filtered by copies of L, any R-action extending the B-action satisfies dim_k Ext_R¹(N,N)≥9. Neither commutativity nor a Frobenius hypothesis on R is required.

Evidence: [Coefficient End, full graded Ext and extension closure](notes/2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md); [normalization, nonsplit action equations and commutator argument](notes/2026-10-27-135449-coefficient-filtrations-resist-all-finite-free-coupling.md). Constructed by /root, /root/canonical_engineering and /root/dg_realization; not independently audited or owner-checked.

Dependencies: none.

### 28. Self-orthogonality supplies higher Koszul coherence

Status: proved/agent

Statement: Let R be commutative Artinian local Gorenstein, P a minimal complete resolution of a finite module M with Ext_R^j(M,M)=0 for every j>0, and x₁,…,xᵣ∈Ann_R(stableEnd_R(M)). Any chosen scalar nullhomotopies extend to an action on P of a nonnegative semifree associative dg R-algebra F admitting a surjective quasi-isomorphism F→K_R(x₁,…,xᵣ). Besides the degree-one scalar homotopies, F has finitely many generators in each degree, all additional generators having degree at least three. No strict Koszul action or finite-rank strictification is asserted.

Evidence: [Semifree construction and extension of the action](notes/2026-10-27-135331-higher-koszul-coherence-and-induced-cone-obstructions.md). No coefficient field is needed. Not independently audited or owner-checked.

Dependencies: none.

### 29. Induced scalar Koszul cones are not rigid

Status: proved/agent

Statement: Let R be commutative Artinian local Gorenstein, X≠0 in its stable category of finite modules and x∈rad R. Then N=K_R(x)⊗_R X has Ext_R¹(N,N)≠0, where tensoring is defined on complete resolutions. For a double cone N=K_R(x,y)⊗_R X, length_R Ext_R¹(N,N)≥length_R stableEnd_R(N)/3>0. These assertions concern the full cone, not its proper summands.

Evidence: [Nonzero contraction and quantitative double-cone bound](notes/2026-10-27-135331-higher-koszul-coherence-and-induced-cone-obstructions.md). Valid also in mixed characteristic; not independently audited or owner-checked.

Dependencies: none.

### 30. Bounded fiber self-Ext under obstructed coefficient coupling

Status: proved/agent

Statement: Let B be commutative Artinian local over k, finite free over D=k[t]/t², with C=B/tB of residue field k and radical n satisfying n²=0 and r=dim_k n≥2. Let R be a finite free central B-algebra and M a finite R-module free over B. Put R₀=R/tR, M₀=M/tM, G=R/m_B R and V=M/m_B M. If all positive Ext_R(M,M) vanish, the dimensions of Ext_R₀^i(M₀,M₀) are a constant h for i≥1, and eᵢ=dim_k Ext_G^i(V,V) satisfy eᵢ≤h/(r−1)+(e₀−h/(r−1))/r^i. In particular the fiber self-Ext dimensions are bounded.

Evidence: [Two minimal Hom complexes and rank recurrence](notes/2026-10-27-135743-mixed-syzygy-extensions-and-obstructed-coefficient-lifts.md). Constructed by /root; not independently audited or owner-checked.

Dependencies: none.

### 31. Isotypic bounded fibers retain self-extensions under all coefficient lifts

Status: proved/agent

Statement: Let G be the twelve-dimensional Jørgensen–Şega algebra with parameter α of infinite multiplicative order, U_a=coker([[x₁,a x₃],[x₄,x₂]]) for a∈α^Z in column convention, and B any split commutative local Artinian k-algebra. If an R=G⊗_k B-module M is B-free with M/m_B M≅U_a^r, r≥1, then Ext_R^n(M,M)≅B^(8r²) for n≥2. Moreover Ext_R¹(M,M)=coker(d:B^(r²)→B^(9r²)) for a minimal B-linear map with a unimodular kernel vector; its length is at least (8r²+1)length B and its minimal number of B-generators is 9r². For r=1 it is B⁹.

Evidence: [All-parameter cross-Ext calculation and graded lifting argument](notes/2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md). Constructed by /root/canonical_engineering and /root; not independently audited or owner-checked.

Dependencies: none.

### 32. Scalar Koszul summands cannot improve rigidity within the vanishing window

Status: proved/agent

Statement: Let R be commutative Artinian local Gorenstein, M a nonzero indecomposable projective-free finite module, E=stableEnd_R(M), and x₁,…,xᵣ∈rad R. Put I=∑xᵢE and q=dim_(E/rad E)(I/(rad E)I). Choose q of the scalars minimally generating I. If Ext_R^j(M,M)=0 for 1≤j≤q, their Koszul tensor N_q is indecomposable with residue endomorphism division ring E/rad E, and the full Koszul tensor is ⊕_(j=0)^(r−q)N_q[j]^(binom(r−q,j)). If q>0 each of its nonprojective indecomposable summands has nonzero first self-Ext; if q=0 they are shifts of M. No coefficient field is required.

Evidence: [Minimal central Koszul complex and dg truncation](notes/2026-10-27-142129-summands-of-scalar-koszul-constructions.md). Constructed by /root/structural_route; not independently audited or owner-checked.

Dependencies: 29.

### 33. Finite exceptional diagrams retain a nonzero constant self-Ext tail

Status: proved/agent

Statement: Let G and U_s be the Jørgensen–Şega algebra and modules of claim 31, let B be any split commutative local Artinian k-algebra with m_B³=0, and let M≠0 be B-free over R=G⊗_k B with fiber ⊕_s U_s^(r_s) of finite index spread D. If its first-order deformation class uses only the exceptional classes A_s∈Ext_G¹(U_s,U_(s+1)) of internal degree −1 and B_s∈Ext_G¹(U_s,U_(s+2)) of internal degree +1, then dim_k Ext_R^n(M,M) is a positive constant for all n≥D+3. Arbitrary second-order deformation classes are allowed. Ring multiplication is the fixed tensor product.

Evidence: [Finite homological transfer and the bounded scalar complex](notes/2026-10-27-142810-exceptional-diagrams-and-surviving-self-ext-tails.md). Constructed by /root/dg_realization using /root/canonical_engineering's cross-Ext calculation; not independently audited or owner-checked.

Dependencies: none.

### 34. Diagonal self-Ext vanishing gives graded Koszul indecomposability

Status: proved/agent

Statement: Let R be a finite-dimensional positively graded commutative local Gorenstein k-algebra, M a graded module with local ordinary stable endomorphism ring E, and x₁,…,x_q homogeneous linear scalars minimally generating their image ideal in E. If Ext_R^p(M,M)_(−p)=0 for 1≤p≤q, then K_R(x₁,…,x_q)⊗_R M has local degree-zero graded stable endomorphism ring and is indecomposable in the graded stable category. If k is algebraically closed, its ordinary stable endomorphism ring is also local. The Koszul exterior-degree-j term has cohomological shift [j] and internal shift (−j), where M(d)_a=M_(a+d).

Evidence: [Graded truncation surjection and finite diagonal window](notes/2026-10-27-142810-graded-diagonal-and-koszul-summands.md). Constructed by /root/structural_route with /root's surjectivity observation and /root/dg_realization's ordinary-locality transfer; not independently audited or owner-checked.

Dependencies: none.

### 35. Graded flat extensions preserve the last nonzero Ext degree

Status: proved/agent

Statement: Let B be a commutative local Artinian k-algebra with residue field k, and R a finite B-free nonnegatively graded commutative algebra with R₀=B. Put G=R/m_B R. For finite graded B-free R-modules M,N, sup Ext_R^*(M,N)=sup Ext_G^*(M/m_B M,N/m_B N), also separately in every internal degree; the value may be infinite or the empty supremum. For ordinary B-free M with Ext_R¹(M,M)=0, the ordinary equalities hold for N=M and N=R. Consequently G satisfies ARC if and only if every B-free R-module satisfying all positive ARC vanishings is R-free. No Gorenstein assumption is needed.

Evidence: [Finite bar strands, rigidity, field descent and module lifting](notes/2026-10-27-144638-graded-flat-descent-of-arc.md). Constructed by /root and /root/dg_realization; not independently audited or owner-checked.

Dependencies: none.

### 36. Extreme weights detect every mixed JS lift

Status: proved/agent

Statement: Let B,R,G be as in claim 35, with G the Jørgensen–Şega algebra of claim 31 and parameter α of infinite order. Let M be graded and B-free with fiber ⊕_(ℓ=1)^r U_(α^(s_ℓ))(d_ℓ), r>0, where the shift d multiplies Hilbert series by t^d. Put D=max s_ℓ−min s_ℓ, W=max d_ℓ−min d_ℓ, and let r₊,r₋ count the maximal and minimal shifts. For every n≥D+2, the internal-degree 1−n+W part of Ext_R^n(M,M) has exactly 8r₊r₋ minimal B-generators. For an ordinary B-free lift of this ungraded fiber, either Ext_R¹(M,M)≠0 or dim_k Ext_R^n(M,M)≥8 for every n≥D+2.

Evidence: [Last free term and the explicit cross-Ext weights](notes/2026-10-27-144638-extreme-weights-for-all-mixed-fiber-lifts.md). Constructed by /root/dg_realization with /root's strand argument; not independently audited or owner-checked.

Dependencies: 35.

### 37. Cube-zero ring coupling preserves the isotypic JS obstruction

Status: proved/agent

Statement: Let k have characteristic zero, let B be split commutative local Artinian over k with m_B³=0, and let R be a finite flat commutative B-algebra with fiber the Jørgensen–Şega algebra G₂. If a B-free R-module M has fiber U_(2^s)^r for an integer s and r≥1, then Ext_R^n(M,M)≠0 for every n≥3. If m_B²≠0 its dimension is at least 8r²(dim_k m_B−1); if m_B²=0 it is B-free of rank 8r² in those degrees. No grading on R is assumed.

Evidence: [Complete negative pair tangents and the minimal-Hom consequence](notes/2026-10-27-145124-coupled-ring-tangents-and-cube-zero-coefficients.md); [conormal certificate](../../results/commutative-auslander-reiten/js-residual-conormal.md); [polynomial-minor certificate](../../results/commutative-auslander-reiten/js-coupled-module-tangent.md). Constructed by /root, /root/structural_route and /root/canonical_engineering; not independently audited or owner-checked.

Dependencies: none.

### 38. Stable coefficient actions survive adjoining free summands

Status: proved/agent

Statement: For the coefficient algebra B and module L of claim 27, stableEnd_B(L)≅k⋉k⁸ with square-zero radical, and the scalar map induces an injection B/m_B²→stableEnd_B(L). For p≥0 and q>0, stableEnd_B(B^p⊕L^q)≅M_q(k⋉k⁸), and its positive B-self-Ext groups are M_q(Ext_B^n(L,L)). No conclusion about self-Ext over an additional coefficient algebra R is implicit in these identities.

Evidence: [Maps to free modules and the projective-factor ideal](notes/2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md). Constructed by /root/dg_realization; not independently audited or owner-checked.

Dependencies: none.

### 39. Eventual Ext descends without coefficient freeness

Status: proved/agent

Statement: Let B be a commutative local Artinian k-algebra with residue field k, and R a finite B-free nonnegatively graded commutative algebra with R₀=B. For any finite graded R-modules M,N, eventual vanishing of Ext_R^n(M,N) implies eventual vanishing of Ext_B^n(M,N). No coefficient freeness is required. For an ordinary rigid R-module M the implication also holds for self-Ext, by gradability after field extension. This asserts eventual vanishing, not degreewise vanishing.

Evidence: [Bounded columns and the extreme unbounded internal degree](notes/2026-10-27-151045-eventual-ext-descent-without-coefficient-freeness.md). Constructed by /root; not independently audited or owner-checked.

Dependencies: none.

### 40. All-module ARC reduces to the fiber over graded short coefficients

Status: proved/agent

Statement: Let B be a commutative local Artinian k-algebra with residue field k and m_B³=0. Let R be a finite B-free nonnegatively graded commutative algebra with R₀=B and Gorenstein fiber G=R/m_B R. Then R satisfies ARC if and only if G does, for all finite modules. Neither B nor R is assumed Gorenstein. In particular the tensor product of the eight-dimensional JS coefficient ring with G₁₂ satisfies ARC at the inherited status of the project theorem for its fiber.

Evidence: [Relative Frobenius comparison, coefficient freeness and the exact HSV source](notes/2026-10-27-151332-all-module-arc-over-graded-short-coefficients.md). Constructed by /root with /root/structural_route's source check; not independently audited or owner-checked.

Dependencies: 35, 39; classical-conjecture-campaign:85 for the G₁₂ specialization.

### 41. Mixed positive coefficient syzygies remain free plus two-layer modules

Status: proved/agent

Statement: For the coefficient B and L=L_α of claim 27, put L_s=coker([[v,y],[α^s x,z]]) for s≥1 and let W be the graded degree-zero extension closure of their normalized Hilbert-(2,6) modules. Every ordinary n-factor extension of the L_s is B^(2f)⊕W₀ with W₀∈W of filtration length n−2f. Its additive closure is exactly {B^p⊕W₀:p≥0,W₀∈W}. For W₀,V₀∈W of positive filtration lengths h,l, dim_k Ext_B^i(W₀,V₀)≥8hl for every i≥1.

Evidence: [Mixed extension classification, summand extraction and linear resolutions](notes/2026-10-27-151138-mixed-coefficient-extension-closure.md). Constructed by /root/structural_route; not independently audited or owner-checked.

Dependencies: none.

### 42. One free and one nonreflexive coefficient summand cannot be rigid

Status: proved/agent

Statement: For B,L as in claim 27 and any finite free commutative B-algebra R, every R-module N with N_B≅B⊕L has Ext_R¹(N,N)≠0. No grading or Frobenius hypothesis is required. More generally, on a local component with N_B≅B^p⊕L, if the L-top has a nonzero image in N/m_R N then dim_k Ext_R¹(N,N)≥2. A rigid such action must generate the entire L-top from the free coefficient part and satisfy 2≤dim_k(N/m_R N)≤p. At p=2, two independent top maps from the free part to L force all return maps to be socle-valued and all L-block curvature terms GF to vanish; free-block products FG may survive.

Evidence: [Natural reflexivity kernel, coefficient tangents and the cyclic alternative](notes/2026-10-27-151302-nongraded-first-mixed-coefficient-obstruction.md); [the two-free-summand boundary](notes/2026-10-27-152514-two-free-summands-and-independent-top-directions.md). Constructed by /root/dg_realization and /root/structural_route respectively; not independently audited or owner-checked.

Dependencies: 38.

### 43. Total grading restricts mixed coefficient multiplicities

Status: proved/agent

Statement: Let B,L be the standard graded coefficient ring and module of claim 27. Let R be a finite-dimensional nonnegatively graded commutative B-algebra extending that grading, with H_R=(1+t)²(1+3t)(1+4t+t²). If a nonzero ordinary R-module M restricts to B^p⊕L^q and has all positive self-Ext zero, then after algebraic closure and grading, H_M=(1+3t)((1+t)P+2Q), where P,Q have nonnegative integer Laurent coefficients and P(1)=p,Q(1)=q. Necessarily (1+t)P+2Q=(1+t)(1+4t+t²)S for an integer Laurent polynomial S that is not a monomial, and H_End(M)=t(1+3t)(1+4t+t²)SS(t⁻¹). In particular q is even and p+q is divisible by six. The nonsplit ring B⊗_D R_A of claim 44 has this Hilbert series.

Evidence: [Homogeneous coefficient decomposition and reciprocal Euler factors](notes/2026-10-27-152543-total-grading-screen-for-mixed-coefficients.md). Constructed by /root; not independently audited or owner-checked.

Dependencies: 12.

### 44. Nonsplit products retain a nonflat coefficient complex

Status: proved/agent

Statement: For the explicit 24-dimensional A-direction JS deformation R_A over D=Q[ε]/ε² and U=coker D(1) at α=2, Yoneda multiplication Ext¹(U,U)₀⊗Ext¹(U,U)₀→Ext²(U,U)₀ is surjective. Ext¹(U,U)≅D⁸⊕Q, with torsion class C6. As a D-complex, RHom_(R_A)(U,U) is homotopy equivalent to D¹⁶ in degree zero, D⁸ in each positive degree, and [D —ε→ D] in degrees zero and one. This is not a multiplicative splitting. For B=B₈ with ε↦v_B and any finite B-module N, the induced module U⊗_D N over R_A⊗_D B has derived self-Hom represented by the tensor of this complex with RHom_B(N,N).

Evidence: [Corrected products, torsion homotopy, weighted-equation transport and the nonflat cone](notes/2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md); [exact rational native certificate](../../results/commutative-auslander-reiten/js-nonsplit-c-products.md). Constructed by /root/canonical_engineering and /root/dg_realization; not independently audited or owner-checked.

Dependencies: none.

### 45. Cone corrections integrate two-sided and adjacent coefficient couplings

Status: proved/agent

Statement: Over R=R_A⊗_D B₂, let Z,W be the original corrected cone and τ=C6 on the tensor resolution of U⊗_D(B₂^p⊕L₂^q). For any free/nonfree cross map T supported in coefficient-resolution degree zero, sZ+s²W+rτ⊗T is an exact Maurer–Cartan polynomial, giving a flat ordinary family with Ext_R^{>0}(M,R)=0 and minimal ranks β_n=2p+4q(n+1). A second cone correction is strictly compatible with every negative adjacent free-to-L₂ comparison. Its pure target restricts to Filt(L₂) at every scalar parameter. The resulting two-node adjacent family has positive regular-target Ext zero; every nonzero-parameter specialization is absolutely indecomposable, and every direct summand of every specialization satisfies ARC. The pure-target coefficient obstruction does not apply to arbitrary further actions on its mixed restriction B¹²⊕N_s.

Evidence: [Two-sided coupling](notes/2026-10-27-162644-two-sided-torsion-couplings.md); [corrected adjacent cone](notes/2026-10-27-180647-corrected-cones-and-adjacent-comparisons.md); [coefficient structure](notes/2026-10-27-184241-coefficient-structure-of-the-corrected-cone.md); [first Ext certificate](../../results/commutative-auslander-reiten/js-adjacent-corrected-cone.md); [absolute indecomposability](../../results/commutative-auslander-reiten/js-adjacent-top-end.md). Constructed by /root, /root/dg_realization and /root/canonical_engineering; not independently audited or owner-checked. Claim 46 excludes the first construction. The second changes coefficient-resolution degree, so its exclusion requires the separate evidence cited here.

Dependencies: 27, 44, 49.

### 46. All positive filtered mixed constructions retain first self-Ext

Status: proved/agent

Statement: Work over a characteristic-zero field and put R=R_A⊗_D B₂. For M₀=U⊗_D(B₂^p⊕L₂^q), p+q>0, every filtered algebra/module pair with this associated graded pair and strictly weight-raising corrections has dim Ext¹≥43p²+90pq+227q²+1 with all coefficient generators in degree zero. Giving the free coefficient generators degree −θ, with rational 0<θ<1, instead gives 43p²+44pq+227q²+1. More generally, replace U by any rank-r matrix seed E(J,K) of claim 48 and use this shifted filtration: every such pair has dim Ext¹≥r²(19p²+44pq+227q²)+1. For r=2, J=E₁₂,K=0 the sharper bound is 150p²+184pq+910q²+1. Simultaneous filtered ring changes and arbitrary positive higher cross corrections are included; arbitrary other associated graded modules or nonpositive corrections are not.

Evidence: [Original seed and shifted bound](notes/2026-10-27-162644-positive-filtered-mixed-obstruction.md); [all-size matrix-seed bound](notes/2026-10-27-171617-uniform-matrix-seed-mixed-obstruction.md). Constructed by /root, /root/structural_route and /root/canonical_engineering, with /root/dg_realization tensor inputs; not independently audited or owner-checked.

Dependencies: 44, 48.

### 47. An indecomposable exact linear part determines a gradable module

Status: proved/agent

Statement: Let R be a fixed finite standard graded algebra with R₀=k. If a finite module M is gradable and the linear part of its minimal resolution is exact in positive degrees and resolves an indecomposable module N, then M≅N up to grading shift. If N is absolutely indecomposable, generated in degree zero and has maximum degree smaller than R, no ordinary module with that exact linear part can have all positive self-Ext zero. Over the 96-dimensional ring of claim 44, this excludes the modules with exact linear parts given by absolutely indecomposable degree-zero extensions 0→(U⊗_D L)^q→E→(U⊗_D B)^p→0; such extension data are representations of an eighteen-arrow quiver and include explicit seeds of dimension 192n for every n≥1.

Evidence: [Offset strands, gradability, width and matrix extension data](notes/2026-10-27-162846-exact-linear-parts-and-extension-seeds.md). Constructed by /root and /root/structural_route; not independently audited or owner-checked.

Dependencies: 12, 44.

### 48. Arbitrary matrix perturbations give exact seeds and flat coefficient lifts

Status: proved/agent

Statement: Let R_A and U be as in claim 44 over a characteristic-zero field. For every pair of r×r matrices J,K, with no commutativity or nilpotence assumption, the matrices D_n⊗I_r+(-1)^(n−1)(diag(t,0)⊗J+diag(0,t)⊗K) form an exact doubly infinite complex with exact dual. Their cokernel E(J,K) is D-free of rank 12r with Hilbert series r(2+10t+10t²+2t³). The ring/module pair lifts flatly through every k[ε]/ε^N using the same presentations. Degree-zero Hom between two seeds is exactly their simultaneous-intertwiner space. The generic seed and the pairs (E₁₂,0) at r=2 and (E₁₂,E₂₃) at r=3 give ordinary indecomposables. For the fiber over ε=0, writing d for the simultaneous-centralizer dimension, the graded End profile is d+12r²t+4r²t², first self-Ext is 8r²+d in weight zero, and n-th self-Ext is 8r² in weight 1−n for every n≥2.

Evidence: [All-matrix normal form and exact resolution](notes/2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md); [polynomial ring lift and Bockstein complex](notes/2026-10-27-171617-polynomial-matrix-lifts-and-bocksteins.md); [intertwiners and indecomposability](notes/2026-10-27-162846-degree-zero-matrix-seeds.md); [finite r=2 certificate](../../results/commutative-auslander-reiten/js-c3-matrix-seed.md). Constructed by /root and the three named agents, with specific provenance in the notes; not independently audited or owner-checked. Claim 46 excludes the specified positive filtered mixed constructions.

Dependencies: 44.

### 49. Coefficient-compatible adjacent ladders and their summands satisfy ARC

Status: proved/agent

Statement: Over R=R_A⊗_D B₂, take a finite triangular total complex with diagonal terms P_s⊗_D Q_s, where P_s resolve D-free adjacent matrix seeds with bounded projective ranks over the fiber G₁₂, and Q_s resolve coefficients in add(B₂⊕L₂). Suppose its perturbation lowers only the P degree by one, preserves the Q degree, satisfies the complex equations, and lifts through every common first-order deformation of L₂. Then every R-direct summand of its degree-zero module satisfying ARC vanishing is projective. Any summand whose B₂-restriction contains L₂ has first self-Ext dimension at least nine. This includes finite adjacent diagrams whose comparison products vanish through J²=0 and whose coefficient maps are scalar matrices on L₂, maps between free coefficients, or maps between a free coefficient and L₂. There is no diagram-size bound.

Evidence: [All-degree adjacent resolution, coefficient deformation lifts, idempotent compression and bounded projective ranks](notes/2026-10-27-172925-adjacent-ladders-and-summand-obstructions.md). Constructed by /root and /root/dg_realization; not independently audited or owner-checked. The general bounded-resolution ARC lemma used for B-free summands is proved there without a self-injectivity assumption.

Dependencies: 27, 48.

### 50. A quartic action obstructs one coefficient direction and commuting extensions retain the others

Status: proved/agent

Statement: For B,L of claim 27 at α=2 over k=Q(μ), where 2μ⁴+3μ−2=0, there is an explicit rank-four monogenic commutative Frobenius B-algebra R₁ and action on N=B⊕L whose restriction map Ext_R₁¹(N,N)→Ext_B¹(N,N) has an eight-dimensional image omitting the central L-parameter class η. Every individual coefficient endomorphism lifts along η, but the full action does not. For every commutative B-algebra S under R₁ and every S-action extending this specified action, the restriction image is exactly the same eight-dimensional subspace. Thus dim_k Ext_S¹(N,N)≥8. No finiteness or freeness condition on S is needed. The R₁-action also has a nonzero self-extension with fixed coefficient module.

Evidence: [Full lifting obstruction and surviving relative action](notes/2026-10-27-180537-ramified-action-and-coefficient-obstruction.md); [full centralizer and deformation transport through every commuting action](notes/2026-10-27-182119-commuting-actions-and-the-quartic-obstruction.md); [native restriction-map certificate](../../results/commutative-auslander-reiten/js-full-end-ramification.md). Constructed by /root/structural_route and /root/canonical_engineering; not independently audited or owner-checked.

Dependencies: 27, 38.

### 51. Monogenic extensions retain at least the invariant coefficient first Ext

Status: proved/agent

Statement: Let B be a finite-dimensional k-algebra, g(t) a central monic polynomial of positive degree, R=B[t]/(g) with t central, and M a finite R-module with t-action T. Then dim_k Ext_R¹(M,M)≥dim_k ker(T_*−T^*:Ext_B¹(M,M)→Ext_B¹(M,M)), without B-flatness of M. For the coefficient B,L of claim 27 and M_B≅B^p⊕L^q, the bound is 9 dim_k Cent(C)≥9q, where C is the q×q scalar quotient of the L-block of T. All free/nonfree cross maps and all monic coefficient choices are allowed. If B and R are local with residue field k, Ext_R¹(M,M)=0 forces Ext_B¹(M,M)=0; consequently rigidity descends through every finite tower of such central monogenic extensions.

Evidence: [Exact relative periodic resolution, ordinary Ext comparison and dimension identity](notes/2026-10-27-182159-monogenic-extensions-and-first-ext.md); [nilpotent generator and tower consequence](notes/2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md). Constructed by /root and /root/dg_realization; not independently audited or owner-checked.

Dependencies: 27, 38.

### 52. Square-zero extensions with mixed kernels have no regular-orthogonal nonfree modules

Status: proved/agent

Statement: Let (A,m,k) be any commutative Artinian local ring, let V be finite with m²V=0 and length_A(mV)>dim_k(V/mV), and let p≥1. For every commutative Artinian square-zero extension 0→J→R→A→0 with J≅A^p⊕V as A-modules, every finite module M with Ext_R^n(M,R)=0 for all sufficiently large n is free. No ring section, coefficient-field, grading, reflexivity or self-Ext hypothesis is required. In particular this holds for B⋉(B^p⊕L^q), p,q≥1, and with L^q replaced by any normalized nonzero filtered L-module from claim 27.

Evidence: [Exact Ext recurrence and decreasing minimal free ranks](notes/2026-10-27-184241-nonflat-idealizations-and-regular-ext.md). Constructed by /root/structural_route, with /root proposing the general V and nonsplit formulations; not independently audited or owner-checked.

Dependencies: none.

### 53. A dualized derived quotient detects the full commutative ARC conditions

Status: proved/agent

Statement: Let A be finite-dimensional over k, e an idempotent, R=eAe commutative, N=Ae=R⊕M as a right R-module, Q=A/^L AeA, and C=Q⊗_A^L DA with D=Hom_k(−,k). Then H⁰(C)=D ker λ, H⁻¹(C)=D coker λ for λ:A→End_R(N), and H^{−n−1}(C)=D Ext_R^n(N,N) for n≥1. Thus H⁰(Q)≠0 and C≃0 are equivalent to λ being an isomorphism and M being a commutative ARC counterexample. No Gorenstein assumption is needed. Such an A has infinite left self-injective dimension and DA does not generate the derived category of left A-modules; Q is not perfect as a right A-module. Tensoring (A,e) with a nonzero ordinary finite-dimensional algebra cannot remove a nonzero C.

Evidence: [Oriented quotient triangle, injective generation, tensor persistence and conditional replacement criterion](notes/2026-10-27-185050-nakayama-bimodule-and-commutative-corners.md). Constructed by /root/dg_realization and /root, using the precisely identified Booth derived-quotient triangle; not independently audited or owner-checked. This is an equivalent-strength interface, not a realization. The separate Rickard consequence for big finitistic dimension has its explicit source and side conventions in the note.

Dependencies: none.

### 54. Minimal exact zero divisors force self-Ext for a different coefficient input

Status: proved/agent

Statement: Let (S,n) be a commutative Artinian local algebra with an exact pair ell,h∈n∖n². If finite modules M,Y have minimal generators m,y with ell·m=ell·y=h·y=0, then Tor_i^S(M,Y)≠0 for every i≥0. For B=B₂ of claim 27, ell=v+x−z and h=−6v+2x−y−6z form such a pair; C=B/(ell) is totally reflexive with layers (1,3), outside the fixed L-normalization. If S is any finite free commutative local B-algebra where ell,h remain minimal, every nonzero M with M_B≅C^a has Ext_S^i(M,M)≠0 for every i>0. Nonzero first self-Ext persists after any finite local central-monogenic tower over S with unchanged residue field.

Evidence: [Exact pair, minimal-generator Tor cycles, socle argument and monogenic-tower consequence](notes/2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md). Constructed by /root/structural_route and /root, adapting the precisely identified Bergh–Celikbas–Jorgensen proof; not independently audited or owner-checked. The note retains the transgression needed outside this scope.

Dependencies: 51.

### 55. Regular-orthogonal coefficient modules and their initial Betti gap

Status: proved/agent

Statement: For B=B₂ over Q, every finite nonfree N with Ext_B^{>0}(N,B)=0 has β_i=u for i≥1 and radical layers (t,4t−u,3(t−u)), where t=β₀ and u=β₁. If N is projective-free, it is gradable with H_N(z)=u(1+3z)+d z⁻¹H_B(z), d=t−u, and every B-endomorphism preserves its descending degree filtration. Such N are exactly the cokernels of minimal left add(B)-approximations of torsionless regular-orthogonal K with normalized layers (u,3u); their gap is d=dim_Q((K*)₂/m_B(K*)₁), with top K in degree zero. The zero-defect class contains the positive JS and linear exact-pair seeds and is closed under normalized degree-zero extensions, ordinary surjection kernels and summands. The specified invertible linear matrix chart with central z coefficient also cannot produce an isolated first dual defect, in any matrix size. Claim 62 realizes a positive gap over Q and after transcendental field extension.

Evidence: [Layer count and precise Ringel–Zhang input](notes/2026-10-27-185816-exact-zero-divisors-and-coefficient-coupling.md); [approximation equivalence, gradability and closure](notes/2026-10-27-193343-initial-betti-gap-and-quadratic-dual-generators.md); [exact chart hypotheses, two-sided recurrence and endomorphism grading](notes/2026-10-27-200203-central-coefficient-matrix-charts.md). Constructed by /root/structural_route and /root; not independently audited or owner-checked. Normalized means a two-layer grading, not the fixed L three-arrow condition.

Dependencies: none.

### 56. Ordinary epimorphic commutative targets of the recorded corners satisfy ARC

Status: proved/agent

Statement: Every ring epimorphism from a finite-dimensional k-algebra to a finite-dimensional commutative k-algebra is surjective. For the rational indexed triangular corner Λ and symmetric corner Σ=Λ⋉DΛ specified in the evidence, every such commutative target has radical cube zero and therefore satisfies ARC. This includes every finite chain of ordinary ring epimorphisms ending in a commutative algebra. Thus no homological-epimorphism replacement of these starting corners can retain a nonprojective commutative ARC witness; different starting corners and non-epimorphic or dg operations are outside the assertion.

Evidence: [Epimorphism lemma, complete abelianizations and short-ring consequence](notes/2026-10-27-190441-ordinary-commutative-corner-quotients.md). Constructed by /root and /root/dg_realization, retaining the indexed witness's existing constructing provenance and the recorded Huneke–Şega–Vraciu literature theorem; not independently audited or owner-checked.

Dependencies: none.

### 57. Coefficient duality and mixed exact-pair actions

Status: proved/agent

Statement: Let R be a finite free commutative algebra over a commutative Artinian B. For finite R-modules M,N whose B-restrictions are totally reflexive, B-duality X*=Hom_B(X,B) gives Ext_R^n(M,N)≅Ext_R^n(N*,M*) for every n≥0, without a relative Frobenius hypothesis. For B=B₂ and C=B/(ell) of claim 54, every action on B⊕C has nonzero first self-Ext. Every action on B²⊕C containing the operator e₂↦c₀↦h e₁↦0 has first self-Ext dimension at least three, under arbitrary additional commuting generators. Here e₁,e₂,c₀ generate the displayed summands and ell,h are the exact pair of claim 54. For local R and M_B≅B^p⊕C^q, q>0, every positive self-Ext is nonzero if the pair remains minimal and the C-top survives in both top_R M and top_R M*. Pair minimality excludes all p=1, q>0 actions.

Evidence: [Duality, full action algebra, cyclic cases and two-top criterion](notes/2026-10-27-192953-mixed-exact-pair-actions.md); [full chain centralizer and three independent extensions](notes/2026-10-27-200203-mixed-chain-action-self-extensions.md). Constructed by /root/canonical_engineering, with /root supplying the all-degree duality extension; not independently audited or owner-checked. Arbitrary corrections to the specified chain operator are outside the latter theorem.

Dependencies: 54.

### 58. Central enlargement and compression cannot commutativize the recorded corners

Status: proved/agent

Statement: For the recorded rational triangular corner Λ and its symmetric trivial extension Σ, Z(Λ)=Q and rad Z(Σ) has square zero. If C is any unital Q-subalgebra of either center, D is any nonzero finite commutative C-algebra, n≥1 and p is a nonzero idempotent of M_n(Λ⊗_C D) or M_n(Σ⊗_C D), respectively, then the corner cut out by p is noncommutative. Thus central scalar extension, matrix enlargement and arbitrary idempotent compression cannot supply a commutative corner from these inputs. Subsequent quotients and noncentral or dg operations are outside this statement.

Evidence: [Free connecting-bimodule summand, centers and primitive corners](notes/2026-10-27-192953-central-enlargement-and-corner-compression.md). Constructed by /root/dg_realization using the recorded indexed witness; not independently audited or owner-checked.

Dependencies: none.

### 59. Artinian monomial quotients over any field satisfy ARC

Status: proved/agent

Statement: If k is any field and I is a proper monomial ideal of k[x₁,…,xₑ] with Artinian quotient R, then R satisfies ARC for every finite R-module. There is no grading hypothesis on the module or bound on the number of variables, exponents or ring length. This includes the primitive-corner quotient R₂₀ in the evidence. Arbitrary binomial quotients, deformations and mixed-characteristic rings are outside the assertion.

Evidence: [Free polarization, completed codimension-one geometry and regular-sequence descent](notes/2026-10-27-195914-artinian-monomial-quotients-and-polarization.md), constructed by /root; [R₂₀ and the earlier quadratic case](notes/2026-10-27-194223-primitive-quotient-polarization-and-derived-correction.md), constructed by /root/dg_realization from /root's proposal. Not independently audited or owner-checked; no novelty claim is made.

Dependencies: 2, 4.

### 60. Burch rings satisfy ARC

Status: proved/agent

Statement: Every commutative Noetherian local Burch ring satisfies ARC, without a Cohen–Macaulay assumption. If such a ring R is non-Gorenstein, every finite M with Ext_R^i(M,R)=0 for all i>0 is free.

Evidence: [Resolving-generation argument and unrestricted source scope](notes/2026-10-27-222244-burch-rings-without-a-cm-restriction.md), constructed by /root from Dao–Kobayashi–Takahashi; not independently audited or owner-checked, and not claimed novel. The [Cohen–Macaulay special case](notes/2026-10-27-200322-burch-truncations-and-ext-freeness.md) remains a matched `proved/literature` result of Holanda–Miranda-Neto, arXiv:2212.05521v1, source lines 758–768.

Dependencies: none.

### 61. A matrix correction cancels all Tor through a commutative quotient

Status: proved/agent

Statement: Let k=Q, n>m≥2, A=k⟨x,y,z⟩/(z central, zⁿ,x²,y²,xy+yx−zᵐ), Ahat=A⋉DA and N=min(n,2m). Its abelianization is R=k[x,y,z,t]/(x²,y²,2xy−zᵐ,zᴺ,t²,tx,ty), of length N+3m. For c≠0 and 1≤r<m, the matrix D=[[y−cx,zʳ],[czᵐ⁻ʳ,−y+cx]] gives a complete rank-two A-resolution and an induced Ahat-module W. If n≥2m, Tor_i^Ahat(R,W)=0 for all i>0, and R⊗_Ahat W is nonfree, totally reflexive and one-periodic. If m<n<2m, these Tor groups are (k[z]/zᵈ)², with d=min(2m−n,r,m−r,n−m). Every displayed R satisfies ARC; in the truncated range, two consecutive regular-target Ext vanishings beginning in degree ≥3 force freeness.

Evidence: [Clifford deformation, symmetric extension, abelianization and exact matrix correction](notes/2026-10-27-200322-clifford-curvature-and-tor-correction.md), constructed by /root/dg_realization; [Burch identification and finite Ext criterion](notes/2026-10-27-200322-burch-truncations-and-ext-freeness.md), constructed by /root/canonical_engineering from /root's proposed witness. Not independently audited or owner-checked. No preservation of the large noncommutative witness is claimed.

Dependencies: 4, 60.

### 62. A projective-free coefficient module with a positive initial Betti gap

Status: proved/agent

Statement: Over F=Q(ξ), with ξ transcendental, B=B₂⊗_Q F admits an explicit projective-free, absolutely indecomposable module N of dimension 20 with Ext_B^i(N,B)=0 for every i>0, Betti sequence (4,3,3,…), and radical layers (4,13,3). It has a grading with H_N(t)=t⁻¹+7+12t. Its construction gives a torsionless regular-orthogonal normalized module K with layers (3,9) whose B-dual has three linear minimal generators and one additional quadratic generator. These assertions persist under field extensions of F. The same presentation and conclusions also hold over Q at every rational parameter a with v₁₉(a)≤−3, including a=1/6859, and after every field extension of Q. The subsequent coupling claims use the transcendental model unless explicitly stated otherwise.

Evidence: [Explicit presentation, rational recurrence, all-degree Laurent argument and universal extension](notes/2026-10-27-203124-positive-initial-betti-gap.md), constructed by /root/structural_route with /root proposing the augmented presentation; [absolute indecomposability](notes/2026-10-27-203658-initial-gap-endomorphisms-and-actions.md), constructed by /root/canonical_engineering; [scalar-identity verification](../../results/commutative-auslander-reiten/initial-gap-parameter-identities.md); [rational specialization by a 19-adic invariant region](notes/2026-10-28-051808-rational-positive-gap-inputs.md), constructed by /root, with its [exact identity and finite native certificate](../../results/commutative-auslander-reiten/initial-gap-rational-specialization.md). Not independently audited or owner-checked. These inputs do not supply a self-orthogonal module or an ARC counterexample.

Dependencies: none.

### 63. Endomorphisms and commuting actions on the positive-gap input

Status: proved/agent

Statement: For the transcendental N of claim 62, End_B(N) has graded dimensions (5,43,12) in degrees (0,1,2) and is zero otherwise. Its degree-zero part is F·id⊕H with H²=0, dim H=4, and H factoring through the embedded Bf in 0→Bf→N→C→0. The 19-dimensional space Ext_B¹(N,N)₀ is annihilated on both sides by rad End_B(N). For any commuting family, let H_i be its degree-zero radical part and r_i the image in C₀ of its degree-one part applied to f. Then r_i⊗H_j=r_j⊗H_i for all i,j. Thus either all H_i vanish, all r_i vanish, or the pairs (H_i,r_i) are proportional. For every finite free commutative local B-algebra R acting compatibly on this N, Ext_R¹(N,N)≠0, without a size, grading, complete-intersection or Frobenius restriction on R. The assertion concerns the fixed N, not arbitrary powers or extensions of it.

Evidence: [End algebra and action equations](notes/2026-10-27-203658-initial-gap-endomorphisms-and-actions.md), constructed by /root/canonical_engineering with /root's Ext count; [positive actions](notes/2026-10-27-210937-positive-gap-positive-action-extensions.md), by /root and /root/canonical_engineering; [mixed actions](notes/2026-10-27-210937-positive-gap-mixed-action-extensions.md), by /root/structural_route; [no-top actions](notes/2026-10-27-210937-positive-gap-no-top-action-extensions.md), by /root/dg_realization; [completed residual argument](notes/2026-10-28-032813-positive-gap-hyperplane-rank-and-all-couplings.md), by /root using the [exact four-chart polynomial certificate](../../results/commutative-auslander-reiten/initial-gap-hyperplane-ranks.md). Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 62.

### 64. Normal curvature preserves aperiodicity but its commutative targets satisfy ARC

Status: proved/agent

Statement: The normal-curvature family in the evidence, over characteristic-zero k with an infinite-order scalar λ and n>m≥2, has symmetric source algebras Ahat and explicit modules W(r,c), 1≤r<m, c≠0, with aperiodic complete rank-two resolutions. Their commutative quotient R_m(κ), κ=λᵐ/(1+λᵐ), has Tor_i^Ahat(R_m(κ),W(r,c))≅k² for every i>0. For any map between finite sums of these modules and projectives, bounded derived base change of its cone forces that cone and its R-image to be perfect. The target R_m(c)=k[x,y,z,t]/(x²,y²,xz,yz,t²,tx,ty,xy−czᵐ) satisfies ARC for every field k, c≠0 and m≥2, despite being non-Gorenstein and non-Burch. Thus arbitrary modules over these unchanged targets are excluded.

Evidence: [Normal-curvature source, aperiodic resolution and natural comparison on residual Tor](notes/2026-10-27-203541-normal-curvature-and-comparison-cones.md), constructed by /root/dg_realization from /root's proposed family; [independent-factor cover and ARC proof](notes/2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md), constructed by /root and /root/dg_realization. Not independently audited or owner-checked. No transport of the large noncommutative witness is claimed.

Dependencies: 65.

### 65. ARC descends to closed fibers of complete flat deformations

Status: proved/agent

Statement: Let D→S be a flat local map of commutative Noetherian local rings with S complete and closed fiber A. Every finite ARC candidate on A has a finite D-flat S-lift satisfying both vanishings after arbitrary base change on D. Thus ARC(S) implies ARC(A). If S is S₂, a nonfree candidate remains nonfree in the local fiber at some prime of S of height at most one. For S finite flat over complete local S₂ base D, ARC of all height-at-most-one fiber factors implies ARC(A), and also ARC(S) if D is regular in codimension one.

Evidence: [Resolution lifting over singular bases and fiberwise detection](notes/2026-12-06-001910-flat-deformations-over-singular-bases.md), constructed by /root. [Regular-base theorem and source checks](notes/2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md). Independent audit and owner check deferred.

Dependencies: 2, 4.

### 66. Finite-colength subrings with a two-degree freeness criterion

Status: proved/agent

Statement: Let (S,n,k) be a complete equicharacteristic Noetherian local ring with a chosen coefficient field and depth S>0. Let I be n-primary with dim_k(S/I)≥3 and n²≠nI; in particular I⊂n² suffices. Then R=k+I is complete Noetherian local of dimension dim S and depth one. For every finite R-module M, Ext_R³(M,R)=0 implies pd_R M≤1; hence Ext_R¹(M,R)=Ext_R³(M,R)=0 implies freeness. Infinite projective dimension forces Ext_R^j(M,R)≠0 for every j≥3. Both R and every quotient by an R-regular sequence satisfy ARC.

Evidence: [Second-syzygy action and unliftable maps to S/R](notes/2026-10-27-214701-finite-colength-subrings-and-ext-freeness.md); [linear conductor generators and the sharper ideal criterion](notes/2026-10-27-220046-linear-conductors-and-the-residual-reduction.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. The first note also preserves the no-small-CM property under these subrings in dimension at least two and applies the result conditionally to the reported OpenAI example.

Dependencies: 4.

### 67. Finite-quotient gluing gives long self-Ext gaps with early regular Ext

Status: proved/agent

Statement: Let (S,n) be complete commutative Noetherian local of depth t≥2, I a proper n-primary ideal, T=S/I, and R=S×_T S. Then R is complete Noetherian local of dimension dim S and depth one. For the branch module A=S through either projection, Ext_R^i(A,A)=0 for 1≤i≤t and Ext_R^{t+1}(A,A)≅Hom_S(I,Ext_S^t(T,S))≠0. Also Ext_R¹(A,R)=0 and Hom_S(I,T) injects nontrivially into Ext_R²(A,R); this injection is an isomorphism if t≥3. Mixed characteristic is allowed. Existence of a nonzero finite maximal Cohen–Macaulay module is equivalent for R and S.

Evidence: [Branch resolutions, change-of-rings spectral sequences and the connecting class](notes/2026-10-27-221010-gluing-over-finite-quotients-and-branch-ext.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. The result excludes the branch modules as witnesses, not all modules over the gluing.

Dependencies: none.

### 68. Arbitrary finite free covers along Burch ideals satisfy ARC

Status: proved/agent

Statement: Let (S,n) be any commutative Noetherian local ring of positive depth and I an ideal with n(I:n)≠nI. For every finite free commutative S-algebra C of rank at least two, R=S+IC⊂C is Noetherian local, has dimension dim S and depth one, and satisfies ARC for every finite module. It is complete if S is complete. This includes arbitrary quadratic covers, m-fold gluings over S/I, and every I=n^q with q≥1. No presentation condition on C is imposed; mixed characteristic and non-Cohen–Macaulay S are allowed.

Evidence: [Regular Burch witness and the syzygy freeness test](notes/2026-10-27-222244-quadratic-covers-along-burch-ideals.md); [arbitrary finite free covering algebras](notes/2026-10-28-030641-burch-covers-and-powers-of-regular-conductors.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. The Burch condition is imposed on I in S, not on S as a ring.

Dependencies: 4.

### 69. All free-plus-conductor coefficient couplings satisfy a two-Ext freeness test

Status: proved/agent

Statement: Let (S,n) be any commutative Noetherian local ring and I a proper ideal containing an S-regular sequence of length two. Put R=S×_{S/I}S and embed S diagonally. For any finite R-module M whose S-restriction is S^p⊕I^q, with p,q≥0, Ext_R¹(M,R)=Ext_R²(M,R)=0 forces p=q and M≅R^q. The R-action is arbitrary. There is no bound on the multiplicities and no primary, Burch, completeness or characteristic assumption.

Evidence: [Free hull, arbitrary idempotent action and the two branch Ext blocks](notes/2026-10-27-224123-all-couplings-of-free-and-conductor-coefficients.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. Nonsplit coefficient modules outside the displayed S-module class remain outside the theorem.

Dependencies: none.

### 70. Quadratic actions are polynomial endomorphisms of a double dual

Status: proved/agent

Statement: Let S be commutative Noetherian local, I a proper ideal containing an S-regular sequence of length two, α,β∈S, and R=S+Iu⊂S[u]/(u²−αu−β). Let N be finite torsionless, identify N with its evaluation image in H=N**, and assume IH⊂N. Compatible R-actions on N are in bijection with F∈End_S(H) satisfying F²=αF+β·id, by (s+iu)n=sn+iF(n). Isomorphism classes are conjugacy classes under Aut_S(H,N). For the gluing α=1,β=0 these are idempotents, and the action splits into branch modules exactly when F(N)⊂N. The assertions apply to every finite power and arbitrary ungraded actions.

Evidence: [Double-dual extension and the conductor condition](notes/2026-10-27-231313-double-dual-idempotents-and-segre-couplings.md); [arbitrary quadratic multiplication](notes/2026-10-28-004530-quadratic-actions-and-segre-self-extensions.md), constructed by /root. Not independently audited or owner-checked.

Dependencies: none.

### 71. Mixed Segre coefficients satisfy a finite Ext freeness test

Status: proved/agent

Statement: Let S₀,I₀,N₀,R₀ be the explicit Segre input and gluing, and W₀ the rectangular coefficient module with extension row (b,c,d), as defined in the evidence. Work over any characteristic-zero field, and use S,R,I,N,W for homogeneous localization or completion. For any compatible R-action on S^p⊕I^q⊕N^r⊕W^s, Ext_R¹(M,M)=Ext_R¹(M,R)=Ext_R²(M,R)=0 implies r=s=0, p=q and M≅R^q. The same vanishings force freeness for every coefficient extension 0→S^p→M|_S→I^p→0. For pure powers N^r, r≥1, the two first-Ext groups alone cannot both vanish. For graded actions on arbitrary sums of shifts of S₀,I₀,N₀,W₀, the two regular-target Ext vanishings in degrees one and two suffice. Multiplicities and local ungraded actions are unrestricted.

Evidence: [Pure powers](notes/2026-10-27-232833-all-isotypic-segre-coefficient-actions.md); [mixed coefficients and balanced extensions](notes/2026-10-27-234033-mixed-segre-coefficients-and-extension-ranks.md); [rectangular coefficients, one-way hull maps and all mixed actions](notes/2026-10-28-022908-rectangular-segre-modules-and-one-way-hull-maps.md), constructed by /root using Keller–Murfet–Van den Bergh, arXiv:0803.0720v3, Proposition 7.1, and the linked native rational certificates. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 69, 70.

### 72. A finite Ext freeness test for regular-pair idealizations

Status: proved/agent

Statement: Let S be any commutative Noetherian local ring of residue characteristic zero, let I=(f,g) be generated by an S-regular sequence in its maximal ideal, and put R=S⋉I. For every finite R-module M with pd_S M≤1 and I·Ext_S¹(M,S)=0, the conditions Ext_R¹(M,M)=Ext_R¹(M,R)=Ext_R²(M,R)=0 imply that M is R-free. In particular this holds for every S-restriction fitting 0→S^p→M|_S→I^q→0, with arbitrary extension classes and multiplicities. If M already has a finite grading with deg S=0 and deg Iu=1, the two regular-target vanishings alone suffice, in any characteristic.

Evidence: [Relative Euler grading, lowest-degree Ext and free-summand removal](notes/2026-10-28-000912-relative-grading-and-regular-pair-idealizations.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. The same note gives an explicit changed-coefficient module on S²⊕I² with its first two regular-target Ext groups zero but its third and first self-Ext nonzero.

Dependencies: none.

### 73. Quadratic Segre actions inside the lattice conductor are nonrigid

Status: proved/agent

Statement: Let S₀,N₀ be the explicitly presented Segre coefficient input over any characteristic-zero field. Let L₀⊂(a,e,cf) be homogeneous and contain an S₀-regular sequence of length two. For d≥1, α∈(S₀)_d and β∈(S₀)_{2d}, put R₀=S₀+L₀u with u²=αu+β and deg u=d. Every graded R₀-action on a shift of N₀ satisfies dim_k Ext¹_R₀(N₀,N₀)_d≥6, with lower bound seven when d=2. After homogeneous localization or completion, every compatible action on the ungraded N has Ext¹_R(N,N)≠0. The final ring's coefficients must have the specified homogeneous degrees; its local module action is unrestricted.

Evidence: [Trace, Hilbert identities and gradability](notes/2026-10-28-004530-quadratic-actions-and-segre-self-extensions.md); [arbitrary lattice conductors and the explicit endomorphism enlargement](notes/2026-10-28-005704-endomorphism-enlargement-of-the-quadratic-order.md), constructed by /root using the linked rational certificate and Keller–Murfet–Van den Bergh, arXiv:0803.0720v3, Proposition 7.1. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 70.

### 74. Complete resolutions patch across a regular-sequence conductor

Status: proved/agent

Statement: Let S be commutative Noetherian local, I a nonempty regular-sequence ideal in its maximal ideal, T=S/I, and R the m-fold fiber product of S over T, m≥2. For finite totally reflexive S-modules H_j with fixed identifications H_j/IH_j≅V, their residue-difference kernel M is totally reflexive over R and has Tor-independent base changes H_j and V to every branch and T. There is a long exact sequence comparing Tate Ext_R^i(M,M), ⊕_j Tate Ext_S^i(H_j,H_j), and Tate Ext_T^i(V,V)^{m−1}. In particular positive self-Ext vanishes exactly when the difference-of-reductions maps are surjective in degree zero and isomorphisms in every positive degree. Degree zero here means stable endomorphisms modulo maps through finite free modules.

Evidence: [Patching complete free complexes and the Hom comparison](notes/2026-10-28-013936-complete-resolution-patching-and-koszul-deformations.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: none.

### 75. Patched parameter syzygies and all their nonzero summands are nonrigid

Status: proved/agent

Statement: Let A be any finite-dimensional commutative Artinian local Gorenstein k-algebra with residue k, and U a nonzero finite A-module with no free summand. For r≥2 put S=A[[t₁,...,t_r]], I=(t₁,...,t_r), H=Ω_S^r U with parameters annihilating U, and R=S×_A ... ×_A S with m≥2 branches. Patch m copies of H by arbitrary identifications of their A-fibers. Every resulting M is nonfree and totally reflexive, and every nonzero R-direct summand N has Ext_R¹(N,N)≠0. Writing e₀=dim_k stableEnd_A(U), the whole module satisfies dim_k Ext_R¹(M,M)≥[(m−1)binom(2r+1,r)−m(r+1)]e₀+1>0. The field, seed size, branch count and fiber automorphisms are unrestricted. The final rings have dimension r and depth one.

Evidence: [Koszul complete resolutions, stable endomorphism deficit and summand classification](notes/2026-10-28-013936-complete-resolution-patching-and-koszul-deformations.md), constructed by /root using the exact symmetric Tate duality in Linckelmann, arXiv:1211.5999v1, Section 2. The linked rational periodic certificate calibrates one instance. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 74.


### 76. Non-Gorenstein fibers leave an infinite coefficient-dimension obstruction

Status: proved/agent

Statement: Let D satisfy the coefficient hypothesis of claim 21, R be finite flat commutative local over D, and A=R/m_D R, without a Gorenstein assumption. Every finite M with Ext_R^{>0}(M,R)=0 has D-free R-dual. If A satisfies ARC, every ARC module with finite pd_D is R-free. Every totally reflexive R-module is D-free, has totally reflexive A-fiber, and is self-orthogonal or free exactly when its fiber is. If D is complete with a coefficient field, every ARC witness over A has a D-free R-lift; a totally reflexive witness has a totally reflexive lift. Thus existence of nonfree self-orthogonal totally reflexive modules is equivalent for R and A, while any counterexample over a known-ARC fiber must have infinite pd_D and fail total reflexivity.

Evidence: [Dual freeness, syzygy transport, complete resolutions and non-Gorenstein branch application](notes/2026-10-28-022709-non-gorenstein-fibers-and-coefficient-projective-dimension.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 21.

### 77. Conductor orders over normal bases satisfy ARC

Status: proved/agent

Statement: Let S be commutative Noetherian local and L a nonzero proper ideal. Assume either that S has normal completion and L=I^q for a regular-sequence ideal I and q≥1, or that S is excellent normal and every L_p at p∈Ass_S(S/L) is a positive power of an S_p-regular sequence ideal. Let C be finite free commutative over S of rank N≥2. Suppose C has normal m_S-adic completion, has a polynomial presentation S[U₁,...,U_e]/(f₁,...,f_e) with f₁,...,f_e regular, or has a monomial presentation containing a positive power of every variable. Then S+LC satisfies ARC for every finite module, in every characteristic, and has dimension dim S. If L itself is a regular-sequence ideal of length r, its depth is depth S−r+1. This includes all m-fold normal-branch gluings via C=S^m, successive monic covers and arbitrary Artinian monomial covers.

Evidence: [Normal deformations and polynomial complete-intersection covers](notes/2026-10-28-025953-complete-intersection-conductor-covers.md); [powers of regular ideals](notes/2026-10-28-030641-burch-covers-and-powers-of-regular-conductors.md); [normal and polarized monomial covers](notes/2026-10-28-032218-conductor-transfer-and-non-complete-intersection-covers.md); [Segre conductor hypotheses](notes/2026-10-28-025432-all-module-arc-for-the-segre-conductor-families.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 2, 4, 68, 78.

### 78. Conductor transfer over a complete reduced base

Status: proved/agent

Statement: Let S be complete reduced commutative Noetherian local, I=(f₁,...,f_r) a nonempty S-regular sequence ideal in its maximal ideal, q≥1, and C a finite free commutative S-algebra of rank at least two. If every localization of C[[x₁,...,x_r]] satisfies ARC, then S+I^q C satisfies ARC. Consequently a counterexample over this order forces one over a localization of that formal power series cover. The same sufficient condition may be imposed on a finite free S[[y₁,...,y_t]]-deformation C′ with C′/(y)=C, using every localization of C′[[x₁,...,x_r]]. ARC for C alone is not asserted to imply the localization hypothesis.

Evidence: [Auxiliary Burch conductor, depth-one detection and two regular specializations](notes/2026-10-28-032218-conductor-transfer-and-non-complete-intersection-covers.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 4, 68.

### 79. Tensor couplings and full endomorphism actions on positive-gap powers

Status: proved/agent

Statement: Let B,N,F be the transcendental input of claim 62 and E₀=End_B(N)₀ as in claim 63. For every finite-dimensional commutative F-algebra G, r≥1, and compatible R=B⊗_F G-action on M_B≅N^r, Ext_R¹(M,M)≠0, without a grading assumption. If M is graded for the B-grading with G in degree zero, the restriction Ext_R¹(M,M)→Ext_B¹(M,M) has image dimension at least fifteen, allowing arbitrary grading shifts and higher-degree matrix entries. The same quantitative bound holds for arbitrary finite-dimensional associative G when its action lies in M_r(E₀) on equally graded copies. For E_r=End_B(N^r) acting by evaluation, the restriction Ext_{E_r}^i(N^r,N^r)→Ext_B^i(N^r,N^r) is zero for every i>0. This last statement uses left E_r-modules, or right modules with reversed endomorphism multiplication.

Evidence: [All tensor actions via extreme shifts and rigid gradability](notes/2026-10-28-043738-all-tensor-actions-on-positive-gap-powers.md); [simultaneous deformation and split evaluation](notes/2026-10-28-041702-positive-gap-multiplicities-and-full-end-actions.md), constructed by /root. The [mixed-degree check](../../results/commutative-auslander-reiten/initial-gap-extreme-blocks.md) and [restriction diagnostic](../../results/commutative-auslander-reiten/initial-gap-action-restrictions.md) have only their stated a=1 scope. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 62, 63.

### 80. Parameter connections obstruct rigidity on positive-gap powers

Status: proved/agent

Statement: Let F=Q(a) and B,N be the transcendental positive-gap input of claim 62. Let R be a unital associative F-algebra with a map B→R and a Q-linear derivation ∇ extending d/da on F and fixing the four displayed generators of B. For every R-module M with M_B≅N^r, r≥1, the restriction Ext_R¹(M,M)→Ext_B¹(M,M) has nonzero image. No finite-dimension, commutativity, B-flatness or grading assumption on R is needed. In particular this excludes every coefficient algebra obtained by scalar extension from a map B_Q→R_Q, and every B-isomorphic algebra, on every such power.

Evidence: [Parameter derivatives and coefficient connections](notes/2026-10-28-045532-parameter-connections-and-varying-coefficient-algebras.md), constructed by /root using the positive-gap input with its original provenance. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 62.

### 81. Coefficient descent from multiplicity actions

Status: proved/agent

Statement: Let (B,m,k) be commutative Noetherian local with coefficient field k, and N a finite faithful B-module whose endomorphism ring E is local with E/rad E≅k compatibly with k. Let R be a unital associative central B-algebra and M an R-module with M_B≅N^r, r≥1. Reduction modulo rad E defines an r-dimensional G=R/mR-module Q. Put I=B∩(rad E)². There is an R/IR-module free of rank r over B/I with residue module Q, without any rigidity hypothesis. If additionally B is complete, R is finite free over B, and Ext_G¹(Q,Q)=0, then M≅U⊗_B N for some R-module U free of rank r over B with U/mU≅Q; consequently Ext_B^*(N,N) embeds as a graded Yoneda algebra in Ext_R^*(M,M). No commutativity of R, flatness of E over B, or second-Ext vanishing of Q is assumed.

Evidence: [Descent along the induced radical filtration and the tensor extension functor](notes/2026-10-28-053634-rigid-fiber-descent-and-coefficient-self-extensions.md); [first-order descent without rigidity](notes/2026-10-28-055724-coefficient-cotangents-and-end-abelianization.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: none.

### 82. Endomorphism-valued JS seeds retain scalar self-extensions

Status: proved/agent

Statement: Let (B,m,κ) be commutative Noetherian local with char κ=0, b∈m, and R the rank-twelve A-direction polynomial algebra of claim 48 base-changed by ε↦b. For any nonzero finite B-module W and arbitrary C,J,K∈End_B(W), let M be the cokernel on (R⊗_B W)² of [[u+tJ,wC],[z,v+tK]]. Then M_B≅W¹², Ext_R^i(M,R)≅Ext_B^i(W,B)¹² for all i≥0, and scalar translations give three independent Q-linear first self-extensions splitting over B. They are k-linearly independent for any characteristic-zero field k⊂B. Alternatively, if B has coefficient field k=κ of characteristic ≠2 and E=End_B(W) satisfies E/rad E≅∏_i Mat_(r_i)(k), the same construction and regular-target comparison hold and dim_k Ext_R¹(M,M)≥Σ_i(2r_i²+c_i), where c_i is the common centralizer dimension of the three residual matrices. No commutativity of the parameters, coefficient freeness of W, Artinianness or size bound is assumed. No conclusion about arbitrary direct summands or further commuting enlargements is asserted.

Evidence: [Twelve-copy normal form and trace obstruction](notes/2026-10-28-062108-endomorphism-valued-seeds-and-scalar-extensions.md); [universal polynomial identities and exact rational extensions](../../results/commutative-auslander-reiten/endomorphism-valued-js-seeds.md), constructed by /root using the polynomial JS algebra with its recorded provenance. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 48.

### 83. A commuting JS action becomes rigid only with an eleven-dimensional image

Status: proved/agent

Statement: Let k have characteristic zero, G be the JS fiber of claim 48, and U=coker [[u,w],[z,v]]. Every commutative k-algebra T with a unital map G→T and an action restricting to U, and satisfying Ext_T¹(U,U)=0, has eleven-dimensional image in End_k(U). The operator H(p)=zp−tq+uq, H(q)=−tp/2 gives such a faithful image A and module M, with dim A=11, dim M=12, Ext_A¹(M,M)=0, dim Ext_A²(M,M)=7 and dim Ext_A¹(M,A)=8. For every commutative square-zero extension 0→Hom_k(A,k)→S→A→0, unchanged inflation of M satisfies dim Ext_S¹(M,M)≥9. No grading or finiteness assumption on T is required; the dimension restriction concerns its image. Ordinary induction to S=A⋉DA gives a 24-dimensional module with first self-Ext dimension 16, so that particular module change also fails. Other changed modules and canonical-kernel actions remain outside these exclusions.

Evidence: [Commuting operator, image-dimension restriction and canonical-kernel obstruction](notes/2026-10-28-065303-commuting-rigidification-of-the-js-fiber.md), constructed by /root, using the [exact rational certificate](../../results/commutative-auslander-reiten/js-commuting-rigidification.md) and the [ordinary-induction calculation](../../results/commutative-auslander-reiten/canonical-induction-rigid-fiber.md). Finite invariants are verified-computationally over Q and extended by flat scalar extension. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 48.

### 84. First-order JS deformations allow no rigid commuting fiber action

Status: proved/agent

Statement: Let k have characteristic zero, U,G be the pair of claim 83, D=k[ε]/ε², and G̃ the A-direction deformation with w²+2ut−vt−εw=0. For every D-free G̃-module lifting U, the End image on U is the same sixteen-dimensional subalgebra E′: maps f with zero tp coefficient in f(q), in the basis (p,q,vp,wp,zp,tp,uq,wq,zq,tq,uzp,vtp). Every commutative k-algebra T under G acting on U with image in E′ has Ext_T¹(U,U)≠0. More generally let B,N satisfy the coefficient hypotheses of claim 81 in characteristic zero, I=B∩(rad End_B(N))², b∈m_B∖I, and R the A-direction polynomial algebra base-changed by ε↦b. Every R-action on N¹² with multiplicity module U has End image contained in E′; every compatible commutative enlargement has a nonrigid multiplicity module. No grading, Artinianness, completeness or specific End-valued presentation is assumed. Nonrigidity of the full coefficient-coupled module is not asserted.

Evidence: [First-order obstruction and coefficient descent](notes/2026-10-28-071225-first-order-obstruction-to-the-rigid-js-operator.md); [all allowable commuting actions via a universal extension and semicontinuity](notes/2026-10-28-073052-all-allowable-js-commuting-actions-are-nonrigid.md), constructed by /root. Native certificates: [endomorphism lifting](../../results/commutative-auslander-reiten/js-rigid-operator-lifting.md), [polynomial extension identities](../../results/commutative-auslander-reiten/js-allowed-commuting-actions.md). Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 48, 81, 83.

### 85. Euler characters obstruct enlarged actions on coupled seeds and syzygies

Status: proved/agent

Statement: Let k have characteristic zero, B,N be the rational model N(1/6859) of claim 62, F=End_B(N), and R the standard graded A-direction algebra of claim 82. There is a derivation-compatible character π:F→k[ε]/ε² killing b,x,y,s and sending g₁,g₂,H₄ to ε,0,0, with δ(ε)=ε; these endomorphisms are defined in the evidence. For arbitrary r≥1 and C,J,K∈Mat_r(F), put M=coker [[u+tJ,wC],[z,v+tK]] on (R⊗_B N^r)² and write their π-images as A_i+εB_i. Suppose no L₀,L₁∈Mat_r(k) satisfy [L₀,A_i]=0 and [L₀,B_i]+[L₁,A_i]=−B_i for i=1,2,3. Then every W stably isomorphic over R to (Ω_R^n M)^q, n≥0, q≥1, satisfies Ext_T¹(W,W)≠0 under every compatible action of a k-algebra T under R carrying a k-linear derivation extending the Euler derivation. The inconsistency hypothesis holds if any tr B_i≠0; in particular it holds for block-triangular C with all diagonal entries 1+g₁, regardless of J,K or size. It includes degree-preserving enlargements and finite-dimensional canonical split covers with nonzero canonical-ideal action. No commutativity, finiteness or grading assumption on T is needed beyond the specified derivation. Arbitrary iterated module extensions and arbitrary direct summands are not covered.

Evidence: [Euler characters, full-module extensions and syzygies](notes/2026-10-28-080011-euler-characters-and-coupled-module-extensions.md); [full dual-number connection equations](notes/2026-10-28-081615-dual-number-connections-and-graded-parameter-ladders.md), constructed by /root. Native certificates: [coefficient character](../../results/commutative-auslander-reiten/initial-gap-euler-character.md), [full-module diagnostics](../../results/commutative-auslander-reiten/js-coupled-euler-obstruction.md). The coefficient character and finite dimensions are verified-computationally over Q and extended by flat scalar extension. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 62, 82.

### 86. Graded indecomposable parameter ladders retain regular-target vanishing

Status: proved/agent

Statement: Over every characteristic-zero field k, use B,N=N(1/6859), R and g₁,g₂,H₄ of claim 85. For each q≥1 let Q_q be the nilpotent Jordan matrix sending copy i to copy i+1 and let L_q be the claim-82 module on N^q with parameters C=I+g₁Q_q, J=H₄I, K=g₂Q_q. Then L_q is graded, absolutely indecomposable and nonfree, has dimension 240q, and satisfies Ext_R^i(L_q,R)=0 for every i>0. Its Euler self-extension splits. For q≥2 the coefficient-copy filtration gives a nonsplit exact sequence 0→L_{q−1}→L_q→L₁→0, split over B. Every L_q still has at least three independent first self-extensions, so none is an ARC counterexample. Claim 87 excludes unchanged actions of positive graded enlargements and canonical induction; arbitrary other commuting actions remain unresolved.

Evidence: [Dual-number connections and graded parameter ladders](notes/2026-10-28-081615-dual-number-connections-and-graded-parameter-ladders.md), constructed by /root from the recorded coefficient character and JS End algebra. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 62, 82, 83, 85.

### 87. Relative graded enlargements and canonical induction retain nonrigidity

Status: proved/agent

Statement: Let (A,m,k) be commutative Noetherian local with coefficient field k, let M be finite, and assume E=End_A(M) is local with E/rad E≅k compatibly with k. If char k=0 and T is any nonnegatively graded central A-algebra with T₀=A, every compatible rigid T-action on M has T₊M=0 and Ext_A¹(M,M)=0. Thus a nonrigid such M stays nonrigid under every compatible T-action, without a grading assumption on M or a finiteness assumption on T. For T=A⋉I with I any central A-module, the same conclusion holds in every characteristic, including nonzero I-actions. If A is Artinian and I is nonzero finite, every such action on a nonzero M is nonrigid, even when M is rigid over A. Separately, let A be finite-dimensional commutative local over any field and Ext_A^{>0}(M,A)=0. For T=A⋉DA and X=T⊗_A M, Ext_T^i(X,X)≅Ext_A^i(M,M)⊕Ext_A^i(M,DA⊗_A M) for every i≥0, and End_T(X)≅End_A(M)⋉Hom_A(M,DA⊗_A M). Consequently canonical induction preserves indecomposability when End_A(M) is local and cannot remove existing self-Ext. These assertions do not exclude different module changes or nonsplit ungraded enlargements.

Evidence: [Relative Euler obstructions and canonical induction](notes/2026-10-28-083409-relative-euler-obstructions-and-canonical-induction.md); [the inflated-module first-Ext decomposition](notes/2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: none.

### 88. Rigidity forces freeness for canonical two-layer modules

Status: proved/agent

Statement: Let A be a finite-dimensional commutative local k-algebra with residue field k, D=Hom_k(−,k), T=A⋉DA, U any finite A-module, and φ:U→A^p with p≥0. Give X_φ=U⊕(DA)^p the action d·(u,v)=(0,d·φ(u)). Then Ext_T¹(X_φ,X_φ)=0 if and only if φ is an isomorphism, equivalently X_φ is T-free. This covers every two-layer action with injective upper layer and has no characteristic restriction. With K=ker φ, C=coker φ and t=dim_k soc A, dim_k Ext_T¹(X_φ,X_φ)≥t² μ_A(C) dim_k soc_A(K). For the ring R and modules L_q of claim 86, every such action on L_q^a⊕(DR)^p has first self-Ext dimension at least 54apq for a,p,q≥1. Extra free lower-layer summands cannot produce rigidity. Separately, in characteristic zero, if U,V are nonisomorphic absolutely indecomposable finite A-modules, every (A⋉I)-action on U⊕V with zero diagonal blocks and nonzero blocks in both directions is nonrigid, for any finite A-module I. The square-zero relations are required; arbitrary actions with more summand types or multiplicities are not covered by this latter assertion.

Evidence: [Rigidity forces freeness for every lower layer](notes/2026-10-28-090149-rigidity-forces-freeness-in-canonical-two-layer-modules.md); [reverse extensions and mixed canonical modules](notes/2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md), constructed by /root; [exact evaluation kernel and finite mixed-module calibration](../../results/commutative-auslander-reiten/canonical-mixed-reverse-extensions.md). The coefficient computation is over Q and extends by flat scalar extension; the uniform bounds use the proof in the note. Not independently audited or owner-checked; novelty is unassessed.

Dependencies: 82, 86.

### 89. Two-layer canonical actions detect evaluation defects and higher Tor

Status: proved/agent

Statement: Let A be finite-dimensional commutative local over k with residue field k, I=DA, T=A⋉I, and X=U⊕V with I killing V and acting by α:I⊗_A U→V. Put C_U=ker(U→U**), where (−)*=Hom_A(−,A). If C_U≠0, vanishing of Ext_T¹(X,X) and Ext_T²(X,X) forces α to be an isomorphism. For X=T⊗_A U and n≥1, if Tor_j^A(I,U)=0 for 1≤j<n, then Hom_A(I⊗_A Tor_n^A(I,U),C_U) injects into Ext_T^{n+2}(X,X). Consequently, all-positive self-Ext vanishing with C_U≠0 forces U to be an ARC counterexample over A. If ARC(A) holds, both U and DV must therefore be torsionless for every self-orthogonal two-layer X. For the ladders of claim 86 and every U=A^b⊕L_q^a with A=R, a,q≥1 and b≥0, every such action with arbitrary finite V has nonzero self-Ext in degree one or two. More generally, for any finite I and two two-layer (A⋉I)-modules Y,X, Hom_A(I⊗coker α_Y,ker[U_X→Hom_A(I,V_X)]) injects into Ext_{A⋉I}¹(Y,X). There is no characteristic restriction on the general assertions.

Evidence: [Cross extensions, action kernels and higher Tor](notes/2026-10-28-091814-two-layer-actions-and-higher-tor-obstructions.md), constructed by /root. Not independently audited or owner-checked; novelty is unassessed. The conclusion about an ARC counterexample over A is a conditional reduction, not a resolution.

Dependencies: 86, 87.

### 90. Growth of Betti numbers and socle extensions of Gorenstein rings

Status: proved/agent

Statement: For each commutative Noetherian local ring R there is s≥0 such that every nonfree finite M with Ext_R^{>0}(M,M⊕R)=0 has max(β_n,…,β_{n+s})→∞. If R/H is Gorenstein of dimension d and H has finite length, then Ext_R^{>0}(M,R)=0 gives Tor_n(M,DH)≅Tor_{n−d−2}(M,H) for n≥d+3, with D the Matlis dual. In particular ARC holds if H≅DH has a residue-field summand. For nonzero semisimple H one has β_{j+d+2}=β_j for all j≥1.

Evidence: [Koszul DG orbits and change of rings](notes/2026-12-06-002121-bounded-betti-windows-and-gorenstein-socle-quotients.md) and [finite-length recurrence](notes/2026-12-06-004756-syzygies-over-finite-length-extensions.md), constructed by /root/local_detection. Independent audit and owner check deferred.

Dependencies: none.

### 91. Tor in extreme weights and ARC over canonical idealizations

Status: proved/agent

Statement: Let T=A⋉I for a nonzero finite module I over a commutative Noetherian local A. For finite graded T-modules X,Y in weights [0,d],[0,e], put F_j(Z)=(A⊗^L_T Z)_j. In weight d+e+s with s≥0 their derived tensor is (F_d(X)⊗^L_A I^{⊗^L s}⊗^L_A F_e(Y))[s] in homological conventions. For split finite commutative local A over k and I=DA, every nonfree two-layer self-orthogonal module gives a nonfree ARC module on A after optionally dualizing and taking its bottom layer. ARC(T) holds for all finite modules if every positive-Tor-independent pair of finite A-modules has a free member.

Evidence: [Extreme-weight calculation, width reduction and scalar descent](notes/2026-12-06-002121-tor-at-the-end-weights-of-a-canonical-cover.md), constructed by /root/artinian. Independent audit and owner check deferred.

Dependencies: 11.

### 92. Free idealization preserves and reflects ARC

Status: proved/agent

Statement: Let A be any commutative Noetherian local ring, r≥2, T=A⋉A^r and X a finite T-module. If Ext_T¹(X,X)=0 and Ext_T^{>0}(X,T)=0 then Tor_i^T(A,X)=0 for every i>0. Full ARC vanishing for X descends to X⊗_T A, which is A-free exactly when X is T-free under these hypotheses. Thus ARC(T) is equivalent to ARC(A), in arbitrary characteristic and dimension.

Evidence: [Relative grading after flat extension and the free resolution](notes/2026-12-06-003748-free-idealizations-and-relative-gradings.md), constructed by /root/artinian. Independent audit and owner check deferred.

Dependencies: none.

### 93. Central socle classes survive extensions of induced endpoints

Status: proved/agent

Statement: Let H₁,H₂ be split commutative local Frobenius k-algebras, G=H₁⊗H₂, A=G⋉W with W finite and free on each factor, and T=A⋉DA with canonical weights 0,1. Let E=T⊗_{H₁}Z, F=T⊗_{H₂}P for finite Z,P without free summands. For every graded extension of F (generators in weight 1) by E (generators in weight 0), the n-th self-Ext of its middle module has dimension at least dim Ext_{H₁}ⁿ(Z,Z)+dim Ext_{H₂}ⁿ(P,P) for n≥1. Nonsplit examples realize the two extreme vanishings both with finite and with unbounded positive cross-Ext.

Evidence: [Diagonal cosyzygy, partial transpose and central socle proof](notes/2026-12-06-003748-nonsplit-three-weight-modules-and-socle-actions.md), constructed by /root/construction. Independent audit and owner check deferred.

Dependencies: none.

### 94. Embedded socles over curve singularities

Status: proved/agent

Statement: Let (R,m,k) be commutative Noetherian local with H⁰_m(R)≅k^t, t>0, and S=R/H⁰_m(R) Cohen–Macaulay of dimension one. A finite ARC candidate free on the punctured spectrum is free whenever e(S)≤4t or S has minimal multiplicity. Thus R satisfies ARC under either condition if all minimal localizations of S satisfy ARC, including for reduced S.

Evidence: [Stable Hom of syzygies, rank bounds and multiplicity recurrences](notes/2026-12-06-004756-syzygies-over-finite-length-extensions.md), constructed by /root/local_detection. Independent audit and owner check deferred.

Dependencies: 90.

### 95. Canonical idealization preserves and reflects ARC over Artinian rings with totally acyclic free complexes

Status: proved/agent

Statement: Let A be a commutative Artinian local ring in which dualizing any acyclic complex of finite free modules by A preserves acyclicity. Write I for the injective hull of its residue field. Then ARC(A⋉I) holds if and only if ARC(A) holds. Every counterexample over A⋉I gives a nonfree totally reflexive self-orthogonal module over A. For complete Cohen–Macaulay A with canonical module ω under the same acyclicity condition, ARC(A⋉ω) is equivalent to ARC(A). For an arbitrary square-zero surjection R→A of local Noetherian rings with kernel free over A of rank r≥2, ARC(A) implies ARC(R) if A satisfies the same acyclicity condition, or if A is Artinian of length L and type t with (r+1)t>L.

Evidence: [Column resolutions, total acyclicity and nonsplit square-zero extensions](notes/2026-12-06-005213-canonical-covers-and-acyclic-free-complexes.md), constructed by /root/artinian. Independent audit and owner check deferred.

Dependencies: 91, 92.

### 96. Stable endomorphisms of rigid modules on curves and graded Artinian rings

Status: proved/agent

Statement: Over a complete one-dimensional commutative Gorenstein local ring, every nonfree maximal Cohen–Macaulay module free on the punctured spectrum with division stable endomorphism ring is stably periodic. Over a split connected positively graded Artinian commutative Gorenstein algebra of socle degree s>0, the stable endomorphism Hilbert polynomial L of any graded module with vanishing positive self-Ext satisfies L(t)=t^s L(t⁻¹). If the module is nonfree, its stable endomorphism algebra contains a nonzero nilpotent in degree s.

Evidence: [Stable duality and homogeneous evaluation](notes/2026-12-06-005213-stable-endomorphism-rings-of-commutative-modules.md), constructed by /root/construction. Independent audit and owner check deferred.

Dependencies: none.

### 97. Virtual smallness of ARC modules and the supports of syzygies

Status: proved/agent

Statement: For a finite module M satisfying both ARC vanishings over a commutative Noetherian local R, thick(M) contains a nonzero perfect complex if and only if M has a nonzero free summand. For any finite module of infinite projective dimension, the cohomological support of ΩⁱM equals V_R(M)∪V_R(R) for all but at most the number of irreducible components of V_R(R) indices i≥0. In a counterexample the positive syzygies yield infinitely many pairwise disjoint nonempty opens among thick subcategories maximal subject to omitting the residue Koszul complex, with opens defined by membership of an object.

Evidence: [Perfect complexes, minimal representatives and cohomological supports](notes/2026-12-06-005807-virtual-smallness-and-support-of-syzygies.md), constructed by /root, /root/local_detection and /root/artinian with provenance indicated there. Independent audit and owner check deferred.

Dependencies: none.

### 98. Positive Tor vanishing over a birational extension forces smallness

Status: proved/agent

Statement: Let R→S be module-finite with R commutative Noetherian local and S commutative. Suppose X,Y are nonzero finite S-modules, their positive Tor over R vanishes, and the two S-actions on X⊗_R Y agree. There is a common residual character S→k such that k⊗^L_R X and k⊗^L_R Y split over k⊗^L_R S as sums of shifts of k. The natural map Tor^R(k,k)→Tor^S(k,k) is injective. In particular a one-dimensional nonregular Gorenstein local domain satisfies ARC if its map to End_R(m) fails this injectivity at every residual character, including if no such character exists.

Evidence: [Derived diagonal action, residue decomposition and application to curves](notes/2026-12-06-010308-derived-tensor-over-a-birational-extension.md), constructed by /root. Independent audit and owner check deferred.

Dependencies: none.

### 99. ARC for the nonsplit Jørgensen–Şega deformations and their canonical covers

Status: proved/agent

Statement: The rank-twelve family (1) of the evidence, with α∈B and a,b,c,d in the maximal ideal of B, satisfies ARC if B is commutative Artinian local with radical cube zero, complete Noetherian normal local, or a split finite-dimensional commutative local k-algebra satisfying ARC over every field extension of k. For split cube-zero B its canonical idealization also satisfies ARC. This includes the original nonsplit 96-dimensional ring, the varying two-direction family at every scalar parameter, and their 192-dimensional canonical idealizations.

Evidence: [Two parameters, splitting and Frobenius base change](notes/2026-12-31-194434-two-deformations-for-the-nonsplit-96-dimensional-rings.md), constructed by /root/magnitude. Independent audit and owner check deferred.

Dependencies: 2, 4, classical-conjecture-campaign:85.

### 100. ARC for tensor-exchange invariants

Status: proved/agent

Statement: Over any field k, the swap-invariant subring of A⊗_k A satisfies ARC if A is a split local Artinian complete intersection or the twelve-dimensional Jørgensen–Şega algebra at any parameter. The latter invariant ring has dimension 78. Both assertions include characteristic two.

Evidence: [Free invariant algebras and geometric fibers](notes/2026-12-31-194712-arc-for-the-tensor-exchange-invariant-ring.md), constructed by /root/magnitude. Independent audit and owner check deferred.

Dependencies: 2, 4, 99.

### 101. Intrinsic gradability in the mixed canonical family

Status: proved/agent

Statement: Fix the first pure quartic parameter F∘∂/∂x₁ in the 58-dimensional canonical family of the Böhmler–Marczinzik socle quotient over any field of characteristic two. For every cubic parameter η the mixed ring has a nontrivial integer grading if and only if it is isomorphic to the pure ring, equivalently the weight-one class of μ_η in HH² of the pure ring is zero. All nonzero classes in the recorded 286-dimensional image give ungradable rings, including every nonzero multiple of the coefficient functional of x₁²x₂.

Evidence: [Intrinsic filtration, gauges and all possible degrees](notes/2026-12-31-195028-intrinsic-gradability-of-the-mixed-canonical-rings.md), constructed by /root/magnitude using the earlier finite certificates linked there. Independent audit and owner check deferred.

Dependencies: 18.

### 102. Homogeneous specialization and pure quartic canonical covers

Status: proved/agent

Statement: Let H be a commutative graded finite free k[T]-algebra over a field, with T homogeneous of positive degree and H/(T) connected nonnegatively graded and Gorenstein. ARC of H⊗_{k[T]} k(T) implies ARC of H/(T) for all finite modules. All rings of claim 18 satisfy ARC. This includes every 58-dimensional pure quartic cover of the recorded socle quotient in characteristic two. Its 174-dimensional proper semidualizing family with the fourteen quartic coefficients in k[p,q]/(p,q)² also satisfies ARC.

Evidence: [Homogeneous evaluation, a second kernel and the generic splitting](notes/2026-12-31-195647-homogeneous-specialization-and-the-pure-quartic-covers.md), constructed by /root/magnitude. Independent audit and owner check deferred.

Dependencies: 12, 18, 25, classical-conjecture-campaign:85.

### 103. ARC for the explicit nongradable mixed cover

Status: proved/agent

Statement: In the family of claim 101 put V=span(x₁,…,x₁₄), W=span(x₂,…,x₁₄), and let F be the input cubic socle form. ARC holds if η restricted to triples from W equals F(a(y),z,w)+F(y,a(z),w)+F(y,z,a(w)) for some linear a:W→V. This covers every η vanishing on Sym³ W, including all scalar multiples of the coefficient functional of x₁²x₂.

Evidence: [Two parameters and homogeneous lifts on the residual fiber](notes/2026-12-31-195647-arc-for-the-explicit-nongradable-canonical-cover.md), constructed by /root/magnitude. Independent audit and owner check deferred.

Dependencies: 2, 4, 101, 102, classical-conjecture-campaign:85.
