# A cone over the old base and the complete auxiliary return test

Date: 2026-11-18T12:22:42+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [auxiliary-vertex construction](2026-11-18-122054-an-auxiliary-vertex-kills-a-source-on-only-one-side.md), the old bimodule complex

    K = cone(M₀⊗ₖD M₁ → J)

governs the part of the right regular resolutions that runs through the original vertices. The map here is the actual reverse product β₀. Let U=D C be the right Γ-module placed in old row g. A necessary and sufficient test for eventual tensor death of the new left simple S₁ is

    K^r ⊗_Γ^L V = 0 for some r≥0,
    U ⊗_Γ^L M₁ = 0,
    U ⊗_Γ^L K^a ⊗_Γ^L V = 0 for all a≥0,

where V is an explicit old complex defined below. Every finite right regular side requires S₁ to die. These assertions allow an arbitrary additional reverse product β₂:k_g⊗D M₀→U, so the conditions hold independently of that map. There is an ordinary 441-dimensional algebra over ℚ in this construction for which all the comparisons involving U vanish. A separate old return still prevents finite regular dimension.

## Tensor powers after separating the two base factors

The triangular base is B=B_*×T, where B_* contains Γ,f₀,f₁ and T contains g,f₂ with one arrow from f₂ to g. Put G=X_{**}⊗_{B_*}^L−, where the two stars denote the B_* block. The functor F=X⊗_B^L− returns from T to B_* as S₁ tensored with the g component, since the corresponding right T row is e_gT. There is no T-to-T block of X. The g row of the B_*-to-T block is U inflated to a right B_*-module. Thus every excursion out of B_* and back has composite functor S₁⊗ₖ(U⊗_{B_*}^L−). In a tensor power the intermediate B_* and T choices split as a direct sum, because these are direct factors of the base.

It follows that F eventually kills S₁ exactly when G eventually kills S₁ and U⊗_{B_*}^L G^a S₁=0 for every a≥0. Any nonzero such field complex gives a shift of S₁ as a summand after a+2 tensors. In the other direction, if all these complexes vanish, a nonzero word starting at S₁ can only consist of G steps followed by at most one final step to T. Eventual G-vanishing suffices.

On the subcategory of B_*-complexes supported on Γ,f₀ define

    Q(Y)=cone(M₀⊗ₖY_{f₀} → Y_old)

using the structural map. There is a triangle B_*f₀⊗Y_{f₀}→Y→iQ(Y), where i inflates an old complex. One has G(B_*f₀)=0, G(B_*f₁)=S₀, and G always has zero f₁ component. Writing P(Z)=G(iZ), its old component is J⊗_Γ^L Z, its f₀ component is D M₁⊗_Γ^L Z, and its arrow is β₀ tensored with Z. Hence QP(Z)=K⊗_Γ^L Z. Also U⊗_{B_*}^L Y=U⊗_Γ^L Q(Y) on this subcategory.

The triangle iM₁→B_*f₁→S₁ gives

    V=Q(G S₁)=cone(K⊗_Γ^L M₁ → M₀[1]).

The map on the right projects from the cone defining K⊗M₁ to its shifted first term and applies the scalar evaluation D M₁⊗^L M₁→k there, up to the cone sign. For n≥2, G^nS₁=P(K^{n−2}⊗^L V). Eventual vanishing of these complexes is equivalent to eventual vanishing of K^r⊗^L V, since applying Q to P makes one more K tensor. At a=0 the excursion comparison is (U⊗_Γ^L M₁)[1]. At a≥1 it is U⊗_Γ^L K^{a−1}⊗_Γ^L V. This proves the stated equivalence.

## Passing the test to the complete regular module

Write Z_h=D(e_hJ) for the five old inputs. In the regular cone at old h the g component is (U⊗_Γ^L Z_h)[1]. At the auxiliary old vertex g it is the cone of U⊗_Γ^L C→k given by scalar evaluation, dual to the identity of C. Therefore some right regular cone, after one further tensor, contains a shift of S₁. Indeed if all U⊗^L Z_h vanish, the old Euler row forces dim C to belong to kv, as in the [permuted-source calculation](2026-11-18-121613-three-cyclically-paired-sources-and-the-return-through-a-middle-attachment.md). Then χ(C,C)=0, so its entire derived endomorphism complex cannot be k in degree zero, and the auxiliary cone at g detects S₁. This also covers C=0.

Once S₁ dies, a bounded B-complex W has eventual F-vanishing exactly when its B_* component has eventual G-vanishing. In a nonzero word departing from B_* for the first time, the departure must occur before the first consecutive G string vanishes. A subsequent return is a sum of shifts of S₁ and has a uniform finite lifetime. An initial T component also returns to shifts of S₁ in one step. Conversely, words staying in B_* are direct summands of the full tensor powers.

This gives an exact finite-side test. In addition to the three conditions on S₁, require eventual K-vanishing on C and on the five old complexes

    QG cone(P(Z_h) → D(e_hB_*)).

The arrow is the old-vertex right regular evaluation restricted to B_*. Indeed the auxiliary regular cone projects to P(C)[1] in B_*, since its target D(gB) lies in T. For any of the other old cones with projection W_*, one application of G gives an object supported on Γ,f₀ and the next gives P(QG W_*). All three new primitive projectives are injective. The [regular cone criterion](2026-10-07-094556-square-zero-dual-regular-test.md) now gives the asserted equivalence for id(R_R)<∞. In particular the added map β₂ does not enter the finite right-side test.

## An actual product with all the auxiliary comparisons zero

Use C=N(k,1), the old sixteen-dimensional [Lie module](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) with trivial sl₂ action and central character one. Both J⊗_Γ^L C and D C⊗_Γ^L J vanish. For the first, the two-dimensional tensor operator is the identity. For the second, the reflected dual of C again has character one, and reflection preserves J. Furthermore the Lie resolution gives RHom(C,Y) as the five-term complex on the vertex spaces of Y with differential s−z. The [old projective duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) gives RHom(Y,C) as its field dual with the four-degree reversal.

Take the left input B₀=Je₀, supported at zero and one with dimension two at each. Its s is zero and z is invertible. For the right arm take an actual right submodule X₀⊂e₀Γ, supported at three and four. In the old coefficient algebra put V₀=span(e,f,h) and set

    (X₀)₃=s z V₀,             (X₀)₄=z Λ²(V₀) s.

Right multiplication by s identifies the two spaces, up to sign through d₀:V₀→Λ²(V₀), which is invertible by its three defining formulas. Indeed (s zℓ)s=d₀(zℓ)s. The z arrow is zero. For an exterior x∈V₀ the product (s zℓ)x is ±zℓx s, since d₀ vanishes on Λ²(V₀) and z is closed. This proves the right submodule assertion and the stated spaces each have dimension three by the normal form. Multiplication B₀⊗ₖ X₀→J is nonzero. Its b₀ generator times a nonzero element of (X₀)₃ survives because the row-zero presentation has relations only at column four.

For r=2,3 let T_r be the thin old module at r,r−1 with s identity and all exterior arrows zero. Use

    M₀=B₀⊕T₃²⊕T₂⁴,             M₁=D X₀⊕T₃⁶⊕T₂³.

Take β₀ equal to the multiplication just constructed on the indicated arms and zero on the additional summands. Put β₂=0. Every attachment summand has s−z invertible between its two nonzero rows. Thus RHom(C,M_i) and RHom(M_i,C) vanish for i=0,1. The defining cone gives

    K⊗_Γ^L C=0,             U⊗_Γ^L K=0,             U⊗_Γ^L V=0.

For the last equality use the triangle defining V and U⊗^L M₀=0. Together with U⊗^L M₁=0 these identities clear every auxiliary excursion comparison, at all depths, and the auxiliary old projection P(C)[1] eventually dies under G. The attachment vectors are 2b,3(v−b), with notation as in the three-source note. The auxiliary coefficient has vector v. The same graded Gram matrix diag(0,0,1) gives determinant one. The dimension is 81+272+6+2(16+24+1)=441.

There remains a return wholly inside B_*. The unused thin summands in M₁ give a source shift S₀[1] in G S₁ by taking a nonzero endomorphism functional killing the scalar evaluation. They also give S₀[1] in G S₀ because M₀ and M₁ share the thin types, the product kills this part of the second arm and G(B_*f₀)=0. Hence no power of K kills V, by the earlier equivalence, and the right regular dimension is infinite. In the opposite construction the unused dual summands from M₀ give S'₀[1] in F'S'₂ and in F'S'₀ for the same endomorphism and common-thin reasons. The old auxiliary regular cone is B'f₁ and its first tensor is S'₂. Thus the left regular dimension is infinite as well. By contrast the opposite intermediate source satisfies F'S'₁=iC'[1] and F'²S'₁=0, since C' is the reflected dual of C and all its old and field terms vanish. This computes the fate of that particular source independently of the regular cones.

## Canonical implications

The auxiliary vertex realizes the signed bimodule cone K inside ordinary regular resolutions. The complete right-side test identifies which old complexes K must eventually kill and which auxiliary excursions must vanish. A nonzero pairing and determinant one are compatible with vanishing of all the auxiliary comparisons. The 441-dimensional algebra still retains an old source return detected by K^r⊗V at every depth.
