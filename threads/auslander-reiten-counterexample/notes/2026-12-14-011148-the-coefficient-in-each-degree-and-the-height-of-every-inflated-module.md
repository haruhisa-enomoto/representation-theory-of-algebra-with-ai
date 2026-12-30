# The coefficient in each degree and the height of every inflated module

Date: 2026-12-14T01:11:48+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

This generalizes [the ordinary cubic coefficient criterion](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) to the setting of [the higher periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). It also gives the ordinary short exact sequence used instead of derived quotients in the cubic textbook calculation. We calculate the exact height even when the coefficient on the new vertex is not injective.

Throughout k is a field, algebras are finite-dimensional, and modules are finite right modules unless their actions are indicated. For a right T-module X and a target U put hᵁ(X)=sup{i : Extⁱ_T(X,U)≠0}, with sup ∅=−∞, h_T(X)=hᵀ(X), X*=RHom_T(X,T). We use cohomological shifts and homological subscripts Cᵢ=C⁻ⁱ.

## Which off-diagonal blocks give bounded duals?

Use complementary idempotents e,q of a finite-dimensional algebra

    L = [ A  F ]       GF=0,         J=FG⊆A,       T=A/J=L/LqL .
        [ G  B ]

Then J²=JF=GJ=0, and F,G are a (T,B)- and a (B,T)-bimodule. Write μ:F⊗_B G→J for the multiplication. Fix m≥0, let pd_B F≤m and take a length m resolution P of F by (T,B)-bimodules projective on the right. We can take the right B-bar truncated with its last term the m-th syzygy, or P₀=F if m=0. Suppose there is an exact sequence of T-bimodules

    0→T ─ι→ Pₘ⊗_B G → ⋯ → P₀⊗_B G → J→0,                   (1)

with the last map induced by μ. Put z=ι(1), and Pᵢᵛ=Hom_B(Pᵢ,B). For m>0 the assumptions say that μ is an isomorphism and Tor in degree i over B between F and G for i>0 is concentrated in degree m where it is the regular bimodule. For m=0 they say that ker μ=T. They are independent of the choice of the indicated resolution, by comparison or derived tensor. The action of T on F is faithful, since an element annihilating F also annihilates the kernel or the top Tor in (1).

**Theorem.** The following are equivalent.

1. The right L-module T has bounded regular dual.
2. Extⁱ_L(T,L)=0 for every i>0.
3. Extⁱ_B(F,B)=0 for i<m and the contraction

       γ: Extᵐ_B(F,B) → G,               [h] ↦ (h⊗1)z,             (2)

   is an isomorphism.

Under these conditions put H=Hom_L(T,L). There is an exact sequence of (L,T)-bimodules

    0 → T → Hom_B(P₀,Lq) → ⋯ → Hom_B(Pₘ,Lq) → H → 0.            (3)

For any inflated X write N_X for the right L-module. We have a triangle of left L-complexes

    X*[m] → Lq ⊗ᴸ_B RHom_T(X,G) → RHom_L(N_X,L) → X*[m+1].      (4)

In particular

    h_L(N_X) = max{hᴳ(X), h_T(X)−m−1}.                           (5)

If hᴳ(X)≤0 then Extⁿ_L(N_X,L)≅Ext^{n+m+1}_T(X,T) for n≥1, with the left action through T. The formula for the finite-support complex is

    I_L(N_X,N_Y) ≃ ((N_Y⊗ᴸ_L T)⊗ᴸ_T X*)[m+1].                 (6)

**Proof.** Use the exact sequence over L

    0→T→Pₘ⊗_B qL→⋯→P₀⊗_B qL→eL→T→0.

In the e-column this is (1) with J→A→T, and in the q-column the given resolution. The initial inclusion is right-linear by GF=0. All middle terms are projective. Splicing gives a periodic resolution, so 1 and 2 are equivalent. Apply Hom into qL. The repeating part is

    G ─0→ P₀ᵛ → ⋯ → Pₘᵛ → G.

The first map vanishes by GF=0, the last is precomposition with ι after evaluation at e, exactly contraction by z. It kills maps factoring through the preceding differential since z is a cycle. The equation az=za makes (2) right T-linear, and it is visibly left B-linear. Exactness in every positive degree gives 3.

Assume 3. We verify the remaining row, obtained by applying Hom into eL. It repeats

    A → Hom_B(P₀,F) → ⋯ → Hom_B(Pₘ,F) → A.

The first map is the representation through T and the last is contraction by z followed by μ. The key identification is

    Hᵢ(P⊗_B G) ≅ Ext^{m−i}_B(F,F).

Indeed the finite double complex P⊗_B Pᵛ computes RHom_B(F,F) by tensor-Hom evaluation for finite projectives. On taking cohomology in the dual variable only G in degree m remains. Under the identification the identity of F maps to z. To see this, project the chain identity of P onto its degree m component. That component is the coevaluation of Pₘ, and applying 1⊗γ gives z by the dual-basis formula. Choose the usual tensor-Hom sign or compensate for its common sign in top degree. The same comparison takes the left action of a∈T to az. In degree m the identification comes directly from the cokernel of F⊗_B Pₘ₋₁ᵛ→F⊗_B Pₘᵛ, and the map to A is μ under that identification.

For m>0, (1) now gives End_B(F)=T by the left action, Extⁱ_B(F,F)=0 for 0<i<m and Extᵐ_B(F,F)=F⊗_B G=J. This proves the asserted exactness in the e-row at every position after the start. For m=0 the two maps are the action T→End_B(F) and the quotient End_B(F)→J, by (1) and the same dual-basis computation. Combining the rows proves 2.

Evaluation at 1 identifies H with the left annihilator of LqL, which is the column (J,G) in Le by faithfulness on F. In the dual of the spliced resolution the arrow leaving Le factors as the quotient to T and its injection into Hom_B(P₀,Lq), and the arrow returning to Le has image H. This gives (3). The maps are right T-linear by the left action on P and centrality of z.

By 2, RHom_L(N_X,L)≃RHom_T(X,H) by coinduction. Indeed applying Hom_L(T,−) to an injective resolution of L produces an injective resolution of H over T, since inflation is exact. One may use functorial coinduced injective resolutions to retain the left action. Now the complex D of middle terms in (3), starting at degree zero, is Lq⊗_B Pᵛ≃(Lq⊗ᴸ_B G)[−m]. Thus (3) gives a triangle T→D→H[−m]→T[1], also when m=0. Apply RHom_T(X,−) and shift by m. The needed projection formula

    RHom_T(X,Lq⊗ᴸ_B G) ≃ Lq⊗ᴸ_B RHom_T(X,G)

holds by taking a finite resolution of Lq by right B-projectives with compatible L-action (the truncated bar suffices since Lq=F⊕B on the right) and a projective resolution of X. This is (4).

The middle term in (4) has highest cohomology degree hᴳ(X). Indeed tensoring with Lq cannot increase a finite upper bound and its q-component is RHom_T(X,G). The q-component of RHom_L(N_X,L) is the same complex, since q acts by zero on X*. If h_T(X)−m−1 exceeds hᴳ(X), the highest term of X*[m+1] survives by exactness, with the same argument in arbitrarily large degrees for an infinite height. This proves (5) including −∞. If hᴳ(X)≤0 the last arrow of (4) is an isomorphism in every positive degree. Applying N_Y⊗ᴸ_L− kills the term involving Lq, yielding (6). ∎

### A short proof for the scalar vertex

For F={}_T T, B=k and G=DT, equation (3) is simply

    0→T→Lq⊗DT→H→0.

The upper entries of these columns give 0→T→End_k(T)→J→0. The lower entries give 0→0→DT→DT→0. On dualizing the repeating resolution, the rows are

    T′ → End_k(T) → T′ → End_k(T) → ⋯,
    DT ─0→ DT ─1→ DT ─0→ DT ─1→ ⋯ .

The upper row alternates projection to T followed by the representation, and the quotient to J followed by inclusion. Thus H is the only cohomology. Coinduction and dimension shifting by the displayed short sequence already give the regular Ext formula for every X, with no derived quotient or sign considerations. Formula (6) follows by tensoring the very same triangle.

## Which classes can this choice of F carry?

Fix an integer m≥0, a (T,B)-bimodule F with pd_B F≤m and Extⁱ_B(F,B)=0 for i<m. If m>0, suppose that the action identifies T with End_B(F) and that Extⁱ_B(F,F)=0 for 0<i<m. If m=0 suppose just that the action is faithful. These are exactly the conditions on F found above.

Take G=Extᵐ_B(F,B). For m>0 put J=F⊗_B G and use μ=1. For m=0 take J=End_B(F)/T, with μ the quotient under F⊗_B G≅End_B(F). The double complex proof gives (1) with z the image of the coevaluation at the last step. With this choice γ is the identity. Each square-zero extension of T by J gives a block algebra as above. Give the crossing blocks their actions via T,B and the prescribed products μ and zero. Associativity follows by JF=GJ=0 as in the cubic construction.

**Coefficient test.** Among these algebras the possible first classes η in HH^{m+3}(T,T) are precisely those in the kernel of the characteristic map

    HH^{m+3}(T,T) → Ext^{m+3}_{T-B}(F,F),       η ↦ η⊗ᴸ_T F.       (7)

The conventions here are for (left T, right B)-bimodules. The class is read on the first two homology layers of C=T⊗ᴸ_L T, in degrees 0 and m+2. Keeping the identification of G via (2) fixes the coefficient, up to the common orientation sign. If all the Pᵢ are projective over the bimodule algebra, the target of (7) is zero.

**Proof.** The same double complex identifies the triangle from (1) with

    T → RHom_B(F,F) → J[−m] → T[1]

in the derived category of T-bimodules. Its first map is the action. Explicitly lift that action to chain endomorphisms of P, then use projection to the top dual and quotient to G as in the proof of (3). This compares the coevaluation inclusion in (1) with the action, including its two T-actions. The induced map in top degree onto J is the evaluation identification already checked. The triangle for m=0 is just the coefficient sequence. Now apply RHom_{T-T}(T,−). The middle term identifies with RHom_{T-B}(F,F) by adjunction, as can be seen using Bar(T)⊗_T P as a bimodule-projective resolution. The map from Hochschild cohomology is (7). The long exact sequence says that the iterated boundary from HH²(T,J) through (1) has precisely the stated image.

We check explicitly that this boundary is the first class of C, without a smoothness assumption on B. The cone of multiplication Lq⊗ᴸ_B qL→L has only T at zero and T at m+1 by the two columns above. Thus [the result on cuts](2026-12-14-005915-cutting-tor-recognizes-the-cone-of-multiplication-and-bounded-dual-forces-repetition.md) applies with t=m+2. It remains to identify η. Use the unnormalized relative bar over ke⊕kq in L, and the ordinary bar of F over B. In (1) take P truncated as above. For i<m the i-th coefficient consists of words F|B|⋯|B|G of length i+2 and the top one is the quotient of such words by the preceding bar boundaries in the resolution of F, tensored by G. For m=0 this quotient is F⊗_B G. The corresponding differences in C are boundaries, because the exterior actions at F,G are zero and the internal faces give minus the tensor-bar differential.

Choose a vector space section of A→T with multiplication defect α. Use successive k-linear lifts βᵢ through (1) as in the consecutive interval calculation of the [higher construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). At i=m take any linear lift further to actual words. The bar differential on these words still gives the prescribed internal differential in the previous term. In length t+1 the remaining Hochschild differential of this last lift agrees with the inclusion of the iterated boundary through (1), modulo exactly the top word relations just described. All other faces are the two-singleton defect, a singleton acting at a long block or zero by GF=0. Thus that calculation gives the first class up to the choice of generator. To see the generator, compare the spliced resolution with the relative bar ending in L. Up to step m its induced terms map by the initial words F|B|⋯|B. At step m+1 use a right B-linear lift from Pₘ to the full bar in degree m, which exists by projectivity. At step m+2 send e to the lifted word of z (with the common sign). Internal faces sum to zero and the last face gives the chosen lift of the injection. This comparison lifts the identity, so after replacing the last L by T the word of z is a generator. This proves that the image of the boundary is exactly the claimed set. ∎

The formulas also show that hᴳ(X) is an independent issue. For B=T, F=T and m=0 only the zero class can be realized with this F, and G=T. In this example (5) gives h_L(N_X)=h_T(X), without a drop.

## A faithful projective smaller than the regular module

For the scalar auxiliary vertex one can take any faithful principal left projective F=Tp with p an idempotent of T. The representation λ:T→End_k(F) is left multiplication and G=DF is right injective. For a normalized Hochschild three-cocycle η a lift to the middle term is

    β(a,b)(x)=−η(a,b,x)p,         x∈Tp.

The cocycle identity gives ∂β(a,b,c)(x)=η(a,b,c)xp=η(a,b,c)x. Thus projection modulo λ(T) gives the needed multiplication defect, with every class allowed.

An elementary way of choosing p is to use the right socle of T. Faithfulness means xTp≠0 for every nonzero x∈T. This is equivalent to Sp≠0 for every simple right submodule S of T. Indeed each nonzero xT contains such a simple, and conversely any nonzero element of S generates S. In particular choosing one primitive idempotent for each simple isomorphism class present in the right socle suffices. Its set of classes is minimal among faithful choices of this form.

In the join T of two circles built with the two-arrow model over the dual numbers and the identity identifications on the simple, let fᵢ be the sink idempotents of Rᵢ. We may take p supported only at f₁⊗f₂ in the overlap. In each Rᵢ, every nonzero element of Rᵢ and of Vᵢ has a nonzero product with Rᵢ fᵢ. For Rᵢ the second column detects itself and the first diagonal acts faithfully on the arrow block. For Vᵢ the target detects itself and the first arrow detects the source. Tensoring the injective linear maps U→Hom_k(Rᵢ fᵢ,U fᵢ) for U=Rᵢ,Vᵢ shows that each block in the last column of the join is detected by the overlap times p. A nonzero diagonal on either arm can first be multiplied into the last column, using Rᵢ⊗Vⱼ or Vⱼ⊗Rᵢ with Vⱼ≠0. Hence this one corner is faithful. This is a choice of coefficient, with no minimality claim for the resulting algebra.
