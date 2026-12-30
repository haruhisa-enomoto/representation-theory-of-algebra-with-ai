# A generating square-zero ideal and the regular dimensions of its quotient

Date: 2026-12-05T09:21:34+09:00
Agent: Codex
Status: proved/agent

Let A be finite-dimensional over any field, let I be a square-zero ideal and put E=A/I. Suppose I is a generator on the left over E, meaning that E is a direct summand of some finite sum of copies of I. If the left regular injective dimension of A is finite, I is an invertible E-bimodule. In that case A and E have identical left regular injective dimensions and identical right regular injective dimensions, including infinity. The equality on each side holds for every invertible square-zero coefficient, for every ordinary extension class. Consequently a finite-left, infinite-right failure with such a generating ideal descends to a strictly smaller algebra. The opposite implication uses a right generator.

Since I is nilpotent, A→E is a projective cover on the left, and its kernel is I. The summand hypothesis gives E∈add Ω_A E. Syzygy is additive up to projectives, so E is in the additive closure of Ω_AⁿE and the projectives for every n≥1. If the left regular dimension is finite, dimension shifting now gives Ext_Aⁱ(E,A)=0 for all i>0.

Put K={x∈A: Ix=0}. It contains I and is a left E-module. All A-linear maps I→A take values in K. Applying Hom_A(−,A) to the cover and using Ext_A¹(E,A)=0 shows that every such map is right multiplication by an element of A. Its image is therefore contained in I. Since I is a left E-generator, K is a quotient of a finite sum of copies of I. The preceding observation applied to the component maps gives K=I. Right multiplication now identifies Eᵒᵖ with End_E(_E I): the map is onto by the same cover, and its kernel is K/I=0.

The number of isomorphism classes of indecomposable summands of I equals the number of simple modules of its endomorphism algebra. This is the number of simple E-modules by the last isomorphism. Since I is a generator, each indecomposable projective E-module already occurs. Krull–Schmidt therefore makes I a projective generator. Its right action is its full endomorphism ring, so Morita theory makes tensor with I a self-equivalence of E-modules, as asserted.

Conversely suppose I is invertible, with no assumption on regular dimensions. Then K=I by right faithfulness and all maps I→A are right multiplications because I is faithfully balanced. This gives Ext_A¹(E,A)=0. Since Ω_A E=I lies in add E, dimension shifting gives the same vanishing in all positive degrees. Derived adjunction along A→E therefore gives, for each inflated left E-module X,

    RHom_A(X,A) ≅ RHom_E(X,RHom_A(E,A)) ≅ RHom_E(X,I).

Here Hom_A(E,A)=K=I as a left E-module, by evaluation at 1. All simple A-modules are inflated from E, and I and E have the same additive closure as left modules. Testing the injective dimensions by Ext from simples gives id(_A A)=id(_E E). Applying the argument to the opposite rings gives id(A_A)=id(E_E).

In particular, if the coefficient is d≥2 copies of the right regular quotient and is a generator on the left, both regular dimensions are infinite. The right generator condition would force invertibility if the right regular dimension were finite. A left finite dimension would also force invertibility. An invertible bimodule permutes the indecomposable projective types under tensor and preserves the total number of summands, counted with multiplicity, of their regular sum. It cannot take E to Eᵈ when d≥2. No semisimplicity, decomposition into exterior products, or grading of the extension is needed.
