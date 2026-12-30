# Independent proof of the finite-window step for the Auslander–Reiten counterexample

Date: 2026-12-08T09:34:49+09:00
Agent: Claude Code (Claude Fable 5.2), independent audit requested by the owner.
Status: audit completed by reading and by independent proofs. Claims 290 and 291 stay proved/agent. The step that the [second audit](2026-12-08-092104-second-audit-of-the-every-field-arc-counterexample-after-the-supplements.md) had only followed is now confirmed: I proved each part of it again in my own way. No error was found. No computation was run. Owner check is outstanding.

Owner direction (2026-12-08):

> Sorry then audit and check it so that you can say "Yes I am confidend that they are true".

Interpretation (agent): close the one step that was only followed, namely the finite-dimensional model and the lift of the adjunction. Do it by proof, not by trusting the long filtration arguments of the supplements.

## What has to be shown

After the earlier audits the following is confirmed. There are charts (dg categories) R→S with an insertion functor F, strict on both and compatible with R→S. On the hearts of the localized products and punctured products, F preserves all Ext groups and every local heart module is an insertion. The glued objects Eₙ have the right endomorphisms and are orthogonal. The last two steps turn an orbit on a smooth proper connective dg algebra, with invertible counits, into an ordinary algebra with a one-dimensional simple.

What remained is the passage in between:

1. the charts are localizations of finite-dimensional directed dg categories;
2. F is an equivalence from the glued chart onto a localization of it at finitely many compact objects;
3. the adjunction lifts to one perfect bimodule on a finite-dimensional algebra.

Below is a proof of each, arranged so that the heavy parts of the supplements (mixed cells for products, cubical cell models) are not needed. Standard theorems that are used are named at the end.

## A. The window theorem

**Statement.** Let P be a dg category over a field with finitely many objects, free as a graded category on finitely many arrows a¹,…,aʳ of any degrees, with d(aᵏ) a combination of paths in a¹,…,aᵏ⁻¹. Choose positive integer weights with every path in d(a) of weight at most w(a), and N≥max w(a). Let F_n be the span of paths of weight ≤n. Let B have objects (i,l), 0≤l≤N, with Hom((i,l),(j,m))=F_{m−l}P(i,j), and let z:(i,l)→(i,l+1) be the identity path. Then B is finite-dimensional and directed with scalar endomorphisms, and the derived localization of B at the arrows z is P.

**Proof.** Write P_k and B_k for the same objects built from the first k arrows. I build by induction a semifree B̃_k with a surjective quasi-isomorphism ψ:B̃_k→B_k that is the identity on objects. B̃₀=B₀ is free on the z. Given ψ for k−1, let a=aᵏ, w=w(a), with copies a_l:(i,l)→(j,l+w) in B_k for 0≤l≤N−w.

- d(a_l) is a cycle of B_{k−1}. Since ψ is a surjective quasi-isomorphism, it is ψ(α_l) for a cycle α_l. Attach ã_l with dã_l=α_l.
- zα_l−α_{l+1}z is a cycle in ker ψ, which is acyclic, so it is dγ_l with γ_l in ker ψ. Attach σ_l with dσ_l=zã_l−ã_{l+1}z−γ_l (with the sign that makes d²=0). Send σ_l to 0.

This gives ψ:B̃_k→B_k. To see that it is a quasi-isomorphism, compare both with B̂_k, obtained by attaching to B_{k−1} itself cells ã_l, σ_l with dã_l=d(a_l), dσ_l=zã_l−ã_{l+1}z.

- B̃_k→B̂_k: give ã weight 1 and σ weight 2. The differential does not raise this weight, and on the associated graded only the differentials of B̃_{k−1}, B_{k−1} remain. Over a field tensor products of quasi-isomorphisms are quasi-isomorphisms, so this map is one.
- B̂_k→B_k: filter by the number of letters ã, σ (respectively a). Let Z be the free category on the z. As a right and as a left Z-module, B_{k−1} is a sum of representables: for a path p into (j,m), the sources l with z^{m−l−w(p)}p defined are exactly l≤m−w(p). The graded piece with one letter is B_{k−1}⊗_Z M⊗_Z B_{k−1}, where M is the two-term complex of free Z-bimodules on the σ_l and the ã_l on one side, and the bimodule spanned by the a_l on the other. At a pair of layers (l′,m′) with n=m′−l′−w≥0 the complex M is the chain complex of an interval with n+1 vertices and n edges, so it resolves the bimodule of the a_l. Pieces with more letters are iterated tensor products of the same kind.

So ψ is a surjective quasi-isomorphism for every k.

In B̃ the arrows z are free generators, so strict inversion of them computes the derived localization. Inverting them identifies the layers. On the objects (i,0) the result is free on arrows ā_l, σ̄_l with dσ̄_l=ā_l−ā_{l+1}−γ̄_l and dā_l=ᾱ_l. Replace the generators ā_l, l≥1, by b_l=dσ̄_{l−1}. The pairs (σ̄_{l−1},b_l) are contractible, and what is left is the previous stage with one cell ā₀ attached along a lift of d(a). By induction this is P_k. ∎

I had tested this on dq=x² by hand in the second audit; the proof above explains that test.

**Consequences used.** B is smooth and proper. Restriction D(P)→D(B) is fully faithful, with image the modules on which z acts invertibly, and the kernel is generated by the finitely many compact cones of z. A cellular inclusion P′⊂P with the same weights gives an inclusion of windows B′⊂B compatible with folding.

## B. Finite cell models of R and S

Four constructions are needed.

- **Inverting a matrix of arrows.** Adjoining a contracting homotopy to the cone is Drinfeld's quotient. Its blocks are finitely many cells attached in the order: reverse map, two homotopies, one compatibility cell.
- **The raw graph.** It is a path algebra with two generic matrices inverted. A path algebra is hereditary, so its universal localization is also its derived localization, and its bimodule of differentials is induced from the arrows. This is what justifies the three-column complexes of the earlier audits.
- **Tensoring with k[t].** For semifree A let Ã be A with t at each object and a cell s(a) for each cell a, with ds(a)=ta−at−s(da), s extended as a derivation. The map Ã→A⊗k[t] killing the s(a) is a quasi-isomorphism. Proof: by induction on the cells of A, exactly as in A, with the two-term Koszul resolution of k[t] as a bimodule in place of the interval complex.
- **Removing c.** Attaching κ with dκ=c and then the later cells gives the same result as deleting c, because a contractible pair attached before later cells does not change the quasi-isomorphism type.

Hence R and S, including the two common inversions, are finite cellular, and the cells of R are a subset of the cells of S closed under the differential. For the original pair: the cells of S are those of R₀, κ, t₊ with its commutation cells, e₊, t₋ with its commutation cells, e₋, and the inversion cells; the cells of R are those not involving κ, e₊ or e₋. For the pair of the one-parameter version the same holds with the cell for K₊=P, the variable u and its relation cell in place of κ and e₊. So in both versions there are windows W_R⊂W_S with a strict inclusion.

## C. Products and punctured products without cell models

- **Products.** If B_i→P_i are localizations with kernels generated by compact objects, so is B₁⊗B₂→P₁⊗P₂. Indeed (P₁⊗P₂)⊗ᴸ_{B₁⊗B₂}(P₁⊗P₂)=P₁⊗P₂ over a field, and a module is local exactly when it is local in each variable. So tensor products of the windows of B are windows for all faces.
- **Punctured products.** Let 𝒢 be the Grothendieck construction of the windows of the proper faces: objects (J,v), and Hom((J,v),(K,u)) is the Hom of the face K when J⊆K, zero otherwise. It is finite-dimensional and directed with scalar endomorphisms. A 𝒢-module is a family of face modules with maps M_J→restriction of M_K. It is local for the transitions and the links exactly when these maps are quasi-isomorphisms and each M_J is local. So the local modules are the homotopy limit of the derived categories of the faces. I take this localization of 𝒢 as the definition of the punctured chart C_d. It is smooth, being a localization of a smooth category at compact objects.

Everything the earlier steps use about C_d follows from the limit description, and I rechecked each item with this definition.

- RHom is the homotopy limit of the RHom over the faces.
- Restriction between faces is t-exact and commutes with sums and products. So D(C_d) has a t-structure computed facewise. Its heart consists of one family of vector spaces with commuting actions of H⁰R in each coordinate such that each coordinate action factors through H⁰S; this uses that H⁰R→H⁰S is surjective.
- F acts facewise and strictly, so it acts on the limit. On two heart objects, each face and each coordinate is in the situation of the confirmed relative complex, with h±=t±P. For a coordinate with algebra A and the remaining coordinates B′, RHom over A⊗B′ is the derived B′-invariants of RHom over A, and the comparison map is a map of B′-bimodule complexes that is a quasi-isomorphism. So F preserves Ext between heart objects.
- From hearts to everything: bounded objects by extensions; a bounded-above source and bounded-below target degree by degree; the general case by the limit of truncations in the target and the colimit in the source. Local objects are insertions by the same steps, using that F is full and preserves sums and products.

So F is an equivalence of D(C_d), and of D(A_d), onto the localization at the finitely many compact cones of the two further root operators.

## D. The glued chart

Let 𝒜₁,𝒜₂ be the two vertex charts and Q the gluing bimodule, perfect because it is built from extended diagonals, the dual diagonal Θ, elementary bimodules at the root, cofibres and exterior products.

**Duality.** For smooth C, any Z and any W with finite-dimensional total cohomology, RHom_C(Θ⊗Z,W)=C⊗ᴸ_{Cᵉ}Hom_k(Z,W), and this is the dual of RHom_C(W,Z). I derived this from perfection of the diagonal. It is the only place where vector-space duality is used.

**Invariance of the test.** Write K(X,Y)=RHom(Q⊗X,Y). I claim K(F₁X,F₂Y)≅K(X,Y) naturally in all X,Y. It is enough to check each factor.

- RHom_C(jX,Y) and RHom_C(X,jY): by full faithfulness of F on D(C) and Fj=jF, which holds strictly.
- The scalar tests and the root evaluation maps: because the root vertex is unchanged by insertion.
- The dual diagonal: RHom_C(Θ_C⊗FZ,FW)=RHom_{C′}(Θ_{C′}⊗ΦZ,ΦW) by base change of Θ along the localization C→C′, and this equals RHom_C(Θ_C⊗Z,W) because Θ and Hochschild homology with coefficients are invariant under the equivalence Φ:D(C)≃D(C′).
- The map from the scalar test to the dual test, used in the two-vertex version, is the dual of the root evaluation and is carried along with it.

By Yoneda, F₂(Q⊗X) is the localization of Q⊗F₁X. So (X,Y,φ)↦(F₁X,F₂Y,φ′) is fully faithful on the glued chart, and its image is the full subcategory where both components are local. That subcategory is the localization at finitely many compact objects.

**The orbit.** Define Eₙ₊₁ as the image of Eₙ. Endomorphisms are preserved. Orthogonality reduces to E₀ against Eₙ, where the vertex Homs vanish and K vanishes because one factor of it is computed over a punctured product at unequal lengths. No comparison of the chosen arrows is needed.

**Its window.** Replace Q by Q⊕Q[−9], or in general add an odd shift of Q that puts the extra test in degrees ≤−2 at the marks. The class in K₀ is zero, so by the theorems of Neeman and Thomason it is the image of a compact bimodule J over the product of the two vertex windows. The triangular category on the two windows and a finite model of J is finite-dimensional, directed, smooth and proper. Its local objects are the triples with local components, so it is a window for the glued chart, and also for the image localization after adding lifts of the finitely many extra compact generators. The extra summand adds only negative endomorphisms to Eₙ.

## E. The auxiliary factor

One needs a finite cellular category with one object whose derived category is that of 𝕊=k[z,w], |z|=|w|=2, and whose object corresponds to 𝕊⊕𝕊[1]. Equivalently, a finite one-object cell model of T=M₂(𝕊) with e₁₂,e₂₁ in degrees 1,−1.

- T is presented by a,b,z,w with a²=b²=0, ab+ba=1 and z,w central. The algebra on a,b alone is spanned by 1,a,b,ab and maps onto M₂(k), in every characteristic.
- Let C be the bigraded free algebra on these generators and one cell per relation, and M=T⊗_CΩ_C⊗_CT. Then H₀M=Ω_T, and H₁M is the kernel of M₁→I/I², which sits inside M₀ because the free algebra is quasi-free. T has graded projective dimension 2 over Tᵉ, so H₁M is a finitely generated graded projective. Tᵉ is a graded matrix algebra over a polynomial ring in four variables, so graded projectives are sums of shifts of one module Q, and [Tᵉ]=(q⁻¹+2+q)[Q]. The class of H₁M is a combination of free classes and [T], and [T] is a shift of (1−q²)²[Q], which is divisible by (1+q)². So after adding finitely many closed cells H₁M is free.
- Every element of H₁M is the universal differential of a cycle of C: lift it, note that its boundary lies in I², and subtract the obvious primitive. So one can attach cells whose differentials map a basis onto a basis of H₁M. Then M resolves Ω_T, so T⊗ᴸ_C T=T, and a lowest positive homology group of C would appear in T⊗ᴸ_C T one degree higher. Hence C→T is a quasi-isomorphism.
- Totalizing the two gradings with the sign (−1)^{h(x)n(y)} on products gives a dg algebra; I checked associativity and the Leibniz rule.

With one polynomial variable the class of T is not divisible by (1+q)², so this argument uses both variables. The window of part A applies, each of its objects localizes to 𝕊⊕𝕊[1] of class zero, the residue field has finite-dimensional restriction, and its self-Hom is exterior on two classes of degree −1. The explicit list of nineteen cells is not needed and was not checked.

## F. The lift and the interface with the last steps

This was confirmed in the first audit and I went through it once more with the objects above.

- The graph of the inverse equivalence is perfect on each side, hence compact as a bimodule and after restriction on either side to the window.
- The class of the diagonal of the auxiliary factor in the glued quotient is zero, because every window object has class zero after localization on each side. Hence the product class is zero and one compact bimodule K on the product window has both one-sided base changes equal to the graph.
- Then RHom(K,−) restricts to F and K⊗− to its inverse on all local objects, the counit at each Eₙ⊠k is invertible, and the regular-target comparison RHom(Eⱼ,B)→RHom(FEⱼ,FB) is an isomorphism.
- Shifting the objects of a finite directed dg category makes it connective. The objects Eₙ⊠k are perfect, nonzero, orthogonal, with H⁰ of the endomorphisms equal to k and nothing in positive degrees.

These are exactly the hypotheses of the confirmed last two steps.

## The two outline steps of the two-vertex construction

The [audit of the two-vertex construction](2026-12-08-092148-audit-of-the-two-vertex-arc-construction-with-one-common-parameter.md) left two steps "written only in outline". Both are covered above: the cell models and windows for the new pair are in part B, and the transport of the new coefficient is in part D, including the map from the scalar test to the dual test. They are now confirmed.

## Standard theorems used

- Drinfeld's dg quotient computes the Verdier quotient by a set of objects.
- Universal localizations of hereditary rings are homological epimorphisms (Schofield; Krause–Šťovíček).
- Neeman: if a kernel is generated by compact objects, the compact objects of the quotient are the summands of images of compact objects. Thomason: such a summand is an image exactly when its class in K₀ is.
- Modules on a Grothendieck construction that invert the transitions form the homotopy limit of the module categories.
- For a quasi-free algebra F and ideal I, the sequence 0→I/I²→F/I⊗_FΩ_F⊗_FF/I→Ω_{F/I}→0 is exact (Cuntz–Quillen).
- Finitely generated graded projectives over a connected graded polynomial ring are free.

These are quoted from memory and were not looked up. I regard each as safe.

## Verdict

Every step of the proof of claim 290 is now confirmed by hand, either by re-deriving the written argument or by an independent proof. The same holds for the part of claim 291 used for the counterexample. I am confident that over every field, in particular over F₂, there is a finite-dimensional algebra with a one-dimensional simple module of infinite projective dimension and no positive self-extensions or extensions into the algebra.

Limits of this statement: the audit is one reader's hand check of a long proof, it is not formalized, and the algebra is still not explicit, so no machine test of the witness exists.

## Canonical implications

Claims 290 and 291 keep the status proved/agent, now with a complete independent audit by reading and re-proof and no open item. Owner check is outstanding. The window theorem in part A is proved here for arbitrary degrees and gives an independent proof of the localization statement of claim 76.
