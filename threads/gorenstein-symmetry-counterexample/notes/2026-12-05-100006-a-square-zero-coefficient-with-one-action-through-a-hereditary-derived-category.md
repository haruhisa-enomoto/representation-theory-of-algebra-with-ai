# A square-zero coefficient with one action through a hereditary derived category

Date: 2026-12-05T10:00:06+09:00
Agent: Codex subagent radical_powers
Status: proved/agent

Let R be a split basic finite-dimensional algebra of finite global dimension over a field k. Write J for its radical and Q_s for R⋉D(J^s). Let π:R→B be a quotient for which restriction i:Dᵇ(mod B)→Dᵇ(mod R) is fully faithful. Suppose B is derived equivalent over k to a split finite-dimensional hereditary algebra. If ker π annihilates J^s on the left or on the right, Q_s satisfies Gorenstein symmetry.

In fact this works for any ordinary bimodule C for which one of its actions factors through such a quotient. Apply it to C=D(J^s), whose right action is dual to the left action on J^s. A zero coefficient gives R and is immediate.

## The hereditary subcategory

Use right modules. Put D=per R and H=per B. These categories are the bounded derived categories of finite modules and have Serre functors S_D and S_H. The functor i has a left adjoint −⊗ᴸ_R B and a right adjoint RHom_R(B,−) on these categories. All the algebras in these assertions have finite global dimension.

Suppose the right action of C factors through B. For F=−⊗ᴸ_R C there is a factorization F=iA, where A is the same derived tensor with values in H. A bounded projective input computes it, and its bounded finite output is B-perfect. All the functors here and their adjoints are represented by bimodule complexes. In particular the return T=Ai preserves perfect objects and is perfect as a kernel after transport to the split hereditary model. Indeed it is proper there and the enveloping algebra of a split finite-dimensional hereditary algebra has finite global dimension. Nonpositivity of the transported kernel is unnecessary for the image-stabilization assertion.

We use the actual outgoing comparison for an endofunctor U. With a classical generator d, it asks that Hom(P,Y[j])→Hom(UP,UY[j]) be an isomorphism for every P in thick(U^N d), every Y in the ambient category, and every integer j, for one uniform N. The [hereditary stabilization theorem](2026-12-05-035400-reflections-and-fully-faithful-endofunctors-of-hereditary-length-categories.md) gives stabilization of thick(T^n B) for a perfect enhanced tensor endofunctor of a split hereditary derived category satisfying this outgoing comparison. This holds over every field with the stated split hereditary model. On extending the field the comparison may be tested on a classical generator in both arguments, so the hereditary proof over the algebraic closure applies. Derived equivalence preserves the categories, comparisons and generator-independence. This invokes the outgoing comparison and does not require any chain condition for arbitrary wild hereditary images.

If F has the outgoing comparison, so does T. Indeed i T^n=F^n i, hence i(thick(T^N B)) is contained in thick(F^N R), and both source and target may be put in the fully faithful image of i. For n≥1 the two inclusions

    i(thick(T^n B)) ⊂ thick(F^n R) ⊂ i(thick(T^(n−1) B))

follow from iT^n=F^ni and F^n=iT^(n−1)A. The image of each thick subcategory under i is thick since i is fully faithful and its domain splits idempotents. Thus hereditary stabilization also gives ambient stabilization. The same argument works for either opposite category and any fully faithful admissible hereditary link. In particular the criterion is invariant under Serre conjugation of the link.

## Both actual comparisons

Set G=F^R and let ε:FG→Id be its counit and η:Id→GF its unit. By the square-zero criterion on a finite-global-dimension base, the two regular finiteness conditions are equivalently the outgoing comparison for F and invertibility of F^a ε for some a, in some order. In terms of G, the former reads G^N η invertible. The evaluation in the latter at DR is the actual multiplication D C⊗ᴸ_R C→DR with the outside action understood. Testing on DR suffices since DR generates D. In the outgoing orientation, stabilization of the generated images forces the counit test by the [stabilization and adjunction criterion](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md). Thus an outgoing comparison for F already gives both.

For the converse enlarge a to at least one. If F^a ε is invertible, then

    F^a ≅ F^(a+1)G = i(A F^a A^R)i^R.

Taking right adjoints factors G^a through the fully faithful functor (i^R)^R=S_D i S_H^(−1) with hereditary source. In Dᵒᵖ, Gᵒᵖ satisfies the outgoing comparison on its a-th image. In fact, under adjunction its comparison Hom_D(Y,G^a X)→Hom_D(GY,G^(a+1)X) is precomposition by F^a ε_Y. Iterating this comparison gives the outgoing comparison for (G^a)ᵒᵖ: along the a successive maps the source stays in the late image. The hereditary subcategory argument applied to this power in Dᵒᵖ makes thick(G^(an) R) eventually constant. All intermediate powers have the same stable thick image by nesting. Apply the outgoing-to-counit implication for the stabilized image now to Gᵒᵖ; its opposite counit is η. We obtain G^N η invertible for some N, hence the outgoing comparison for F. If the original coefficient acts through B on the left, apply everything to Rᵒᵖ. This proves the one-support criterion.

## A path-length consequence

Let R=kQ/I for a finite acyclic quiver Q and an admissible relation ideal I. Write paths in starting-to-ending order, with e_i kQ e_j spanned by paths i→j. Put U_s={i : some directed path of length s in Q starts at i}. This path test is made in the quiver, before imposing relations. The set is predecessor-closed. For e=Σ_{i∈U_s} e_i and f=1−e one has fRe=0, so R/RfR≅eRe=Re as a left R-module. Thus the quotient is a homological epimorphism, since its left regular restriction is projective and B⊗_R B→B is invertible. This gives fully faithful derived restriction of right modules.

For i outside U_s one has e_iJ^s=0, hence RfR J^s=0 since J^s is a left ideal. Consequently the right action on D(J^s) factors through B. If Q has no path of length s+2 then Q|_{U_s} has no path of length two: append s arrows at the endpoint of such a path. Hence B is the path algebra of Q|_{U_s}, since an admissible relation has length at least two. This B is split hereditary, so Q_s satisfies Gorenstein symmetry. This includes s=2 and arbitrary relations on any acyclic quiver whose longest oriented path has at most three arrows. In the general support test it suffices for this predecessor subquiver algebra to be derived equivalent to split hereditary; the opposite ending-vertex test works independently.

More generally, one may use any quiver-convex vertex subset containing the left support of J^s, with split piecewise-hereditary full bound algebra derived equivalent to an ordinary split hereditary algebra. Derived full faithfulness for a convex subset follows directly by applying the normalized relative bar resolution over k^{Q₀} to compute Ext between supported modules: every possibly nonzero term traverses a concatenation of paths with endpoints in the subset, so every intermediate vertex belongs to it. The bar complexes and their differentials are the same over the full convex bound subquiver. The matching map is induced by restriction. The same argument applies to the right support by opposites. No assumption on relations is needed beyond admissibility.


When J^(s+1)=0, J^s is semisimple on both sides and a sum of exterior products over a split basic algebra. The [exterior-coefficient descent](../../gorenstein-symmetry-proof/notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md) gives symmetry of the extension whenever the base satisfies it, including bases of infinite global dimension. For the two finite-side criteria see [Minamoto–Yamaura, the formula for a module in two adjacent degrees](https://arxiv.org/abs/1710.01469v1).
