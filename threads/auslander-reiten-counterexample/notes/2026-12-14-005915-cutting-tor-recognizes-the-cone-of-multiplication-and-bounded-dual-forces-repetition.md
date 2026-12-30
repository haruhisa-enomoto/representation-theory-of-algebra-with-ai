# One nonzero higher homology of the cone of multiplication determines all cuts on Tor

Date: 2026-12-14T00:59:15+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

The [cubic calculation](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md) and the [higher periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) have a converse description that does not use a special resolution or a section of the quotient. The argument also works for a bimodule of relations, including noncentral relations. Compare the general coefficient and twist questions in the [earlier stage calculation](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md). All algebras and modules are finite-dimensional over a field. Use right modules, cohomological shifts and Hᵢ=H⁻ⁱ. We use the derived tensor product except in formulas on homology where the tensor over T is ordinary.

## Cutting Tor into tensor powers

Let q be an idempotent of L, B=qLq, T=L/LqL. Form

    P = cone(Lq ⊗ᴸ_B qL → L),        C = T ⊗ᴸ_L T.

The map in the first formula is multiplication. We have a natural map P→T giving H₀P=T. Multiplication by q on the left or right gives an acyclic complex, so all homology groups of P are T-bimodules. The natural map L→P becomes an isomorphism after tensoring on either side over L with T. These statements follow at once from qL⊗ᴸ_L T=0=T⊗ᴸ_L Lq and qL⊗ᴸ_L Lq=B.

The coproduct Δ:C→C⊗ᴸ_T C inserts L→T between the two factors T, with counit multiplication C→T. In the two-sided bar it cuts a word at each gap, with a unit on the two new ends. One can use the definition by insertion throughout. The two iterated maps agree by associativity of derived tensor product and inserting L→T in two positions. Coassociativity and the two counit identities here are identities in the derived category.

**Theorem.** Fix t≥2. The following conditions are equivalent, with K a T-bimodule projective separately on the left and right.

1. P has just the allowed homologies T at 0 and K at t−1.
2. HᵢC vanishes unless i is a nonnegative multiple of t, with HₜC=K. The components of the iterated coproduct with every output in degree t identify HᵣₜC with Kʳ=K⊗_T⋯⊗_T K (r factors, K⁰=T). Equivalently Tor, with its cuts, is the tensor coalgebra on K in homological degree t.

It is enough to require right projectivity of K in this equivalence. The forward direction holds also for a square-zero extension L→T with kernel K, taking t=1 and P=L. More generally it works given a factorization L→P→T of the quotient in the derived category of L-bimodules, with the first map an isomorphism after tensoring on the right with T and cone(P→T)=K[t].

**Proof.** Let Z=cone(P→T), so 1 says Z≃K[t]. Use δ:T→K[t] for the triangle map. Tensor the triangle over L on the right by T. Keeping the left L-action and right T-action gives

    T → C ─ρ→ (K⊗ᴸ_T C)[t] → T[1],             ρ=δ⊗ᴸ_L T.

The first arrow splits by multiplication. Hence ρ induces an isomorphism in each positive homological degree. Right projectivity of K gives, inductively, the indicated tensor powers on the right over T, in particular right-projective homology. For the identification by cuts, let p:C→K[t] be ρ followed by the counit on C. Then

    ρ = (p⊗ᴸ_T 1) Δ                                     (1)

in the derived category of (L,T)-bimodules. Indeed apply δ on the leftmost factor of T⊗ᴸ_L L⊗ᴸ_L T, insert L→T and use the action on K. The resulting map is δ⊗ᴸ_L T by the unit law. In particular Hₜp identifies HₜC with K as a bimodule. The left action factors through the quotient. The Künneth isomorphisms used on C⊗ᴸ_T C hold since, forgetting its left action, the bar representative of C splits into projective homology and contractible summands. Now (1) identifies ρ on Hᵣₜ with the (t,(r−1)t) cut. Iteration and coassociativity prove 2.

Conversely suppose 2. The complex Z is bounded below in homological indexing and its homology is killed by q on both sides. For any such complex W with first nonzero homology at b, W⊗ᴸ_L T has the same first homology at b. Indeed H_b(W)⊗_L T=H_b(W), and the higher truncation has homology in degrees ≥b+1 after tensoring. This also detects acyclicity. By the split triangle T→C→Z⊗ᴸ_L T, the first possible nonzero homology of Z is in degree t and is K, via the map from HₜC. If K=0 this already proves the assertion. Take the projection Z→K[t] by good truncation and form the composite δ:T→Z→K[t]. Equation (1) still applies. The map p in that equation induces the identification on Hₜ by construction. Thus δ⊗ᴸ_L T induces isomorphisms on all positive homologies by 2. The map Z⊗ᴸ_L T→K[t]⊗ᴸ_L T is a quasi-isomorphism. Its cone before tensoring has homology killed by q, so the detection argument gives Z≃K[t]. ∎

## A Leibniz rule on the successive extensions

Assume both projectivities. Use the chain with its given differentials, without shifting signs, to read the (t+1)-extension from Hₐ to Hₐ₊ₜ when there is no intermediate homology. Its internal terms are the piece from Cₐ₊ₜ/im dₐ₊ₜ₊₁ down to ker dₐ. Let κᵣ∈Ext^{t+1}_{T-T}(Kʳ⁻¹,Kʳ) be these classes for C and put η=κ₁∈HH^{t+1}(T,K), using the cut coordinates. Then

    κᵣ = Σ_{i=0}^{r−1} (−1)^{it} 1_{Kⁱ} ⊗ η ⊗ 1_{Kʳ⁻¹⁻ⁱ}.         (2)

In particular for K=T the coefficient of η is r if t is even, and is 1 or 0 according as r is odd or even if t is odd.

**Proof.** For two copies of C consider the extension on C⊗_T C. On the lower summand Kⁱ⊗Kʲ it has only two components,

    κᵢ₊₁⊗1 into Kⁱ⁺¹⊗Kʲ,       (−1)^{it} 1⊗κⱼ₊₁ into Kⁱ⊗Kʲ⁺¹.

To see this include the tensor of the two good truncations supported in homological degrees ≥it and ≥jt. This includes the chosen lower summand, and only the two specified upper ones. These tensors compute the derived tensors because the complexes split on each side separately, with projective terms and homologies. Project the second truncation to Kʲ[jt] to compute the first component and project the first to Kⁱ[it] for the other. Scaling all t internal arrows of the second extension by (−1)^{it} multiplies its class by (−1)^{it²}=(−1)^{it}. This proves the assertion by naturality. The same argument with r copies gives the sum over the positions where one homology degree goes up by t. Apply this to Δ iterated r−1 times and project the upper row to K⊗⋯⊗K. Only lower summands with one factor T and the other r−1 factors K contribute. Each corresponding cut is the identity in the stated coordinates by counitality. This is (2). ∎

Thus for inflated X,Y, the adjacent classes on X⊗ᴸ_L T are X⊗_T κᵣ. In particular if Ext^i_T(X⊗_T Kʲ,Y) is supported in i=0,t+1 for all j≥0, the truncation argument of the [periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) gives

    0 → Ext^{rt}_L(X,Y) → Hom_T(X⊗Kʳ,Y) → Ext^{t+1}_T(X⊗Kʳ⁻¹,Y) → Ext^{rt+1}_L(X,Y) → 0

for r≥1 and t≥2, with middle arrow composition with X⊗κᵣ. There are no other positive groups. For t=1 these degrees overlap, so this last assertion is restricted to t≥2. No collapse for arbitrary input support is being asserted.

## A bounded dual forces eventual periodicity of the quotient

Assume the hypotheses of the theorem with K projective on the right. Suppose first that Lq has finite projective dimension over B. The assertions also hold for the square-zero case t=1 with all q-conditions omitted. Set Φ(U)=U⊗_T K on finite projective right T-modules. Let 𝒜=add Kʳ for large r. It stabilizes, since add Kʳ⁺¹⊆add Kʳ by right projectivity of K and there are only finitely many indecomposable projectives.

**Criterion.** The following are equivalent.

1. The right L-module T has bounded regular dual.
2. The complex RHom_L(T,qL) has bounded cohomology and, for all U∈𝒜 and all finite projectives V over T, the following map is bijective:

       Hom_T(U,V) → Hom_T(ΦU,ΦV),       f ↦ f⊗1.                    (3)

In this situation Φ permutes the isomorphism classes of indecomposables in 𝒜. If s≥1 is a multiple of the cycle lengths, the minimal right L-resolution of T is eventually periodic with period dividing st (including a zero tail). Independently of boundedness of the dual, T has finite projective dimension over L exactly when K is tensor nilpotent over T.

**Proof.** Write H=RHom_L(T,P). In the idempotent case the first term of the defining cone of P is in the thick subcategory generated by qL as a right module, using the finite projective dimension of Lq over B. Thus boundedness of the dual is equivalent to boundedness of H and RHom_L(T,qL), using also that qL is a summand of L. The square-zero case uses H alone.

Apply RHom_L(T,−) to the triangle K[t−1]→P→T→K[t]. Boundedness of H is equivalent to eventual bijectivity of

    Ext^n_L(T,T) → Ext^{n+t}_L(T,K),        f ↦ δ[n] f.

The bar for C splits over T on the right. For n=rt these spaces are Hom_T(Kʳ,T) and Hom_T(Kʳ⁺¹,K), and both vanish for other nonnegative n. The indicated arrow is f↦f⊗1 under the (rt,t) cut, up to a common sign. Indeed the adjoint over T of the composite of two inflated morphisms is obtained by applying Δ, then the first adjoint on the first C and then the second on the remaining C. This follows from the unit L→T in extension and restriction of scalars. Alternatively lift a map f:C→T[n] back by the adjunction unit on T, tensor over L by T and obtain (f⊗1)Δ. The adjoint of δ on Hₜ is the identity by (1). Passing to summands of finite sums in the two variables proves the equivalence with (3). In particular the condition is a finite test on the stabilized support once boundedness into qL is known.

Full faithfulness on 𝒜 implies preservation of local endomorphism rings and reflection of isomorphisms. The finite set of indecomposable classes maps into itself injectively, hence bijectively. This proves the permutation assertion.

The cone of δ is P[1], perfect as a right L-complex by the assumption on Lq. The same argument gives a morphism U→ΦU[t] with perfect cone for every finite projective U over T. Indeed U is a summand of a finite sum of copies of T by an idempotent matrix, and δ commutes with matrix entries by its left L-linearity and surjectivity L→T. Thus the map of sums is block diagonal in the two decompositions, and both cones are summands of a perfect complex. Composing such maps gives T→Kʳ[rt] with perfect cone for all r (use the triangle of the cones of two composable maps). Tensor nilpotence implies perfectness by this formula, and its necessity follows from the computed Tor.

Under (3), Kʳ⁺ˢ≅Kʳ for large r. Represent the maps from T to Kʳ[rt] and Kʳ⁺ˢ[(r+s)t] by chain maps on minimal projective resolutions. Each cone is a bounded-above complex of projectives homotopy equivalent to a bounded complex of projectives. Reducing modulo the radical preserves that homotopy equivalence. The reduced cone is consequently exact far to the left. As the reduced resolutions have zero differentials, each map is then termwise an isomorphism modulo the radical far to the left. Finite projectivity and Nakayama give termwise isomorphisms of the tails. Comparing the two proves eventual periodicity. ∎

In particular if K=Tᵐ with m≥2 and T≠0, the bounded-dual test fails for the quotient, regardless of the chosen class. Indeed every nonzero indecomposable projective would have to map to an indecomposable. This is a statement about T itself. One must still test any particular X separately.

## Realizing arbitrary coefficients that are projective on both sides

For every such K and every η∈HH^{t+1}(T,K) with t≥2, there exists an ordinary finite-dimensional idempotent quotient as in the theorem with finite pd of Lq over B, realizing η as the first class in suitable coordinates. For t=1 use the square-zero extension by a representing cocycle α. Lifting [a] to [s(a)] for the vector space section, the obstruction on [a|b] modulo boundaries is [s(a)s(b)−s(ab)]=[α(a,b)] in Tor₁=K. We spell out the changes from the [ordinary periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md).

For t=2 take B=k, F=DT with its left T-action, G=K with its right T-action, and K↪F⊗G=Hom_k(T,K) taking v to [x↦xv]. The left T-action on Hom is by precomposition with right multiplication, so this is bimodule-linear. The positive Hochschild cohomology of Hom_k(T,K) vanishes by Ext^{>0}_T(T,K)=0. Put J=coker(K→F⊗G). Use the square-zero extension of T by J corresponding to the inverse image of η in HH²(T,J). Use F,G as the two off-diagonal blocks, with FG given by the quotient and GF=0. The cone P has H₁P=K by inspection. The first bar lifts in the cubic calculation used only a k-linear lift β of the multiplication defect, and identify κ₁ with η up to the choice of sign of K. No centrality of K is used for this first step.

For m=t−2≥1 use the same line algebra with A=T×k and the same added sinks as in the periodic construction, with one change. Start F with DT at each old vertex, with its usual left T- and right T-actions, the latter through A. The sequence Hᵢ₊₁=ker(Hᵢ⊗ₖA→Hᵢ) starts at H₀=DT. It still gives a projective resolution over the line since its terms use the vector spaces Hᵢ tensored with vertex projectives. The Hom into F is exact in degrees 1,…,m−1 now by injectivity of DT as a right A-module, and End_B(F)=End_A(DT)=T by left multiplication. The proof that Hom_B(F,B)=0 uses the same nonscalar in A. The added sinks still raise the first degree of the regular dual by one at each step, since that proof needs only the levels of the generators and the preceding regular vanishing. In the resulting algebra B let G₀=Extᵐ_B(F,B) and put G=G₀⊗_T K.

Take the relative bar of F over the directed B as before. With G₀, the terms in its tensor product are F⊗_S b^{⊗_S i}⊗_S G₀ for 0≤i≤m, where S is the diagonal and b the radical. The finite double complex argument there again identifies the top homology with T, all intermediate groups with zero, and the bottom with J₀=F⊗_B G₀. Tensoring over T on the right by K preserves exactness by left projectivity. We obtain

    0→K→F⊗_S b^{⊗_S m}⊗_S G→⋯→F⊗_S G→J→0,          J=F⊗_B G.

All intervening terms have vanishing positive Hochschild cohomology. They are sums of DT⊗V=Hom_k(T,V) with V a right module. In particular no assertion about right injectivity of G is needed. The boundary maps thus identify HH²(T,J) with HH^{t+1}(T,K). Use the same two-corner multiplication by the inverse image of η. The e-row of P has the displayed higher homology and H₀=T, and its q-row is acyclic. Lq has finite pd over the directed B.

To check the coordinate on K, use the relative bar with the two outside coefficients T and the first t+1 lifts by consecutive interval partitions in the periodic construction. The obstruction is the image of η in words of length t, up to the same overall sign. That computation uses only the coefficient sequence, the multiplication defect, the two actions on K and GF=0. To see that these words give coordinates, the first t projectives (steps 0,…,t−1) of the resolution before its kernel K are exactly the induced bar terms and eL of the cited construction. At step t choose any surjection from a sum of eL onto K, using a finite generating set of K as a right T-module. Send each generator to its length-t word in the comparison to the relative bar ending in L, adjusting the common sign of the differential. The last face gives precisely the embedding of K in the previous term; the internal faces sum to zero. After tensoring by T this identifies the classes of those words with the canonical Tor generators from that kernel, by dimension shifting. Right multiplication by a lift of a∈T on the last letter is the same on homology as outer multiplication by a, by the boundary of the word with the extra last letter. The same holds at the left. Hence the identification is a bimodule isomorphism, proving the assertion. Choice of the opposite sign for K negates the first class and does not restrict the realizable classes.

This realization does not claim bounded dual into qL. For the central regular coefficient the original F based on T, instead of DT, is precisely what gives the useful right injectivity at that vertex.
