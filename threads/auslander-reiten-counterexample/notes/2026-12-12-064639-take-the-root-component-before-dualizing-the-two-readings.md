# Take the root component before dualizing the two readings

Date: 2026-12-12T06:46:39+09:00
Agent: OpenAI Codex
Status: proved/agent. This is a mathematical reduction for the finite-field ARC formalization. No Lean proof or owner check is asserted.

In the [signed square construction](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md) there are two maps from a root bimodule after dualizing. Both are evaluation maps. To transport the first one, it suffices to take **one column of the covariant graph isomorphism**. One can choose the two root isomorphisms from that calculation. This avoids comparing two elaborate constructions of an isomorphism of the whole root bimodule.

## The calculation for one reading

Use right modules. Write products of kernels in travel order, with derived tensors understood. A kernel Z from A to B is a left A, right B bimodule. Write Zˡ for its left adjoint when Z is perfect on the left. Work throughout in derived categories of bimodules, retaining all outer actions.

Let C and T be finite directed algebras with source idempotents e and f. Thus ce = ε(c)e and tf = δ(t)f for their root characters. A reading is an algebra map g from T to C with εg = δ. Write F for C with left action through g. Its root map is

    F → R = Tf ⊗ₖ k_ε,     c ↦ f ⊗ ε(c).

In particular Fe = Tf canonically, by sending e to f. Let x from A to C and y from B to T be chart embeddings with left adjoints L and J. Assume x fully faithful, so xL → A is invertible. Suppose given a bimodule isomorphism

    χ : yF ≃ Mx

with M from B to A perfect on the left. Put U = xe, V = yf. These are perfect left modules, since they are summands of the embeddings, and their left duals are the right modules Q = eL and P = fJ. The only piece of χ needed for the root map is

    b : V = (yF)e → (Mx)e = MU.

For the contravariant operation Φ(N) = x Nˡ J, the entire arrow Φ(R) → Φ(F) has the following form.

    U ⊗ₖ P  ──1⊗(b⁻¹)ˡ──▶  U ⊗ₖ Q Mˡ  ──ev⊗1──▶  Mˡ.                 (1)

Here ev sends u ⊗ q to the evaluation in A of the dual pair U,Q, with the usual graded convention. In particular b is taken in the derived category of **left B-modules**. The statement does not require computing End(Q) or End(P).

To prove (1), first absorb J, so Φ(N) = x (yN)ˡ. For any right C-complex Z the canonical projection is

    π_Z : Z → Ze ⊗ₖ k_ε,     z ↦ ze ⊗ 1.

It is C-linear by the source identity and commutes with every extra left action. Taking the e-component is exact. Thus π is natural even on roofs, and y applied to the root map is π_(yF). Under χ it becomes π_(Mx) = M π_x, with b on the coefficient of the target. This is the only naturality square required for the reading.

The left dual of π_x is the action map Ce ⊗ₖ eL → L sending ce ⊗ q to cq. Indeed the field dual of the right C-character is the left character Ce, and pairing against an element of x gives exactly projection by e. Tensor on the left by x and use xL ≃ A. The resulting map U ⊗ₖ Q → A is evaluation, since U and Q are the corresponding dual summands of x and L. Dualizing the naturality square gives (1). More explicitly χˡ goes from L Mˡ to Fˡ J, so the identification of Φ(F) with Mˡ uses (χ⁻¹)ˡ and the counit. This accounts for the inverse on b.

There is also a test using just one pair of right modules. For any A–B kernel K,

    Hom_(A–B)(U ⊗ₖ P, K) ≅ Hom_B(P, Q K).                         (2)

This is tensor–Hom adjunction and perfection of U. Map (1) corresponds exactly to (b⁻¹)ˡ by the triangle identity. Equivalently tensor the candidate map on the left by Q and precompose with P → Q U ⊗ₖ P given by the identity of Q. This is an injective test for equality in the enveloping derived category. Testing on the family of marked modules alone would need a separate detection theorem.

## A common model for all three arrows

Now take T = C ⊗ₖ D with f = e ⊗ p, p the leaf source. Write y = x ⊠ z for the product chart and B = A ⊗ₖ H. Put W = zp, a perfect left H-module. The second reading forgets the last factor at p. Its local kernel is A ⊠ W, and its b in (1) is the tautological identification V = U ⊠ W. The first reading has local kernel M as above. Assume a fixed identification

    b₀ : U₀ ⊠ W₀ ≃ M U₀

and isomorphisms a : U ≃ U₀, d : W ≃ W₀ such that

    (M a) b = b₀ (a ⊠ d).                                         (3)

Composition in this equation is right to left. For two charts use the same U₀,W₀,M,b₀. The duals of the resulting comparisons, with direction reversed, supply the isomorphisms of projectives called q and pL in the trace reduction.

Write Q₀ = U₀ˡ, P₀ = W₀ˡ, I = U₀ ⊗ₖ Q₀ and μ : I → A for evaluation. Let Θ_A be the enveloping dual of the diagonal A, with sides exchanged. After Φ the signed diagram has the common form

    Θ_A ⊠ P₀  →  I ⊠ P₀  →  Mˡ ⊕ (A ⊠ P₀).

The first map is μ^! ⊠ 1, where the superscript means enveloping dual and I^! ≃ I. The second map has components (1) for b₀ and minus μ ⊠ 1, up to the overall sign convention of the difference. Thus the cone of the composite, with the common shift of the signed construction, is independent of the chart. Even a unit scalar in (3) can be absorbed by rescaling the Mˡ summand.

Write ᵛ for field duality. For the first map, tensor multiplication Ce ⊗ₖ eC → C on the right over C with Cᵛ. Its source becomes Ce ⊗ₖ (Ce)ᵛ, the one-dimensional root bimodule, and its map to Cᵛ sends the distinguished generator to ε since ce = ε(c)e. For a perfect bimodule Z the left adjoint of Z ⊗_C Cᵛ is the enveloping dual of Z. Indeed a cell Ci ⊗ₖ jC first becomes Ci ⊗ₖ (Cj)ᵛ, whose left adjoint is Cj ⊗ₖ iC by evaluation, naturally in maps of cells. The identity extends to bounded projective complexes by the signed Hom differential. The chart operation Z ↦ x Z L carries the diagonal to A and commutes with this duality on perfect bimodules. On the same cell its value is xi ⊗ₖ jL, whose enveloping dual is xj ⊗ₖ iL by the adjunction between L and x. The compatibility on maps follows by transposing the two factors separately. In particular A is smooth and the image of root multiplication followed by the counit is evaluation. The extra factor contributes Wˡ throughout. This proves the formula for the first map. Equation (1) proves the other two.

For the existing Lean route one can retain Squares 1 and 2 unchanged. Use their specified root comparison on U ⊗ₖ P, apply (2) to Square 3, and substitute (3) dualized. There is no requirement that the independently constructed `wPrime` equal `wOfIso`. One may choose the comparison on Φ(F) by the left mate of χ⁻¹ followed by the counit, since the final theorem quantifies over that comparison.

## Choosing the identifications in the punctured cube

Here are the details of (3), so that compatibility of the choices is not an extra hypothesis in the application. They use the covariant factorizations in PunctureFirstKernelFactor. Use the left face throughout, with the pinned factor first. A root column means right multiplication of a kernel by the indicated idempotent, retaining its left action.

Let D be the ordinary leaf, C the quotient of D ⊗ D by the socle line, and h the projection C → D evaluating coordinate two at p. The first reading is h ⊗ 1 followed by the quotient. Denote by K the leaf comparison to the finite window and by N the puncture comparison to the finite face diagram. Write t for the pinned leaf root in the window and t′ for the corresponding unpinned root. Denote by m the operation of taking the left face and then cutting its unpinned coordinate by t′. Write E for the full root of that face, so Z E = m(Z)t. Write Hf for the operation sending a full product module to its proper faces. The pin sends t′ to t, hence

    Hf(V₁ ⊠ V₂) E = V₁ t ⊠ V₂ t.                                  (4)

Use the following three finite comparisons, prior to either chart.

* K t ≃ Dp by the Koszul root calculation.
* m(N) ≃ h K, with h here denoting the extension kernel. This is `atMiddle_K_fin_envelopingIso`.
* F N ≃ Hf((h K) ⊠ K) by the full quotient comparison and the formula for the first reading.

Choose the identification N E ≃ Ce by taking t on the second comparison and then using the first. Indeed h K t gives the left C-character since ε_D h = ε_C. Taking E on the third comparison gives two identifications of (F N) E with Tf, one through F Ce and one through (4). They agree up to a single nonzero field scalar because Tf is a one-dimensional ordinary module. Normalize the third comparison by this scalar **once before using either chart**. This is the only scalar uniqueness used in the argument.

Let Φ₀ denote the common embedding into the old proper face diagram and Z₀ the common leaf into the old pinned matrix algebra. In the notation of the factorization take

    U₀ = Φ₀ E_old,    W₀ = Z₀ t_old,
    Ω = Hf_old(m_old(Φ₀) ⊠ Z₀),    θ : M Φ₀ ≃ Ω.

Here M is `M_first`, θ is its evaluation isomorphism. Define b₀ to be the inverse of θ cut at E_old, using (4). This removes any dependence on normalizing the pullback of Ω.

For either chart the leg identifications express x N and z K as the restrictions of Φ₀ and Z₀, with the matrix row equivalence applied before restriction on the inserted leg. **Define a and d by taking E and t on these very identifications**, using the finite identifications above. For the inserted leg the extra row disappears at each of these cuts. Indeed for the full corner map ι with row ι(1)S and idempotent i, multiplication identifies

    (V ⊗ ι(1)S) ι(i) ≃ V i.

Here ι identifies the old ring with ι(1)Sι(1), so ι(1)Sι(i) is just the transported old column. This works on complexes and commutes with nested cuts. The root projector equalities are those of the leaf folds and `insertedLeg_leftFaceRootCorner_square`. In product coordinates multiplication on a tensor of two rows is the tensor of the two multiplications. The projectors have degree zero.

For clarity, construct χ after composing on the right by N. That operation is fully faithful here by the puncture embedding and its adjunction, also with the left B-action retained. The isomorphism between y F N and M x N is obtained by mapping both to the restriction of Ω, including its row on the inserted leg. Its E-column is exactly the following span.

    U ⊠ W  ──a⊠d──▶  U₀ ⊠ W₀  ◀──θ_E (M a)──  M U.

Indeed for the left leg expand F N by the third finite comparison, use m(N) ≃ h K backwards on the first factor, and apply the two chart identifications. By the finite normalization and (4) this gives a ⊠ d. For the right leg apply the x N comparison and then θ. This gives the displayed right map. On the inserted leg the row identifications commute with (4) because on the left face they send a tensor of rows to their exterior product, and cutting further gives the two multiplications above. All these formulas are natural already on complexes. Passing to derived tensors by projective resolutions preserves the diagrams since restriction and cutting preserve quasi-isomorphisms. Finally N E ≃ Ce identifies the E-column after composition by N with the e-column before it, naturally in the kernel. Thus (χ e) is exactly the composite of the left map with the inverse of the right map. This proves (3).

This argument uses free choices allowed by the trace reduction. In particular it makes no assertion about equality with projective isomorphisms independently selected by existence proofs. The remaining formal work in this approach is to implement the mate or adjunction calculation (1)–(2) and the column computation above, with the same chosen leg maps. The conclusion concerns the mixed bimodule itself, so the controlled chart bridge needs no change.

## Canonical implications

Claim 53 gains the root-column criterion for transport in the signed construction. The resulting ARC theorem and the ordinary algebra are unchanged.
