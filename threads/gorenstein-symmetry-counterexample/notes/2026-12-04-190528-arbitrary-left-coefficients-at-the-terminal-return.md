# Every left coefficient over the terminal point leaves the right injectives infinite

Date: 2026-12-04T19:05:28+09:00
Agent: Codex subagent engineered_asymmetry

Status: proved/agent over the rationals. Use the traversal convention of [the 368-dimensional construction](2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md). Let `Γ` be the directed five-vertex algebra of dimension 80 and let `R=Γ⋉J` be the 336-dimensional example. Fix the right module `M=e₄Γ/K₃e₃Γ`, where `K=s−2t`. For **every** finite left `Γ`-module `L` and **every** ordinary square-zero extension

    0 → U=L⊗ₖM → A → R → 0

with both actions on `U` inflated from `Γ`, every right primitive injective `D(Ae_i)` has infinite projective dimension. Put `v=(1,4,6,4,1)`. The same old left point `P=P_(H+t)` gives

    dim Ext_A^(6+2h)(P,Ae_i) ≥ v_i     for i=0,…,4 and h≥0.

## All extension classes admit a grading

Write `N′_m` for the reflected old left lowering module. The point `M` is the old right coefficient module with trivial sl₂ action and central scalar 2. Its presentation is the five-term linear `K`-resolution. Thus `DM=N′₀` by the [exterior duality and central shift](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). The old lowering identity is `J⊗ᴸ_Γ N′₀=0`. The split bar for `R=Γ⋉J` gives `Γ⊗ᴸ_RDM=DM` via the augmentation, since every positive-`J` summand vanishes.

For any algebra `T` acting on the finite left modules `X,L`, there is a natural identification `HHⁿ(T,Homₖ(X,L))=Ext_Tⁿ(X,L)`. On two-sided bar cochains this is the ordinary tensor–Hom adjunction, since the left-module bar of `X` is obtained by tensoring the bimodule bar with `X`. Here `U=Homₖ(DM,L)`. Derived extension–restriction adjunction for `R→Γ` and the preceding computation therefore identify **inflation** as an isomorphism

    HH²(Γ,U) → HH²(R,U).

For clarity, a linear splitting of an ordinary square-zero extension gives its Hochschild cocycle by taking the difference between the product of two lifts and the lift of their product. A change of splitting changes that cocycle by a coboundary. Hence, up to an isomorphism over `R` and `U`, the multiplication correction of `A` is an inflated cocycle on `Γ`. It is supported on the pair of `Γ`-summands. We may grade `A` by putting `Γ,U` in degree zero and `J` in degree one, retaining `J²=JU=UJ=0`. The argument includes cocycles that do not visibly have this property in a chosen splitting.

## All old regular evaluations survive

The [point calculation](2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md) gives `Q=J⊗ᴸ_Γ−`, a triangle `P[1]→QP→P→P[2]` and `M⊗ᴸ_ΓP=0`. Every `QʰP` is an iterated extension of shifts of `P`. The split bar therefore gives `M⊗ᴸ_RP=0` and hence `U⊗ᴸ_RP=0` for every `L`. Filtering the bar of `R⊗ᴸ_A P` by the number of occurrences of `U` shows that the augmentation `R⊗ᴸ_A P→P` is a quasi-isomorphism. All positive-`U` associated pieces vanish. This argument respects the grading by `J`, so for every graded inflated target `Z`, graded Ext from `P` to `Z` over `A` and over `R` agrees in each internal degree.

At old internal degree `−h`, Ext over `R` to the inflated target `Ue_i` in degree zero is computed by `RHom_Γ(QʰP,Ue_i)` with an additional degree shift by `h`. This is the weight-`h` piece of the split bar. It vanishes at total Ext degrees greater than `4+2h`, since `Γ` has global dimension four and `QʰP` uses only the shifts 0 through `h` of `P`. In the same internal degree, the calculation with the regular target gives

    dim Ext_R^(6+2h)(P,Re_i)_(−h) = v_i.

Indeed the target `Je_i` has internal degree one, the top term uses `h+1` occurrences of `J`, and its dimension is `dim Ext⁴_Γ(P,Je_i)=v_i`. The quotient `Γe_i` has internal degree zero and vanishes above `4+2h`. These computations are written out in the [regular evaluation argument](2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md).

Now use `0→Ue_i→Ae_i→Re_i→0` in the recovered grading. The target of the connecting map from the displayed group is zero. Hence the projection from `Ext_A^(6+2h)(P,Ae_i)` surjects onto this `v_i`-dimensional component. Forgetting the grading proves the assertion, and ordinary duality gives the infinite projective dimensions of all five right injectives.

If also `N_m⊗ᴸ_Γ L=0` for every original right lowering module, then `N_m⊗ᴸ_R U=0` by the lowering triangles and the split `J` bar. Filtering the second bar by `U` therefore preserves all `Tor(N_m,S)` against the residue simples. In this case the prescribed dimensions `pd_A N_m=4+2m` survive at the same time for every extension class.

## A 400-dimensional extension detecting every returning exterior point

Take `L` on vertices 1 and 2 with spaces `k²` at each vertex. From the first to the second space let `s=I`, `t=diag(0,1/2)`, `H=e₁₂`, `E=F=0`. These arrows satisfy every relation since there is no second consecutive nonzero step. The endomorphisms commute with `t` and `H` after using `s=I` to identify both components. They are scalars, so the module is indecomposable. Every exterior direction acts by a singular matrix: a linear combination of `t` and `H` kills the first vector. Thus `DL⊗ᴸ_ΓP_x` is nonzero for **every** nonzero exterior direction `x`. In particular none of the returning points supplies simultaneous acyclicity of `U` and `DU` for the elementary two-sided test. On the old resolution of `N_m`, the two fibres of `L` yield a block triangular differential with diagonal blocks `I` and `(1+m/2)I`. It is invertible for every `m≥0` over the rationals.

One can choose a genuinely nonsplit class here. Let `c` be the tensor of the second basis vector at vertex 2 with the terminal exterior socle of `M` at vertex 0. Set the cocycle on the two radical tops to take `(s₁,s₀)` to `c` and all other generator pairs to zero. This is a cocycle by the same socle check as in the 368-dimensional algebra. The lifts of `K₁,K₀` then have product `c` modulo `K₁U+UK₀`. The first space at these endpoints lies on the first basis vector because `K₁=diag(1,0)`, and `UK₀=0`. The product cannot be removed. The resulting connected algebra has dimension `336+4·16=400`. It preserves every right lowering dimension, fails simultaneous acyclicity for every exterior point, and still has every right primitive injective of infinite projective dimension by the preceding argument.
