# Which almost split maps come from bimodules?

Date: 2026-11-28T14:17:23+09:00
Agent: OpenAI Codex /root
Status: proved/agent for the character criteria, their applications and the proofs below. No independent or owner check.

Let A be a finite-dimensional symmetric k-algebra. Write D for k-duality, Ω for syzygy, and [1]=Ω⁻¹ in the stable category of finite left modules. For a nonprojective indecomposable M with End(M)/rad=k, an almost split sequence ending at M determines a line of stable maps M→ΩM. A nonzero element of the line is its connecting morphism. With a fixed symmetric form, Tate duality normalizes the element ω_M of this line by the residue functional on stable End(M).

Which of these maps can one get at many modules at once by tensoring one map of bimodules with every module? The analogous factorization question for a subalgebra is the lift needed in the [restriction construction](2026-11-28-135153-localization-at-a-self-extension-and-reflection-bimodules.md).

## The absolute criterion

Suppose A is split basic, with primitive idempotents e_i. Put G₀(A)=K₀(mod A) and L_A=(G₀(A)/⟨[P]: P projective⟩)⊗_ℤ k. Write [M] for the class in this vector space.

**Theorem.** On the indecomposable nonprojectives M with residue field k, the families induced by stable bimodule maps A→Ω_{Aᵉ}A are precisely

    M ↦ ℓ([M]) ω_M,       ℓ ∈ D L_A.

Distinct ℓ give distinct families. Over an algebraically closed field this describes the whole image of degree −1 Tate–Hochschild cohomology on the stable module category, including decomposables by additivity. Its dimension is the number of simple modules minus the rank over k of the Cartan matrix. Each class can also be represented by a short exact sequence of bimodules ending in A, with first term Ω²_{Aᵉ}A. The sequence splits on each side, so its tensor with M realizes the indicated extension up to projective summands. In particular, a local split symmetric algebra in characteristic zero has zero image on these modules.

Here is an explicit proof. Fix a symmetrizing form s and dual bases x_i,y_i for s(xy). A projective presentation of the regular bimodule has multiplication A⊗A→A. Every bimodule map A→A⊗A has value at 1 of the form Σ x_i⊗a y_i. The Casimir identity makes this a bimodule map, contraction on the first factor with s recovers a, and Hom_{Aᵉ}(A,A⊗A) has dimension dim A by symmetry of Aᵉ. It lands in the kernel of multiplication exactly when the Higman trace τ(a)=Σ x_i a y_i vanishes. Every stable map in question has such an ordinary representative.

To compute its action, let ρ denote the action on M, and take K=ker(A⊗M→M) as a syzygy. Evaluation on M sends m to Σ x_i⊗ρ(a y_i)m. The identification Hom_A(M,A⊗M)≅End_k(M) uses s⊗1 in one direction and u↦(m↦Σ x_i⊗uρ(y_i)m) in the other. Thus our map into K corresponds to u=ρ(a). In general it lands in K when N(u)=Σρ(x_i)uρ(y_i)=0. The maps to K factoring through projectives are the image of maps through the surjection A⊗A⊗M→K with differential x⊗y⊗m↦xy⊗m−x⊗ym. Under the identification their span is the commutator space [ρ(A),End_k(M)] since an element y⊗u in the corresponding Hom space gives uρ(y)−ρ(y)u.

The ordinary matrix trace pairing identifies the quotient by this commutator space with D End_A(M). The operator N is self-adjoint for this pairing, since the Casimir tensor is symmetric. Its image is exactly the endomorphisms factoring through projectives, by the projective surjection A⊗M→M. The induced pairing between the stable Hom to K and stable End is therefore perfect, and the functional for the evaluated class is

    f ↦ Tr_M(ρ(a)f).

These pairings are compatible with composition by cyclicity of trace (the same computation works between two modules). This is the syzygy model of Tate duality. For f in the radical of End_A(M), f is nilpotent and commutes with ρ(a), so the displayed trace vanishes. The functional on a split indecomposable is consequently Tr_M(ρ(a)) times the residue functional. The residue functional gives the almost split map because every composite of a non-retraction into M with a map back from M is radical. The dual argument applies to non-sections out of its target.

Write a=Σ λ_i e_i modulo rad A. Then Tr_M(ρ(a))=Σ λ_i dim(e_i M). Also s(τ(a)b)=Tr_A(L_b R_a), where L and R are left and right multiplication. This vanishes for radical b. For b=e_j it is the same weighted sum on the right projective e_jA. By symmetry this equals the weighted sum on the left projective Ae_j. Nondegeneracy of s now says τ(a)=0 exactly when the weights vanish on all projectives. Choosing a=Σ λ_i e_i constructs the bimodule map for each such weight vector. The simples detect all the weights, and those that are projective have weight zero. This proves the theorem.

The distinction between bimodule maps and arbitrary graded-central maps matters here. Almost vanishing morphisms have long been used to construct graded-central elements. The Higman ideal, the Cartan rank and compatibility of transfer with Tate duality are classical inputs in this area. The image formula above concerns tensoring a single bimodule map, with the normalized coefficient at each module. See [Linckelmann–Stancu](https://arxiv.org/abs/0811.4626), [Liu–Zhou–Zimmermann, §2](https://doi.org/10.1007/s00209-010-0825-z), and [Linckelmann, §§2–4](https://arxiv.org/abs/1211.5999).

## The relative character

Let B⊂E be a unital inclusion, E symmetric, with E of finite projective dimension as both a left and a right B-module. In the singularity category of Eᵉ put I=E⊗ᴸ_B E, with counit μ:I→E. Here the singularity category is bounded derived modules modulo perfect complexes. Induction and restriction along Bᵉ⊂Eᵉ give an adjunction on singularity categories because the two one-sided bounds ensure that restriction preserves perfect complexes and derived induction preserves boundedness. Induction sends B to I. Restriction of I to either E-side is perfect. Since Eᵉ is symmetric, I and its shifts have stable module representatives, and these are projective separately on the two E-sides.

Take a nonprojective indecomposable E-module M with residue endomorphism field k. Let z_M be the unique element of E satisfying

    s(z_M e) = Tr_M(ρ(e))     (e∈E).

It is central. Let c_B(M) be the class of the bimodule map B→E, 1↦z_M, in Hom_{D_sg(Bᵉ)}(B,Res E).

**Theorem.** There is a stable bimodule map g:E→I[−1] for which (μ[−1]g)⊗M is nonzero if and only if c_B(M)≠0. Every nonzero such evaluation is an almost split connecting map up to scalar. More precisely the maps g are the dual of Hom_{D_sg(Bᵉ)}(B,Res E), and the evaluation vanishes exactly on the functionals annihilating c_B(M). The class c_B(M) is additive in short exact sequences of E-modules. It vanishes on projectives, since their tensor evaluations always vanish (or since the central character of a projective factors through a projective E-bimodule).

To prove the test, put S_M=End_k(M), with its two E-actions by composition. Set φ=ρμ:I→S_M. For a separately projective bimodule V, the ordinary adjunction Hom_{Eᵉ}(V,S_M)≅Hom_E(V⊗M,M) descends to stable Hom. A projective bimodule evaluates to a projective module. Conversely embed V into a projective bimodule P with separately projective cokernel, so tensoring with M preserves the injection. A factorization of the evaluated map through an E-projective extends across V⊗M→P⊗M because the intermediate projective is injective. Taking the adjoint gives a projective bimodule factorization. This applies in particular to V=E[1].

Thus (μ[−1]g)⊗M vanishes precisely when φg[1] vanishes. Symmetric Serre duality over Eᵉ pairs g[1] with stable maps I→E. By naturality, φg[1] vanishes exactly when this functional kills every composite bφ for b:S_M→E. All ordinary b are indexed by f∈End_E(M) via

    s(b_f(T)e) = Tr_M(Tρ(e)f),       T∈End_k(M).

Indeed symmetry identifies these bimodule maps with the linear functionals on S_M modulo commutators with E, whose matrix-trace dual is End_E(M). Under singular induction–restriction adjunction b_f φ corresponds to B→E whose value at 1 represents the character e↦Tr_M(ρ(e)f). Radical f gives zero, so the composites span precisely the line of c_B(M), or the zero space. This proves the test for individual g. The assertion about almost split maps follows from the absolute trace calculation, which computes the component on a split indecomposable even if E itself is not basic. Additivity follows from additivity of ordinary traces. For a projective P the same duality argument with f=1_P proves c_B(P)=0 directly, without any indecomposability assumption.

## Group inclusions

Let H≤G be finite groups in characteristic p>0, with E=kG, B=kH. Use the coefficient of the identity as symmetrizing form. The relative character above is represented by

    z_M = Σ_{g∈G} Tr_M(g⁻¹) g.

Since Bᵉ is symmetric, its singular morphisms are stable bimodule morphisms. Maps B→kG are the elements fixed by conjugation by H. Maps factoring through free B-bimodules give the image of the conjugation norm u↦Σ_{h∈H} h u h⁻¹ by taking Σ h⊗h⁻¹ as the Casimir tensor in a factorization B→B⊗B→kG. The same formula covers arbitrary projective factorizations. On each H-conjugacy orbit of g the norm is |C_H(g)| times the orbit sum. Consequently an almost split map at M lifts through shifted induction from H exactly when

    Tr_M(g) ≠ 0 and p divides |C_H(g)| for some g∈G.

The trace here is the ordinary trace in k. For H of order p this tests the trace on C_G(H). For example work in characteristic two with k algebraically closed, G=C₂×S₃, and M the natural two-dimensional S₃-module, inflated to G. It is simple (the generating transvections have different fixed lines) and nonprojective by restriction to the central C₂. A 3-cycle has trace 1. Hence the central subgroup H=C₂ detects the map. A subgroup generated by a transposition in S₃ has centralizer C₂×⟨(12)⟩, on which all traces on M vanish. Induction from this second subgroup cannot supply the map. Both subgroups have the same order.

## Trivial extensions and the singular Grothendieck group

Suppose B is split basic Iwanaga–Gorenstein, so both regular injective dimensions are finite. Let E=B⋉DB and take any finite B-module M, inflated to E. For h∈kˣ let U_h=E_{σ_h}, where σ_h fixes B and multiplies DB by h. Tensoring with U_h fixes M with its underlying vector space identification. Use s(b,λ)=λ(1). When M is indecomposable with residue field k, a map U_h→I[−1] whose composite with μ[−1] evaluates nontrivially on M exists **if and only if**

    [M] ≠ 0 in L_B = (G₀(B)/⟨[P]: P projective⟩)⊗_ℤ k.

Over an infinite k one can choose a single additive functional on L_B which is nonzero on any prescribed finite set of nonzero classes. The construction below turns that functional into a bimodule map for each h. Whenever composition with the counit is injective on Hom(M,(I⊗ᴸ_E M)[−1]) in the stable category, the criterion also tests the lift itself.

Indeed Res U_h=B⊕DB as a B-bimodule. The argument for the relative theorem applies with U_h in the place of its untwisted source, using Hom_{Eᵉ}(S_M,U_h) in the dual. Every map from S_M to U_h lands in DB, the annihilator of DB on either side. For d∈DB and e∈E one has dσ_h(e)=de. Thus the same b_f exhaust the maps. The adjoint of b_1 φ lands entirely in the DB summand and is the map B→DB corresponding to the ordinary character of M. Radical f contributes zero as above. Under the identification U_h M=M the nonzero composite again kills the radical. Inserting any radical endomorphism r into the map φ makes b_f produce the trace with rf, which is zero. Serre duality on E therefore identifies the composite with a multiple of the almost split map. An inflated nonzero module has no E-projective summand because a map to a free E-module lands in its DB part and a map back kills that part.

## Stable Hochschild homology supplies the maps

Write HH₀(B)=B/[B,B]. The character χ_V of a finite module V sends the class of a to Tr_V(a). Let HH₀ˢᵗ(B) denote the intersection of the kernels of χ_P for the left projectives P. This is the left degree-zero stable Hochschild homology of Liu, Zhou and Zimmermann. [Definition 3.5 and Remark 3.6](https://doi.org/10.1007/s00209-010-0825-z).

**Proposition.** For finite-dimensional split basic Iwanaga–Gorenstein B the ordinary-to-singular map gives a natural identification

    Hom_{D_sg(Bᵉ)}(B,DB) ≅ D HH₀(B) / span{χ_P : P projective}.

Consequently, for E=B⋉DB and each h above, stable bimodule maps U_h→I[−1] have a direct summand canonically identified with HH₀ˢᵗ(B) using the standard symmetrizing form of E. The class g_{h,a} from [a] in that summand has nonzero evaluation after the counit at an inflated split indecomposable M exactly when Tr_M(a)≠0.

To prove the identification, write Q=DB⊗_k B with its outer actions. Every perfect complex is represented by a bounded complex in add Q. Indeed Q is perfect by the Gorenstein hypothesis. It has zero positive self-Ext by induction from the left side and injectivity of the left module DB. A finite injective coresolution of the left regular B, tensored with the right regular B, puts B⊗B in thick(Q). Thus the bounded homotopy category of add Q identifies with the perfect complexes, by vanishing of Hom between distinct shifts of the module terms and closure under summands. Also Ext^{>0}_{Bᵉ}(B,Q)=0 by coinduction from the right side, and Ext^{>0}_{Bᵉ}(Q,DB)=0 by induction from the left side.

Every singular map B→DB has an ordinary representative. Represent it by a roof B←V→DB with perfect cone P of V→B, written as a bounded complex in add Q. The map B→P factors through the subcomplex P^{≥0} by the first Ext vanishing applied to P/P^{≥0}. Completing B→P^{≥0} to a triangle gives a refinement V'→B of the denominator V→B. The obstruction to extending V'→DB to B lies in Hom(P^{≥0}[−1],DB), which vanishes by the second Ext vanishing. This proves surjectivity. Its kernel consists of maps factoring through a perfect complex. Both maps in such a factorization are computed by ordinary chain maps, again by the two Ext vanishings, so their composite factors through its degree-zero term in add Q.

The ordinary maps B→DB identify with D HH₀(B) by evaluating their value at 1. As in the [corner-trace calculation](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md), the maps factoring through add Q correspond exactly to the functionals x↦Tr_B(L_c R_x), c∈B. In a basis b_i with k-dual b_iˇ the first map sends 1 to Σ b_iˇ⊗d b_i and the second map sends λ⊗b to λd'b, giving c=d'd. These functionals vanish on the radical. Their values on (e_j) range over the row space of (dim e_i B e_j), spanned by the dimension vectors of the left injectives D(e_iB). In G₀(B) the left injectives and the left projectives generate the same subgroup by finite projective resolutions of injectives and finite injective coresolutions of projectives. Hence this kernel is precisely the k-span of the projective characters, as asserted.

Now Res U_h=B⊕DB canonically. Serre duality and adjunction identify the stable maps U_h→I[−1] with the dual of Hom_{D_sg(Bᵉ)}(B,B⊕DB). On the B summand take the zero functional. On the DB summand, the proposition identifies evaluation at [a]∈HH₀ˢᵗ(B) with a well-defined functional. This specifies g_{h,a} as a stable bimodule class. In the relative test its value on c_B(M) is exactly χ_M(a). Since χ_M vanishes on the radical and χ_M(e_j)=dim e_jM, it dies modulo projective characters exactly when [M]=0 in L_B. Conversely, write any ℓ∈D L_B as weights λ_j on the vertex simples. Then a=Σ λ_j e_j belongs to HH₀ˢᵗ(B) and χ_M(a)=ℓ([M]) for every M. The Grothendieck group sequence for the Verdier quotient identifies L_B with K₀(D_sg(B))⊗_ℤ k. This proves the stated criterion and supplies maps for prescribed weights.
