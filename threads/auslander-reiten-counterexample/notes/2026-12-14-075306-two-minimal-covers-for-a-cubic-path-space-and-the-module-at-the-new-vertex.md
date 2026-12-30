# Two minimal covers for a cubic path space and the module at the new vertex

Date: 2026-12-14T07:53:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. All dimensions below follow from presentations and exact sequences, with no computational search.

This records the construction from the course edition. Modules are finite right modules over finite-dimensional algebras over a field k. Write D for k-duality.

## The two covers

Use a finite faithful projective left T-module F with action λ:T→Endₖ(F), put G=DF and J=coker λ, and identify F⊗ₖG with Endₖ(F). Choose η∈HH³(T). Positive Hochschild cohomology with coefficients in Endₖ(F) vanishes by the identification with positive self-Ext of the left module F. Choose α∈HH²(T,J) with connecting image η and a normalized representative. Take the [cubic path space algebra](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md)

    L = [ T⊕_α J     F ],    FG = J by the quotient,   GF = 0.
        [ G          k ]

Use e,q for the first and second idempotents. The faithful column F=Tp and the explicit lift β(a,b)(x)=−η(a,b,x)p are in [the coefficient argument](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md). The first return in T⊗ᴸ_L T is η in the coordinates with the negative coevaluation tensor for the degree-two generator.

For right T-modules put U_F=U⊗_T F. Denote inflation to L by N_U and, for projective Q, the L-projective cover of N_Q by Q̂. For X fix the minimal T-presentation

    0 → Z → Q₁ ─δ→ Q₀ ─π→ X → 0.

**Proposition.** The first two terms of the minimal projective resolution of N=N_X are

    P₀=Q̂₀,      P₁=Q̂₁ ⊕ (X_F ⊗ₖ qL).

The first map is induced by π. Use any projective lift of δ, and for the second summand send w⊗q to any fixed k-linear lift σ(w) along π_F:Q₀_F→X_F. For M=Ω²_L N and f=dim F,

    Mq = Z_F,       dim M = (f+1) dim Z_F + dim X,        dim L = (f+1)².

**Proof.** The radical is the kernel of L→(T/rad T)×k since the block ideal with entries J,F,G,0 has square J and cube zero. Reduction of Q̂ to T is the projective Q. Indeed it is a projective surjection onto Q inducing an isomorphism on tops, hence an isomorphism. Every such Q̂ is a summand of a sum of eL. For eL, and therefore naturally for all Q̂, we have Q̂q=Q_F and

    0 → Q ─ρ_Q→ Homₖ(F,Q_F) → Q̂e → Q → 0,    ρ_Q(u)(a)=u⊗a.

The middle arrow is multiplication by G after the tensor identification. For Q=T the first map is λ. All these identifications commute with maps through the reduction of those maps, by the block multiplication. In particular dim Q̂=(f+1) dim Q_F.

Put K=ker π and U=ker(P₀→N). Then Uq=Q₀_F, UqG kills the whole kernel of reduction when passing to the top of Ue, and Ue F=K_F by exactness of (−)_F. Hence the top of U is K/K rad T at e and X_F at q. The two stated summands give exactly a cover of that top. At q the map is (δ_F,σ), with kernel Z_F⊕0. Use dim qL=f+1 and the alternating sum for the dimension. The formula for L follows from dim J=f²−dim T.

## The original class in the second syzygy

Set W=Me/MqG=M⊗_L T. There are exact sequences over T′ and T, respectively,

    0 → Homₖ(F,Z_F)/ρ_Z(Z) → Me → W → 0,
    0 → X → W → Z → 0.

The first submodule is MqG, with G acting from Mq by v·g=[a↦v g(a)]. The map Me⊗_{T′}F→Mq is induced by W→Z. In particular Me F=Mq. Splicing the second sequence with Z→Q₁→Q₀→X gives η_X∈Ext³_T(X,X).

Indeed Mq=Z_F is in the first summand of P₁q. Inside Homₖ(F,Q₁_F), the intersection of Homₖ(F,Z_F) and ρ_{Q₁}(Q₁) equals ρ_Z(Z). An element u of Q₁ representing a map into Z_F has ρ_{Q₀}(δu)=0, so δu=0. This proves the first assertion. Reduce a full projective resolution of N to T. Its zeroth and second homologies are X, and the intervening homology vanishes by claim 119. The cokernel at position two of the incoming differential is W by right exactness. Thus the two-layer sequence is

    0 → X → W → Q₁ → Q₀ → X → 0.

Its class is the action of the first return by comparison with the two-sided bar, whose terms and homology are free on the left over T. On P₁ the multiplication map from the e-component by a∈F sends a lift of u∈Q₁ to u⊗a in Q₁_F. It kills the qL summands at e by GF=0. Restriction to M proves the assertion about the arrows.

**Two consequences.** If Hom_T(X,T)=Ext²_T(X,T)=0, then M has no nonzero projective summand. A qL summand would contradict Me F=Mq. A summand from the other corner gives a nonzero projective summand of W. Every map W→T factors through Z by the first vanishing, then extends from Z across Q₁ by the second. Its image lies in rad T by minimality. A projection to a nonzero summand of T cannot have such image. In particular if the stable endomorphism ring is k then M is indecomposable.

For F=T there is a linear inclusion Endₖ(Z)/End_T(Z)→End_L(M) with pairwise zero products. Given h:Z→Z linear, send Me through W→Z and the T-linear map z↦[a↦h(za)] to MqG, and send Mq to zero. The two arrow identities hold since the map kills MqG and its image is killed by F. Evaluation at 1 identifies its kernel as precisely the T-linear h. This explains why scalar stable endomorphisms need not mean scalar ordinary endomorphisms.

## What the same two columns give in every degree

Let P be a minimal L-resolution of N and C=P⊗_L T with the augmentation omitted. Use Z_i,B_i,H_i for cycles, boundaries and homology in C, with Z₀=C₀. For j≥1 put U_j=Ωʲ_L N. Then

    U_j q ≅ (Z_{j−1})_F,             U_j e F = (B_{j−1})_F,
    0 → H_j → U_j⊗_L T → B_{j−1} → 0,
    dim U_j = (f+1) dim (Z_{j−1})_F + (−1)ʲ dim X.

In the first line identify P_{j−1} with Ĉ_{j−1} plus copies of qL. The radical of P_{j−1} at q is precisely (C_{j−1})_F in its first summand, since q(rad L)q=0. It contains U_j q by minimality. On this subspace the outgoing differential is the reduced differential tensored with F and has zero component into the new summands. Indeed every element there is a product by F, and the corresponding product from (qL)e is GF=0. At j=1 the augmentation to N is zero at q. This proves the formula for cycles. The image of U_j e in C_{j−1} is B_{j−1} by surjectivity of P_j→U_j. Multiplication by F gives the boundary formula. The second line follows by taking cokernels of the reduced differentials and using right exactness.

As before the kernel at e of reduction to U_j⊗_L T is U_j qG. It is Homₖ(F,(Z_{j−1})_F)/ρ(Z_{j−1}). Indeed the intersection argument above applies to the differential out of C_{j−1}, with the zero map used at position zero. Taking dimensions gives (f+1) dim (Z_{j−1})_F + dim H_j − dim H_{j−1}. This is the third line, since C has X at all even positions and zero at odd positions. In particular the qL multiplicity of P_j is dim (H_{j−1})_F. This is dim X_F at odd j and zero at positive even j.

## Two circles over any characteristic-zero field

Use the dual-number circle R with source and sink idempotents p,r, source and sink loops x,y, arrows a,b from p to r, and relations

    x²=y²=0,          ay=xa,       by=2xb,

in path traversal order. V has one copy of k at each vertex, both arrows identity, both loops zero. It is generated by v at p, with relations x and b−a. For clarity, the regular dual of V is concentrated in degree one. The induced two-term arrow presentation over the dual numbers has dual terms with no positive cohomology since the dual numbers are self-injective. Its map on degree zero sends x to xa−xb in Rr·y and is injective. The [circle and join calculation](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md) uses the return 2ⁿ on ordinary self-Ext of the simple and 2^{−n−1} in finite-support degree −n. Thus only the scalar and the degree-one line remain on the circle, its finite-support term vanishes, and projection onto b supplies the Hochschild lift.

Take the join T with diagonal R₁,R₂,R₁⊗R₂, arms R₁⊗V₂ and V₁⊗R₂, and X with components V₁,V₂,V₁⊗V₂ and evaluation on the arms. An explicit cocycle reads the entries of three consecutive arguments in the second diagonal, second arm and overlap. On entries c, u⊗a, v′⊗b, its value in the second arm is

    −u Δ₁(v′) ⊗ Δ₂(c) a b,

where Δᵢ projects onto the twisted-arrow summand, spanned by bᵢ and xᵢbᵢ. This is the connecting lift, up to common nonzero sign. For example on multiplying two inputs the second arm entry of their product is the sum of the action from the second diagonal and that from the overlap. Substituting this in the Hochschild differential leaves precisely the two derivation identities. The evaluation is the joining boundary of the two degree-one classes by the bimodule arm presentation of claim 37, or by the explicit lift in Chapter 10 of the course edition. The dimension argument applies to every lift.

Put p₀=p₁⊗p₂ in the overlap. The two generators v₁,v₂ give

    Q₀=p₁T⊕p₂T,      Q₁=p₁T⊕r₁T⊕p₂T⊕r₂T⊕p₀T.

The five columns are the two old relations on each source and (p₁⊗v₂,−v₁⊗p₂). Indeed the four old relations give the induced source modules, whose sum surjects onto X with kernel the overlap V₁⊗V₂ via the difference of inclusions. That kernel is cyclic with top at p₀. Independence at the two sources and on this quotient proves minimality. All columns are radical. The cocycle vanishes when either of its first two inputs is a vertex idempotent, so one may lift individual entries by the chosen section. The first two summands of X lift by pᵢ,aᵢ, and tensor basis elements lift in the first arm using these choices on the first factor.

The dimensions of Rᵢ, Vᵢ, T, X are 8,2,112,8. For F=T the dimensions of Q₀,Q₁,Z are 36,84,56, since pᵢT has dimension 18, rᵢT dimension 6, p₀T dimension 36. For F=Tp with p=r₁⊗r₂, faithfulness was shown in the coefficient note. Indeed Rᵢ and Vᵢ are detected by products with Rᵢrᵢ, and the tensor of the two resulting injections detects each entry of the last column. Any nonzero source diagonal can first be multiplied into that column. Then dim F=6+6+36, and Q₀p,Q₁p,Xp have dimensions 4+4, 4+2+4+2+16, 1. This gives the two presentations.

| F | dim L | dim P₀ | dim P₁ | dim M | dim Mq |
| --- | ---: | ---: | ---: | ---: | ---: |
| T | 12769 | 4068 | 10396 | 6336 | 56 |
| Tp | 2401 | 392 | 1421 | 1037 | 21 |

Over every characteristic-zero field these M violate ARC and have only scalar singular self-maps in degree zero. Indeed the join has regular dual in degree three by claim 31. Both input finite-support terms are acyclic, hence so are those on X and N by claims 31 and 126. The cubic insertion calculation gives ordinary self-Ext of N equal to k in degree zero only. Its regular dual has highest degree two and positive action through T, so M is left perpendicular to the regular module and its positive ordinary self-Ext and stable endomorphisms agree with the corresponding singular maps. N and M differ only by a shift in the singularity category. Infinite projective dimension follows from Tor in every even degree. The two regular vanishings above now show indecomposability. For the first example the displayed family of ordinary endomorphisms is nonzero. In Z one has the two vectors xᵢ in the respective first relation summands. Sending the first vector to the second cannot commute with p₁.

## Canonical implications

The formula for the minimal covers and the reduction of the second syzygy are reusable for an arbitrary cubic class and faithful projective coefficient. The small numbers here describe this particular construction and do not improve the thread's global size bounds.
