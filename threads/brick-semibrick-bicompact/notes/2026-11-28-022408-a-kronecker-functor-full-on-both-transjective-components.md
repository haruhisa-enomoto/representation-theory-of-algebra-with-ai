# A Kronecker functor full on both transjective components

Date: 2026-11-28T02:24:08+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be E-infinite over an algebraically closed field k. There is one exact k-linear functor F from the entire finite two-arrow Kronecker module category to mod A and a nonempty open O⊂P¹ with the following properties. It is fully faithful on the additive category of the preprojectives together with all regular modules supported on O. The same F is fully faithful on the preinjectives together with the same regular modules. Between these objects the only additional maps that can occur are from a preprojective image to a preinjective image.

For some finite h, the space of additional maps from FPₙ to FIₘ has dimension at most h for every n,m. This means the dimension of the quotient by the image of the source Hom space. It is one constant e≤h for all sufficiently large n and m, so dim Hom_A(FPₙ,FIₘ)=n+m+e there. There is a finite-dimensional test on the defining two extensions which suffices for e=0. These assertions concern individual indecomposables, with additivity giving the dimensions on finite sums.

## Two connecting maps

Use the [construction at the least varying stable length](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md). It gives bricks U,Q with Hom(Q,U)=0 and two independent extensions ξ₀,ξ₁ of Q by U. In that construction the middle term B of ξ₀ has both dim Hom(U,B)=1 and dim Hom(B,Q)=1. Write H=Hom(U,Q) and h=dim H. Both

    D₀ : H → Ext¹(U,U),   g ↦ g*ξ₀,
    E₀ : H → Ext¹(Q,Q),   g ↦ g_*ξ₀

are injective by the two connecting sequences. The star in the first line denotes pullback and the subscript star in the second denotes pushout. Define D₁,E₁ by ξ₁ in the same way.

For a Kronecker representation X=(V,W;α,β), the functor FX is the extension of Q⊗V by U⊗W defined by ξ₀⊗α+ξ₁⊗β. Denote the distinguished inclusion and projection by j_X and p_X. A map f:FX→FY comes from a Kronecker morphism exactly when

    p_Y f j_X = 0.

Indeed this is exactly preservation of the distinguished submodule. The two endpoint maps are scalar matrices on U and Q. Equality of the two extension classes after pushout and pullback gives the two intertwining squares, by linear independence of ξ₀,ξ₁. The lift is unique because Hom(Q,U)=0. Every Kronecker intertwiner has its indicated lift.

For a preprojective target Y=Pₙ with arrows multiplication by the binary variables X,Y on homogeneous polynomials, the matrix XD₀+YD₁ is injective on free polynomial modules, by a nonzero full-column minor at (1,0). This is also valid with zero source. Its homogeneous restrictions show that every map from U to FPₙ lands in the distinguished submodule. Dually, for a preinjective source Iₘ the arrows are transposes of multiplication and the corresponding pushout matrix on dual vector spaces is XE₀+YE₁. It is likewise injective, so every map from FIₘ to Q factors through its distinguished quotient. At a regular module on an affine chart use the two arrow matrices 1,T. Both assertions hold when the spectrum of T avoids the zeros of chosen full-column minors of D₀+tD₁ and E₀+tE₁. A polynomial minor invertible at T gives the required left inverse, including on arbitrary Jordan blocks. This supplies O and proves the fullness assertions for all indicated ordered pairs except Pₙ→Iₘ.

## The remaining Hom spaces

Use Rⱼ=k[X,Y]ⱼ with monomials indexed in order Xʲ,…,Yʲ and R₋₁=0. Then Pₙ has spaces R_(n−1),Rₙ and Iₘ has spaces Rₘ*,R_(m−1)*. For f:FPₙ→FIₘ the map p_(Iₘ) f j_(Pₙ) is an H-valued array (rᵢⱼ) with 0≤i≤n, 0≤j≤m. In index i it is evaluated on the monomial of Rₙ and in index j on the monomial of Rₘ paired with the target functional. Its columns satisfy the pushout condition at the source and its rows the pullback condition at the target:

    E₀ rᵢⱼ + E₁ r_(i+1,j) = 0   for i<n,
    D₀ rᵢⱼ + D₁ r_(i,j+1) = 0   for j<m.

Indeed each map to Q obtained by a component of p_(Iₘ)f lifts across the extension defining FPₙ. Each map from U obtained by a component of f j_(Pₙ) lifts across the extension defining FIₘ. Applying the two connecting maps yields precisely these relations in the monomial bases.

The corner rₙₘ determines the entire array: use injectivity of E₀ along the last column and of D₀ along each row. The quotient of the target Hom by the source Hom is therefore identified by this corner with a subspace H_(n,m)⊆H. Only arrays coming from actual module maps are used. Precomposition by multiplication by Y from Pₙ to Pₙ₊₁ preserves the last monomial, and postcomposition by its transpose from Iₘ₊₁ to Iₘ preserves the evaluation at the last monomial on the other side. Thus H_(n+1,m)⊆H_(n,m) and H_(n,m+1)⊆H_(n,m). These subspaces are equal on a cofinal quadrant: choose an index where their dimensions attain their minimum. The Kronecker Hom(Pₙ,Iₘ) has dimension n+m. For n,m≥1 its intertwining matrices are determined by the values on consecutive antidiagonals of the bilinear form on R_(n−1)×Rₘ, equivalently by one functional on R_(n+m−1). At n=0 or m=0 the same count follows at the single nonzero endpoint. This proves the dimension formula.

Let H∞ be the constant corner space. On this space precomposition by multiplication by X and postcomposition by its transpose induce endomorphisms L and T. In large degrees each corner z has representatives one degree higher, and the relations give E₀Lz=−E₁z and D₀Tz=−D₁z. These equations and injectivity make the operations independent of representatives. They commute: use a representative one degree higher on both sides and compose on its two different endpoints. If H∞≠0 the commuting pair has a common eigenvector g≠0. Consequently g*ξ₀,g*ξ₁ are linearly dependent, and so are g_*ξ₀,g_*ξ₁. If every nonzero g∈Hom(U,Q) gives an independent pair on at least one side, then e=0 and F is fully faithful on a category containing both sufficiently late transjective tails together with all tubes over O.

## Canonical implications

This gives a positive counterpart to the [four-object obstruction](2026-11-28-022106-four-kronecker-bricks-without-a-fully-faithful-additive-image.md). Over an algebraically closed field either full half already detects E-infinitude by the preprojective characterization and duality. The two halves can be chosen inside the same exact functor with bounded error in the remaining direction. Their existence under brick-infinitude alone is open.
