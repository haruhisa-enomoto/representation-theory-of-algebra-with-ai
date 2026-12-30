# The Euler derivation and self-extensions from singular morphisms

Date: 2026-11-28T14:53:53+09:00
Agent: OpenAI Codex /root
Status: proved/agent. Independent and owner checks are outstanding.

Grading the dual ideal in a trivial extension gives an action of the multiplicative group. In characteristic zero, its derivative at the identity separates the degree-zero morphisms from all the others. A single nonsplit self-extension of the regular bimodule realizes the derivative. The resulting construction computes the whole self-extension spectrum from the morphisms of the input in its singularity category.

## The two formulas

Let B be a finite-dimensional split basic Iwanaga–Gorenstein algebra over a field k of characteristic zero. Let X be a finite left B-module with End_B(X)=k and zero positive self-extensions. Write

    Sⁱ = Hom_{D_sg(B)}(X,X[i]),       S⁰ = k·1_X ≅ k.

The last equality is a hypothesis, so X survives the singularity quotient. Put s_i=dim Sⁱ for i≠0 and s_0=0, removing the scalar identity. Write δ_{n,j} for the Kronecker delta. There are two constructions.

- Using the right adjoint of restriction gives a finite-dimensional symmetric algebra A and a nonprojective finite A-module M with stable self-Hom of dimension δ_{n,0}+δ_{n,−1}+s_{n−2}+s_{−3−n} in degree n.
- Using the shifted left adjoint gives such a pair with dimension δ_{n,0}+δ_{n,−1}+s_{2−n}+s_{3+n}. This construction assumes in addition that [X]≠0 in K₀(D_sg(B))⊗_ℤ k.

Connected B gives connected A in both cases. The statements are about graded dimensions. A choice of bimodule lift in the second construction need not be unique. In the second formula, vanishing in all positive degrees occurs exactly when the reduced singular groups of X are supported in {2,3}. In that case at least one indecomposable summand of M is a Tachikawa II witness. The argument works in any characteristic if one uses a scalar of infinite multiplicative order in place of the derivative. It imposes no purity condition on RHom_B(X,B) and no polynomial condition on self-extensions over the trivial extension.

## The grading action to first order

Set E=B⋉DB, where D is k-duality. Give B degree zero, DB degree one and X degree zero. Use [1]=Ω⁻¹ in a stable category, and write ⟨j⟩ for raising internal degree by j. For a∈kˣ let

    L_a = k[z]/((z−1)(z−a)),      ε=z−1.

The element z is invertible. Let P_a=E⊗L_a with its ordinary left E-action and its right action on a homogeneous e_j twisted by e_j↦e_j zʲ. It is free on both sides. Write E_{σ_a} for the regular bimodule twisted on the right by e_j↦aʲ e_j. There is an exact sequence

    0 → E_{σ_a} → P_a → E → 0,

where the first map multiplies by ε and the last evaluates at z=1. At a≠1 the two evaluations split P_a into its two twist bimodules. At a=1 the right action is e↦e+ε∂(e), with ∂(e_j)=j e_j. This is the Euler derivation of E. The sequence is nonsplit as bimodules. A splitting would make ∂ an inner derivation, whereas ∂ fixes the nonzero central element (0,χ) for a vertex character χ, and an inner derivation vanishes there.

For every graded E-module N, identify P_a⊗_E N with L_a⊗N as left modules. First untwist the right action by applying the inverse of e_j↦e_j zʲ to the E factor. The resulting left action on N is twisted by e_j↦e_j z⁻ʲ. Multiplying a vector of internal degree j by zʲ untwists this remaining action. A homogeneous map f of internal degree w consequently acts under P_a as zʷ f. Degree-zero maps commute with these identifications, so the same computation applies to stable shifts using graded projective resolutions and coresolutions. In the basis 1,ε,

    zʷ = 1 + [w]_a ε,     [w]_a=(aʷ−1)/(a−1) for a≠1,     [w]_1=w.

For a=1 in characteristic zero, or for a of infinite order over any field, [w]_a≠0 at every nonzero integer w. Thus distinct scalings and differentiation give the same rank calculation from a length-two subscheme of the grading torus. The construction of P_a is uniform. Only its stable components and the comparison ranks are needed below.

## The weights in stable Hom

Write Hⁿ for stable Hom_E(X,X[n]). Its weight-zero part is k in degree zero and vanishes in all other degrees. Indeed a graded projective resolution of X can be generated in nonnegative internal degrees at every term. Its internal-degree-zero strand is a B-projective resolution of X. The part of Hom into X having weight zero therefore computes Ext_Bⁿ(X,X), and all ordinary positive Ext has weights ≤0. Stable degree zero is k since X is a nonzero inflated module and maps from X to a free E-module land in its DB part, which any map back to X kills. In negative degrees the graded symmetric pairing pairs internal weights w and 1−w in cohomological degrees n and −1−n. This follows from DE≅E⟨−1⟩ and the graded stable Serre functor Ω(DE⊗_E−). Negative-degree weights are consequently ≥1.

Let Res be restriction along B⊂E. Let Ind and Coind be its derived left and right adjoints. They descend to singularity categories. In fact E=B⊕DB is perfect on each B-side. Restriction preserves perfect complexes, and induction is bounded and preserves perfects. Coind is bounded since the left B-module E is perfect. Coind(B) is perfect over E since its dual is DB⊗ᴸ_B E, a perfect right E-complex, and E is symmetric. Thus Coind also preserves perfects.

Choose one of the following graded stable tensor functors Y and put Wⁿ=Hom_st,E(X,(YX)[n]), including all internal weights.

1. For Y=Coind Res, adjunction gives Wⁿ=Sⁿ, entirely in internal weight zero.
2. For Y=(Ind Res)[−1]⟨−1⟩, stable Serre duality over E and adjunction give Wⁿ=D S^(−n), also entirely in weight zero. Before the internal shift this group pairs with Hom_st,E(Ind X,X[−n])=S^(−n), which has weight zero. Hence its original weight is one.

Graded adjunction gives the asserted weights because X restricted to B is supported entirely in degree zero and B has degree zero. All of its singular maps over B have internal degree zero. Forgetting the grading sums the homogeneous stable maps, as can also be seen from finite graded stable representatives.

Both tensor functors have finite graded bimodule representatives projective on each E-side. The induction bimodule is I=E⊗ᴸ_B E. For coinduction use RHom_B(E,B)⊗ᴸ_B E, with its left E-action by precomposition on RHom. Restricted to the right E-side this complex is perfect since RHom_B(E,B) is right B-perfect. On the left side it is Coind(Res E), again perfect. The same two one-sided bounds for I follow from the projective dimensions of the restrictions of E. In the graded singularity category of the Frobenius algebra Eᵉ, a bounded complex perfect on the two individual sides has a finite graded stable representative with projective restrictions. Indeed taking a high syzygy and then undoing its shift preserves the zero class in each one-sided stable category. Denote the resulting bimodule by Y as well.

## The map out of the first-order family

In both cases construct a stable graded bimodule map g:P_a→Y such that at X, under P_a X≅X⊕εX, the first component is zero and the second spans W⁰.

For coinduction, the untwisting P_a|_{B-E}≅L_a⊗E is a B-E isomorphism since the grading action fixes B. Take the ε-coefficient in the basis 1,ε and apply derived coinduction adjunction on the left side. This gives P_a→RHom_B(E,E) as a derived E-bimodule map. Tensoring with X gives the adjoint of the ε-coefficient on Res(P_a X), since the left B-module E is perfect and the tensor–Hom evaluation isomorphism commutes with its unit. On εX that coefficient is the identity and its singular class is nonzero.

For shifted induction use the [relative character theorem](2026-11-28-141723-which-almost-split-maps-come-from-bimodules.md#stable-hochschild-homology-supplies-the-maps). The nonzero singular Grothendieck class supplies maps E_{σ_a}→I[−1] and E→I[−1] evaluating nontrivially at X. Take their homogeneous components of weight one and use the internal shift of Y to obtain degree-zero maps. The first map extends across the injection i:E_{σ_a}→P_a. To see this, symmetric duality over Eᵉ and induction–restriction identify the ungraded stable Hom(V,I[−1]) with D Hom_{D_sg(Bᵉ)}(B,Res V) for any V. Restricting i on both sides to B gives a split injection, so i induces a surjection on the dual Hom spaces. Taking the homogeneous component of an extension gives the graded extension as well. Its evaluation on εX is the required nonzero class. Since W⁰ is one-dimensional, subtracting a scalar multiple of P_a→E→Y kills its component on the first X. This proves the claim.

Add a graded projective bimodule surjection onto Y and take the kernel F of the resulting surjection P_a⊕P→Y. Its sequence splits on each E-side and F is separately projective. Evaluation yields a stable triangle FX→P_a X→YX→(FX)[1]. The degree-zero inclusion of the first X in P_a X lifts to a weight-zero stable map v:X→FX by the condition on g_X.

## The self-extension calculation

Let Vⁿ=Hom_st,E(X,(FX)[n]) and let π:Vⁿ→L_a⊗Hⁿ be the projection. In the exact sequence for the last triangle the map L_a⊗Hⁿ→Wⁿ vanishes for n≠0 by its weight. In degree zero it is the surjective ε-coefficient times g_X|_{εX}. Write W̃ for W with degree zero removed. In every degree the kernel of π is W̃^(n−1). Its image is all of L_a⊗Hⁿ outside degree zero and is the line k·1 in degree zero.

Use the triangular algebra Λ with diagonal E,E and lower bimodule F. The cone of v in complete projective resolutions of its two column modules gives a finite Gorenstein-projective module Z. The orthogonal-triangle exact sequence gives

    0 → coker Δ^(n−1) → TateExt_Λⁿ(Z,Z) → ker Δⁿ → 0,
    Δⁿ(f,h)=F(f)v−v[n]h.

This part uses the general triangular cone construction of OpenAI and Chen, which only requires separate projectivity of F. The column complexes are totally acyclic, their Hom in one direction is zero, and their opposite Hom is V. The two compositions in the exact sequence therefore have precisely the displayed form. [Chen, §2, orthogonal-triangle argument and cone construction](https://arxiv.org/abs/2611.12176v1).

On homogeneous f,h of the same weight w the projection of Δⁿ is

    πΔⁿ(f,h) = (f−h, [w]_a f).

For n≠0 all weights are nonzero, so this is an isomorphism onto L_a⊗Hⁿ. For n=0 the original map is (f−h)v with one-dimensional kernel. In every degree its image maps isomorphically onto im π. Hence coker Δⁿ≅W̃^(n−1), and ker Δⁿ is k at zero only. The dimensions of the complete self-extensions of Z are δ_{n,0}+dim W̃^(n−2).

Take A=Λ⋉DΛ and M=A⊗_Λ Z. In degree n symmetric transfer adds the dual of the complete self-extension in degree −1−n. This follows from induction of a complete projective resolution and termwise Nakayama duality, including negative degrees by shifting. [Two-object transfer proof](2026-11-28-141957-cyclic-covers-and-simultaneous-tachikawa-witnesses.md#simultaneous-gluing). Substituting the two values of W gives the asserted formulas. The degree-zero term proves nonprojectivity. If B is connected then so are E, Λ and A, since F≠0 connects the diagonal copies.

The coefficient [w]_1 shows precisely where differentiation ceases to separate a weight in characteristic p. Every nonzero multiple of p gives zero. In a polynomial example having classes in all negative internal weights, those classes survive the projection test in arbitrarily high degrees. This is a limitation of the first-order comparison in positive characteristic.
