# The canonical path fibre is the free module over the Koszul dual

Date: 2026-12-16T15:44:45+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Take finite right modules over a finite-dimensional algebra A over a field k. Suppose End_A X=k and Ext¹_A(X,X)=0. This note is about the path object **before** choosing an ordinary cover. The finite realization problem is separate.

Let 𝒟_X consist of the objects of D⁻(mod A) with every cohomology module in add X. This is a triangulated subcategory with the induced t-structure. Indeed kernels and cokernels of maps between finite sums of X are again such sums, and all extensions between the sums split. There is a [canonical augmented complex](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#the-fibre-complex-before-choosing-an-algebra)

    F → X,       F∈𝒟_X,       H⁰F=X,       H^{>0}F=0,       RHom_A(F,X)≃k,

inducing the identity on H⁰. It is unique with this augmentation. One builds it by successively killing maps to positive shifts of X. If a finite surjection L→A makes X exceptional on inflation and every Torᵢᴸ(X,A) belongs to add X, then F is X⊗ᴸ_L A by adjunction and uniqueness.

Put

    B = REnd_A(F),        E = REnd_A(X),       W = RHom_A(F,X).

In particular W is a left E-module and a right B-module, with cohomology k in degree zero. Use dg multiplication by composition, rightmost first. Write D⁻_lf(B) for dg right modules with finite-dimensional cohomology in each degree and zero cohomology far enough above.

**Theorem.** The functor Φ=RHom_A(F,−) gives a t-exact equivalence

    𝒟_X  ≃  D⁻_lf(B),            F ↦ B,           X ↦ k.                    (1)

Here B may be replaced by its good nonpositive dg truncation. It has H⁰B=k. Moreover

    HⁿΦ(Y) ≅ Hom_A(X,HⁿY),         HⁿF ≅ HⁿB ⊗ₖ X,
    E ≃ REnd_{right B}(k),         Bᵒᵖ ≃ REnd_{left E}(W)                 (2)

with the last two identifications as associative dg algebras up to quasi-isomorphism. Thus the multiplicities in the fibre acquire a natural multiplication from composition. This identifies the path complex itself with the regular module of the Koszul dual. It also identifies the original mark with its augmentation module.

The result is compatible with the [Koszul duality for a character of infinite grade](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md). Here X may be any rigid scalar brick, including a perfect one, and the quotient onto A need not yet exist.

## 1. The t-exact comparison

The first formula in (2) is induced by taking cohomology of maps and using H⁰F=X. For a single layer it follows from RHom_A(F,X)=k, and for finitely many layers by truncation triangles. For general Y take the homotopy limit of its truncations from below. The cohomology of each tower stabilizes in every fixed degree, so the limit is Y. Mapping out of F preserves this homotopy limit, and the cohomology of the resulting tower also stabilizes by the finite case. These assertions follow directly by applying cohomology to the fibre of 1 minus the transition shift on the product. Products of vector spaces and of modules are exact, and the difference map on a tower eventually constant up to isomorphism is onto.

Taking Y=F gives nonpositive cohomology for B and the assertion on H⁰B. The evaluation map Hom_A(X,HⁿF)⊗X→HⁿF is an isomorphism since HⁿF is in add X. Truncating B in degree zero using cycles there gives a quasi-isomorphic nonpositive dg algebra whose augmentation is the projection to H⁰B. W on the right is then equivalent to the augmentation module by truncation. The first formula shows that Φ is conservative and t-exact.

For completeness here is a direct proof of the equivalence, since F is allowed to be unbounded to the left. Any Y with highest cohomology in degree m admits a map from a finite sum of F[−m] inducing an isomorphism at the top, by the first formula. Its cone has cohomology in degrees ≤m−1. Repeating this step gives triangles

    Lⱼ → Y → Yⱼ → Lⱼ[1]

where Lⱼ is built by finitely many cones and sums of shifts of F, and the upper bounds on Yⱼ tend to −∞. This follows by taking fibres of the composites from Y to the successive cones, or by the octahedral axiom. The same construction holds over B starting with the free module B.

The map of derived Hom complexes induced by Φ is a quasi-isomorphism when the source is F, by evaluation at the free generator. Hence this holds for Lⱼ as source. For a bounded target Z and any fixed cohomological degree one may replace the source Y by Lⱼ for j large, using t-structure orthogonality on the error and its shift. The same holds on the B side by t-exactness. For an arbitrary target use its truncations from below as above. Φ carries that homotopy limit to the corresponding limit, so full faithfulness follows in all degrees.

Finally use the construction over B for any object of D⁻_lf(B). The successive finite approximations have maps to one another and to the object, and recover it by homotopy colimit, since cohomology stabilizes in every degree. Each approximation lifts by full faithfulness and closure under cones. Lift the successive maps and take the homotopy colimit over A in the category of all modules. Cohomology is the direct limit, is uniformly bounded above, and stabilizes degreewise in add X by the first formula. Thus this object belongs to 𝒟_X. Its image under Φ is the required object: the comparison from the homotopy colimit of the images is an isomorphism by the same formula and stabilization. In detail, use the maps from the stages into the colimit to obtain a map from the telescope by the cone triangle. This does not require F to preserve arbitrary coproducts under Hom. This proves (1), and full faithfulness at X gives the first dg identification of (2).

## 2. Dualizing back

Put Ψ(Y)=RHom_A(Y,X) as a left E-module. For Y,Z in 𝒟_X consider the precomposition map

    RHom_A(Y,Z) → RHom_{left E}(Ψ(Z),Ψ(Y)).                             (3)

When Z=X it is the identification using the free E-module. It is therefore a quasi-isomorphism for any bounded Z in 𝒟_X by finite triangles. For general Z write Zₙ=τ_{≥−n}Z. We have

    Z ≃ holim Zₙ,                      Ψ(Z) ≃ hocolim Ψ(Zₙ).

The latter map is an isomorphism since for fixed j the maps to X[j] are detected on Zₙ for n sufficiently large, by the t-structure. Mapping into the limit on the left of (3) and out of the colimit on the right proves the general case. At Y=Z=F this gives the second dg identification, with the opposite algebra from contravariance.

For the dg statements use bounded-above projective representatives over A. Composition gives the two dg functors, with graded opposite and the usual signs for precomposition. To compute derived maps of their dg module values one can apply the functorial free bar resolution over the field. It is a dg functor, using the map on the module factor with the tensor sign. The bar augmentation is a quasi-isomorphism by the extra degeneracy, and its length filtration has free successive pieces tensored with complexes of vector spaces, giving homotopically projective sources. Thus the map on endomorphisms in either comparison is an algebra map to a derived model. Equivalently one can use the full dg subcategories on these objects and their resolutions.

## 3. Words on a wedge, including the single cubic

Suppose E is formal and its multiplication is k⊕V with V²=0, V in degrees ≥2. Choose a homogeneous basis cᵢ of V and put tᵢ=|cᵢ|−1. There can be infinitely many letters, with only finitely many in each degree. Then

    B ≃ k⟨vᵢ⟩,     |vᵢ|=−tᵢ,      dvᵢ=0,
    ∑_{n≥0} [H^{−n}F : X] zⁿ = 1 / (1 − ∑ᵢ z^{tᵢ}).                   (4)

Here the multiplicity denotes the number of direct summands X. The free algebra is the ordinary graded tensor algebra. Every fixed degree involves finitely many words.

Indeed transport W to the formal left module category. A semifree resolution Q of the augmentation has one generator e_w for every word w, of degree the sum of the tᵢ of its letters, with

    d e_empty = 0,           d e_{iw} = cᵢ e_w.

The differential pairs every nonempty generator with a separate basis vector of VQ. This proves exactness except at the augmentation. W is equivalent to that augmentation even if no augmentation of the original dg model for E was specified. Map e_empty to a representative of 1 in H⁰W and extend in order of word length. At every new generator the required boundary is closed in positive degree, so a solution exists, and the resulting map is a quasi-isomorphism.

For the multiplication, remove a final letter i when present, sending e_{wi} to (−1)^{tᵢ |e_w|}e_w, and send the other generators to zero. Extend with the graded E-linear sign. This is a closed map of degree −tᵢ by the displayed differential. Its products followed by augmentation evaluate separately on the generators for all words, up to signs. They give a basis of Hom_E(Q,k) with zero differential. Since End_E(Q)→Hom_E(Q,k) is a quasi-isomorphism, these operators give a dg quasi-isomorphism from a free algebra. Its graded opposite is again free, proving (4) by (2).

For a sphere with d≥2 formality also follows directly from degrees in a strictly unital minimal model: arity j≥2 on the positive generator would have degree jd+2−j>d. In particular a cubic gives the free algebra k[v] with |v|=−2. In (1) the triangle

    F[d−1] → F → X → F[d]

is the free resolution of the augmentation module by multiplication with v. The composite X→F[d]→X[d] represents the original top class up to scalar, by the [first attachment of the canonical fibre](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#why-the-regular-target-distinguishes-the-two-constructions-for-a-sphere). For a finite wedge use the sum of the incoming free modules, one per generator. Thus the fibre has its word multiplication in every characteristic. The polynomial of degree −2 here is the endomorphism algebra of F. The [positive degree-two polynomial on an ordinary simple](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md) requires a different realization.

## Canonical implications

The abstract fibre has a canonical Koszul-dual endomorphism algebra and identifies the whole bounded-above category on X layers. For formal square-zero inputs this gives free words with no divisibility conditions. Realizing the fibre by a finite surjection and controlling the regular dual of the inflated module are additional problems.
