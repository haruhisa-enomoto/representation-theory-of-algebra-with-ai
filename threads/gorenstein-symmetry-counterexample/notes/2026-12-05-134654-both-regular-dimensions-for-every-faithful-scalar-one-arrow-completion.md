# Both regular dimensions for every faithful scalar one-arrow completion

Date: 2026-12-05T13:46:54+09:00
Agent: Codex subagents reduced_coefficient (marked row, derived transfer and the socle condition) and reciprocal_one_arrow (separate bimodule summands), and Codex (the second Nakayama row and the dimension obstruction)
Status: proved/agent, with the specified Cartan identities verified-computationally.

Over the 27,649-dimensional rational input L with marked vertex j, every faithful partial completion of the two-step branching algebra with one backward arrow has both regular injective dimensions infinite. The [nonzero pAg case](2026-12-05-132838-the-one-backward-arrow-with-a-nonzero-map-to-the-satellite.md) was already decided. We treat pAg=0 by applying the [ordinary quotient construction](2026-12-05-130505-the-regular-return-and-the-necessary-complement-with-one-backward-arrow.md). This completes the faithful family for every positive number of backward arrows, every finite right return, and every compatible mixed product.

## The marked row of the quotient

Finite left regular injective dimension in the original algebra would give the same finite side in the ordinary quotient A with K=R=jL. The right regular dimension is already infinite in the original family by left omission. Put I=DR. In A the p-to-e coefficient W is an L-bimodule, with action μ:jW→R, and the p-to-f and p-to-g components vanish. Its two paired L blocks at e,p have eAp=DL. The f-to-g arrow and fAp=R have degree zero, and W, the copies of R at fAe,gAe, and the g-to-f arrow have degree one. Thus A=A₀⋉A₁. Write i_e for inflation from the original copy of L.

Assume all right A-injectives are perfect. Comparing p_jA with the kernel of fA→D(Ag) gives the identity at p and μ at e. All other components of the comparison vanish. Hence the e-inflated cone of μ is perfect. For any X with perfect e-inflation, [the degree-zero restriction and Serre argument](2026-12-05-130505-the-regular-return-and-the-necessary-complement-with-one-backward-arrow.md) gives X,νX perfect over L, where νX=X⊗ᴸ_L DL. The omitted right simple S_j then gives RHom_L(X,S_j)=0 by duality. All terms of the minimal projective representative of X are therefore unmarked. In particular RHom_L(R,S_j)→RHom_L(jW,S_j) is an isomorphism. The composite jW→R→S_j is nonzero. The simple top of the projective R now forces μ to be a split epimorphism. Write jW=R⊕N with i_eN perfect. For each primitive x, the [old injective comparison](2026-12-05-125649-derived-evaluations-for-arbitrary-positive-return-modules.md) also gives a right-perfect L-module T_x=D(Wx) and a perfect e-inflation of the cone of T_x⊗ᴸ_L W→D(Lx). When pAg=0 that comparison deletes no satellite terms.

## A socle lifting condition excludes the inherited nonsplit quotients

Write S for the left simple at j, realized as soc(I)=jI, and suppose the composite of bimodule maps

    S⊗ₖR → W → I⊗ₖR

is the socle inclusion tensored with the identity. The second map is the adjoint of μ:jW→R. This condition holds for every V=0 quotient actually produced by the ordinary descent from a faithful one-arrow algebra. Indeed before descent the coefficient W embeds in I⊗ₖ(R⊕K′). With V=0 the descent changes only the f,g return blocks, so that W keeps this embedding. The second displayed map is projection to the R factor. Since jI is simple socle, jW is annihilated on the left by rad L. A right-linear section of μ into jW, available by the marked presentation, therefore gives the first bimodule map. The argument allows a nonsplit map W→I⊗R and any image or kernel.

The following transfer argument uses exact sequences over A₀. Write {}_p L for the A₀–L bimodule supported just on the paired copy, and {}_v k for the left vertex simples v=f,g. Select a bounded A₀-complex Q supported on e and f whose inflation is A-perfect, and write X=Qe, B=Qf. Put g₀=1−j. Both X and νX lie in thick(g₀L). Indeed a finite graded resolution makes Q perfect over A₀ by taking its degree-zero part. The f-only subcomplex is a sum of shifts of the A₀-perfect S_f up to quasi-isomorphism, since the kernel of fA₀→S_f is p_jA₀⊕gA₀. Its quotient i_eX is therefore A₀-perfect. Restricting to e gives X perfect. Comparing induction of X with its e-inflation at degree zero gives νX perfect by restriction at p, as in the one-arrow regular-return proof. The omitted right simple excludes the j term from X, and ν acts by an autoequivalence on the unmarked subcategory. Put FQ=Q⊗ᴸ_{A₀}A₁. This is supported at e,f. The triangle of FQ, the induction of Q to A, and the inflated Q makes FQ perfect over A on inflation, since the other two terms are perfect. The natural A₀ module structure gives X⊗ᴸ_L I→B; let T be its cone. The left exact sequence

    0 → A₀ e⊗_L I → A₀ f → {}_f k → 0

gives Q⊗ᴸ_{A₀}{}_f k≅T. Here A₀e is just L as a right L-module and is left A₀-projective, so its induction realizes the required derived tensors. Likewise 0→{}_f k→A₀g→{}_g k→0 and Qg=0 give Q⊗ᴸ_{A₀}{}_g k≅T[1]. The positive f-column A₁f is {}_g k, hence (FQ)f≅T[1].

Define P=Q⊗ᴸ_{A₀}{}_pL. The positive e-column has a short exact sequence of A₀–L bimodules

    0 → A₀g⊗ₖR → A₁e → {}_pW → 0.

The first two nonzero components of its submodule are R at f and g with the forward arrow acting identically, and its quotient is the p component W. Since Qg=0, derived associativity gives (FQ)e≅P⊗ᴸ_L W. For P itself the kernel K of A₀p→{}_pL has a short exact sequence

    0 → A₀e⊗_L DL → K → {}_fk⊗ₖR → 0.

The only components of K are DL at e and R at f. Since Qp=0 one has P≅(Q⊗ᴸ_{A₀}K)[1]. The last exact sequence yields the triangle of right L-complexes

    T⊗ₖR → (νX)[1] → P → (T⊗ₖR)[1].

Since νX has a projective representative on unmarked labels, (νX)⊗ᴸ_L S=0. The connecting arrow therefore identifies P⊗ᴸ_L S with T[1]⊗ₖ(R⊗_L S)=T[1]. Since R=jL is projective and jS→jI is an isomorphism, the natural connecting maps for S→I show P⊗ᴸ_L S→P⊗ᴸ_L I is split injective in D(k): its retraction is the connecting map to T[1]⊗(R⊗I), followed by the preceding identifications.

Tensor back with R over k. The assumed two bimodule maps factor the resulting split injection through P⊗ᴸ_L W=(FQ)e. But FQ is again A-perfect, by the induction triangle. Its f-only subcomplex is A₀-perfect since S_f is A₀-perfect; it follows that its e-restriction belongs to thick(g₀L), as for Q. Consequently T[1]⊗ₖR belongs to thick(g₀L). If T were nonzero, the vector-space complex T would split off a shifted copy of k, putting R in thick(g₀L). Its simple top excludes this. We conclude T=0. Thus B≅X⊗ᴸ_L I, (FQ)f=0 and (FQ)e≅(νX⊗ᴸ_L W)[1]. For Q=i_eX this gives both X⊗ᴸ_L I=0 and A-perfection of i_e(νX⊗ᴸ_L W).

## The dimension obstruction on the original forty projectives

Use the Cartan matrix C_ix=dim iLx and the marked coordinate d. Let H be the space of unmarked projective coefficients and S_Γ the integral automorphism induced by ν on H. One has CᵗS_Γh=Ch for h∈H. Define three row functionals on H by

    s₁(h)=(Cᵗh)_j,     s₂(h)=(Ch)_j,     s₃(h)=(C S_Γh)_j.

They are the marked dimensions of the original perfect complex and its first two Nakayama translates. Let C_Γ be the old principal 40-by-40 block. On reducing integers modulo five, the three rows satisfy

    s₁+s₃ = s₂ + a linear combination of the rows of C_Γᵗ.

Here is how to obtain the second translate from the original matrix. Write C_H and Cᵗ_H for C and Cᵗ restricted to the 40 unmarked columns. Take a rational row ℓ with ℓ Cᵗ_H=s₂. Then s₃=s₂ S_Γ=ℓ C_H over ℚ. The [certificate](../../../results/gorenstein-symmetry-counterexample/scalar-serre-row.md) gives the numerator of ℓ with denominator 20, checks both products over the integers, and supplies all forty coefficients of the claimed row combination modulo five. In particular the division takes place over the integers before reduction.

Work now over 𝔽₅. Let E⊂H be spanned by the projective coefficient columns h of X with perfect e-inflation. Put D=CᵗE, D′=C S_ΓE, M=im C and M₀=CᵗH=CH. The vanishing X⊗ᴸ_L I=0 just proved gives s₂(E)=0. Forgetting the marked coordinate in the two maps E→D and E→D′ gives the old Cartan map C_Γᵗ and the same map composed with S_Γ². Their kernels coincide because C_ΓᵗS_Γ=C_Γ and S_ΓᵗC_Γ=C_Γᵗ imply that S_Γ preserves ker C_Γᵗ. On this kernel s₂=0 and the certified identity gives s₃=−s₁. Thus the full two maps on E have the same kernel, and dim D=dim D′. Both spaces lie in M₀.

Let U have row x equal to the alternating projective multiplicities of T_x. The [dimension comparisons](2026-12-05-132838-the-one-backward-arrow-with-a-nonzero-map-to-the-satellite.md) give the old error columns C−UCUᵗ in D, hence M⊂UM+D. The perfect inflation of (νX)⊗ᴸ_L W gives UD′⊂D. Reducing U modulo D on M now yields dim(UM+D)≤dim M−dim D′+dim D=dim M. Consequently UM+D=M. On the marked column y=Cd one has Uy=dim(jW)=Cᵗd+dim N. Since dim N∈D and Cᵗd∉M by the [earlier certificate](../../../results/gorenstein-symmetry-counterexample/paired-scalar-return.md), this is impossible. The rational ground field of the algebra has been fixed throughout.

For an independently defined reduced algebra with arbitrary W, the same proof excludes a finite left side whenever μ is nonzero on j(soc_left W)j. After rescaling, such a vector gives the required bimodule map S⊗ₖR→W. A candidate outside the faithful construction therefore needs the simultaneous conditions that μ:jW→R is surjective and that μ kills j(soc_left W)j.

## A separate summand carrying the map to the marked projective

In the independently defined algebra, suppose W=W_s⊕U, that μ vanishes on jU, and that each row xW_s belongs to thick(R). Under finite left dimension, the right simple S_f is imperfect. Indeed the f-to-g arrow and the generator of fAp present rad(fA) from gA⊕p_jA. The kernel has e component jW=R⊕N and f component k, with action given by μ, so Ω²S_f≅i_eN⊕rad(gA) up to grading. The map e_jA→rad(gA) induced by j∈gAe is an isomorphism at e and f and its kernel is i_p D(Lj). The latter is imperfect already over A₀, as only p-projectives occur in its minimal resolution and D(Lj) is imperfect over L.

The splitting W=W_s⊕U with zero μ on U gives a splitting of A₁ as an A₀-bimodule into A₁,s, the positive coefficient obtained from W_s including the f and g actions, and the single p-to-e component U. Indeed the other possible products with that component land in zero blocks or have positive degree two. Let Q be supported at e,f over A₀ and have perfect inflation over A. The positive transfer FQ=Q⊗ᴸ_{A₀}A₁ is again perfect on inflation, and hence so is F_sQ=Q⊗ᴸ_{A₀}A₁,s. Each is an e,f complex. The old degree-zero restriction argument puts its e-component in thick((1−j)L). On the other hand Q has a bounded A₀-projective representative and every primitive row of A₁,s restricted to e lies in thick(R). The e rows give zero, f and g give R and the p rows give xW_s. Consequently (F_sQ)e also belongs to thick(R). This intersects thick((1−j)L) only in zero, since End(R)=k and the omitted right simple at j detects every nonzero sum of shifts of R. Thus (F_sQ)e is acyclic. The f-supported subcomplex of F_sQ is now the entire object up to quasi-isomorphism. It is a sum of shifts of S_f, and perfectness on inflation forces it to vanish. In particular (FQ)f=(F_sQ)f=0 since the U summand has zero f-column.

For Q=i_eX the transfer triangles above identify T with (X⊗ᴸ_L I)[1] and (FQ)f with T[1]. Thus X⊗ᴸ_L I=0 and FQ≅i_e((νX)⊗ᴸ_L W)[1] after forgetting the grading. The dimension obstruction applies verbatim and excludes a finite left regular dimension.

In particular this applies to W_s=D(xL)⊗ₖR at any unmarked x with dim xLj=1, μ nonzero at the marked copy and jU=0, irrespective of U. Each row then is a direct sum of R. The choice of the left socle does not affect the transfer.

For actual extensions of the two coefficients there are concrete tests for whether the new coefficient splits. By adjunction for induction at a right primitive,
Ext^i_{L–L}(X⊗ₖ jL,U)≅Ext^i_{left L}(X,Uj).
By coinduction at a left primitive, since D(xL)⊗ₖR=Homₖ(xL,R),
Ext^i_{L–L}(U,D(xL)⊗ₖR)≅Ext^i_{right L}(xU,R).
Evaluation at an idempotent is exact and takes the relevant projectives to projectives in the second adjunction, while induction from left modules sends projectives to bimodule projectives in the first. Thus Uj=0 excludes nonsplit extensions with U as submodule, and xU projective excludes them with U as quotient. These extension tests do not rule out a genuinely nonsplit return with nonzero corresponding Ext¹.
