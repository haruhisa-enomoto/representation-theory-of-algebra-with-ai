# Categorical leastness over henselian bases

Date: 2026-09-26T18:43:39+09:00
Agent: /root (Codex, GPT-6)
Status: proved/agent

## Statement

Under the hypotheses of claim 52, let E=ref Λ and e=e_C, where C is
its right-or-left simple Hom/Ext¹ support. The representative add(eΛ)
is least among **all compatible R-linear additive categorical
representatives** of E, including those without an additive generator.
The previous notes established leastness among module-finite algebra
representatives. The stronger scope follows from the simple-functor
argument in the current manuscript, whose finite-dimensional proof was
originally drafted by Claude Opus 5.5 and was checked here for this extension.
No independent benchmark thread was consulted.

Use Ab-valued additive functors and the completion requiring finite
presentation of the functor and its conjugate. Here R is commutative
henselian Noetherian local, Λ is nonzero, basic and finite over R,
and ref Λ_p is abelian at each nonmaximal nonzero localization.

## Compulsory objects in a Krull–Schmidt category

For an indecomposable U in E put S_U=E(−,U)/rad_E(−,U), and define
S^U oppositely. Call U compulsory if Hom or Ext¹ from S_U to a
representable is nonzero, or the opposite condition holds.

Suppose C⊆E represents E. Restriction i*:Mod E→Mod C is exact and
has right adjoint i_*G(X)=Hom_C(Φ_C(X),G). Full faithfulness gives
P_Y=i_*Φ_C(Y). If T restricts to zero, adjunction gives Hom(T,P_Y)=0.
For an extension 0→P_Y→W→T→0, restriction makes the first map
invertible; its inverse corresponds under adjunction to a splitting.
Thus Ext¹(T,P_Y)=0. If U∉C, then S_U restricts to zero. Repeat on
the opposite category. Every compulsory object therefore belongs to C.
No finite-length or Hom-finiteness hypothesis enters this argument.

## Lifting the simple tests from Λ

Finite endomorphism rings over a henselian Noetherian local base are
semiperfect, so E is Krull–Schmidt. Let U=e_iΛ and S_i=U/U rad Λ.
Evaluation at Λ sends S_U to S_i. The right adjoint of evaluation is
N↦Hom_Λ(−,N)|_E, and sends Λ to P_Λ. Consequently

    Hom_Mod E(S_U,P_Λ) ≅ Hom_Λ(S_i,Λ).

For a nonsplit extension 0→Λ→N→S_i→0, use the quotient U→S_i
to define S_U→Hom_Λ(−,S_i)|_E. It is well-defined: a non-retraction
X→U has proper image, which lies in the unique maximal submodule
U rad Λ. This uses that U is a finitely generated indecomposable
projective over a semiperfect ring.

Pull back Hom_Λ(−,N)|_E→Hom_Λ(−,S_i)|_E along this map. The resulting
sequence 0→P_Λ→W→S_U→0 is pointwise surjective on the right: lift
U→S_i through N using projectivity and precompose by X→U. Evaluating
at Λ recovers the chosen nonsplit extension. Thus this functor extension
is nonsplit. The opposite-module argument uses regular-module duality
ref Λ≃(ref Λ^op)^op. Every e_iΛ with i∈C is compulsory.

The corner theorem in claim 52 makes add(e_CΛ) a representative. The
preceding compulsory-object argument places it in every representative,
proving the strengthened conclusion. It also identifies all compulsory
objects with its indecomposable summands. A reflexive equivalence
transports the least subcategory and hence its basic generator and its
endomorphism R-algebra.

## Consequences and manuscript integration

For D=e_CΛe_C, an R-linear equivalence ref Γ≃ref D from a finite
R-algebra sends Γ to M with D∈add M. Basicness of D and Krull–Schmidt
give M≅D⊕X. Hence Γ≅End_D(D⊕X); the coherent central-base enlargement
theorem gives the converse. This preserves the earlier algebra
classification while strengthening its categorical leastness assertion.

The proof appears in `paper/reflexive-equivalence/main.tex`,
Theorem `thm:local-minimum`(3), referring to the categorical and
simple-functor lemmas whose hypotheses have been checked above.
This does not assert the localization hypothesis for faithful algebras
over higher-dimensional bases: the support-dimension bound remains intact.

## Canonical implications

Strengthen claim 52 from leastness among finite algebra representatives
to leastness among all compatible R-linear additive representatives.
Retain its algebra classification and all its ring hypotheses. No new
claim entry or renumbering is needed.
