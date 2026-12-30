# An infinite-order return detected by the derived endomorphism algebra

Date: 2026-12-16T09:44:42+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let S be the scalar object at the first pole, with g=1, in the **common** algebra Γ over k of characteristic two. The [calculation of extension categories](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md) gives a two-dimensional Ext¹ and one-dimensional Ext² with products

    x²=xy=yx≠0,      y²=0.

This looks like the mod-two cohomology of a Klein bottle. Nevertheless RHom_Γ(S,S) is **not formal as an associative dg algebra**. In fact its deformation algebra has center exactly k. Its quadratic approximation has a nontrivial center, as does a formal disk with any finite-order monodromy. The difference is intrinsic, even after forgetting the names of the root loop and the nilpotent parameter.

## 1. The deformation algebra

Use finite-dimensional augmented associative k-algebras R with nilpotent augmentation ideal m and residue k. Deform S with fixed reduction, identifying deformations by changes of basis reducing to the identity. Concretely these are representations into Endₖ(S)⊗R with the given reduction. The vertex projections can be kept fixed, since two sets of lifts eᵢ,eᵢ′ are conjugated by Σeᵢ′eᵢ which reduces to 1. Make the links and c identities. All this is done by changes of basis reducing to the identity. The [matrix elimination at the pole](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md#3-the-pole) over m now leaves exactly t,s∈m with

    (1+s)t=f(t)(1+s),                 s=g−1,                            (1)

modulo simultaneous conjugation by 1+m. Every remaining letter is forced by the formulas there. Thus the deformation functor is continuous maps out of

    D = k⟨⟨t,s⟩⟩ / ((1+s)t−f(t)(1+s)),

taken up to conjugacy. Ideals in completed presentations are closed. We recall why this determines D up to isomorphism and is an invariant of the derived endomorphism algebra.

For two such representing complete augmented algebras with finite-dimensional quotients by the powers of their augmentation ideals, a natural isomorphism of the conjugacy-class functors gives maps between them in both directions. Indeed evaluate it and its inverse on all the universal maps to finite quotients. Compatible conjugacy classes lift to compatible maps by successively lifting the conjugating units. The two composites are inner on each finite quotient, by naturality. In particular they are bijective there, which gives the desired isomorphism on taking limits.

One dg model E for RHom is the normalized algebra cochain complex of Γ with values in Endₖ(S), with its usual cup product. It computes Hom from the bar resolution of S to S. Acting on the last arguments of that resolution by a cochain gives a dg algebra map to its endomorphism complex. The bar differential gives the cochain differential by the product rule, and successive actions give the cup product. Composing with augmentation recovers the cochain itself and induces a quasi-isomorphism since the resolution is bounded above projective. All signs here are in characteristic two.

In this model deformations are precisely elements a of degree one in E⊗m with da+a²=0, modulo invertible degree-zero identifications reducing to 1. This follows by writing the representation as the given action plus a. We include an invariance argument. A dg algebra quasi-isomorphism preserves these equivalence classes bijectively.

* For two such a,b the differential on E⊗m given by du+bu+ua squares to zero. Existence of an identification 1+u is exactly vanishing of the class of b+a in its H¹. The twisted complexes compare by quasi-isomorphism, by filtering by m-powers. This proves injectivity.
* For surjectivity lift one power of m at a time. At a last nonzero square-zero ideal I killed by m, after lifting an identification from the quotient, a tentative lift a has curvature da+a² in degree two over I. It is closed, and changing the lift changes the curvature by a coboundary. The class vanishes because it does in the target, so correct a to have zero curvature. The remaining discrepancy is closed in degree one over I. Lift its class by the isomorphism on H¹ and correct the coboundary by an identification over I.

This proves the invariance under zigzags as well. If E were formal its deformation algebra would therefore be given, using the multiplication table above, by

    Q = k⟨⟨t,s⟩⟩ / (st+ts+t²).

Indeed the cohomology algebra has degree-zero part k, so the identifications over R are again just conjugations. The central element t² of Q is nonzero, as one sees for instance by representing t by multiplication and s by t² d/dt on k[[t]]. Both operators raise the t-adic filtration, so this representation is continuous.

## 2. Center of the actual algebra

Every element of D has unique normal form Σ aⱼ(t)sʲ. One proof starts with the skew polynomial ring in s with rule

    s a(t) = a(f(t)) s + a(f(t))−a(t).

This is the ordinary skew polynomial ring in g=1+s after a change of variable. The substitution preserves orders and the difference raises orders by at least one. Consequently the subspaces of total order at least n form a multiplicative filtration and the completion has the indicated normal forms. Conversely the rule follows from (1) by continuity and reorders every word modulo each total order. This identifies the completed ring with D.

A central series commutes with g, so all its coefficients aⱼ are fixed by substitution of f. Every fixed coefficient is constant. Otherwise k((t)) would be a finite extension of k((aⱼ−aⱼ(0))), as is seen by successively expanding in powers of aⱼ−aⱼ(0) with remainders of degree below its order. Its automorphism group over that subfield is finite, contradicting [infinite order](2026-12-16-094324-the-ramification-breaks-of-the-root-loop-and-a-cubic-local-field.md#2-the-first-three-squarings-and-the-stable-recurrence).

Take a nonconstant series in s alone. Let d be the least 2-adic valuation of its positive exponents with nonzero coefficient. Write it as A(u) with u=s^(2ᵈ), A′ nonzero. Since 1+u=g^(2ᵈ), for L=ord(f⁽²ᵈ⁾(t)−t) we get

    [u,t] ≡ tᴸ(1+u) mod t^(L+1).

The leading coefficient is 1 over 𝔽₂. The ideal (t) is two-sided, and tᴸ commutes with s modulo t^(L+1). The product rule gives

    [A(u),t] ≡ tᴸ(1+u)A′(u) mod t^(L+1),

nonzero by the normal forms. Hence Z(D)=k. The discrepancy with Q proves nonformality. The same argument rules out replacing the action in (1) by any finite-order substitution, since then a positive power of 1+s is a nonconstant central element.

This example separates the Cartier calculation, the Yoneda products and the full derived endomorphism algebra on a single small object of the integral comparison. It is the full derived algebra that rules out a finite-order model.
