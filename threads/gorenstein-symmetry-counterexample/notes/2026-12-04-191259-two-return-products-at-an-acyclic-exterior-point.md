# Two-return products with a right factor acyclic at an exterior point

Date: 2026-12-04T19:12:59+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent over the rationals. In the traversal convention let `R=Γ⋉J` be the 336-dimensional core. Write `Q=J⊗ᴸ_Γ−`. Let `P=P_x` be any rank-one returning exterior point, for example `x=H+t`. Choose any finite left module `L` and any finite right module `M` over `Γ`. Assume just

    M⊗ᴸ_ΓP=0.

For every ordinary square-zero extension of `R` by `U=L⊗ₖM` with the bimodule actions inflated from `Γ`,

    dim Ext_A^(6+2h)(P,Ae_i) ≥ v_i     for h≥0, i=0,…,4,
    v=(1,4,6,4,1).

Thus every right primitive injective has infinite projective dimension. The pairs of old return arrows may have a nonzero product in `U`, and the extension class can have components involving zero, one and two old returns simultaneously. The proof also works for a finite direct sum of coefficients `L_a⊗M_a` when the same `P` is acyclic on all the `M_a`. It imposes no restriction on the left factors.

## The universal two-return product

The old point `P` is perfect of projective dimension four. Its projective dual `RHom_Γ(P,Γ)` is `Y[−4]`, where the right point `Y=e₄Γ/x₃e₃Γ` has a right projective resolution obtained by dualizing the five-term left projective resolution of `P` and reversing the degree. Exactness of these two linear `x`-complexes is the exterior word normal form. Both `QP` and `Y⊗ᴸ_ΓJ` have their respective point as zeroth and first homology and no other homology by the [returning point calculation](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md).

Put `X=DM` and `V=J⊗_ΓJ⊗_ΓX`, using ordinary tensor here. The double derived tensor `C=Q²X` belongs to nonpositive cohomological degrees and has `H⁰(C)=V`. By the assumption, `RHom_Γ(P,X)=D(M⊗ᴸ_ΓP)=0`. Since `P` is perfect, this gives `Y⊗ᴸ_ΓX=0` by the displayed projective dual. The successive right return triangles express `Y⊗ᴸ_ΓJ⊗ᴸ_ΓJ` by extensions of shifts of `Y`, hence `RHom_Γ(P,C)=0` as well. Write `C′=τ_{≤−1}C`. The projective bound four implies that `RHom_Γ(P,C′)` is concentrated in degrees at most three. Applying `RHom_Γ(P,−)` to `C′→C→V→C′[1]` therefore proves

    Ext_Γ^q(P,V)=0  for q≥3.                                      (1)

Represent the ordinary extension by a Hochschild cocycle `ψ`, using linear lifts preserving the old primitive-idempotent algebra. Such lifts exist because `k⁵` is split separable: equivalently lift the orthogonal primitive idempotents and split each finite corner linearly. Decompose its inputs according to `R=Γ⊕J`. The components `ψ₀,ψ₁,ψ₂` with zero, one and two input factors in `J` are individually cocycles. Indeed the original multiplication and the bimodule action are graded when `deg J=1`, with `U` originally placed in degree zero, so the Hochschild differential preserves their respective homogeneous weights.

The cocycle identity in the three mixed triples `(Γ,J,J)`, `(J,Γ,J)` and `(J,J,Γ)` says exactly that `ψ₂` is given by a bimodule map `f:J⊗_ΓJ→L⊗M`. Conversely any such map on the two `J` slots, extended as zero on other pairs, is a cocycle because the actions by `J` on the output are zero. The natural isomorphism

    Hom_(Γ−Γ)(J⊗_ΓJ,L⊗M) ≅ Hom_Γ(V,L)

sends `f` to a map `g:V→L`. To see it, identify `L⊗M` with `Homₖ(X,L)` and evaluate on the last tensor factor `X`. In particular `f` is the composite of the corresponding **universal** bimodule map `f_univ:J⊗_ΓJ→V⊗M` (the identity of `V`) with `g⊗1`. This factorization is the reason that only the bound (1) is needed even when the old point has large Ext into `L`.

## A graded cover of an ordinary extension

Consider the square-zero extension `Â` of `R` with coefficient

    Û=U₀ ⊕ U₁ ⊕ (V⊗M)₂,

where the first two summands are copies of `U` and the subscripts now give actual internal degrees. Define its cocycle using the three components `ψ₀,ψ₁,f_univ` in that order. The algebra `Â` is graded with `deg Γ=0` and `deg J=1`. There is a surjective ordinary algebra map `Â→A`, the identity on `R` on the chosen vector-space splittings, induced by the coefficient map

    (u₀,u₁,w) ↦ u₀+u₁+(g⊗1)w.

This kernel `K` identifies as an inflated bimodule with `U₁⊕(V⊗M)₂` after forgetting the grading, by solving for the first coordinate. In particular all right coefficient factors of `U,Û,K` are copies of `M`.

The return triangles for `P` imply `M⊗ᴸ_ΓQʰP=0` for every `h`, so the split `J` bar gives `M⊗ᴸ_RP=0`. The square-zero bar comparison now gives `R⊗ᴸ_A P=P` and `R⊗ᴸ_Â P=P`. In fact, for any square-zero extension `T→S` with kernel `I`, if `I⊗ᴸ_S P=0`, filtration of the ordinary bar by the number of `I` factors kills every positive associated piece and identifies `S⊗ᴸ_TP→P` as a quasi-isomorphism. The filtration is finite in each homological degree. The comparison respects every available grading. Applying transitivity gives `K⊗ᴸ_A P=K⊗ᴸ_R P=0`, and the same comparison for `Â→A` proves `A⊗ᴸ_Â P=P`. Consequently all inflated targets have the corresponding Ext comparisons by derived adjunction.

Take the internal weight `−h` of the long exact sequence for `Ûe_i→Âe_i→Re_i`. From the split bar for `R` and the graded comparison just proved, a coefficient `Ze_i` of degree `p` on which `J` acts by zero uses `b=h+p` occurrences of `J` in exactly this weight. Its total Ext group is the old Ext from `QᵇP`, with the additional bar shift by `b`. If the `Γ`-Ext from `P` to `Ze_i` vanishes above `d`, the return triangles therefore give zero above total degree `d+2b`.

For `p=0,1` one may take `d=4`. For `p=2` one may take `d=2` by (1), since the left coefficient at `i` is a direct sum of copies of `V`. Thus the internal weight `−h` of `Ext_Â^(7+2h)(P,Ûe_i)` vanishes. At weight `−h`, the old `Ext_R^(6+2h)(P,Re_i)` has dimension `v_i`. This calculation is given [for all five primitives](2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md): `Je_i` in internal degree one contributes its top `Ext⁴_Γ(P,Je_i)` with `h+1` returns, and `Γe_i` in degree zero vanishes above `4+2h`. Therefore the weight-`−h` projection from `Ext_Â^(6+2h)(P,Âe_i)` onto this old group is surjective.

Forget the grading. The projection on coefficients factors through `Ae_i`, while for `Ae_i` and `Re_i` the ordinary Ext comparisons from `Â` to `A` are isomorphisms. The dimension of the image of `Ext_A^(6+2h)(P,Ae_i)→Ext_A^(6+2h)(P,Re_i)` is therefore at least `v_i`. This proves the result. For a finite direct sum of coefficients, take the universal factor separately for each `M_a`; its kernel and both augmented coefficient ideals are still acyclic on `P`, so the proof goes through verbatim.

## An actual two-return product with the lowering dimensions intact

Let `N′_r` denote the reflected left lowering modules and take `M=D N′₂`. Then the ordinary lowering isomorphisms identify `V=J⊗_ΓJ⊗_ΓN′₂` with `N′₀`. Take `L=V` and give `A=R⊕(L⊗M)` precisely the product correction `f_univ` on the two `J` factors. This correction is nonzero, since its adjoint is `1_V` and `V≠0`. It cannot be a coboundary: a bimodule-valued coboundary evaluated on `(j,j′)` vanishes as `j j′=0` in `R` and `J` acts trivially on the coefficient. Thus two old returns genuinely compose nontrivially in this ordinary algebra. The original five primitives remain, and its dimension is `336+16·48=1104`.

By [the exterior duality calculation](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), `M` is the right Lie coefficient of highest weight two and central scalar four. The differential for any exterior point acts on it by exterior multiplication by that nonzero direction, hence `M⊗ᴸ_ΓP_x=0`. The theorem proves that every right primitive injective still has infinite projective dimension. On the right lowering modules `N_m`, `N_m⊗ᴸ_ΓL=0` because the dual `D L` is the right Lie coefficient with central scalar two and `N_m` has central scalar `−m`. Contraction by the central Lie generator proves this vanishing in every degree. It persists after the successive right `J`-tensors by the old lowering triangles, so the split bar first gives `N_m⊗ᴸ_R(L⊗M)=0`. The square-zero comparison against the residue simples then gives `pd_A N_m=4+2m` for every `m≥0`. Thus both regular injective dimensions of this actual example are infinite.

The remaining boundary for a finite right-projective dimension of the dual regular module is precise within the finite external-sum construction. For every returning exterior direction, at least one right coefficient must have nonzero derived tensor with its point. The proof applies to arbitrary extension classes and does not require simultaneous acyclicity of any left factors.
