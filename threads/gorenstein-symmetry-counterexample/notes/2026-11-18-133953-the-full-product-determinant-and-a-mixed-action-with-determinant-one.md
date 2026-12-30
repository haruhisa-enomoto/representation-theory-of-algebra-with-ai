# The full product determinant and a mixed action with determinant one

Date: 2026-11-18T13:39:53+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Use the [464-dimensional old algebra](2026-11-18-133805-a-new-ideal-row-absorbs-the-self-extension-and-the-nonsplit-product-returns-at-the-next-tensor.md) with J′=J⊕(L⊗B), L=N(k,1) and the eight-dimensional quartic row B. Every full first product f:M′→J′P gives infinite right regular dimension, with arbitrary nonzero projective P and arbitrary triangular action h. For arbitrary products, finite right dimension requires that both B and B⊗^L J′ kill M′ by derived tensor. A 585-dimensional ordinary algebra satisfies the graded conditions with determinant one. Its triangular action has nonzero components both in the original J and in the added ideal summand. Its nonsplit full first product also gives an explicit return on the opposite side.

## The graded restriction including the enlarged ideal

Let G be the old Cartan matrix, J_c the matrix with rows dim R_i, v=(1,4,6,4,1)ᵀ, c=(0,0,1,4,3)ᵀ and A=J_c G⁻¹. The new ideal matrix is J_c+v cᵀ. Here Av=0 and cᵀG⁻¹v=0. Hence G+y(J_c+v cᵀ) still has determinant one and the row cᵀ(G+y(J_c+v cᵀ))⁻¹ equals cᵀ(G+yJ_c)⁻¹, by the rank-one inverse formula. For u=dim M′ the [graded source elimination](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) therefore gives the full determinant

    p(y)=1+y² Σ_{j=0}³ (−y)^j r A^j u,        r=cᵀG⁻¹.

The five old row vectors give, in increasing order of j,

    r       = ( 0,  0,   1,  −1,  −2),
    r A     = ( 0,  2,   0,  −6,  16),
    r A²    = ( 4,  4, −12,  20, −28),
    r A³    = (16,−16,  16, −16,  16),       r A⁴=0.

All coefficients above degree two are even. Finiteness on either side requires the leading coefficient to be ±1, so the last three rows must annihilate u. Their common nullspace has basis (1,3,3,1,0)ᵀ and (−3,−8,−6,0,1)ᵀ. The coordinates of u in this basis are the integers u₃ and u₄, giving r u=2u₃−8u₄. Thus the degree-two coefficient is even as well and must vanish. The common nullspace of all four rows is k v. For any first product, the integer vector u must be a nonnegative integer multiple of v. For the preceding 743-dimensional full product the polynomial is 1+10y²−48y³+100y⁴−16y⁵, which also detects both infinities.

Since B is zero at vertex zero and the left presentations of the old columns have their relations entirely there, B⊗^L J is ordinary of vector (0,2,10,14,6). Denote this right module by D₁. It also equals B⊗^L J′ because B⊗L=0. For any f, a homological kernel of B⊗f gives a split shift of X_p in the p component of Q²X, since its defining field map factors through B⊗f. The p component of the intermediate regular cone has Euler characteristic 1−χ(B,B)=10, so finite right regular dimension requires injection on all homology. Its target D₁P is ordinary and its source has Euler characteristic r u=0. The source B⊗^L M′ must therefore vanish. The formula for Q³ in the next section likewise requires D₁⊗f to be injective on homology. Here D₁⊗^L J′P is ordinary since D₁e₀=0 and D₁L=BJL=0. Again the source has Euler characteristic (rA)u=0, proving D₁⊗^L M′=0 for every putative finite right side.

For a full first product the ordinary B tensor of f is surjective. Since its source must vanish, D₁P=0, forcing every projective summand of P to have index zero.

## The next comparison for an arbitrary full product

It remains to test P=(Γe₀)ᵃ with a>0 and u=bv. Set I=J′P=(Je₀)ᵃ. The B tensor of I and hence of M′ is zero. The projective cover of I has 2a generators at one and its kernel is a sum of Γe₀. Since D₁ e₀=0, this cover becomes an isomorphism on derived tensor by D₁, onto an ordinary space of dimension 4a. Lift the cover through the surjection f. It follows that D₁⊗^L f:D₁⊗^L M′→D₁⊗^L I is onto in degree zero. On the other hand χ(D₁⊗M′)=(rA)u=0. Thus the map has nonzero homological kernel: it already surjects onto the positive-dimensional ordinary target, whereas an injection on all homology could then only have positive Euler characteristic.

For every left Λ-complex X, write X_p for its field component. The triangular tensor formula and B⊗M′=0 give (Q²X)_p=D₁⊗X_Γ. The subsequent p component is the cone of

    (D₁⊗M′)⊗ₖ X_p → D₁⊗_Γ^L J′⊗_Γ^L X_Γ.

The arrow factors through (D₁⊗f)⊗X_p. A nonzero homological kernel over the field splits from its domain, so (Q³X)_p contains a nonzero sum of shifts of X_p. This recurrence requires no splitting of f and no restriction on h. The p component of the intermediate right regular cone has Euler characteristic 1−χ(B,B)=10: its target has field dimension one and its source field component is B⊗D B. Thus the right side is infinite for all remaining full products.

The right signed tensor also returns on D T itself. It first sends D T to the induction of B, then to rD₁ since B⊗M′=0 and D₁P=0. This right inflation equals induction because D₁P=0. Its next tensor is the cone of (D₁⊗M′)⊗D T mapping to the induction of D₁⊗J′, with field map D₁⊗f. The same nonzero homological kernel gives a shifted D T summand. For the particular algebra below an opposite regular cone reaches that recurrent simple.

## A nonsplit first product on the required column

Take P=Γe₀ and I=J′P=Je₀, of left vector (2,2,0,0,0). Let α:P→L and g:B→R₀ both be nonzero. Use h=(g,α(e₀)⊗id_B):B→e₀J′. Its second component splits, so all six ordinary Hom and Ext comparisons are onto, even though the action also reaches the original J.

Let 0→P→E→I→0 be nonsplit. Such an extension exists since the cover of I has two generators at one, and its kernel is P⁸ by the reflected terminal row presentation. Inside L³ take the left submodule Z supported at zero and one that contains the entire three-dimensional space at zero and any two-dimensional plane in the first copy of L at one. Write V=L³/Z, so dim V=(0,10,18,12,3), and set M′=E⊕V. The first product is the projection E→I, killing V. Its vector is u=3v. On all three spaces used by the resolution of B, the quotient V agrees with L³, so B⊗V=0. Also B⊗E=B⊗I=0 by support. This verifies the exact first-product comparison, and H₀⊗E≅H₀⊗P≠0 interrupts the old right lowering endpoint since H₀ I=0. The ordinary base including g has dimension 83, the four triangular ideal entries have dimensions 384,4,8,0, and the cyclic sources and paired arms contribute 106. This gives the stated connected 585-dimensional algebra.

## The returns on the split kernel summand

Since J L=0 one has J⊗V≅(J⊗Z)[1]. The module D₁ has zero component at zero, a two-dimensional component at one and no minimal relations before two. Therefore D₁⊗^L Z is ordinary of dimension four, by the minimal projective resolution and dim Z₁=2. Consequently

    B⊗^L J⊗^L V ≅ k⁴[1].

Write K₀ for the signed bimodule using E alone, while retaining the mixed action h. The full signed coefficient splits as K₀⊕(iV⊗D T)[1]. Its corresponding left tensor splits as Q₀ and the functor X↦iV⊗X_p[1]. The p component of Q₀(iV) is zero and its old component is JV. Thus the p component of Q₀²(iV) is k⁴[1]. Applying the extra functor returns four shifted copies of iV, so iV has infinite signed orbit. At old vertex zero, e₀(iV⊗D T)=0, whereas the p component of D(e₀K₀) has nonzero cohomology dual to the kernel of e₀E→e₀I. The cross term (iV⊗D T)[1] tensored with D(e₀K₀) therefore contains a shift of iV and maps to zero under the graded regular evaluation, by the direct bimodule splitting. It gives an infinite right regular summand.

On the right the K₀ tensor sends D T to the right induction of B. Its next tensor is rD₁ with zero p component: B⊗E=0 and D₁P=0. The extra right tensor functor then supplies D T shifted and tensored with D₁⊗V≅k⁴[1]. Thus D T is recurrent. In the opposite auxiliary cone the extra tensor term on rD M′ is D T[1] tensored with D M′⊗V and maps into D T[1] by scalar evaluation. The degree-zero field space has dimension at least three since V is the direct sum of the quotients of the three copies of L, all nonzero, and V is a summand of M′. At least two copies of D T survive this evaluation and recur. The [ordinary auxiliary criterion](2026-11-18-133805-a-new-ideal-row-absorbs-the-self-extension-and-the-nonsplit-product-returns-at-the-next-tensor.md) gives infinite left regular injective dimension as well.

## A proper first product with both initial tensors zero

Continue with P=Γe₀ and the same mixed h. Let U=L/P, using the whole one-dimensional component of L at zero as the submodule P. Put M′=P⊕U and send its first summand isomorphically to a line in the two-dimensional socle of I=Je₀, killing U. Its vector is v and its dimension is sixteen. The ordinary algebra has dimension 83+396+42=521. The determinant is one, all six preliminary comparisons are onto, and H₀⊗M′≠0 from P. Both B and D₁ kill M′ by derived tensor: they kill L and P separately, and hence U as well.

Put D₂=D₁⊗^L J′. This is ordinary since D₁e₀=0 and D₁L=0. Its vector is 2 dim R₁−6 dim R₃+16 dim R₄=(4,24,48,40,12). Since D₂L=0 and D₂P has dimension four, the sequence defining U gives D₂⊗^L U≅k⁴[1]. For every X the two initial vanishings give (Q³X)_p=D₂⊗X_Γ. In (Q⁴X)_p the field map from (D₂⊗M′)⊗X_p factors through D₂⊗f, which kills the nonzero summand from U. Every nonzero X_p therefore returns. The intermediate right regular cone again has nonzero field Euler characteristic ten.

On the opposite side, use K₀ for the summand with first arm P alone. Starting with D T its first step is the induction of B, its second is the induction of D₁ because B P=D₁ P=0, and its third is the induction of D₂ because D₁ P=0. The extra tensor from U returns four shifted copies of D T at the fourth step. In the opposite auxiliary cone, D M′⊗U has positive Tor from Ext¹(U,U). This self-extension is nonzero: twisting s by εz on U changes the earliest left relation (s−z)a=0 on its one-dimensional generator at four by z a≠0, which no change of generator can absorb. A shifted D T therefore survives the scalar evaluation and recurs. Both regular dimensions are infinite for this proper product as well.

More generally the image of a nonzero first product for a finite right side would have to reach vertex three or four. Write I′=im f. Ordinary right exactness gives B⊗I′=D₁⊗I′=0 by the preceding necessary derived vanishings. If I′ is supported through two, the presentation of B gives B⊗I′=I′₂. After that component vanishes, the earliest generators of D₁ at one give D₁⊗I′=(I′₁)². Thus I′ must be supported at zero. Its surjection from M′ splits because I′=P^q for some q>0 with P=Γe₀ projective. Write M′=P^q⊕U′. The Euler characteristic of D₂⊗M′ is (rA²)u=0, whereas D₂⊗P^q has dimension 4q. The kernel summand U′ therefore gives nonzero D₂⊗U′. The fourth-field recurrence just used applies to any such f and h. This also excludes every nonzero first product, proper or full, on a projective column supported only at zero.

## Canonical implications

For this enlarged ideal and the quartic coefficient, every full first product gives infinite ordinary right regular dimension. A nonzero proper product with finite right side would require vector b v in its source, simultaneous vanishing of its first two indicated derived tensors, and an image reaching at least vertex three. The displayed 585- and 521-dimensional algebras have infinite opposite dimension as well.
