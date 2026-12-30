# Compactness of the Wakamatsu functor for finite bimodules

Date: 2026-12-05T17:31:10+09:00
Agent: Codex /root/bigwakamatsu, with the supported-idempotent obstruction by /root
Status: proved/agent, without independent or owner review.

Let A be a finite-dimensional algebra over a field k and let T be a finite-dimensional faithfully balanced A–B bimodule with B=End_A(T)ᵒᵖ. Write D for k-duality on finite-dimensional bimodules and Triv(R)=R⋉DR for the symmetric trivial extension of a finite-dimensional algebra R. We use all left modules except where finiteness is indicated. Write H=Hom_A(T,−), and let (U,V) be a complete hereditary cotorsion pair in Mod A with core Add T.

## A compactness criterion for every finite bimodule in the construction

For a finite A-module X inflated to Triv(A) with zero action of DA let

    0 → X → V_X → W_X → 0

be a special V-preenvelope, meaning V_X∈V and W_X∈U. Consider the object S(X) of the Chen–Wei construction with these possibly infinite terms, using their cokernel formula. It is compact in the large stable category StMod Triv(B) **if and only if** X has a finite special V-preenvelope. Both later terms then have finite dimension. It suffices to test the inflated ordinary simple A-modules to determine whether this construction preserves all finite objects up to stable isomorphism. Compactness on those simples implies that U∩mod A and V∩mod A form a complete hereditary cotorsion pair in mod A with core add T. In particular any equivalence of the full stable categories obtained in this way would already require a finite good Wakamatsu module.

First, the counit T⊗_B H(V₀)→V₀ is an isomorphism for every V₀∈V. Completeness gives a sequence 0→V₁→T₀→V₀→0 with V₁∈V and T₀∈U; extension closure gives T₀∈U∩V=Add T. The sequence stays exact upon application of H because Ext¹(T,V₁)=0. Apply the construction once more to V₁ to get a two-term Add T presentation of V₀ inducing a projective presentation of H(V₀). The counit is an isomorphism on Add T, including arbitrary sums since T is finite. Right exactness of the tensor gives the asserted isomorphism.

The inflated X has zero structure map in Chen and Wei's formula, so its image as a B-module is

    H(V_X) ⊕ (DT⊗_A W_X).

Indeed DT⊗_A X→DT⊗_A V_X is monic: the dual of Tor₁ᴬ(DT,W_X) is Ext¹_A(W_X,T)=0, also when W_X is infinite. The other component of the cokernel map is zero. The ideal DB in Triv(B) sends H(V_X) into the second summand by the composite of DB=DT⊗_A T, the counit T⊗_B H(V_X)→V_X, and V_X→W_X. This action is onto by the preceding paragraph. It kills the second summand. Consequently there is an ordinary isomorphism

    S(X)/(DB)S(X) = H(V_X).

A compact object of StMod Triv(B) is stably isomorphic to a finite module. Indeed the finite simple modules are compact generators: vanishing of Ext¹ from them implies injectivity by finite-length induction and Baer's criterion. The compact objects are the thick closure of the generators, which is exactly the idempotent-complete stable category of finite modules. A stable isomorphism S(X)→N with N finite gives an ordinary isomorphism S(X)⊕Q≅N⊕P for projectives P,Q: adjoin a projective factor to the stable isomorphism to make it a split monomorphism, whose complement is zero stably.

Apply reduction modulo DB to this ordinary isomorphism. This functor sends every Triv(B)-projective to a B-projective. Now apply T⊗_B− and use the counit above to get

    V_X ⊕ U_Q ≅ F ⊕ U_P,

where F=T⊗_B (N/(DB)N) is finite and U_P,U_Q∈Add T. Every object of Add T is a direct sum of finite indecomposables in add T, by the equivalence with projectives over the Artin algebra B. Map X into V_X in the left side. Its image under the isomorphism is contained in a finite summand F₀ of the right side, by finite generation. The complement is again in Add T, by taking F and the finite support in U_P as F₀. Thus F₀ is a summand of V_X⊕U_Q and belongs to V. Dividing out by X shows that the finite cokernel F₀/X is a summand of W_X⊕U_Q and belongs to U. This is a finite special preenvelope.

Conversely a finite special preenvelope in the cokernel formula makes S(X) finite. Independence of choices uses only lifting and factorization for special envelopes: a difference of lifts vanishing on X factors through W_X→V′, and every map from U to V factors through the core by completeness. The induced difference therefore factors through L(Add T), consisting of projectives in Chen and Wei's construction. No duality on arbitrary modules is used.

If every inflated ordinary simple has compact image, all the simples have finite special preenvelopes. The special-envelope horseshoe builds finite such envelopes along every composition series: its middle V-term extends the two finite V-terms and its cokernel extends the two finite U-terms. The lifting is supplied by Ext²(U,V)=0. This gives finite special preenvelopes for all finite X. Taking those same choices for the underlying A-module of an arbitrary finite Triv(A)-module in the full Chen–Wei formula gives a finite representative for its image. The finite intersection U∩mod A supplies special precovers as well: from a finite projective surjection onto X, push the kernel into its finite special V-preenvelope and take the resulting pushout. The middle of the new surjection is an extension of a finite U-term by the projective and so lies in U. These two systems of special maps imply the cotorsion equalities in mod A by splitting, and heredity is inherited. Finite summands of Add T lie in add T. The finite complete hereditary core criterion from [the resolving counting thread](../../resolving-pic/notes/2026-10-08-195746-good-wakamatsu-equivalences.md), proved/agent, gives finite goodness.

For the split symmetric 50-simple algebra of [the Enomoto construction](../../enomoto-questions/notes/2026-12-03-114042-infinitely-many-orthogonal-self-orthogonal-modules-and-eno004.md), take T to be the regular module and a nonempty finite sum of its indicated nonprojective self-orthogonal modules. Then V=T^{⊥>0}, U=⟂₁V form a complete hereditary big cotorsion pair by Eklof–Trlifaj applied to T and its finite syzygies, including A. Its core is Add T. Indeed the T-evaluation epimorphism onto a member of V has kernel in V by the Hom long exact sequence and dimension shifting, and the direct sums of T lie in V since T has a resolution finite in every degree. This sequence splits on an object of the core. But T cannot be the core generator of a complete hereditary cotorsion pair in mod A. Its resolving left member would be contravariantly finite, and the [cosyzygy theorem for symmetric algebras](../../enomoto-questions/notes/2026-12-03-123909-contravariantly-finite-resolving-subcategories-over-symmetric-algebras.md), proved/agent, gives only ordinary projectives as its relative injectives. Therefore at least one of the 50 ordinary A-simples, inflated to Triv(A), has a genuinely noncompact big Wakamatsu image. An equivalence of the two entire stable categories would preserve coproducts and compactness.

## The second cotorsion class for finite bimodules

Assume in this section that A is split basic symmetric and T contains A as a summand. Let e∈B correspond to A and write T=⊕Tᵢ. Then eBe=A and T_B=eB. The functors associated to e are

    j_!W = Be⊗_A W = DT⊗_A W,     j_*W = Hom_A(eB,W) = Hom_A(T,W).

Indeed Be=Hom_A(T,A)=DT by the symmetric form; multiplication by e on the left is respectively right and left adjoint to these functors, with e j_! = Id = e j_*.

Even the subgroup of hypotheses supplying an inverse in Chen and Wei cannot hold for any such pair with a nonprojective summand of T. Suppose complete hereditary pairs (U,V) over A and (Y,Z) over B satisfied the required two equivalences Y=j_*V and Z=j_!U and core U∩V=Add T in all modules. Choose any nonzero B/BeB-module K. Such K exists when T has a nonprojective summand, since the identity of that summand does not factor through A-projectives. A special Y-precover gives

    0 → j_!U₀ → j_*V₀ → K → 0.

Applying e identifies U₀ and V₀ with a common W∈Add T. By the two adjunctions the map is then the canonical comparison β_W:Hom_A(T,A)⊗W→Hom_A(T,W), evaluating f⊗w at t by f(t)w. Its image is the subspace of maps through projectives. For any W one has ker β_W ≅ stable Hom_A(ΣT,W), as vector spaces. Take a finite injective copresentation T→I⁰→I¹ in selfinjective mod A. Its A-dual gives a projective presentation of Hom_A(T,A). Tensoring with W shows the domain of β_W is the cokernel of Hom_A(I¹,W)→Hom_A(I⁰,W), and β_W is induced by restricting to T. Its kernel therefore consists of maps ΣT→W modulo maps extending to I¹. These are exactly the projective-factor maps. For a finite W the kernel is dual to stable Hom_A(W,T) by symmetric stable Serre duality. Thus on any nonprojective indecomposable summand of T it is nonzero; on any projective A-summand the comparison is an isomorphism. Every member of Add T is a direct sum of finite indecomposables in add T (equivalence with projectives over the Artin algebra B). Both functors commute with these sums. Hence β_W cannot be both monic and have nonzero cokernel. This contradicts the special precover.

In fact for the natural pair the class Y=j_*(T^{⊥>0}) really is the left class of a complete hereditary cotorsion pair on all B-modules. It is resolving. Extensions of two members are preserved by e and by Hom_A(T,−) on the resulting sequence; comparison of the units gives the claim. For an epimorphism j_*X₁→j_*X₂, applying e and the Hom(T,−) long exact sequence shows its underlying kernel is again in T^{⊥>0} and the original kernel is its j_*-image. It contains B=j_*T. It is also definable: the conditions are eN∈T^{⊥>0} and that the adjunction unit N→Hom_A(T,eN) be an isomorphism. Each of the Ext, kernel and cokernel test functors commutes with products and filtered colimits (over an Artin algebra T has finite projectives in its resolution in every degree), and sends pure exact sequences to exact sequences by the filtered-colimit-of-split-sequences criterion. The class is deconstructible: take a transfinite pure filtration with factors of cardinality bounded by max(ℵ₀,|B|), using small pure submodules in the successive quotients. The factors stay in Y by pure submodule and quotient closure. Extensions and direct limits stay in Y, and it is summand-closed. Applying Eklof–Trlifaj to the resulting set of bounded members together with B gives its complete cotorsion pair. The promised obstruction is therefore at Z=j_!U even when the two separate completeness assertions are available.

## The actual trivial-extension endpoints

There is a numerical obstruction to *any* additive stable equivalence in this example. Suppose A is split basic symmetric with n simple labels, and T=A⊕M₁⊕⋯⊕Mᵣ with distinct split indecomposable nonprojective Mᵢ; split means their endomorphism division residues are k. Set Hᵢⱼ=dim_k stable Hom_A(Mᵢ,Mⱼ). Then

    dim_F₂ (K₀(stmod Triv(A)) ⊗ F₂) = n,
    dim_F₂ (K₀(stmod Triv(B)) ⊗ F₂) = n+r−rank_F₂(H+Hᵗ).

Indeed for any split basic D₀ the ordinary Cartan matrix of its trivial extension is C+Cᵗ. Its stable Grothendieck group is the cokernel of this matrix. For symmetric A its Cartan is symmetric. For B the entries of C_B are dim Hom_A(Tᵢ,Tⱼ) in one of the transpose conventions. The projective-factor dimensions form a symmetric matrix, by [projective-factor duality](2026-12-05-162934-matching-boundary-simples-and-interior-corners.md). The stable Hom entries outside the additional r-by-r block vanish. Reducing C_B+C_Bᵗ modulo two gives the asserted extra block. For split symmetric endpoints, arbitrary additive stable equivalences preserve this stable Grothendieck group. On the node-free pieces the objectwise cone and suspension transport of [the support descent argument](2026-11-19-092159-descent-by-composition-factors.md) preserves its presentation; the isolated symmetric radical-square-zero blocks are split dual-number blocks and contribute matching copies of ℤ/2.

In particular H+Hᵗ would have to be nonsingular modulo two and r even. In the Enomoto examples the stable endomorphism algebra is k[ε]/ε² and the distinct Mᵢ are pairwise orthogonal in degree zero by the linked construction, proved/agent. Thus B is split and H+Hᵗ is zero mod two. The two dimensions are exactly 50 and 50+r in every characteristic-zero field of that construction. This excludes these pairs outright. It extends the elementary parity obstruction for trivial extensions, since an alternating matrix mod two always has even rank.

The source for the finite Wakamatsu functor is Xiao-Wu Chen and Jiaqun Wei, [arXiv:1610.09649v1](https://arxiv.org/abs/1610.09649v1), source lines 214–275 (cokernel), 290–351 (exact triangles) and 388–425 (two pairs and inverse). Its finite good-cotorsion-pair implication is also recorded in [the resolving counting thread](../../resolving-pic/notes/2026-10-08-195746-good-wakamatsu-equivalences.md). The compactness argument above uses the indicated large-module cokernel objects directly and does not infer a large equivalence from the finite theorem.
