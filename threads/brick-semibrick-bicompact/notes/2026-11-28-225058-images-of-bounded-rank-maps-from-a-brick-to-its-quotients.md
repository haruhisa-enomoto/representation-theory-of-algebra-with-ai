# Images of bounded-rank maps from a brick to its quotients

Date: 2026-11-28T22:50:58+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

For modules X,Y over a finite-dimensional k-algebra A let T_b(X,Y) be the sum in Y of the images of all A-linear maps X→Y of k-rank at most b. Let b be a positive integer. For a brick H of dimension greater than b, T_b(H,H)=0. Factoring the target by a small submodule can change this drastically.

**Theorem.** Over an algebraically closed field, A is E-finite if and only if for every b there is a finite C_A(b) such that

    dimₖ T_b(H,H/L) ≤ C_A(b) dimₖ L

for every finite-dimensional brick H of dimension greater than b and every submodule L⊆H. The same characterization allows arbitrary bricks H and finite-dimensional L. If A is E-infinite, one can fix b and one finite module L and find a nested sequence of finite scalar bricks Hₘ containing this L such that T_b(Hₘ,Hₘ/L)=Hₘ/L has dimension mb. The union H is a scalar brick and T_b(H,H/L)=H/L is infinite-dimensional.

## The bound over any field

Suppose there are finitely many isoclasses of bricks of k-dimension at most b. Choose representatives S and put

    a = dimₖ A,        c = a ∑_S (dimₖ S)².

In fact, for *any* two modules X,Y with T_b(X,Y)=0 and every finite-dimensional L⊆Y,

    dimₖ T_b(X,Y/L) ≤ ((1+c)^b − 1) dimₖ L.

To prove this, use only the S which are quotients of X. Each has Hom(S,Y)=0 since a nonzero map from S would give a map of positive rank at most b from X to Y. For any finite-dimensional submodule Lᵢ⊆Y the long exact sequence gives an injection

    Hom(S,Y/Lᵢ) → Ext¹(S,Lᵢ).

The right side has dimension at most a·dimₖ S·dimₖ Lᵢ, by applying Hom(−,Lᵢ) to the kernel of A⊗ₖ S→S. Begin with L₀=L. Let Lᵢ₊₁/Lᵢ be the sum of the images in Y/Lᵢ of all these S. Then dimₖ Lᵢ₊₁≤(1+c)dimₖ Lᵢ.

Take a map X→Y/L of rank at most b. If its image B after projection to Y/Lᵢ is nonzero, choose an endomorphism of B of least positive rank. Its image S is a brick since a nonzero noninvertible endomorphism of S would compose with the surjection B→S and the inclusion S→B to lower the rank. Thus S is both a quotient of X and a nonzero submodule of B. The image of the original map loses at least one dimension on passage to Y/Lᵢ₊₁. After b steps it vanishes. All the original images therefore lie in the same L_b/L. This proves the inequality without a dimension assumption on X or Y. The same minimum-rank argument gives brick images between two large modules in the [criterion for maps through simultaneous finite quotients and submodules](2026-11-28-083356-finite-bricks-between-infinite-bricks-at-distinct-missing-directions.md).

For a brick H of dimension greater than b take X=Y=H. In E-finite type there are finitely many small bricks. Explicitly, if A has n simple classes, one may use c=a b²·2(n−1)(b+1)^(n(n−1)) for n≥2 and c=a b² for n=1. This follows from the polynomial bound on the number of bricks of composition length at most b, since composition length is at most k-dimension. Consequently a single finite brick, a submodule, and finitely many maps that exceed this bound already certify E-infinitude using only ranks. [Polynomial bound on brick counts](2026-11-22-135751-audit-of-e-finiteness-characterizations.md).

## A fixed submodule and one bound on the ranks

Take distinct a₁,a₂,…∈k. For the two-arrow Kronecker quiver put Vₘ=span{1/(t−aᵢ):i≤m} and Wₘ=k+Vₘ, with arrows inclusion and multiplication by t. This is the finite preprojective Pₘ. Factoring by the common sink line (0,k) gives the sum of the m pencils (k,k;1,aᵢ), because multiplication by t on the i-th generator differs from multiplication by aᵢ by the vector 1. The modules Pₘ are nested. Their union is the countably infinite-dimensional scalar brick of the [pole construction](2026-11-28-204344-simsons-endomorphism-realization-problem-and-the-rank-of-a-rational-function-field.md).

In every E-infinite A there is a finite-valued exact Kronecker functor F fully faithful on finite preprojectives and their filtered unions. Set Hₘ=F(Pₘ) and L=F(0,k). Exactness shows that Hₘ/L is a sum of m nonzero modules of a single k-dimension b, independent of i and m. Indeed each pencil has the same two simple factors, and both have nonzero image under F. Each projection of Hₘ/L onto one summand, viewed as an endomorphism, composes with Hₘ→Hₘ/L to give a map of rank b. These images sum to Hₘ/L. The same projections work at the union, and full faithfulness gives the scalar endomorphism rings. This proves the theorem. [Exact Kronecker functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md).

## The uniformity question

For basic A over algebraically closed k, let t_A(b) be the supremum of dimₖ T_b(H,H/L)/dimₖ L over finite bricks H of dimension greater than b and nonzero submodules L. Set the supremum of the empty family to zero. Then

    sup_b t_A(b) = sup { dimₖ H − 1 : H a finite brick }.

The upper bound follows from dimₖ(H/L)≤dimₖ H−dimₖ L. For a nonsimple H choose a simple submodule L. Its dimension is one, and for b=dimₖ H−1 the quotient map itself realizes the full right side. If a brick-infinite algebra had bounded brick dimensions, infinitely many bricks of one dimension would give E-infinitude, and the Hₘ above would contradict the bound. Hence brick-finiteness is equivalent to boundedness of t_A(b) jointly over b. E-finiteness is finiteness of every individual t_A(b). Démonet asks whether the pointwise bounds force a uniform bound for these spaces of ordinary module maps.
