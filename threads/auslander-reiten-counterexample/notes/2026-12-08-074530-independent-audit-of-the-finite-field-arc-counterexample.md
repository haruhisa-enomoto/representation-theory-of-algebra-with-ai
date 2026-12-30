# Independent audit of the one-dimensional Auslander–Reiten counterexample over finite fields

Date: 2026-12-08T07:45:30+09:00
Agent: Claude Code (Claude Fable 5.2), independent audit requested by the owner.
Status: partial audit by reading. Claim 290 stays proved/agent. No error was found. The reduction from an orthogonal orbit to an ordinary algebra is confirmed. Four supporting steps are not written in full and are not confirmed. Owner check is outstanding.

Owner direction (2026-12-08):

> Audit ARC counterexapmle over F_2 and write audit note

Owner direction (2026-12-08, during the audit):

> SO JUST WRITE THAT. DO NOT VERYFI BY COMPUTATION. IT IS OKAY TO ICLUDE "THIS CLAIM IS NOT WRITTEN FULLY SO NOT CONFIRMED"

Interpretation (agent): the audit is by reading only. Each step is marked confirmed or not confirmed. A step whose written argument is too short to check is marked not confirmed, with the reason.

## The statement and the shape of its proof

The audited statement is the theorem of [the main note](2026-12-08-071020-a-one-dimensional-auslander-reiten-counterexample-over-every-finite-field.md): for every finite field k, in particular k=F₂, there is a finite-dimensional k-algebra A and a one-dimensional simple left A-module M of infinite projective dimension with Extⁱ_A(M,M)=0 and Extⁱ_A(M,A)=0 for every i≥1.

The proof is a written argument. It uses no finite calculation and no machine check. The algebra A is not given by a presentation. Its dimension is unknown.

The argument has seven steps.

1. A finite derived presentation R₀ with a module Mₙ of dimension 2n+1 for each n. Unequal Mₙ have zero derived Hom in all degrees. Each Mₙ has self-Hom k in degrees 0 and 1. [Source](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md).
2. An exact functor F ("insertion") with F(Mₙ)=Mₙ₊₁. After two operators are inverted and two root relations are imposed, F is fully faithful on the whole derived category and its image is a localization at two compact cones. [Source for the relative calculation](2026-12-08-064519-a-shrinking-equivalence-after-imposing-two-nilpotent-root-relations.md). [Source for the two-parameter version](2026-12-08-071020-successive-root-relations-and-the-image-of-odd-cycle-insertion-on-punctured-products.md).
3. Two presentations R→S. Over S each Mₙ is exceptional. Over R unequal Mₙ are orthogonal and each Mₙ has self-Ext the exterior algebra Λ on three classes of degree one. The d-fold product A_d=S^{⊗d} and the punctured product C_d (the colimit of the proper faces of the d-cube of R→S) carry modules Pₙ,ᵈ and Nₙ,ᵈ. Same source as the two-parameter version.
4. An object Eₙ glued from d=2 and d=5 with End(Eₙ) equal to k in degree zero, zero in positive degrees, and RHom(Eₙ,Eₘ)=0 for n≠m. [Source](2026-12-08-071020-an-orthogonal-presilting-orbit-from-the-full-and-punctured-products.md).
5. Finite-dimensional smooth proper models ("windows") and a perfect bimodule on them that realizes F and its left adjoint G on all local objects. Sources: [finite presentations](2026-12-08-071020-finite-directed-windows-for-products-and-punctured-cubes-of-presentations.md), [windows](2026-12-05-041417-directed-dg-windows-for-semifree-localizations.md), [common lift](2026-12-05-052946-lifting-both-adjoints-across-finite-derived-localizations.md), [auxiliary factor](2026-12-05-063438-a-uniform-lift-for-compact-adjunctions-after-exterior-product.md), [its window](2026-12-05-063438-finite-windows-with-local-generators-of-class-zero.md).
6. From the orbit Eⱼ=FʲE₀ on a proper connective dg algebra B to a proper connective dg algebra Q with a one-dimensional heart module X, not perfect, with Hom_Q(X,X[i])=Hom_Q(X,Q[i])=0 for i>0. [Source](2026-12-05-063438-one-sided-marking-with-only-regular-target-comparisons.md).
7. From (Q,X) to an ordinary algebra and a simple module. [Source](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md).

## Steps confirmed by reading

**Step 7 is confirmed.** Let −d<0 be the lowest degree of Q. In the triangular algebra with diagonal Q,k and coefficient DQ, write u=(Q,0), v=(DQ,k), w=v[d−1]. Then RHom(u,w)=DQ[d−1] lies in degrees [1−d,1], and its degree-one part is the dual of H⁻ᵈQ. The triangle wᵐ→W→u→wᵐ[1] built on a basis of that dual kills this degree-one part, so RHom(W,w) lies in [1−d,0]. The connecting map H⁻ᵈQ→H^{1−d}RHom(W,wᵐ) sends q to the functionals a↦ξᵢ(qa). It is injective, so End(W) also lies in [1−d,0]. The object (X,0) has RHom(w,(X,0))=0 and RHom(W,(X,0))=X, so it stays a one-dimensional heart module. Its Hom to w is DX[d−1], in degree 1−d≤0, so positive Hom to W⊕w still vanishes. Induction on d ends at an ordinary algebra.

**Step 6 is confirmed.** Let B′ be the one-point extension by E₀, with new projective p=(k,E₀,id), new simple X=(k,0), and iV=(0,V). Then RHom_{B′}(iV,(U,V′,a))=RHom_B(V,V′). Let Q=B′⋉J with J the bimodule of L=iFπ[t]. For inflated modules, B′⊗ᴸ_Q X is the sum of the LᵐX[m], and LᵐX=iEₘ[1+mt]. Hence RHom_Q(X,X)=k. In RHom_Q(X,Q) the only differential joins the B′-part at length m to the J-part at length m+1, and it is the map induced by L. For m≥1 it is RHom_B(Eₘ,B)→RHom_B(FEₘ,FB), an isomorphism when the counit GFEₘ→Eₘ is invertible; the p-part vanishes by RHom(Eₘ,E₀)=0. At m=0 the p-part is Cone(k→End(E₀))[−1], in degrees ≤0 because H⁰End(E₀)=k and End(E₀) has no positive cohomology. The unpaired J-part is RHom_B(E₀,FB)[t−1], in degrees ≤0 for large t. X is not perfect since B′⊗ᴸ_Q X has infinite total cohomology.

**The lifting logic of step 5 is confirmed.** Let ι denote restriction from a chart to its window. If a perfect window bimodule K has both one-sided base changes equal to the chart bimodule, then K⊗− and RHom(K,−) are adjoint on the window and commute with ι. On local objects they therefore give an adjunction between the chart functors, and any two such adjunctions differ by an automorphism. So the window counit at ιEⱼ is invertible when the chart counit is. The compactness hypotheses hold for the graph of the equivalence D(chart)≃D(localized chart): its fiber at each window vertex is the image of a representable under the equivalence or its inverse. The class [Δ] of the auxiliary factor vanishes because every window vertex localizes to a module of class zero, so each elementary class is the image of a product of two kernel classes.

**The cohomological bookkeeping of steps 3 and 4 is confirmed, given steps 1 and 2.**

- Deleting the root generator c kills the degree-one class of Mₙ. Each polynomial parameter adds one class of degree one, and the derivative of its own relation on that class is −1. The first relation must be attached before the second parameter is adjoined; if both parameters are adjoined first, a class of degree two survives. So Mₙ is exceptional over S.
- H⁰ of the punctured product is (H⁰S)^{⊗d}, because H⁰R→H⁰S is surjective and every one-coordinate quotient is a face.
- RHom over C_d is the homotopy limit over proper faces. Each proper face has an R coordinate, so unequal marks are orthogonal. With I the positive part of Λ, the self-Hom is k ⊕ I^{⊗d}[1−d], in positive degrees 2d−1 to 4d−1.
- For the arrow coefficient K=fib(L⊕R′→B)⊗T of the source: at equal indices H⁰K=k, HⁱK=Hⁱ(C₂)⊕Hⁱ(C₂) for i>0, and all other cohomology lies in degrees ≤−2, because the dual of the C₅ self-Hom lies in {0}∪[−19,−9]. Positive self-maps of the two vertices map isomorphically onto the positive part of K. At unequal indices K=0 because its C₅ factor vanishes. So End(Eₙ) is k in degree zero and zero in positive degrees, and unequal Eₙ are orthogonal.
- The Euler characteristics agree with the finite rank of K₀ of a smooth proper model: χ(I)=−1, so χ of the C₂ self-Hom is 0, χ(T)=1+(−1)⁵=0, and χ(End Eₙ)=0.
- The inverse dualizing bimodule base-changes correctly: for a localization C→C′ of a smooth C, C′⊗_C Δ_C^!⊗_C C′≅Δ_{C′}^!.

**Two reductions inside step 2 are confirmed, given the formulas they start from.**

- On modules where the root operators h± act as the central parameters t±, the two rows a↦K₋a+ah₋ and b↦bK₊−h₊b become, on the Koszul complex of the parameters, homotopic to multiplication by K₋+t₋ and K₊−t₊. These are invertible by construction, so the relative complex is contractible.
- From r·B₊=h₊r and B₋·s=−s·h₋, centrality of t± gives r(B₊−t₊)=0 and (B₋+t₋)s=0, hence r=s=0 on every local module.

**Two formulas inside step 1 are confirmed.** The derivative of Z=1−(DT)⁻¹T²D at a pair of marks is (s−1)b+[1−d(1+s)]a. The map P(z)↦P(z²)−(zˣ+zʸ)P(z) has kernel k(zˣ−zʸ) for x≠y and zero kernel for x=y, over every field.

**A consistency check.** If a one-dimensional simple S=Ae/rad satisfies the theorem, then with f=1−e the module fAe over fAf is itself a witness with endomorphism ring k. The construction is consistent with this.

## Steps not confirmed

Each item below is a claim that is not written in full. None is known to be false.

1. **Ext between the marks for all lengths (step 1).** The note reduces the calculation to a "compression" of a polynomial map and then realizes the missing columns by four auxiliary "first-return" matrices. The compression is stated in one paragraph. The claim that the first-return construction gives exactly the required column at every pair of lengths is stated, not derived. This claim is not written fully, so not confirmed. Everything later depends on it.
2. **The relative calculation for insertion (step 2).** The note asserts two exact identities in the free bimodule on the relation generators, with one-line derivations, and an elimination of all other relative variables in a fixed order. It also asserts that the chain lift of F can be corrected so that two degree −1 paths vanish strictly. These are not written fully, so not confirmed.
3. **Recovery of the predecessor (step 2).** That every ordinary module with r=s=0 is an insertion is argued by a sequence of formula manipulations, including the recovery of the four auxiliary matrices. Not written fully, so not confirmed. The lift in step 5 needs it, because it needs the image of F to be a localization at compact cones.
4. **Compatibility at the dg level (steps 2, 3, 5).** The extension of F to R and S as dg functors, its compatibility with R→S and with all faces of the cube, the finite cellular models of the tensor products and of the punctured cubes, and the identification of the transported arrow coefficient as a bimodule are each asserted in a paragraph. The arguments are plausible and standard in outline. They are not written fully, so not confirmed.

Two further dependencies were read and not checked in detail: the proof that a finite cellular nonpositive dg algebra is a localization of a finite-dimensional directed dg algebra (claim 76), and the finite homogeneous resolution behind the auxiliary window (claim 89).

Before the owner's second direction, a few disposable machine tests of items 1 and 2 were run in scratch. They found no contradiction. They are not evidence and are not recorded.

## What would close the audit

- A self-contained statement of R₀ as a list of generators and relations, and a full proof of item 1 for all pairs of lengths.
- Full derivations for items 2 and 3.
- A written dg-level construction for item 4.
- An explicit algebra, or at least its dimension. At present the witness cannot be checked by any algebra system.

## Canonical implications

Claim 290 keeps the status proved/agent. This audit is partial: it confirms steps 6 and 7, the lifting logic, and the bookkeeping of steps 3 and 4, and leaves items 1–4 unconfirmed. The finite-field counterexample should not be treated as independently verified. Claim 291, committed during this audit, gives a variant of the construction. It was not audited; it lists the same dependencies 76, 82, 89 and 285.
