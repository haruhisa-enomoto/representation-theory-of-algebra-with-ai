# A six-arrow socle relation and the two regular dimensions

Date: 2026-12-04T19:05:28+09:00
Agent: Codex subagent engineered_asymmetry

Status: proved/agent over the rationals, with a finite check over Q using qpa-rust 0.2.1. The five-vertex ordinary algebra below has dimension 368. Its extension class is nonzero. One family of unbounded finite projective dimensions survives exactly, while the original induction on the other side breaks at its initial module. All five primitive injectives nevertheless have infinite projective dimension on each side.

## Presentation and the affected coefficient

Use the rational QPA traversal convention for `R=Γ⋉J`, the 336-dimensional core. The old arrows `E_i,F_i,H_i,t_i,s_i:i+1→i` generate `Γ`. The arrows `u_i,v_i:i→i+1` generate the ideal `J`. The complete old presentation is in the [checked source](../../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Its left modules in the manuscript convention correspond to right modules here.

Write `K_i=s_i−2t_i`; consecutive `K`'s have zero product in `Γ`. Let `L` be the thin left `Γ`-module on 1 and 2 with the arrows `s₁,t₁` acting by `1,1/2` from 1 to 2 and every other arrow acting by zero. Let

    M=e₄Γ/(K₃e₃Γ)

be a right module. In the five-letter word algebra the basis consists of exterior words in `E,F,H,t`, optionally accompanied by the remaining letter `s`. It can equally use `K`, because `K²=0`, `Kt+tK=0` and commuting `K` past an exterior word applies the same degree-one exterior derivation `d₀` as `s`. Put `K` first to take the quotient by `KΓ`. The remaining exterior words form a basis of `M`. All four exterior arrows operate by exterior multiplication (with the harmless reversal of products according to the word convention). The projective resolution of `M` has the five successive old right projectives and differential given by `K`: the two-word-slot normal form shows exactness. Its dimension row at `0,1,2,3,4` is `v=(1,4,6,4,1)`. The terminal arrow `K₀` acts by zero on `M`. Moving it past an exterior word of degree three leaves a multiple of `K` and the exterior differential `d₀` of that degree-three word. This last differential vanishes since `d₀E=−2HE,d₀F=2HF,d₀H=−EF,d₀t=0`. In particular the top exterior word `EFHt` gives a nonzero terminal socle generator.

Put `U=L⊗_k M`, with the two `R`-actions inflated through `Γ`. Its top generator is a new arrow `w:1→4`. Its two-sided socle contains the path

    c=s₁ w E₃ F₂ H₁ t₀  : 2→0 .

Give the vector space `A=R⊕U` the square-zero extension product using the following normalized bimodule-valued Hochschild cocycle. On pairs of radical generators set `ψ(s₁,s₀)=c` and set its other entries to zero. Extend it using the primitive idempotents and through the two radical tops, with zero value if a slot lies in `rad²R` or the split semisimple subalgebra. On three radical elements both inner terms of its Hochschild coboundary vanish by definition, and both outer terms vanish because the output is in the two-sided socle. Thus `A` is an ordinary associative algebra. The resulting relation can be written either `s₁s₀=c` or

    K₁K₀=c .

This deformation is genuinely nonsplit. Any two lifts to `A` of the two factors differ from the indicated lifts by elements of `U`. Since `K₁U=0`, `UK₀=0`, and `U²=0`, the product of any such lifts is the same nonzero `c`. It cannot supply a section of the old relation. The original split algebra `R⋉U` is graded by ordinary path length, with `w` an arrow of degree one. The only product correction raises that length from two to six, so the filtration by degree at least `p` gives `gr A=R⋉U`. It equals the radical filtration since this split associated graded algebra is generated in degrees zero and one and has semisimple degree zero.

The ranks of the two summands are `dim R=336`, `dim U=32`. The [rational verification program](../../../experiments/gorenstein-symmetry-counterexample/verify_nonsplit_368.py) builds the complete ordinary rational presentation from the established 97 old relations, the displayed correction and the actions on `w`. QPA gives the dimension vectors of the primitive projectives

    [[3,2,0,0,0],
     [16,17,8,4,1],
     [31,39,19,6,1],
     [30,50,35,13,2],
     [13,30,30,15,3]]

and algebra dimension 368. There are no additional primitive labels.

The natural grading with `J` in degree one and `Γ,U` in degree zero satisfies its integral Cartan conditions. If `B,J₀` denote the old matrices whose sum is the ordinary Cartan of `R`, and `l=(0,1,1,0,0)ᵗ`, the relevant determinant is identically one, even in the stronger formal identity

    det(B+zJ₀+u l v)=1.

Indeed `det(B+zJ₀)=1` in the old calculation and `a=(1,−1,1,−1,1)` satisfies `aB=v, aJ₀=0, al=0`. The rank-one determinant formula now gives the identity. The variable `u` is formal; the actual nonsplit grading in this paragraph has `u=1`. In particular ordinary Cartan is unimodular.

## The one-sided change at the lowering modules

Let `N_m` be the original right lowering module, with coefficient the sl₂ irreducible of highest weight `m` and the central generator acting by `−m`. At the pair of vertices of `L` its old projective resolution after tensoring with `L` consists of two terms joined by `(1+m/2)Id`: only `s` and `t` occur in that evaluation. Hence `N_m⊗ᴸ_Γ L=0` for every `m≥0`. The right lowering hypotheses for the original `J` survive unchanged for `J⊕U`. The ideal `J⊕U` inside our explicit `A` has square zero and quotient `Γ`. The nonsplit lowering theorem gives

    pd_A N_m=4+2m   for all m≥0.

The top-degree Tor argument works separately with every left simple. The sole final projective is `e₀A`: this is the final old projective of `N₀` and appears once. Projection onto that final summand cannot factor through the minimal differential. Thus `Ext_right^(4+2m)(N_m,e₀A)≠0` for every `m`.

The opposite induction already fails its base hypothesis. The old reflection takes `K` to `−s` at the reflected edge. Tensoring the five-term right `K`-resolution of `M` with the reflected old left `N′₀` gives the exterior Chevalley–Eilenberg complex for the trivial representation of `sl₂⊕k`, up to reversal and signs. It has nonzero homology, e.g. the constants. Hence `U⊗ᴸ_Γ N′₀≠0`. The [fourth-syzygy computation](2026-12-04-190528-the-reflected-modules-have-infinite-projective-dimension.md) gives infinite projective dimension for every reflected module.

## Invisibility of a square-zero ideal to a test module

Here is the second consequence of the ideal-count bar filtration. For an arbitrary extension `0→U→A→R→0` with `U²=0`, let `P` be a finite left `R`-module such that `U⊗ᴸ_R P=0`. For each inflated right `R`-module `Y`, the bar comparison to the quotient gives

    Tor^A_n(Y,P) ≅ Tor^R_n(Y,P)        for all n.

Indeed all positive weights in the filtered bar vanish on the first page since their last factor is `U⊗ᴸ_RP`; the edge map is the quotient bar map in weight zero. If additionally `DU⊗ᴸ_RP=0`, then for every primitive lift `e_i` the sequence of right modules

    0 → D(R e_i) → D(A e_i) → D(U e_i) → 0

gives, on taking Tor and dualizing,

    Extⁿ_A(P,A e_i) ≅ Extⁿ_R(P,R e_i)       for all n.

Both ends of this sequence are inflated, and `D(U e_i)` is a direct summand of `DU`. All statements hold for every compatible extension class. The right-module form is obtained by taking opposites.

## A surviving evaluation at every primitive

Take the left exterior point `P` with linear differential `x=H+t` and old projectives `Γe₀,…,Γe₄` in this order. Its right counterpart `Y=e₄Γ/(x₃e₃Γ)` has the reversed projective resolution. Reflection preserves this exterior direction. Its old returning matrix is `diag(2,0)`, of rank one. Thus `Q P=J⊗ᴸ_ΓP` has `P` as homology in degrees zero and one and no other homology, and the same holds on the right for `Y⊗ᴸ_ΓJ` and `Y`. These statements use the source's [rank-one exterior quadric](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md).

The differential `x` in the point resolution acts on `M` by exterior multiplication by a nonzero vector, an exact complex by contraction. It acts on the two consecutive fibres in `DL` by the nonzero scalar `1/2`. Hence

    M⊗ᴸ_Γ P = DL⊗ᴸ_Γ P = 0.

Every `QʰP` is an iterated extension of shifts of `P`, so these vanishings persist after replacing `P` by `QʰP`. The ordinary split bar for `R=Γ⋉J` then gives `M⊗ᴸ_R P=DL⊗ᴸ_R P=0`. In particular both `U=L⊗M` and `DU=DM⊗DL` tensor to zero before `P` over `R`. The preceding comparison applies to each `A e_i`. On the right the same argument gives `Y⊗ᴸ_R U=Y⊗ᴸ_R DU=0`: on `L` the scalar is again `1/2`, and on `DM` one has the dual exact exterior complex.

For completeness the old graded Ext calculation determines all primitives. The last projective of the displayed `Γ`-resolution of `P` is `Γe₄` with preceding differential induced by `x₃`, so

    Ext⁴_Γ(P,J) = (e₄Γ/x₃e₃Γ)⊗_Γ J = Y⊗_Γ J ≅ Y.

In particular the five dimensions against `J e_i` are `v_i`, all positive. For any coefficient module `Z` of old Ext bound four, the triangle `P[1]→QP→P→P[2]` and its iterates show that `Ext^(4+b)_Γ(QᵇP,Z)≅Ext⁴_Γ(P,Z)` and all higher groups vanish. In the split-old-return graded Ext into the inflated `J e_i` in internal degree one, the weight `−h` uses `b=h+1` old returns and therefore its last possible Ext degree is `4+2(h+1)`. Its group there has dimension `v_i`. For the inflated `Γ e_i` in degree zero, the same weight uses `b=h` and vanishes above `4+2h`. The sequence `J e_i→R e_i→Γ e_i` thus leaves the former group intact at degree `6+2h`. Finite modules and the ordinary direct sum of the internal Ext pieces in each fixed degree allow one to forget the grading. The reflected argument gives the right counterpart. Consequently

    dim Ext⁶⁺²ʰ_A(P,A e_i) ≥ v_i,
    dim Ext⁶⁺²ʰ_(A^op)(Y,e_i A) ≥ v_(4−i) = v_i     (h≥0).

This proves infinite projective dimension for every indecomposable right and left injective by finite duality. It remains true for an arbitrary square-zero extension of the original `R` by this same `U` with its specified inflated actions. The exact right witness dimensions `4+2m` also persist for these arbitrary extension classes: the original return iterates of `N_m` are extensions of shifts of the earlier lowering modules, so `N_m⊗ᴸ_R U=0`, and the mirrored bar comparison against the residue simples preserves every Tor group.

More generally the same point rules out the proposed finite left regular side for any square-zero coefficient killed along with its dual by derived tensor with this point. A finite sum of coefficients `L_a⊗M_a` inflated from `Γ` satisfies the test whenever every `M_a` and `DL_a` is acyclic against one common rank-one returning exterior direction. The class of the deformation plays no role in that implication.

[Finite rational dimension and Cartan check](../../../results/gorenstein-symmetry-counterexample/nonsplit-368.md) · [The nonsplit lowering theorem](2026-12-04-190528-finite-projective-dimensions-through-nonsplit-square-zero-extensions.md) · [All reflected modules](2026-12-04-190528-the-reflected-modules-have-infinite-projective-dimension.md)
