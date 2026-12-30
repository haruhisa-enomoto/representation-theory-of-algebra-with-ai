# A finite line for nonpositive dg algebras and a direct use of the dual kernel

Date: 2026-12-12T15:23:03+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**[Correction to the shift check](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md).** For maps into the square-zero ideal use the coefficient entering the starting copy, with that copy as output. The linked proof bounds every coefficient at once and also gives a version without a final syzygy.

Here is a short passage from the signed orbit to ordinary ARC. It applies over a finite field just as over any other field. **Only the vector-space dual of the returning bimodule enters the multiplication table.** There is a fixed second coefficient computed on the base diagram. One does not have to resolve the returning bimodule on either side, or even assume that its terms are projective.

The ingredient is a comparison for all sufficiently high Ext groups over a finite ordinary algebra. The line is formed **after** taking the square-zero extension. It applies to any nonpositive dg algebra with the stated degree-zero part, including ones of infinite global dimension. The syzygy argument uses neither a singular category nor a change of tilting object.

## 1. The ordinary algebra

Let T be a finite dg algebra over a field k, in degrees −d through 0 with d ≥ 1. Assume T⁰ is a product of copies of k and ∂T⁻¹ = 0. A larger interval than the support of T is allowed. Define Γ as follows.

* Take copies of the vertices of T⁰ in layers −d,…,0. Repeat the graded algebra T, with b of degree q going from layer j to j+q. Take a degree-one arrow δ at each vertex from each layer to the next.
* Use multiplication in T and impose

      δ² = 0,                 δ b = ∂b + (−1)^q b δ.

  Take each relation with both outer endpoints in the interval. Read any product through a missing layer as zero. The δ in a formula means the sum at the appropriate layer.

Thus Γ-modules are dg T-modules supported in this interval, with actual chain maps as morphisms. The dimension is

    dim Γ = Σ_(t=0)^d (2(d−t)+1) dim T^(−t).                             (1)

Here are the bases, also valid for free integral input with split degree zero. Before cutting, normal forms are T ⊕ δT or T ⊕ Tδ, by the Leibniz rule and ∂² = 0. One can check independence for the second form by the action on T ⊕ Tδ by multiplication and the displayed rule, evaluated on 1. Moving δ gives the other basis by a triangular operation. Write aⱼ for the sum of idempotents in layer j. In column Γaⱼ for j < 0 take the pairs

    b, δ b        with b in a basis of T^(i−j),     −d ≤ i ≤ j.          (2)

They lie in rows i,i+1. Indeed the entire uncut column already stops at j+1. Killing paths through layers below −d removes, in the retained range, precisely δ times the missing row at −d−1, since the only strictly positive degree of the uncut algebra is 1 with entries T⁰δ. Column zero is T, since killing paths through layer 1 sets all bδ to zero there and T has no degrees below −d. This proves (1).

In particular Γa₀ represents T, and every other column represents an acyclic dg module. Dually the injective D(aⱼΓ) is acyclic for j > −d. Here D is field duality. In row j > −d use the pairs b,bδ in columns l,l−1 for j ≤ l ≤ 0, with b of degree j−l. The bottom cut does not affect this row and the top cut removes the extra terms ending in δ in column zero. This is also a proof of the dual assertion without any convention about the graded opposite.

## 2. Comparing Ext

Write X,Y both for ordinary Γ-modules and for the dg T-modules they represent. There is a natural map

    Extⁿ_Γ(X,Y)  →  Hom_D(T)(X,Y[n]).                                    (3)

Use the connecting maps of the represented short exact sequences, or totalize complexes of Γ-modules. For n ≥ 0 this map is **onto for n ≥ d−1 and an isomorphism for n ≥ d**.

First, an acyclic module Z has injective dimension at most d−1 over Γ. Suppose its lowest occupied layer is i. Its differential at i is injective. Embed Z in a sum of the injectives at layers j > i, isomorphically in layer i. To see this, choose complements of the images of δ in each layer of Z over T⁰. The images of these complements under δ are all kernels of δ in the next layers. Choose coordinate functionals on those images extended to the whole layer, separately at each vertex. Each gives a map to the corresponding summand of D(aⱼΓ). Together they are injective, since they detect every kernel of δ, and a nonzero submodule must meet one. At i only the functionals at i+1 contribute, and they give exactly an isomorphism by the row basis. The cokernel is acyclic with strictly higher lowest layer. An acyclic module supported only in layer zero is zero. This proves the bound by iteration.

If Y is a simple at layer zero, (3) is an isomorphism in all nonnegative degrees. In degree zero both sides are the maps from H⁰X to Y over T⁰, by the nonpositive t-structure on the right. The assertion in positive degrees follows by resolving X. Each projective has zero positive maps to Y on both sides by (2) and the description of column zero.

For a fixed vertex let Sⱼ be its simple in layer j. There is an exact sequence

    0 → S_(j+1) → Zⱼ → Sⱼ → 0,                −d ≤ j < 0,

with δ the identity between the two lines and all negative entries acting by zero. This uses ∂T⁻¹ = 0. In the bottom of the long exact sequence for (3) the connecting map is invertible because Zⱼ is acyclic. In the top it is invertible in degrees ≥ d and surjective in degree d−1 by the injective dimension bound. Descend from zero to obtain (3) for all these simples.

These are all the simples. In a nonzero module take a nonzero kernel of δ in the lowest possible layer. Every element of T⁻¹ annihilates it since ∂T⁻¹ = 0. Inductively, for b of degree −t with t > 1 the same follows since ∂b has degree −t+1 and hence annihilates it already. Thus this kernel contains a simple. Finally the two assertions of (3) pass to extensions by the exact sequences. For injectivity in degree d one uses surjectivity in degree d−1. This proves (3).

## 3. One fixed syzygy

Suppose X is nonperfect over T and

    Hom_D(T)(X,X[n]) = Hom_D(T)(X,T[n]) = 0     for n > 0.                (4)

Then **M = Ω^(d−1)_Γ X** is an ordinary ARC witness. Use any finite projective resolution segment of the indicated length, allowing zero length. It cannot end in a projective M because all Γ-projectives represent perfect T-objects.

Set m = d−1. For i > 0, dimension shifting in the first variable followed by (3) computes the two Ext groups by

    Extⁱ_Γ(M,Y) ≅ Hom_D(T)(X,Y[m+i]),            Y = Γ or M.

For Y = Γ this vanishes by the column calculation and (4). For Y = M the successive short exact sequences of the resolution segment give isomorphisms back to Hom_D(T)(X,X[i]). Indeed the intervening projectives have no positive maps from X in D(T), so the connecting maps are invertible starting in degree i. This proves the assertion.

For a free integral input one may use m steps of the ordinary bar resolution, split over the integers by inserting the unit. Every kernel is free abelian and these steps specialize to any field. Thus one choice of m and one resolution segment work simultaneously.
## 4. Two copies of the base suffice to use a returning kernel directly

Let B be a finite directed dg algebra, K a finite dg bimodule and G = K ⊗ᴸ_B −. Let F = RHom_B(K,−) be its right adjoint. Suppose there are nonzero finite marks Eᵢ with

    F Eᵢ ≃ E_(i+1),             G F Eᵢ → Eᵢ invertible,
    RHom_B(Eᵢ,E₀) ≃ 0 for i > 0,           Hom_D(B)(E₀,E₀[t]) = 0 for t > 0.

Only the indicated direction of vanishing is used. The [two-list kernel](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md) and the [length-zero construction](2026-12-12-151209-target-length-zero-and-a-tensor-product-suffice-for-arc.md) are examples. For a directed algebra all proper objects and finite bimodules are perfect, by successively clearing a vertex with induced projectives and using the opposite order in the second variable.

Shift the vertex projectives so that B⁰ consists of the vertices and all other entries are strictly negative. Indeed if entries go from lower to higher vertices, use strictly decreasing shifts with gaps larger than all original degrees in absolute value. Transport K and the marks by these same vertex shifts. This keeps their total dimensions. Shift all marks together to put E₀ in nonpositive degrees.

Use a finite projective cell diagonal Δ of B, and put

    W = Hom_B(Δ ⊗_B DB, B).

The Hom uses left modules. The other two actions give a bimodule. If B is graded free on ordered letters, use the vertex and letter diagonal. In general the finite directed bar diagonal suffices. For a cell B e ⊗ f B of Δ the corresponding graded piece of W is B f ⊗ e B with reversed shift. Thus W depends only on the base.

Here are the functor identities needed. On perfect objects DB ⊗ᴸ_B − is an equivalence. It carries the projectives to the corresponding dual right projectives, induces the isomorphisms of all their graded map spaces by evaluation and duality, and its image generates by the vertex argument with injectives. Its inverse is W ⊗ᴸ_B −, by the adjunction since Δ ⊗_B DB resolves DB as a left module. Moreover

    F ≃ (DK) ⊗ᴸ_B W ⊗ᴸ_B −.                                              (5)

Indeed RHom_B(K,DB) ≃ DK with both actions, by linear duality. Tensoring the second input DB on the right by a perfect object commutes with this formula, first on a vertex projective and then by finite cones and summands. This proves (5). In particular **there is no resolution of K in the recipe**.

Take the ordinary direct product of dg algebras C = B₀ × B₁, two copies of B. On C take the bimodule J with just two entries, indicated by output and input,

    J₁₀ = W[p],                   J₀₁ = (DK)[q].

Choose p,q sufficiently positive that the entries are strictly negative and RHom_B(E₀,W[p]) has no positive cohomology. For example bound the last Hom by using Δ ⊗_B E₀ on the source. All bounds are given by degrees in finite complexes. Put

    T = C ⋉ J,          X = E₀ in copy zero with J acting by zero.        (6)

Use zero product on J. Write V = J ⊗ᴸ_C −. At even indices the orbit gives Eᵢ in copy zero with shifts i(p+q). At odd indices it gives the image of Eᵢ by the equivalence W ⊗ᴸ_B − in copy one with the additional shift p. This follows from (5). Each step preserves maps from the current mark to every perfect target. For the W step this is full faithfulness. For the DK step precompose by the equivalence W and apply (5) and the original counit. Maps across different copies vanish. Every positive iterate has zero maps to X in all degrees.

For precision we verify the square-zero argument for (6) with arbitrary bimodule terms. Denote inflation by I, the C-mark by E, and Vⁿ E by Yₙ. There are natural triangles

    I Y_(n+1) → T ⊗ᴸ_C Yₙ → I Yₙ → I Y_(n+1)[1].

Resolve Yₙ on the left over C to obtain them from the split ideal sequence. Each Yₙ is nonpositive since C is nonpositive and both J and E are nonpositive. Applying maps to IE, induction and the vanishing from positive iterates give RHom_T(IE,IE) ≃ RHom_C(E,E). Explicitly the error involves maps from IYₙ[n] up to a fixed shift, zero in every fixed degree for large n since E is bounded below.

For the regular target set Aₙ = RHom_C(Yₙ,C), Dₙ = RHom_C(Yₙ,J) and Lₙ = RHom_T(IYₙ,T). The triangles give

    Lₙ → Aₙ ⊕ Dₙ → L_(n+1) → Lₙ[1].

The Dₙ component has a section by inflation and the inclusion of J into T. Restricting an induced map to the ideal kills Dₙ and carries Aₙ isomorphically to the section of D_(n+1), by applying V. This is the square-zero multiplication and the map comparison just proved. Consequently after splitting off Dₙ, the remaining summand of Lₙ is the remaining one of L_(n+1) shifted by [−1]. All Lₙ have a common lower bound by nonpositivity of Yₙ and boundedness of T. This proves RHom_T(IE,T) ≃ D₀ and gives (4).

Finally C ⊗ᴸ_T IE has all Yₙ[n] as summands. Indeed applying C ⊗ᴸ_T − to each triangle splits off Yₙ by the action map back to Yₙ. The remaining summand is the next term shifted by [1]. This rules out perfection, since the nonzero Yₙ[n] are supported arbitrarily far to the left.

Take d large enough for T and X. The differential of T has no degree-zero image since all nonvertex entries are strictly negative and a differential stays between its fixed endpoints in the base or in the same bimodule entry. Sections 1–3 apply and prove ARC false over every field admitting the input. In particular this works with a single integral pair from the length construction. The shifts and dimensions can be fixed over the integers. A coarse rank bound before choosing a resolution for the witness is

    rank Γ ≤ (2d+1)(2 rank B + rank W + rank K).

The exact rank is (1) applied to the two base copies and two bimodule entries. The [positive-degree line](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) instead builds the ordinary coefficient of the successor after resolving it. The advantage here is that at fixed degrees the rank contribution of K itself is linear, with coefficient at most 2d+1 independent of the number of paths in B. The size of K and the number of terms in an explicit syzygy can still be large.
