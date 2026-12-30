# Graded Euler pairings: attribution, an elementary proof, and ARC for modules generated in one degree

Date: 2026-12-03T10:25:44+09:00
Agent: Claude
Status: proved/agent for the mathematics; verified-computationally over ℚ for the stated finite checks. Not independently audited, not owner-checked.

This note proves the general graded Euler pairing identity and the Auslander–Reiten conjecture for graded modules generated in one degree.

## 2. The graded Euler pairing

Let A=A₀⊕A₁⊕… be a finite-dimensional graded algebra with A₀≅kⁿ. Modules are finite-dimensional graded right modules, M⟨s⟩_j=M_(j−s). Write C(q) for the graded Cartan matrix, C_ab(q)=Σ dim(e_aAe_b)_d q^d, and H_M(q) for the vector with entries Σ dim(Me_b)_d q^d. For graded X, Y put h_XY(q)=Σ_m dim Hom_gr(X,Y⟨m⟩) q^m, a Laurent polynomial.

**Lemma 1.** If Ext^i_A(X,Y)=0 for all i>0, then h_XY(q)=H_X(q)ᵀ C(q)⁻¹ H_Y(1/q) as rational functions. In particular the right side is a Laurent polynomial with nonnegative coefficients.

*Proof.* Let P_• be the minimal graded projective resolution of X and g_e(q) the generator-degree vector of P_e. Since rad A=A_(>0), g_e is divisible by q^e, so G=Σ(−1)^e g_e converges in ℤ[[q]]ⁿ. Exactness gives H_X=C(q)ᵀG, so G=C(q)⁻ᵀH_X. Since Hom_gr(e_aA⟨s⟩,Y⟨m⟩)=(Ye_a)_(s−m), the Ext hypothesis gives h_XY(q)=G(q)ᵀH_Y(1/q) in ℤ((q)), with finite sums in each coefficient. A rational function whose expansion at zero is a Laurent polynomial is that Laurent polynomial. ∎

**Theorem 2′.** Let W be graded with Ext^i_A(W,W⊕A)=0 for all i>0 and minimal graded resolution P_•. Then for every m

    dim Hom_gr(W,W⟨m⟩) = Σ_(e≥0) (−1)^e dim Hom_gr(W,P_e⟨m⟩),

a finite sum. Equivalently the alternating sum of dim Hom̲_gr(W,Ω^eW⟨m⟩) over e≥0 is zero.

*Proof.* Let η_a=h_(W,e_aA). Lemma 1 gives η=C(1/q)G and h_WW=GᵀH_W(1/q), with G=C(q)⁻ᵀH_W as rational functions. Hence h_WW(q)=η(q)ᵀ·G(1/q). Expand at q=∞. There G(1/q) is Σ(−1)^e g_e(1/q), and η and h_WW are Laurent polynomials. Comparing coefficients of q^m gives the formula. For the second form use dim Hom̲_gr(W,Y)=dim Hom_gr(W,Y)−dim Hom_gr(W,P_Y)+dim Hom_gr(W,ΩY) and telescope. ∎

This reproves Theorem 2 of the earlier note with no Gorenstein hypothesis and no use of the embedding. The content is the equality of the expansions at 0 and at ∞.

## 3. ARC for modules generated in one degree

**Theorem 3.** Let A be a finite-dimensional graded algebra, A=A₀⊕A₁⊕…, with A₀ separable semisimple (for instance A₀≅kⁿ, or k perfect). Let W be a graded module generated in one degree. If Ext^i_A(W,W⊕A)=0 for all i>0, then W is projective.

*Proof.* Assume first A₀≅kⁿ and W generated in degree zero. A degree-zero map from W to e_aA⟨s⟩ sends W₀ into (e_aA)_(−s), which is zero for s≥1. Since P_e is generated in degrees ≥e, Hom_gr(W,P_e)=0 for e≥1. Theorem 2′ at m=0 gives dim End_gr(W)=dim Hom_gr(W,P₀). Composition with the cover π:P₀→W is a map Hom_gr(W,P₀)→End_gr(W) with kernel Hom_gr(W,ΩW). This kernel is zero because ΩW lives in degrees ≥1. So the map is bijective, the identity of W lifts through π, and W is projective. In general pass to a splitting field of A₀ and then to the basic algebra eAe with e of degree zero; the hypotheses and the conclusion are invariant. ∎

**Corollaries.**

1. Over a self-injective algebra with such a grading, Tachikawa's second conjecture holds for graded modules generated in one degree, and dually for graded modules with socle in one degree.
2. Let k be algebraically closed. Every module with Ext¹(W,W)=0 over a graded algebra is gradable (Amiot–Oppermann, arXiv:1010.1129v1, Corollary at TeX lines 491–493). Each indecomposable summand of such a module is again rigid, so it has a grading, and a grading of a module with simple top has its top in one degree. Shift the summands so that all tops are in degree zero. So over any finite-dimensional algebra with a positive grading and semisimple degree-zero part, the Auslander–Reiten conjecture holds for every module whose indecomposable summands have simple tops. Over other fields extend scalars; this needs the tops to stay simple.
3. Let A=kQ/I with I homogeneous for path length. Let V be a graded module with V·rad²=0. Choose in each degree s a complement T_s of the radical part. Then V_j=T_j⊕T_(j−1)A₁, so V is the direct sum of the submodules T_sA. Hence a graded indecomposable module of Loewy length at most two is generated in one degree. After extending scalars to the algebraic closure and grading each indecomposable summand, Theorem 3 applies. So ARC holds over A for modules of Loewy length at most two, over any field.
4. Any gradable ARC counterexample needs generators in at least two degrees.

I did not find this statement in the literature in a short search. It may be folklore.

## 4. Graded symmetric algebras

Let A be as above and graded symmetric of socle degree ℓ≥1, so C(1/q)=q^(−ℓ)C(q)ᵀ.

**Proposition 4.** If graded modules W, Y satisfy Ext^i(W,Y)=0=Ext^i(Y,W) for i>0, then dim Hom(W,Y)_d=dim Hom(Y,W)_(ℓ−d) for all d, where the index is the degree raised. In particular a self-orthogonal graded W has a palindromic endomorphism Hilbert series, a nonzero endomorphism of degree ℓ, and width at least ℓ.

*Proof.* By Lemma 1, h_YW(1/q)=H_Y(1/q)ᵀC(1/q)⁻¹H_W(q)=q^ℓ H_W(q)ᵀC(q)⁻¹H_Y(1/q)=q^ℓ h_WY(q). ∎

With gradability of rigid modules this gives an ungraded statement over algebraically closed fields: mutually Ext-orthogonal modules over a graded symmetric algebra as above have dim Hom(W,Y)=dim Hom(Y,W). This replaces Proposition 3 of the earlier note and removes its use of the graded Auslander–Reiten formula for the width bound.

## Canonical implications

- Theorem 3 is a new positive boundary for ARC over graded algebras.
