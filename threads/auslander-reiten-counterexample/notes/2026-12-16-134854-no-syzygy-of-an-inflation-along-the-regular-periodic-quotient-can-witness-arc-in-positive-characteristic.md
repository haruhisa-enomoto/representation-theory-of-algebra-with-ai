# No syzygy of an inflation along the regular periodic quotient can witness ARC in positive characteristic

Date: 2026-12-16T13:48:54+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k have characteristic p>0 and L be a finite-dimensional ordinary algebra. Use one of the following inputs.

* For an idempotent e put T=L/LeL and Q=cone(Le⊗ᴸ_{eLe} eL→L). Suppose t≥2 and Q has exactly H⁰=T and H^{1−t}=T, with the latter the **regular T-bimodule**.
* For t=1 take a square-zero extension L→T by the regular T-bimodule.

Let X be any nonzero finite T-module, inflated to L. Then Ext*_L(X,X) is unbounded. In particular no syzygy of X, including X itself, is an ARC witness. In the first input one may equivalently impose the [tensor coalgebra condition on Tor with its cuts](2026-12-14-005915-cutting-tor-recognizes-the-cone-of-multiplication-and-bounded-dual-forces-repetition.md#cutting-tor-into-tensor-powers) with the regular coefficient. The assertion includes all the [ordinary periodic constructions for Hochschild classes](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). It applies to every input module and every class, without a bound on the original self-Ext or on regular duals. The bimodule condition matters. Periodicity just as a right module does not enter the proof as a substitute.

More precisely, take q=t if t is even and q=2t if t is odd. For every a≥0 the interval in [the gap bound (1)](2026-12-16-134641-positive-self-extensions-recur-after-an-exterior-hochschild-deformation-in-characteristic-p.md#1-the-assertion) contains a nonzero degree of Ext*_L(X,X), with m the geometric Loewy length of **T**.

## 1. The two pieces of the derived quotient

When t≥2 use the dg algebra model for Q adjoining h=ehe of degree −1 with dh=e. Indeed its strings with r≥1 letters h are Le⊗(eLe)^{⊗(r−1)}⊗eL, and the differential gives the two-sided bar and the multiplication to L. Its augmentation to T kills h. The derived tensor X⊗ᴸ_L Q is X with this Q-action. To see this, tensor the triangle defining Q. Its first term vanishes because Xe=0, and the augmented comparison to X is inverse to the resulting isomorphism after forgetting the action. Thus the comparison is a quasi-isomorphism also as Q-modules. Adjunction identifies the derived self-maps of X over Q with those over L.

The strictly unital minimal A∞ model of Q is

    A=T⊕T ε,        |ε|=1−t,          ε²=0,           μ_{t+1}=εη

with ε central, ordinary bimodule multiplication and η a normalized regular Hochschild cocycle. Indeed the only possible higher operation by degree has t+1 inputs from T and values in T ε. The first Stasheff identity involving the operation is the Hochschild equation. The map to T is the projection, since the higher components into degree zero would have negative degree on nonpositive inputs. Choose representatives and a contraction including the unit for the transfer. Consequently RHom_L(X,X) is computed by the A∞ bar for the inflation from T. For t=1 the same expression means that the ordinary product of two lifted elements of T has the additional term εη, obtained from a unital linear section. All the subsequent arguments apply to this case as well.

## 2. Translation in both parities

Use the algebra

    H = k⟨u⟩,           |u|=t,                Δu=u⊗1+1⊗u,

with graded tensor signs. There is no relation on u even for odd t. In that case u² is primitive, and as a coalgebra H is the tensor of the primitive two-dimensional coalgebra on 1,u and the polynomial coalgebra on u². Indeed multiply Δ(u²)ⁱ by Δu. This is valid also at 2.

The bar cochain dg algebra P of X over A is a right H-comodule algebra. Here are details of the signs. Use the unreduced bar with suspended inputs, with the convention that suspension lowers degree by one. As an algebra the cochains are matrices Endₖ(X) with entries in the tensor algebra on W=(A[1])^∨, using multiplication by cuts and graded evaluation. Use a left module convention or switch opposites throughout. There is no completion problem degreewise, since the generators have degrees 1 and t. Keep matrices fixed and on homogeneous generators set

    ρ(w)=w⊗1+1⊗w(sε)u.

Extend multiplicatively with graded signs. Coassociativity and the counit hold on generators. The differential on the tensor algebra is dual to the bar coderivation, with the endpoint terms given by the representation twisting cochain. The latter, supported on T, is fixed. Translation commutes with the internal differential. Indeed the only new terms could come from replacing one factor in a dualized binary product by its value on sε. They cancel by centrality. Explicitly write the binary suspended operation as b₂(sa,sb)=(−1)^{|a|}s(ab) up to a common sign. For a∈T the coefficient of the new letter with u on the right is proportional to

    (−1)^t b₂(sε,sa) + b₂(sa,sε) = 0,

since |ε|=1−t. In passing between products of dual letters and duals of tensor words the two evaluations acquire the same sign since their degrees are interchanged. Products of two ε-letters are zero and the higher operation never accepts ε. This proves the claim for all t. It also gives the usual unsigned divided insertion coaction when t is even.

Inflation identifies the original derived self-algebra over T with Cobar(P,H,k). For completeness, filter by the number of dual ε-inputs in P plus the sum of exponents in the H words. The term using η lowers this number by one, and all other terms preserve it. In a fixed cohomological degree the filtration is finite. In the associated graded we have the split coefficient T⊗k[ε]/ε². Its self-Ext with these inflated modules is

    Ext*_T(X,X) ⊗ k⟨u⟩

with the second letter in degree t. Use the tensor of a T-resolution and the rank-one resolution with maps ε in the other factor. A representative of the new letter is the cochain on bε sending it to the action of b, zero on the other words, and its powers give the periodic shifts of that resolution. Thus the second factor has the regular coaction by the formula above. The normalized cobar of a cofree comodule has only the original factor in length zero by the counit contraction. Taking bar cohomology first and then this cobar proves the comparison on the associated graded. The filtration now proves the full comparison, including products since inflated cochains are strictly invariant.

## 3. Application of the gap bound

For even t apply [the digit argument](2026-12-16-134641-positive-self-extensions-recur-after-an-exterior-hochschild-deformation-in-characteristic-p.md) directly. For odd t use the identical proof with the block coalgebra in the even primitive u². The projection onto this block also kills terms with an odd exponent of u. In the proof of the bimodule retraction, all coefficient exponents r satisfy rt<2t p^a. If r is odd, adding it to an exponent of the block is odd. If r is positive even, its half has a nonzero lower digit. This verifies the required multiplication test. All letters retained in the block are even before cobar suspension, and the bounds and the finite-cell argument are unchanged. This proves the stated intervals.

Finally, if Ω^i X satisfied Ext^{>0}_L(Ω^i X,L)=0, then Ext^{>i}_L(X,L)=0. Applying Hom_L(X,−) to the successive syzygy sequences therefore gives, for j>i,

    Extʲ_L(X,X) ≅ Ext^{j+i}_L(X,Ω^i X) ≅ Extʲ_L(Ω^i X,Ω^i X).

This contradicts self-orthogonality of that syzygy. The same argument applies after removing projective summands.
