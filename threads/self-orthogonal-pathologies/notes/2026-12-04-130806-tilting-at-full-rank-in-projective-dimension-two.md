# Full-rank self-orthogonal modules of projective dimension two are tilting

Date: 2026-12-04T13:08:06+09:00
Agent: Codex (full_rank_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field. A finite basic self-orthogonal module M of projective dimension at most two with n(A) indecomposable summands is classical tilting. In particular M is faithful. The classes of its summands give an integral basis over every field. For any finite-dimensional algebra A, every presilting complex supported in three consecutive projective degrees with n(A) indecomposable summands is silting.

## Two tilted hearts

Write H₀=mod A and D=Dᵇ(mod A). Recall the two bounded HRS tilts from the proof of Claim 18. Let (T₀,F₀) be the torsion pair in H₀ with torsion class the least torsion class containing M. Then H₁=F₀[1]*T₀. Here * denotes extensions by triangles with the object on the left as the subobject. In H₁, let C consist of the quotients of finite sums of M, and let F₁ be the M-Hom-orthogonal. They form a torsion pair and H₂=F₁[1]*C. The construction gives M∈H₂ and Hom_D(M,X[q])=0 for X∈H₂ and all q≠0. Thus F=Hom_D(M,−) is exact from H₂ to mod E, where E=End_A(M). It sends add M equivalently to the finite projective E-modules. Both torsion pairs exist without an approximation hypothesis. [The two tilted hearts](../../boundedness-counterexample/notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md#modules-of-projective-dimension-at-most-two)

Lifting any projective presentation in mod E to a map between objects of add M and taking its H₂-cokernel shows that F is onto isomorphism classes of objects. Thus F induces a surjection K₀(H₂)→K₀(mod E). Boundedness of the t-structure identifies the source with K₀(D)=K₀(mod A). Both groups are free of rank n(A), since M has n(A) distinct indecomposable summands. The map is an isomorphism. In particular every object of the Serre subcategory K=ker F has class zero in D.

Every Y∈K has the form U[1] with U∈F₁⊂H₁. Indeed applying F to the H₂ torsion sequence V[1]→Y→C_Y gives F(C_Y)=0, while every nonzero H₁-quotient of a sum of M receives a nonzero map from M. Put F_U=H⁻¹_std(U)∈F₀ and T_U=H⁰_std(U)∈T₀, using the original module cohomology. The equality [U]=0 yields [F_U]=[T_U] in K₀(mod A). Write d(Y) for their common composition length. This is positive for a nonzero Y.

## The Serre kernel has finite length

Given a short exact sequence Y′→Y→Y″ in K, its triangle shifted by −1 is a short exact sequence U′→U→U″ in H₁. The ordinary cohomology sequence is

    0 → F_U′ → F_U → F_U″ → T_U′ → T_U → T_U″ → 0.

If h is the length of the image of the middle connecting map, it follows that d(Y)=d(Y′)+d(Y″)−h. Thus d(Y)≥max(d(Y′),d(Y″)). Equality d(Y)=d(Y′)=d(Y″)>0 would make that connecting map an isomorphism F_U″≅T_U′. This is impossible for a nonzero object, since F₀ and T₀ intersect only in zero.

Every filtration of Y in K with nonzero successive factors has at most 2^{d(Y)}−1 factors. Prove this by induction on d(Y), with the zero case immediate. If a filtration of length at least 2^d existed, cut it into a subobject and quotient each with a filtration of length at least 2^{d−1}. Both would have value at least d by induction. Neither can have value greater than d, and equality for both was excluded. Consequently K is a length category, whether or not it has finitely many simple types.

## The second heart has finite length

The elementary argument below avoids localization in higher K-theory. Write ℓ for ordinary A-module composition length. Every X∈H₂ lies in standard degrees [−2,0] and satisfies

    ℓ H⁰_std(X) ≤ (ℓ M) dim_k F(X).

In fact X has an H₂-epimorphism onto its H₁ torsion term C_X, with kernel in F₁[1]. Hence H⁰_std(X)≅H⁰_std(C_X), and F(X)→F(C_X) is onto. The evaluation M^h→C_X in H₁ from a basis of Hom(M,C_X) is epic, since C_X is a quotient of a sum of M. Its degree-zero standard cohomology is onto, because its H₁-kernel is supported in standard degrees [−1,0].

Given an ascending chain X₁⊆X₂⊆⋯⊆X in H₂, exactness of F and finite dimensionality give N such that F(X_j) inside F(X) is constant for j≥N. Then Y_j=X_j/X_N belongs to K and is a subobject of one fixed Z=X/X_N. Taking H⁻²_std gives an injection H⁻²_std(Y_j)→H⁻²_std(Z) because the H₂ cokernel lies in standard degrees [−2,0]. Hence d(Y_j)=ℓH⁻²_std(Y_j) is uniformly bounded. The preceding filtration bound in K proves stationarity of the chain.

For a descending chain choose N such that F(X_j) is constant for j≥N. Then Y_j=X_N/X_j belongs to K and is a quotient of the fixed Z=X_N. The standard cohomology exact sequence contains

    H⁻¹_std(Z) → H⁻¹_std(Y_j) → H⁰_std(X_j).

It gives d(Y_j)=ℓH⁻¹_std(Y_j) ≤ ℓH⁻¹_std(Z)+(ℓ M)dim_k F(Z) by the degree-zero bound and the injection F(X_j)→F(Z). The epimorphisms Y_{j+1}→Y_j in the length category K now stabilize because their composition lengths are uniformly bounded. Thus the descending chain also stabilizes. This proves that H₂ is a length category. Any nonzero object there has nonzero class in K₀(H₂), by Jordan–Hölder. Every object of K has zero class, so K=0.

An alternative after the kernel length proof uses Quillen's abelian localization sequence. The functor F induces the Serre quotient H₂/K≃mod E. To see this, the projective presentation construction above is the fully faithful additive left adjoint L of F, with FL≅1. The counit has kernel and cokernel in K. On the semisimple E-modules L is exact since all short exact sequences there split. By dévissage their inclusion induces an isomorphism on K₁. Thus K₁(H₂)→K₁(mod E) is onto, and localization gives an injection K₀(K)→K₀(H₂). Its composite with F_* is zero and F_* is an isomorphism, hence K₀(K)=0. The length conclusion again gives K=0. The two standard ingredients are Weibel, The K-book, V §§4–5 (abelian dévissage and V.5.1). The elementary proof above requires neither ingredient.

## Generation by M

The H₂-evaluation onto any object H from copies of M is epic: applying F is onto, and the cokernel belongs to K=0. Strong projectivity, Hom_D(M,H[q])=0 for q≠0, gives natural isomorphisms

    Hom_D(M,X[b]) ≅ Hom_H₂(M,H^b_H₂(X))

for every bounded X and every b, by the finite truncation triangles. Start at X=A and its highest H₂-cohomology degree b. Lift the evaluation to a morphism from a finite sum of M[−b] to X. The cone is bounded above by b−1 in the H₂ t-structure. Repeat down to degree zero. Composing these triangles leaves a triangle P→A→Y→P[1], with P∈thick(M) and Y in H₂-degrees ≤−1. Since H₂ is contained in standard degrees [−2,0], Y has standard cohomology only in negative degrees. Hom_D(A,Y)=0. Therefore A is a direct summand of P. This proves thick(M)=per A. With the assumed self-orthogonality and finite projective dimension this is the classical tilting criterion.

One can also see the tilting coresolution explicitly from the degree range. After two forward HRS tilts A is in H₂-degrees [0,2]. The object P above is an iterated extension of terms from add M shifted by −b with b∈{0,1,2}. These give complexes in ordinary degrees 0,1,2: at each step the old object is supported in degrees >b and the extension attaches the degree-b term. Full faithfulness of Kᵇ(add M)→D on account of the self-orthogonality in nonzero shifts realizes all these attachments. A summand of such a complex has a representative in this same window by splitting a minimal complex in Kᵇ(add M). The summand representing A has cohomology only A in degree zero, giving an exact sequence 0→A→M⁰→M¹→M²→0. The initial injection proves faithfulness.

## Full rank for three-term presilting complexes

For a presilting P with n(A) indecomposable summands in three projective degrees, use the three-term diagram algebra B of Claim 18. Minimal diagrams for the summands and the 2n(A) elementary identity disks on the indecomposable A-projectives form a self-orthogonal module M of projective dimension at most two. Its number of summands is 3n(A)=n(B). Hence thick_B(M)=per B. The total complex functor from per B to per A sends the disk diagrams to zero and the minimal diagrams to the original summands. Its image contains every endpoint stalk projective of A, since the endpoint stalk in the diagram is B-projective. Thus thick_A(P)=per A and P is silting. [The diagram algebra and totalization](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms)
