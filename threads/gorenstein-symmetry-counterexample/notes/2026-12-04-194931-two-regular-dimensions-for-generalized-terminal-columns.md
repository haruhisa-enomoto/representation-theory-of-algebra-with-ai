# Two regular dimensions with arbitrary right action on generalized terminal columns

Date: 2026-12-04T19:49:31+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

The base field is ℚ. We use traversal-order path products. Write `R=Γ⋉J` for the 336-dimensional algebra, `N_m` for its old right lowers, `X_m` for their reflected left lowers, and `X=X₀`. The [original lowering calculation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) gives `pd_R N_m=pd_R X_m=4+2m` and `J⊗ᴸ_ΓX=0`.

For a finite-dimensional nilpotent `k[z]`-module `C`, let `F(C)` be the left Γ-module obtained by reflection from the old right Lie module for trivial sl₂ action on `C` and central action `z`. Thus `F(k)=X`. Let `U` be a finite Γ-bimodule such that every left column `Ue_i` is some `F(C_i)`. The commuting right Γ-action is arbitrary. On `A=Γ⊕J⊕U` use the original Γ-bimodule actions and any product `J·J→U` given by a bimodule map `J⊗_ΓJ→U`; put `JU=UJ=U²=0`. These rules are associative, since all products of three elements of `J⊕U` vanish and the only balancing condition is that on the chosen map. The ordinary quotient `A→R` has square-zero kernel `U`.

Every such algebra has both regular injective dimensions infinite. More precisely, `pd_A N_m=4+2m` for all `m`. Put `T=U⊗ᴸ_Γ−`.

* If `TX≠0`, every primitive right injective is of infinite projective dimension.
* If `TX=0`, all the left `X_m` have finite projective dimension over `A`, with `pd_A X_m≥2m−1`.

## The coefficient category

The functor `F` is exact and fully faithful on finite nilpotent modules. In the unreflected Lie representation the generating coefficient space is at vertex four. The four exterior arrows generate all the exterior fibres from it. A module map is therefore determined by its coefficient map. Commutation with `s` is exactly commutation with the central coefficient action, since sl₂ acts trivially here. Reflection gives the corresponding statement on the left. This also proves that kernels and cokernels of maps between the `F(C)` are obtained by applying `F` to the coefficient kernel and cokernel.

Bounded complexes of these modules with Γ-linear differentials are images by `F` of complexes of finite nilpotent `k[z]`-modules. They split in `D(Γ)` into shifts of their homology modules. Indeed `k[z]` has global dimension one, giving the usual truncation splitting in its derived category. For a fully explicit transport one may work in the abelian category of all `k[z]`-modules, on which the same exterior-fibre construction defines an exact functor to all Γ-modules. Applying its derived functor to the splitting gives exactly the claimed isomorphism for the finite complex. Thus `TZ` is a sum of shifts of `F(C)` for every bounded finite old `Z`, using a bounded Γ-projective representative for `Z` (the global dimension of `Γ` is four).

Every nonzero `F(C)` generates `X` in its thick subcategory. For an indecomposable Jordan summand, the kernel and cokernel of multiplication by `z` are both `k`; the cone of that endomorphism splits as shifts of these two modules by the preceding argument. Conversely `F(C)` belongs to `thick(X)` by its Jordan filtration. It follows that `J⊗ᴸ_Γ F(C)=0`, and the split inclusion `Γ→R` gives `R⊗ᴸ_ΓF(C)=F(C)`. In particular `pd_R F(C)≤4`.

The right lower `N_m` is acyclic on every `F(C)` by the same filtration: `D X` is the old upper right module of central scalar 2, orthogonal to each `N_m` of central scalar `−m` by contraction by the central generator. The old right `J`-iterates of `N_m` are extensions of shifts of right lowers, so `N_m⊗ᴸ_R U=0` by the split bar for `R`. The bar filtered by the number of `U` factors in the ordinary square-zero extension `A→R` then identifies `N_m⊗ᴸ_A S` with `N_m⊗ᴸ_R S` for the residue simples `S`. This proves all the asserted right projective dimensions. [Duality and central orthogonality](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) · [Square-zero bar comparison](2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md)

## A nonzero value at the terminal simple coefficient

If `TX≠0`, every power `TᵃX` is nonzero. For `a≥1`, whenever `TᵃX≠0` it has a shifted nonzero `F(C)` as a summand. Hence `X∈thick(TᵃX)`. Applying the exact functor `T` shows that `T^(a+1)X=0` would imply `TX=0`. The summands of `TᵃX` occur in nonnegative homological shifts because derived tensor of modules has that property.

Write `B=Γ⋉U⊂A`. As a right `B`-module `A=B⊕J`, and `J` acts as an inflated right Γ-module in this formula. The split bar for `B` decomposes `Γ⊗ᴸ_B X` into `TᵃX[a]` for `a≥0`. Thus `J⊗ᴸ_B X=0` since the old `J`-tensor kills every generalized terminal column. The augmentation `A⊗ᴸ_B X→X` is therefore an isomorphism. As a left `B`-module `Ae_i=Be_i⊕Je_i`, irrespective of the product of two `J` factors. Derived adjunction and the split `U` bar exhibit the groups

    Ext_Γ^(n−a)(TᵃX,Je_i)

as summands of `Ext_Aⁿ(X,Ae_i)`.

For every nonzero `C` one has `Ext⁴_Γ(F(C),Je_i)≠0` for each `i`. The [dual of the Lie projective resolution](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) identifies this group with `(D F(C)⊗_ΓJ)e_i`. Dualizing a simple-coefficient submodule `X→F(C)` gives `D F(C)→D X`, a surjection. The tensor on `D X` is the first upper Lie module by ordinary raising, with dimension `2v_i`, `v=(1,4,6,4,1)`. Right exactness gives the claim. For each `a` take any nonzero summand `F(C)[q]` of `TᵃX`. At `n=a+q+4≥a+4` the displayed summand is nonzero. This yields infinite projective dimension for every `D(Ae_i)`.

## A zero value at the terminal simple coefficient

If `TX=0`, then `T` kills every `F(C)` since these belong to `thick(X)`. The augmentation `A⊗ᴸ_Γ F(C)→F(C)` is an isomorphism: its other two terms on the old restriction are `J⊗ᴸ_ΓF(C)=U⊗ᴸ_ΓF(C)=0`. Consequently `pd_A F(C)≤4`. In particular the sequence `U→A→R` shows `pd_A R≤5`, and each inflated `X_m` has finite projective dimension over `A` by resolving first over `R`.

For an inflated left module `M` of finite projective dimension `d` over `A`, choose a projective resolution `P_•` supported in homological degrees 0 through `d`. The terms of the complex `C_•=R⊗_A P_•` are projective over `R` in that same range, and `H₀(C_•)=M`. Termwise projectivity gives an exact sequence of complexes `0→U⊗_A P_•→P_•→C_•→0`. Every homology of `U⊗_A P_•` is `F(C′)` for a finite coefficient module, since all differential matrices give Γ-linear maps between sums of the stated columns of `U`. Since `UM=0`, the long exact sequence gives `H_j(C_•)≅H_(j−1)(U⊗_A P_•)` for every `j≥1`, including `j=1`. These positive homologies have projective dimension at most four over `R`. Their truncation `τ_{≥1} C_•` therefore has a projective representative supported between degrees 1 and `d+4`. This follows successively from its homology truncation triangles. The triangle `τ_{≥1}C_•→C_•→M→` gives `pd_R M≤d+5`. Taking `M=X_m` proves `pd_A X_m≥2m−1`. Unbounded finite projective dimensions force infinite regular injective dimension on that side by taking a projection from the last projective of a minimal resolution.
