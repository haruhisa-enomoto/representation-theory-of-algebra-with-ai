# Every full first product on the nonsplit row returns the field simple at the third tensor

Date: 2026-11-18T14:39:36+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Retain P=P₀, B=D M₀, the nonsplit row Z₀→C→R₀ and the joint surjection (g,q):C→R₀⊕B of the [distinct-row construction](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md). Allow any U, any α:P₀→U and any first product f:M→J′e₀, where J′=J⊕U⊗ₖB. For every surjective f, Q³T contains at least twelve copies of T[1] and both ordinary regular injective dimensions are infinite. This holds for all source vectors, kernels and extension classes.

There is a stronger test for proper products. Let I′ be the image of the original component M→I=J e₀. Identify B e₀=k, put h₀(c)=(g(c),α(1)q(c)) at vertex zero, and set

    L = {c∈C e₀ : h₀(c) belongs to im(e₀ f)}.

Then Q³T contains at least 2 dim(I′₀) dim(L) copies of T[1]. In particular, if I′ and L are both nonzero, the right regular dimension is infinite, and for balanced source vector bv the left regular dimension is infinite as well. For α≠0 the joint map at zero identifies L with im(e₀ f)∩(I₀⊕kα(1)). Thus any proper product with nonzero original component that aims for a finite left side on a balanced source must make this intersection zero.

## The ordinary part of the third tensor

Use the signed functor Q=K⊗^L_Λ− and the old left inflation i as in the [two-term regular criterion](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md). Here QT=iM[1]. Set Y=Q(iM) and use homological grading. Its complexes are connective. The ordinary old and field components of its degree-zero homology are

    Y⁰Γ=(J⊗M) ⊕ U⊗ₖ(B⊗M),       Y⁰ₚ=C⊗M.

Write σ:Y⁰ₚ→e₀Y⁰Γ for the structural map. Its original projection g⊗M onto e₀(J⊗M) is surjective because g is surjective.

The field homology in degree zero of QY is C⊗Γ Y⁰Γ. Its structural map goes through (g,α⊗q) on Y⁰Γ and then the old signed quotient, whose degree-zero homology is

    coker(M⊗ₖY⁰ₚ → J′⊗Γ Y⁰Γ).

These formulas follow from connectivity and ordinary right exactness; no splitting of the derived old term is needed. For c∈L and v∈Y⁰ₚ, the field vector c⊗σ(v) maps to h₀(c)⊗σ(v) in the bottom of the old term. Choose m∈e₀M with f(m)=h₀(c). The latter vector is exactly the image of m⊗v under the signed arrow and therefore vanishes in the quotient.

To measure the span of these killed field vectors, project Y⁰Γ to J⊗I′ via its original component. Since σ is onto the original bottom and M→I′ is onto, the projections of σ(v) span e₀(J⊗I′). The module I′ is supported at zero and one. Thus J⊗I′ is supported through vertex two, and e₀(J⊗I′)=R₀⊗I′ has dimension 2 dim(I′₀) by the presentation G₄²→G₀² of R₀. The resolution G₄³→G₀³ of C identifies C⊗(J⊗I′) with C e₀⊗ₖe₀(J⊗I′). In this projection the killed field tensors span L⊗ₖe₀(J⊗I′), of the asserted dimension. Field complexes split, and P₀ is projective, so each independent degree-zero field class killed by the old structural map splits off T in QY. The common shift from QT gives the stated summands in Q³T. For a full product I′=I has two bottom dimensions and L=C e₀ has three. The conclusion uses no abstract direct summand condition on M.

## Entry into both regular resolutions

A nonzero I′ necessarily has I′₀≠0 since z:I₁→I₀ is invertible. When the field return occurs, the [forward old vertex-four evaluation](2026-11-18-142120-a-full-product-whose-source-contains-the-original-column-has-a-third-tensor-return.md) reaches it: its first Tor source has dimension six, the R₀ target has dimension four, and the B target vanishes. The corresponding field summands map to zero in the ordinary evaluation target. This proves infinite right dimension. On a balanced source the [tested opposite auxiliary evaluation](2026-11-18-143255-a-cubic-kernel-in-the-source-forces-the-intermediate-simple-to-return.md) also survives because χ(M,M)=0.

For a full product the left conclusion holds without balance. The signed column K eₚ splits as T³⊕i(ker f)[1] by pdΛ T=1. Test the opposite p evaluation Q′D(K eₚ)→D(Λeₚ) on iM. Its source in degree zero contains three copies of C⊗M. The ordinary target is S₀ʳ⊗M, where S₀ʳ is the old right simple at zero. If its dimension t is positive, M surjects onto P₀ᵗ by quotienting its old bottom modulo the incoming arrows and killing the other vertices. Thus dim C⊗M≥3t. If t=0, C⊗M still surjects onto C⊗I of dimension six. The tested evaluation never gives an isomorphism. Since every Q^{3a+1}T contains a shift of iM, associativity detects this opposite cone at arbitrarily large powers. The ordinary left dimension is infinite.

## Varying the whole intermediate row and the added old ideal

More generally allow any finite Γ-bimodule Y′ and use J′=J⊕Y′ with any structural action from P₀⊗ₖC whose original projection is adjoint to a surjection g:C→R₀. For every full product M→J′e₀ the left regular dimension is infinite. Indeed the killed vectors above now project under g on the coefficient and under the original projections Y⁰Γ→J⊗I to all of R₀⊗Γ(J⊗Γ I), of dimension eight. Thus Q³T contains at least eight copies of T[1]. In the opposite p test d=dim C e₀≥2 replaces three, and C⊗M surjects onto R₀⊗I of dimension four. The same dimension comparison proves the left conclusion.

If the restrictions of End(C) to C e₀ span at least two dimensions, the right regular dimension is infinite as well. The forward p evaluation has target T and input D(eₚK), whose old part is D C and whose field map identifies the whole old bottom: eₚK=Ind C. Since f is full, the degree-zero old component after one Q is J′⊗Γ(D C/P₀⊗ₖe₀D C). The degree-zero field is C⊗ΓD C. Every tensor of an element of C e₀ with a bottom element of D C maps to zero in the old component. If C is generated at zero these tensors span the entire field of dimension dim End(C). In that case at least dim End(C)−1 independent copies of T map to zero in the evaluation and recur. For C with generators elsewhere the same argument applies when the span of these bottom tensors has dimension greater than one, equivalently when the restrictions of End(C) to C e₀ have rank greater than one.
