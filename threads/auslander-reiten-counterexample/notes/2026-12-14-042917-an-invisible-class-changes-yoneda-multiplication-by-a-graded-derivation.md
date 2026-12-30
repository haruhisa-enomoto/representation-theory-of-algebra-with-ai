# An invisible class changes multiplication by a graded derivation

Date: 2026-12-14T04:29:17+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Here is the opposite case to contracting a framed sphere. A zero characteristic value makes the base change **formal as a right module**. The resulting Yoneda algebra can still detect the Hochschild class by a commutator with a new generator. For a radical-square-zero algebra with one split simple we get every graded derivation of the old free extension algebra this way, and the outer derivation recovers the entire invisible class.

Use [the ordinary coalgebra of words](2026-12-14-015443-separating-visits-to-an-auxiliary-corner-gives-the-entire-bar-coalgebra.md) over any field k, and finite right modules. The [periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) realizes each class of degree d≥3 over a finite-dimensional algebra T. Earlier comparisons include [differentiation for one odd class](2026-12-06-101500-differentiation-and-singular-maps-after-an-odd-hochschild-transgression.md), [divided insertion operators](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md) and [the stage with coefficients Endₖ(X)](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md). Here the coefficient is the **regular bimodule**. For context about characteristic actions, Koszul duality and homotopy derivations, compare Briggs–Gélinas, [arXiv:1702.00721v1](https://arxiv.org/abs/1702.00721v1), source HKC.tex, especially lines 690–719, 1421–1440 and 1496–1509. This is background. The calculation below is direct, including the realization of the derivation inside ordinary Yoneda multiplication. We make no priority claim about the relation of Hochschild classes and derivations.

## A single test for formality

Let π:L→T be an ordinary quotient whose two-sided change of rings C=T⊗ᴸ_L T with counit and cuts has the word model C(T[t],b) of claim 130, t=d−1≥2, with b on d ordinary letters representing a class in HHᵈ(T). Use the orientation in which the **replacement** in the word differential is b. Reversing this orientation negates b and the new generator below. Let X,Y be finite right T-modules, N_X,N_Y their inflations and E=Ext*_T(X,X). Put C_X=X⊗ᴸ_T C.

**Theorem.** These conditions are equivalent.

1. χ_X[b]=0.
2. There is a class θ∈Extᵗ_L(N_X,N_X) whose adjoint C_X→X[t] induces the identity on Hₜ(C_X)=X. The identification of this homology uses the mark 1∈T.
3. In the derived category of right T-modules, C_X≃⊕_{r≥0}X[rt].

When they hold, the identification in (3) can be chosen with coordinates the adjoints of 1,θ,θ²,… . In particular inflation is injective from X to every Y and there is a vector space decomposition in each degree

    Extⁿ_L(N_X,N_Y) = ⊕_{r≥0} inf(Ext^{n−rt}_T(X,Y)) θʳ.             (1)

Multiplication means composition, rightmost map first. A statement of formality for C_X as a right module gives no formality assertion for a dg algebra of self-maps.

**Proof.** Recall the model. Write D for the two-sided unnormalized T-bar. In C a word with exactly r marks belongs to D⊗_T(T[t]⊗_T D)^{⊗_T r}. The tensor differential d₀ preserves the number of marks. The other part replaces d successive T-letters of a segment by a mark with coefficient b on that block, and has sign (−1) to the preceding total length. The filtration by at least r marks has r-th quotient quasi-isomorphic to T[rt] by augmentation of every D. The representatives of homology use marks with all segments empty. After tensoring by X the same assertions hold, since the models are complexes of free left modules with free homology, bounded below homologically. In particular H_{rt}(C_X)=X and there is no other homology.

Adjunction computes Ext over L by Hom_T(X⊗_T C,Y), with product by cutting words outside marks. Inflation is precomposition with projection to the unmarked summand. In degree t a cochain can be nonzero only on unmarked words and words consisting of a single mark. For θ use θ₁(x[m])=xm on the latter. This is closed for d₀ by balancing. Its differential on unmarked words is the cochain x b(a₁,…,a_d) up to the common Hom sign. A correction θ₀ on the unmarked bar is therefore possible exactly when χ_X[b]=0. In the other direction, any cocycle inducing the identity on Hₜ must have precisely the indicated θ₁. Its d₀ closure makes the mark evaluation balanced, and its value on x[1] is x. This proves (1)⇔(2) of the list.

Now cut a word of r unit marks, each of length t, for the r factors of θʳ. Every cut separating consecutive pieces of length t is forced. Hence θʳ induces the identity on H_{rt}. The adjoints together give a chain map to ⊕X[rt], since only one coordinate is relevant in any chain degree, and this map is a quasi-isomorphism. Conversely any decomposition gives a projection inducing an isomorphism on Hₜ, which can be adjusted by an automorphism to give (2).

To compute maps into Y[n], apply Hom to this decomposition. Only 0≤rt≤n can contribute. By naturality of derived adjunction in the target the adjoint of inf(f)θʳ is the composite of the coordinate for θʳ and the shift of f. Equivalently in the word model, split a word after applying θʳ to its beginning and project the suffix onto the ordinary bar. This lifts the same coordinate through the ordinary resolution of X, by the counit formula. This proves (1).

## The product and the outer derivation

**Theorem.** With a fixed θ as above there is a unique graded derivation δ of degree t on E satisfying

    θ f − (−1)^{t|f|} f θ = δ(f)                                    (2)

inside Ext*_L(N_X,N_X), identifying E with its inflated subalgebra. This relation and E present the algebra freely on θ with no other relations. For even t this is the ordinary Ore extension E[θ;δ]. The outer class of δ is independent of the choice of θ, and gives a linear map

    ker(χ_X:HH^{t+1}(T)→E^{t+1}) → Derᵗ_gr(E)/ad(Eᵗ).                (3)

No parity or characteristic assumption is needed for the signed statement.

**Proof.** Use cochains in the word model supported on at most one mark, a subcomplex since the extra part of the chain differential increases mark count. Its unmarked subcomplex consists of inflated cochains. Modulo that subcomplex only d₀ remains and the cochain complex is computed on

    X⊗_T D⊗_T T[t]⊗_T D.

Augmenting the first bar or the last bar gives the same map to X[t] after augmenting both. To test equality before the last augmentation, insert a unit mark in a word of the ordinary bar in all gaps with sign (−1)^{it} after i letters. This is the cut D→D⊗_T D with the shift of length t moved through the first piece, so it is a chain map from (X⊗_T D)[t] to the displayed complex. It is a quasi-isomorphism, since augmenting the bar to the right of the mark leaves only the last gap and the shift sign cancels. These are bounded-below complexes of projective right T-modules, so precomposition gives an isomorphism on cohomology.

Both products in (2) have representatives supported on at most one mark. On this quotient, insertion followed by θ f gives (−1)^{t|f|} f, since the mark has to be last. For f θ it gives f, since the mark has to be first. Thus the signed difference is zero on the quotient in cohomology and comes from an inflated class. Its uniqueness follows from (1). A graded commutator is a graded derivation, and (1) proves the presentation after moving θ to the right with (2). Any two normalized choices of θ differ by an element of Eᵗ by (1), changing δ by an inner derivation.

Changing b by a coboundary induces the filtered coalgebra isomorphism from claim 130, fixing the unmarked quotient and the mark on Hₜ, so the outer derivation only depends on the cohomology class. To see linearity choose θ₀ linearly in b on the kernel of evaluation by choosing a linear splitting onto the space of boundaries. For fixed f the one-mark part of the commutator is independent of b. Choose a primitive of this part for d₀ once, supported on exactly one mark. Subtract its full differential. The remaining unmarked part is the sum of a term linear in θ₀ and a term from one replacement b. The resulting class is linear in b, proving (3).

## A family realizing every derivation

Take T=k⊕V with V²=0 and X=k. The normalized module bar gives E the free associative algebra on V* in degree one, since the cochain differential is zero and cuts give products. In the right-module convention a product ξ₁⋯ξ_n tests the letters in reverse order. Identify Eⁿ with scalar n-linear forms using that convention.

**Theorem.** For this pair (3) is an isomorphism. More precisely every degree-t graded derivation on the free algebra on a finite space in degree one occurs in (2), on the inflation of a one-dimensional simple over a finite-dimensional ordinary algebra.

**Proof.** The classes killed by χ_X are represented by arbitrary multilinear maps b:V^{⊗d}→V, extended to vanish on a unit. Indeed reduction of outputs to k computes evaluation, and there are no boundaries in the normalized module cochains. The Hochschild cocycle condition is automatic on V-valued cochains by V²=0. The change by the coboundary of a scalar t-cochain h is

    v₁ h(v₂,…,v_d) + (−1)^{t+1} h(v₁,…,v_{d−1}) v_d.                 (4)

In the word model take θ to be the scalar part of a mark, and ξ∈V* on a single ordinary letter, extended by zero on 1. Define u of degree t to read ξ on the V-part of a single mark and vanish otherwise. Its composite with the chain differential has only three types of inputs. On an ordinary letter a and a mark m, it is −ξ(a)·scalar(m), from a acting on m and the endpoint action. In the opposite order it is (−1)ᵗ scalar(m)·ξ(a), using the shift of the mark. On d ordinary letters it is ξ b by the replacement rule. These formulas also cover units. Hence, modulo a boundary,

    θ ξ − (−1)ᵗ ξ θ = ξ b.                                         (5)

Thus δ is just the transpose of b on the free generators, read in the specified word order. Arbitrary values of δ on generators extend uniquely by the signed derivation rule. Formula (4) becomes h ξ − (−1)ᵗ ξ h, exactly an inner derivation on the generators. This proves both assertions.

For the dual numbers put V=kε, t=2 and b(ε,ε,ε)=ε. Writing z for the degree-one generator gives

    Ext*_L(N_k,N_k) ≅ k⟨z,θ⟩ / (θ z − z θ − z³),       |θ|=2.

Changing the sign convention for the first connecting class amounts to replacing θ by −θ. For b=0 the two generators commute. These examples have exactly the same groups of extensions and different products, in every characteristic. The difference is detected on a simple even though both characteristic values on it are zero.
