# A coefficient in degree one and a 760-dimensional example over fields with an infinite-order unit

Date: 2026-12-16T15:14:02+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. The dimensions below follow from resolutions, without computational input.

Let q be a unit of infinite order in a field k. There is an ordinary split basic ARC algebra of dimension 760 with six simples, over k. The stable endomorphisms of the witness consist of the scalar and one extra line in degree −1. With eight simples and dimension 808 the same construction gives a specific syzygy of dimension 2132, and thence a polynomial simple of infinite grade over an ordinary algebra of dimension at most 32340. These are upper bounds for constructions. We make no minimality claim.

The underlying small algebras and their size reductions have precedents **in this repository over ℚ**. We use the [seven-dimensional source and degree-three cochain](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md), [deletion on the right](2026-12-05-132122-removing-an-auxiliary-block-and-an-816-dimensional-arc-algebra.md), [dual coefficient of dimension 104](2026-12-05-132930-two-inflated-projective-generators-and-an-808-dimensional-arc-algebra.md) and [identification of the two middle vertices, before the seven quotients](2026-12-05-140354-identifying-the-two-middle-vertices-and-a-520-dimensional-arc-algebra.md). These are also precedents for the two twists at a cubic. We give a direct construction and proof with a variable parameter. We keep the whole defect of the dual coefficient, since the negative class matters for the polynomial conclusion.

## 1. What the crossing measures for an arbitrary bimodule

Take finite left modules. Let C be finite-dimensional, s an ordinary exceptional module with bounded regular dual, L a finite C-bimodule. Assume L⊗ᴸ_C s and RHom_C(s,L) bounded. Define

    F_L = Cone( RHom_C(s,L)⊗ᴸ_C s → RHom_C(s,L⊗ᴸ_C s) ).

This is the [coefficient comparison used for the seven quotients](2026-12-05-135633-seven-coefficient-quotients-and-a-568-dimensional-arc-algebra.md). For L projective on the left this is the singular Hom from s to L⊗ᴸ_C s. Without that hypothesis the displayed cone itself is needed. Take δ∈HH¹(C,L) whose evaluation on s has nonzero image c∈H¹F_L.

**Claim.** A split triangular algebra Λ with two diagonal copies of C⊗k[z]/z² and

    dim Λ = 8 dim C + 4 dim L

admits a bounded object Z with

    Hⁿ REnd_{sg,Λ}(Z) = k·1 in degree zero  ⊕  (H*F_L / kc)^{n−1},      (1)

the second summand a square-zero ideal. The regular height of Z is at most 1 plus the maximum of the two bounds on RHom_C(s,C) and RHom_C(s,L).

Here are the actual ordinary instructions. Use D=k[z]/z², E=C⊗D, M=s⊠k. From the [two-twist construction, §§3–4](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#3-a-separate-periodic-direction) take the two branches P=E⊕E_σ with σ scaling z by q. In the formula there use the length-two coefficient at 1,q, so P=C⊗P_D. The map ρ:P_D→Endₖ(D) reads the divided difference on the two branches after evaluation at k. In detail, with w valued at 1,q, λ extracting the coefficient of w−1 and σ_w(z)=wz, use

    ρ(u)(x)=(1⊗λ)(w⁻¹ u σ_w(x)).

Put K=L⊗Endₖ(D). Use the ordinary extension of E-bimodules

    0→K→W→P→0,                 class δ⊗ρ.

Take Λ=[E,0;W,E]. For a bounded-above finite projective resolution Q→M let iQ,jQ be the first and second column inductions. For the map jQ→iQ take a lift of the constant pair (1,1) under adjunction, and take Z its cone. The lift exists in ordinary derived maps by λ(1)=0. The two inductions are bounded in cohomology by the hypothesis on L⊗ᴸ s. Adjunction into Λ gives the regular height bound using E and W⊕E as targets. The D factors here are projective-injective on the left.

For the cross maps from jQ to iQ, all maps modulo finite-support maps give the cone

    Cone( RHom_E(M,W)⊗ᴸ_E M → RHom_E(M,W⊗ᴸ_E M) ).                      (2)

Indeed on projective complexes the first term is the direct-sum totalization of Hom_E(Q,W)⊗_E Q, identifying termwise with finite-support maps by adjunction. The second term is the full Hom complex. This argument does not require W to be projective on the left. Applying (2) to K instead of W gives F_L because the Endₖ(D) factor evaluates to a single scalar, with ordinary and finite-support comparison an isomorphism in that factor. Applying (2) to P gives two copies of U=REnd_{sg,E}(M), since the two twists are invertible. Thus (2) is the fibre of

    U⊕U → F_L[1].

On weight zero this arrow is λ times c, and on all other weights it is zero on cohomology. Here z has weight one and the other algebra C weight zero. Indeed ordinary self-Ext of M is k[t] with t of degree one and weight −1. The finite-support row involves the finite-support complex on k over D, of strictly positive weights. Thus the weight-zero part of H*U consists of the identity alone. The maps of the two endpoints into (2), followed by the projection, send an input pair (a,b) of weight j to (a−b,qʲa−b). This is invertible in every nonzero weight. At zero the common scalar lifts and the endpoint kernel consists of diagonal scalars. The cokernel in degree n identifies with (H*F_L/kc)ⁿ by the fibre sequence. The orthogonal cone sequence shifts this cokernel up one, giving (1). Its classes factor from the shifted second column to the first and have zero products with one another.

## 2. Moving the two shifts to the coefficient

Let B be a one-point extension with source simple S, source idempotent p, old algebra T=B/Bp and radical X of Bp. We use C=B,s=S first. Let G be a T-bimodule projective on the left, and let G⊗ᴸ_T X be bounded with bounded regular dual. Take

    L=Hom_T(G,T),          ξ∈Ext¹_{Tᵉ}(G,T).

The dual is on left modules. Regard L as a B-bimodule via T. The tensor–Hom adjunction identifies ξ with a class in HH¹(T,L), since G is left projective. Pull it back along B→T to obtain δ. There are natural identifications

    L⊗ᴸ_B S ≃ Hom_T(G,X)[1],
    RHom_B(S,L) ≃ RHom_T(G⊗ᴸ_T X,T)[−1],
    F_L ≃ RHom_{sg,T}(G⊗ᴸ_T X,X).                                      (3)

In fact T⊗ᴸ_B S=X[1] by the source projective sequence. Since B→T is a homological epimorphism, the first comparison defining F_L becomes the evaluation map

    RHom_T(G⊗ᴸ_T X,T)⊗ᴸ_T X → RHom_T(G⊗ᴸ_T X,X).

Here the two shifts from T⊗ᴸ_B S cancel, and finite projectivity identifies L⊗_T X with Hom_T(G,X). Under this calculation c is precisely the singular image of ξ⊗ᴸ_T X, by naturality of adjunction. The same formulas apply to a subalgebra C⊂B with a mark s satisfying B⊗ᴸ_C s=S: restrict L,δ to C, use adjunction on the two Hom terms and associativity on the tensor term. In this version the hypotheses of §1 on s over C are separate.

Suppose G is a second syzygy of the diagonal in a resolution of T whose first two terms, after tensoring with X, give the first two terms of a projective resolution of X, and let ξ represent the corresponding dimension shift of a cubic. Then the right side of (3) is REnd_{sg,T}(X)[2]. This is how a cubic enters the **ordinary degree-one extension** of §1. The class will be constructed on the relative resolution itself below. We use no dimension-shifting isomorphism for a relative resolution in the category of all bimodules.

## 3. The relative resolution with parameter q

For clarity we give the field-uniform details of the earlier rational construction. Put

    R=k⟨x,y⟩/(x²,y²,yx−qxy),      V=R/R(y−x),       H=[k,0;V,R].

Write p₀,e for the source and old idempotents of H, m for the generator of V and s₀ the source simple. The algebra R is Frobenius by extraction of the xy coefficient. Its complete resolution of V uses right multiplications by y−(−q)ʲx with all integer j. Indeed the image of the map at a parameter a is the span of y−ax,xy, also the kernel of the preceding map at parameter −a/q. On applying Hom into V the map at j=0 is zero and every other map has image and kernel kxm since (−q)ʲ≠1. Consequently the singular self-classes have degrees 0 and 1, each of dimension one. Ordinary Ext into V vanishes above degree one. The source sequence gives the same singular self-classes on s₀, ordinary self-Ext just k, and regular height two with the top at Hp₀ represented by xm.

Put B=H⊗H, S=s₀⊠s₀, p=p₀⊗p₀. Then dim B=49, dim T=40. The ordinary self-Ext of S is k and its regular height is four with the top one-dimensional at Bp. By the [singular tensor formula](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md) the singular self-maps of S and hence X are k in degrees 0,3 only. Indeed the finite-support complex for s₀ has one line in degree two, and the two lines tensor to degree four. The regular height of X over T is at most two because the degree-four regular group of S is supported at p.

Use the following H-bimodule resolution Cᵢ=Uᵢ⊕Wᵢ. Generate Uᵢ by vᵢ=e vᵢ e with vᵢx=qⁱ xvᵢ. It is induced over the dual numbers on x, with basis a vᵢ b, a=e,y and b in the six-element path basis of eH. Put W₀=Hp₀⊗p₀H and Wᵢ=He⊗p₀H for i≥1 with generators wᵢ. Augment v₀,w₀ to e,p₀. Use

    ∂vᵢ = yvᵢ₋₁ + (−1)ⁱvᵢ₋₁y,
    ∂w₁ = mw₀−v₀m,
    ∂wᵢ = (y−(−q)^{i−2}x)wᵢ₋₁ + (−1)ⁱvᵢ₋₁m        for i≥2.

These respect the x relation and square to zero by yx=qxy and ym=xm. The U part resolves the ideal eH: its positive differentials have rank at least six from the distinct yvᵢ₋₁b coefficients, and the augmentation has rank six, so the complex identity forces equality throughout. The quotient W resolves the source simple tensored by p₀H by the resolution just computed. All terms are projective on each side separately since He and eH are free on the relevant sides over k[x]/x².

In C•⊗C• replace the subcomplex C•⊗U• by H⊗U• via augmentation in the first factor, taking the pushout. This is still a resolution of B since the map on the subcomplex is a surjective quasi-isomorphism. Its terms are

    Pₙ = H⊗Uₙ ⊕ ⨁_{i+j=n} Cᵢ⊗Wⱼ

with the differential induced by the tensor differential. These are again separately projective. Applying −⊗_B S gives projective terms since Uᵢ kills s₀. Let G₀=ker(P₁→P₀). It is separately projective by splitting successively on either side. Put G=G₀(1−p). Since pP₁=0 one has pG=0 and G is separately T-projective. In detail, right multiplication by 1−p selects a direct summand on the left, annihilated at p and hence a sum of old projectives. On the right the operation takes each projective to an old projective or zero. Because X is supported on the old part, G⊗_T X=G₀⊗_B X. The two terms P₀,P₁ tensored with X are projective: tensor the source projective sequence, using right projectivity, left projectivity and the already noted result for S. They are supported on the old part, as is also seen directly at p. Thus G⊗_T X is a second syzygy of X and has regular height at most zero.

## 4. The extension of the second syzygy and the cubic

Take the bimodule map b:C₁→H given by v₁↦y, w₁↦0. Then t=b∂ sends v₂ to zero and w₂ to xm, with values in Hp₀. On the tensor resolution use b⊗t in bidegree (1,2). It vanishes on the replaced subcomplex and gives a cochain on P₃. Its boundary is ±t⊗t, with values in Bp. Reducing modulo Bp therefore gives a cocycle into T. Push out the resolution sequence

    0→ker(P₂→P₁)→P₂→G₀→0

by this induced map on the kernel, getting an extension by T. Apply right multiplication by 1−p to get an extension of G by T, giving ξ. All modules here after restriction are on the old part on both sides, since the ends are.

To check the evaluation, first tensor the unreduced extension (before removing the p column) and the preceding two resolution steps with S. This computes a class in Ext⁴_B(S,X) since T⊗ᴸ_B S=X[1]. Under X→Bp its value is the class of ±t⊗t evaluated on S, nonzero by the computations of the two degree-two classes above. This is the connecting map of the coefficient sequence Bp→B→T: lifting the relative cocycle by b⊗t gives precisely that boundary. The class survives in singular maps. Indeed the next transition, into Ext⁵_B(S,Ω²S), is injective since Ext⁴_B(S,P₁⊗_B S)=0 as P₁ has no left p part. All further transitions are isomorphisms by the regular bound. Equivalently one can use the finite-support triangle since S has a lengthwise projective resolution with terms away from p in strictly positive resolution degrees.

The same evaluation on X identifies in the singular category with the preceding one shifted down by one. Apply the natural map of triangles induced by X→Bp→S→X[1]: both B and T take Bp to perfect modules by derived tensor, and the same holds for G₀. Finally tensoring the restricted extension by X gives exactly the evaluation of the original extension on X, since all resolution terms may be restricted on the right by 1−p and the target T is right T-projective. Thus c in (3) spans degree one, and H*F_L has just this line and a line in degree −2. The latter comes from the identity. Formula (1) proves the claimed singular algebra.

## 5. Dimensions and the smaller diagonal

Write a=e⊗e, h=e⊗p₀, i=p₀⊗e. As left T-projectives the columns Ga,Gh,Gi have multiplicities

    Ga=Ta,              Gh=(Ta)²⊕Th,              Gi=Ti.

For example the respective (a,h,i) columns of P₀ are 2Ba, Ba⊕(Bh)², 2Bi and for P₁ they are 2Ba, (Ba)³⊕(Bh)², 2Bi. This uses Uⱼ e=(He)² and Uⱼ p₀=He. Subtract the first row of columns from the second and add the regular columns. The column dimensions of T are 16,12,12 and the row dimensions 32,4,4. Consequently dim G=72 and dim L=3·32+4+4=104. With C=B this gives 8·49+4·104=808.

For the smaller version use the subalgebra C in the [520-dimensional note](2026-12-05-140354-identifying-the-two-middle-vertices-and-a-520-dimensional-arc-algebra.md#a-subalgebra-and-its-source-simple). Keep aB and kp, and keep just the graph of factor interchange in hB⊕iB. This is closed under products and has dimension 36+1+6=43. With f=h+i the right C-modules hB and iB each identify with fC by taking components. Thus B is projective over C on the right. The left simple s at p is injective and B⊗_C s=S since the h and i parts of rad Bp are separated by left multiplication with h and i and the a part already belongs to C.

By induction RHom_C(s,B) has height at most four. The left quotient B/C is supported at f and has f component R⊕V by taking the difference of the two rows. Projection to the vertices f,p sends the three projectives to zero, He, Hp₀ respectively. It computes Ext into B/C over H by adjunction, giving zero above two from the source resolution for s₀. Thus RHom_C(s,C) has height at most four. Apply (3) with this C. The algebra of (1) has dimension 8·43+4·104=760. Both dimensions use only the full dual coefficient, without any further quotient of L. The two diagonal copies give eight and six split vertices respectively. In both cases RHom_C(s,L) has height at most one, and L⊗ᴸ_C s is concentrated in degree −1. Hence Z has regular height at most five and has ordinary cohomology in degrees −1,0 only. A fifth syzygy is an ARC witness by dimension shifting and (1).

## 6. A size bound on the polynomial input

For C=B use the tensor resolution of M over E=B⊗D. At homological position n≥0 the multiplicities at (a,h,i,p) are

    vₙ = (n(n−1)/2, n, n, 1).

Indeed each H resolution has one source projective at zero and a single old projective at every positive step. The D resolution contributes one term at every step. The E-projectives have dimensions 32,24,24,18, giving dₙ=16n²+32n+18. Set d₋₁=0. The dimensions of the right columns of L are 48,28,28,0 by the multiplicities of G above, since the column at j is Hom_T(G,Tj). Thus the term at position n of the ordinary cone resolution of Z has dimension

    3dₙ + 4·(48,28,28,0)·vₙ + d_{n−1}.

Here the three copies count the upper column and the two branches, the factor four is Endₖ(D), and the last term is the shifted second column. The first five dimensions are 54, 440, 1144, 2168, 3512. The Euler characteristic of Z is −30. In fact the two copies of M on the diagonal cancel in the cone, and the off-diagonal is W⊗ᴸ_E M. The branches contribute two, and the kernel contributes −2 dim Hom_T(G,X)=−32 by (3) since X has dimensions (4,2,2) on (a,h,i).

For the cokernel N at position five in this resolution the exact tail gives

    dim N = 3512−2168+1144−440+54−(−30) = 2132.

The projective term surjecting onto N has multiplicities v₅ and v₄ on the two blocks, each at most ten. Thus dim Hom_Λ(N,Y)≤10 dim Y for every finite Y. It follows that dim End_Λ(Λ⊕N)≤11(808+2132)=32340. Applying the [polynomial transfer with the opposite convention, §6](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#6-the-polynomial-is-the-connecting-map) now gives the stated right character of infinite grade with self-Ext k[u₂]. The two-extension generator is the defect of the ordinary multiplication map through the regular summand.

## Canonical implications

A direct degree-one calculation with the coefficient comparison gives the whole singular answer on the smaller rational models and extends it over every field with an infinite-order unit. In particular one can take q=t over 𝔽ₚ(t). This route uses the ungraded four-dimensional quantum exterior algebra at each input. The [direct construction on the handbook cubic](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md) uses the handbook pair itself. The size statements here concern the former route. We do not transfer the further seven computationally specified coefficient cuts.
