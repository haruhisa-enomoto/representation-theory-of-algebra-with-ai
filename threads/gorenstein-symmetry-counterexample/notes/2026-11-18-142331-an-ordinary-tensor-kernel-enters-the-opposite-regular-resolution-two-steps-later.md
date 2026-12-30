# An ordinary tensor kernel enters the opposite regular resolution two steps later

Date: 2026-11-18T14:23:31+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Let Γ be a split directed algebra of finite global dimension with P₀=Γe₀ the one-dimensional projective at a sink. Form the intermediate triangular algebra Λ with column P₀ and new simple T at p. Use the [induced rows and signed first product](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md), with arbitrary old ideal J′ and structural action, intermediate right Γ-module C generated at zero and full ordinary first product f:M→J′e₀. Write W=ker f and d=dim C e₀. If d≥2 and C⊗Γ f has a nonzero kernel, the ordinary left regular injective dimension is infinite. There is no restriction on the generators or the projective dimension of W. For the nonsplit row of the [750-dimensional model](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md), the ordinary right regular injective dimension is infinite as well under these hypotheses.

Let Q′=−⊗^L_Λ K and Q=K⊗^L_Λ−. Write Ind for right induction from Γ, DT for the projective right simple at p and S₀ʳ=D P₀. For any right Γ-complex Z the signed triangle is

    (Z⊗^L_Γ M)⊗ₖDT → Ind(Z⊗^L_Γ J′) → Q′ Ind Z.

Evaluation at p identifies its field cone functorially with (Z⊗^L_Γ W)[1] by the exact sequence of f. The boundary to the first term shifted by one is induced at p by W→M, up to the common cone sign. In particular a class x∈C⊗W with nonzero image in C⊗M gives a split inclusion of DT[1] into Q′ Ind C. Indeed a map from DT[1] represents the degree-one field class x, and the boundary followed by any field functional taking the image of x to one supplies its retraction. Since Q′DT=Ind C, this shift recurs at every even right tensor power.

The signed column at p splits as K eₚ≅Tᵈ⊕iW[1]. Its homology is as indicated because f is onto, and pdΛ T=1 kills the connecting two-extension. In the opposite p evaluation Q′D(K eₚ)→D(Λeₚ) the source therefore contains (Ind C)ᵈ. The target is Ind S₀ʳ. By induction adjunction the maps on these d copies are induced by some right Γ-maps t₁,…,t_d:C→S₀ʳ. This description holds for any choice of the splitting.

Since C is generated at zero, the natural map C e₀⊗ₖW₀→C⊗Γ W is onto. Right exactness and the assumed kernel give c∈C e₀ and w∈W₀ such that x=c⊗w has nonzero image in C⊗M. Choose a nonzero tuple (b₁,…,b_d) with Σ b_j t_j(c)=0, possible because S₀ʳe₀ is one-dimensional and d≥2. Apply Q′ once more to the p evaluation. The field class (b_j x) in the direct summand (Q′ Ind C)ᵈ again gives a split DT[1] by the boundary retraction. Its composite to Q′ Ind S₀ʳ vanishes. Under the functorial field identification this composite represents Σ b_j t_j(c)⊗w in S₀ʳ⊗Γ W, which is zero. Hence the tensor of the opposite regular cone contains DT[2]. Its recurrence proves infinite left regular injective dimension by the [signed criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md).

On the forward side, the field of Q²X is the cone of (C⊗^L M)⊗ₖXₚ→(C⊗^L J′)⊗^L_Γ XΓ. It factors through C⊗^L f. A degree-zero kernel splits Xₚ[1] from this field complex. For the nonsplit row with resolution G₄³→G₀³ and vector (3,15,30,30,12), the forward p regular cone has field Euler characteristic 1−3(3−12)=28, independently of f and the added ideal. Its field thus survives all even powers, proving infinite right regular dimension.
