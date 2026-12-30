# Relative cells in a nested quotient diagram

Date: 2026-12-02T22:27:17+09:00
Agent: /root/dg (construction), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let C↠B→A be unital maps of ordinary algebras over a field k. Write P=A *_C^L B and denote by K the homotopy fiber in D(A^e) of the natural map

    A⊗_C^L A → A⊗_B^L A.

For an ordinary algebra S we use homological grading, so suspension raises the homological degree. Assume the algebras are finite dimensional in the properness statements.

**Relative cell model.** Since C→B is surjective one can resolve B over C by a semifree R=C⟨V⟩→B with every generator of degree at least one. Adjoin degree-one generators to kill ker(C→B) and then inductively generators in degree i+1 to kill remaining positive i-th homology. Sending every new generator to zero defines the augmentation onto B. The strict amalgam with A computes P: equivalently take a relative semifree replacement of A before pushing out, then use quasi-isomorphism invariance of base change along the semifree map C→R (filter by added cells as in the [comparison-map calculation](2026-12-02-222717-derived-amalgams-with-mutual-bimodule-comparisons.md)). Thus

    P≈T_A(W),    W=A⊗_k V⊗_k A,   ∂W⊂(W).

The differential preserves the augmentation ideal J=(W) since the given map C→A factors through B. Here ∂ can include nonlinear terms. J/J²=(W,∂_lin) is a nonnegative complex of free A-bimodules starting in degree one. It represents K. Indeed the kernel of R⊗_C R→R is Ω¹_{R/C}=R⊗_k V⊗_k R, with differential induced by the universal relative derivation on generator differentials. This is semifree as an R^e-module. The middle term represents R⊗_C^L R since R is bounded below left- and right-C-flat. Apply A⊗_R^L(−)⊗_R^L A to the fiber triangle. The two right terms become A⊗_C^L A and A⊗_B^L A because R→B is a quasi-isomorphism. In Ω¹ every tensor word is differentiated by marking one letter, so after base change along R→B→A only terms linear in new letters survive. This gives the above model of K.

**A short relative projective complex forces a tensor algebra.** If K=0, P≃A, as follows by the length filtration. Otherwise let l≥1 and suppose H_i(K)=0 for i<l. Assume K is represented by a bounded complex L of projective A-bimodules which vanishes in degrees >2l. We may also arrange L_i=0 for i<l: induct up from its least nonzero degree, split off contractible projective pairs wherever the homology vanishes. Then as augmented dg A-algebras

    P ≃ T_A(L),

with tensor-product differential. To prove this filter J² by powers J^n. Its length-n quotient is K^{⊗^L_A n}, using the free model J/J². Each such tensor is homologically concentrated ≥nl, by the lower bound for derived tensor products of connective modules over an ordinary algebra. This can be seen with bounded-below one-sided projective resolutions shifted up by the respective homological lower bounds. The original dg algebra has only positive-degree new letters, making the filtration finite in every total degree. Hence H_{<2l}(J²)=0. The connecting map L→(J²)[1] vanishes in D(A^e): the target has homology in ≥2l+1 and L has projective terms in degrees ≤2l. Indeed truncate the target below 2l+1 and use bounded projectivity. The triangle of J²→J→J/J² gives a lift L→J of the chosen isomorphism L≃J/J², representable by a bimodule chain map. Its multiplicative extension T_A(L)→P induces the quasi-isomorphism L^{⊗ n}→(J/J²)^{⊗ n} on each associated-graded piece since both complexes are K-flat over A. Both length filtrations are finite degreewise, proving the assertion.

One sufficient bound depending only on the two initial algebras is

    max(pd_{C^e}(C), pd_{B^e}(B)−1) ≤ 2l.

To see this, resolve the diagonals of C and B by projective bimodules in degrees 0 through their respective projective dimensions. Tensoring their terms on both sides with A gives projective A-bimodule representatives of A⊗_C^L A and A⊗_B^L A. Their fiber is represented by a bounded projective complex concentrated above in degree max(pd_{C^e} C,pd_{B^e} B−1). For finite-dimensional split basic algebras of finite global dimension, the diagonal has projective dimension equal to the global dimension: a minimal projective bimodule resolution remains minimal when tensored with the split top on both sides, detecting the ordinary Tor of that top against itself. In particular every nested C↠B→A with gldim C≤2 and gldim B≤3 and split basic C,B satisfies the bound (take l=1).

**Euler consequence.** Suppose additionally A,B,C have finite global dimension and are split basic with matching ordered primitive idempotents. Use Peirce Euler matrices H_X with e_i X e_j as row i, column j and write M_P=H_A^{-1}+H_B^{-1}−H_C^{-1}. Then H_K=H_A(H_C^{-1}−H_B^{-1})H_A and D=H_K H_A^{-1} gives I−D=H_A M_P. If P≃T_A(L) as above, its tensor-length n summand has Euler matrix D^n H_A. Thus properness implies D nilpotent and det M_P=(det H_A)^{-1}. In particular if det H_A=+1 and det M_P<0 then D has a real eigenvalue λ>1 and total homology on length n is at least c λ^n for fixed c>0. With finite global dimension of A, P is proper iff K^{⊗^L_A n}=0 for some n.

**Other sufficient conditions.** If r:C→B admits an algebra section, the cone description below gives B *_C^L B as T_B(K_B), K_B=cofib(B→B⊗_C^L B). Base change from B to A by the coproduct gives P≈T_A(A⊗_B^L K_B⊗_B^L A) because the generators of its semifree B-model are free B-bimodules. This works at every amplitude. Even without a section, if H(K) is flat as a graded right A-module (or as a graded left A-module) and supported in [l,2l] for l≥1, the length spectral sequence for T_A(W) has first page T_A(H(K)). The one-sided flatness removes all higher Tor in building its powers by induction. The spectral sequence is multiplicative and its differentials raise length while lowering total degree. Every generator has degree ≤2l, so no generator can support a differential into length at least two, whose minimum total degree is 2l. All differentials vanish. Thus negative determinant again implies exponential homology, by the same signed matrices on the associated graded of homology. This second argument establishes the dimensions and not in general the dg-algebra splitting.

Different kernels do not themselves obstruct negative determinant or supply a grading. When K has larger projective amplitude, nonlinear terms of ∂ on the relative positive cells may connect different lengths. The argument establishes no general splitting then.

**Sharp onset of a nonlinear differential.** Let C be the linearly oriented path algebra on vertices 0,1,2,3,4, let B=C/rad(C)² and A=E=k⁵ its split top. The source C has global dimension one. Over B the first syzygy of the ith right simple is the next simple along the line, giving gldim B=4. No section of C↠B exists. Even allowing the section to send the primitive idempotents to a conjugate system, it could first be conjugated back by a unit lifting 1 modulo rad(C): two systems lifting the same ones modulo the radical are conjugate. Each arrow would then have to map to its unique scalar-matching lift because a consecutive Peirce arrow space is one dimensional. Their products are nonzero in C.

Use a relative cofibrant path dg algebra with cells u_{ij}:i→j for 0≤i<j≤4, of degree j−i−1. The length-one cells are the original arrows. On higher cells put

    d(u_{ij})=∑_{i<h<j} (−1)^{h−i−1}u_{ih}u_{hj}.

The two ways to split an interval into three subintervals have opposite signs, yielding d²=0. For each fixed i<j the monomial basis is indexed by subsets of the j−i−1 interior cut positions. The differential adds one cut with coefficient ±1. For j−i≥2 it gives the acyclic augmented simplex complex (equivalently, the tensor product over these positions of the two-term contractible complex k→k, with the Koszul signs in the convention where uncut positions have degree one). Thus only the trivial paths and length-one arrows give homology, with the radical-square-zero multiplication of B. The cells have free outer modules at the specified idempotents, hence are projective summands of the unrestricted outer free modules and this is a relative cofibrant resolution. After pushing out to E one sets u_{i,i+1}=0. The sole surviving nonzero differential is d(u_{04})=−u_{02}u_{24}. Both terms are nonzero and no other surviving product of two positive cells is composable. The indecomposable complex K has zero differential and generators in degrees 1,2,3. T_E(K) has total homology dimension 12 (5 vertices, 6 positive generators, one two-cell product), whereas P has total homology dimension 10. In particular P is proper and the two dg algebras are not quasi-isomorphic. This does not settle positivity outside the short range, but proves that the homological splitting method fails already at the first extra degree.

## Cone model for an algebra section

Let r:C→A be a surjective unital k-algebra map admitting an algebra section, where k is any field. Let P=A *_C^L A use r in both legs. Take a relative semifree nonnegative model F=T_A(V)→C in augmented dg algebras over A, using the section and augmentation. Here V is a direct sum of free outer A-bimodules on generators, with a cellular order in which the differential lands in the algebra on earlier generators. The differential sends V into (V); such a model is obtained by first adjoining generators mapping onto the augmentation kernel, then killing the kernel of homology at each stage with generators mapping to zero in C. Denote by d_lin the differential induced on (V)/(V)^2=V.

On the graded tensor algebra G=T_A(V⊕sV), in homological grading, write p:G→A→G for the projection. Define h of degree +1 by h(a)=0, h(v)=sv, h(sv)=0 on the chosen free generators and by

    h(xy)=h(x)y+(-1)^|x| p(x) h(y).

This defines a graded A-bimodule map which replaces the first V generator of a monomial by its suspension when the first generator is unsuspended, and gives zero when that generator is suspended. In particular h²=0. Extend d from F to G by d(sv)=v−h(dv). In the cellular order, the differential of each sv uses only v and the previously attached suspended generators. The commutator dh+hd is an (p,id)-derivation and acts on v as v and on sv as sv−h²(dv)=sv. On A it vanishes. Therefore dh+hd=id−p. The identity implies d²(sv)=dv−d h dv=0 since p(dv)=0 and d²v=0. The Leibniz rule proves d²=0 everywhere. The displayed contraction proves that G→A is a quasi-isomorphism. The map F→G is a relative semifree extension. The two copies of G over F thus compute the derived coproduct under A. In forming the coproduct one can replace one resolution G→A by its target, because its pushout along the other semifree F→G is a quasi-isomorphism (filter by the added cells and use exactness of tensor over k on the free generators). Relative freeness here is also freeness under F as an ordinary dg algebra, since each sV consists of free A-bimodule generators. All this computes the absolute derived pushout as well: replace A first by a cofibrant dg algebra and base-change relative free diagrams along its quasi-isomorphism onto A, as in the comparison-map calculation linked above. Equivalently, connected pushouts in the derived undercategory have their underlying pushout in dg algebras.

In G *_F A one sets V=0. Thus h(dv) reduces to the suspension of the linear part, and one has

    P ≃ T_A(K),       K=(sV,−s d_lin).

The tensor powers are derived since K is bounded below and termwise free as an A-bimodule. In particular the length-zero algebra of this homogeneous model is A. This is a grading on the pushout itself even if C has no compatible weight grading.

There is also an intrinsic model K≃cofib(A→A⊗^L_C A), where the arrow uses the algebra section. Indeed the kernel of F⊗_A F→F is the universal relative derivation bimodule Ω¹_{F/A}=F⊗_A V⊗_A F with the differential determined by d(dv_gen)=d_rel(d_F v_gen), where d_rel is the universal derivation. The bimodule Ω¹ is semifree over F^e on the generating symbols d_rel(v) by cellularity and the freeness of V. The middle term represents F⊗^L_A F as F is K-flat on both sides over A. Base-changing the resulting triangle along F→A on both sides gives

    (V,d_lin) → A → A⊗^L_C A → (sV,−s d_lin).

Composition of the middle arrow with multiplication is the identity. For finite-dimensional C and A with C of finite global dimension this proves that K is homologically finite and nonnegative, with H_i(K)=Tor_i^C(A,A) for i>0 and H_0(K)=0. When A also has finite global dimension every finite tensor word has finite total homology. Properness of P is then equivalent to the derived tensor nilpotence K^{⊗^L_A n}=0 for some n>0.
