# A raising family detects ordinary two-return products that see every exterior point

Date: 2026-12-04T19:12:59+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent over the rationals. Continue with the traversal convention and the [graded-cover proof for arbitrary ordinary extension classes](2026-12-04-191259-two-return-products-at-an-acyclic-exterior-point.md). Let `N_r` be the right lower of index `r` and put `P_r=D N_r`, a left module. Suppose `A` is any square-zero extension of `R=Γ⋉J` by `L⊗M`, with old left and right factors. If there is an integer `m≥0` with

    M⊗ᴸ_Γ P_r=0   for every r≥m,

then all right primitive injectives have infinite projective dimension. More precisely, for every `h≥0` and all five primitives,

    dim Ext_A^(6+2h)(P_m,Ae_i) ≥ (m+h+1)v_i,     v=(1,4,6,4,1).

This applies also to finite sums of external coefficients with a common eventual bound `m`. It applies even when the right factors detect every exterior point.

## The moving test modules

By reflection of the [central-character duality and raising identities](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md), `Q P_r=J⊗ᴸ_Γ P_r` has `P_(r+1)` as its zeroth and first homology and no others. By the [linear projective dual](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md), `RHom_Γ(P_r,Γ)=N_r[−4]`. The right derived return of `N_r` has `N_(r−1)` as its two homology objects for `r>0` and is zero at `r=0`.

The successive left returns `QᵇP_m` are filtered in the derived category by shifts from zero to `b` of `P_(m+b)`. There is just one copy in the highest shift, all others lying below it. By assumption the right factor `M` is acyclic on every such power, hence `M⊗ᴸ_R P_m=0` by the split bar. The square-zero comparisons made in the graded-cover proof therefore all hold with `P_m` in place of `P`.

For `r≥m+2` the universal factor `V=H⁰(Q² DM)` satisfies `Ext_Γ^q(P_r,V)=0` for `q≥3`. In fact `RHom_Γ(P_(r−2),DM)=D(M⊗ᴸ_Γ P_(r−2))=0`. The projective dual formula gives `N_(r−2)⊗ᴸ_Γ DM=0`. Two right lowerings now show `N_r⊗ᴸ_ΓJ⊗ᴸ_ΓJ⊗ᴸ_Γ DM=0`, so `RHom_Γ(P_r,Q²DM)=0`. Truncating `Q²DM` below zero gives the claimed degree bound exactly as for the universal exterior factor.

At weight `−h` in the graded cover, a kernel coefficient of degree `p` tests `Q^(h+p)P_m` followed by the bar shift `h+p`. For `p=0,1` its upper bound is `4+2(h+p)`. For `p=2` its upper bound is `2+2(h+2)` by the preceding vanishing at `r=m+h+2`. Thus the connecting group of total degree `7+2h` is zero. At the same weight and total degree `6+2h`, the old regular target receives the top group `Ext_Γ⁴(P_(m+h+1),Je_i)` from the degree-one ideal, with its `h+1` returns. With `Γe_i` the bound is `4+2h`. The top group is

    (N_(m+h+1) ⊗_Γ J)e_i ≅ N_(m+h)e_i

by the ordinary lower; it has dimension `(m+h+1)v_i`. The highest-shift term above contributes exactly this group because all lower terms have a strictly smaller upper bound. The projection from the graded cover onto that old group is onto. It factors through `Ae_i`, and extension–restriction adjunction identifies its ungraded Ext with the corresponding group over `A` on inflated targets. This proves the claimed lower bound.

## A second 400-dimensional algebra

Take the right two-vertex module `M` at 4 and 3, with `s₃=1`, every exterior letter zero and one-dimensional nonzero spaces. It detects every exterior point: in the five-term exterior-point resolution the two consecutive surviving spaces are joined by zero. On the other hand `N_r⊗ᴸ_Γ DM=0` for every `r`, since its two surviving consecutive coefficient spaces in the Lie projective resolution are joined by the identity. The projective dual of `P_r` and field duality now give `M⊗ᴸ_ΓP_r=0` for every `r`.

Set `L=V=J⊗_ΓJ⊗_ΓDM`. Here `V` is nonzero of dimension 32. For the calculation apply the [two-term bimodule presentation on the s-intervals](../../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md). In that note's original left-module convention a left s-interval `T_j` at `j−1,j` has `QT_j` in degree zero for `j≤3`, an extension of two copies each of `T_j` and `T_(j+1)`. Under path reversal with vertex reflection, `DM` in the present left traversal convention corresponds to `T₁`; the change `s↦2t−s` only changes the sign of its nonzero map. Consequently `Q²DM` is an ordinary module filtered by four copies of the reflected `T₁`, eight copies of the reflected `T₂`, and four copies of the reflected `T₃`. Its vector in traversal order is `(0,4,12,12,4)`. In particular it equals `V`. Its successive s-interval factors are all acyclic for `N_r⊗ᴸ_Γ−`, again by the coefficient identity.

In `A=R⊕(V⊗M)` correct the original multiplication on `(J,J)` by the universal map of `1_V`. Its value is genuinely nonzero and every Hochschild coboundary vanishes on `(J,J)`. This gives an ordinary connected algebra of dimension `336+32·2=400`, with two old return arrows having a nonzero product. Its right lower modules still have `pd_A N_r=4+2r`: every right old lowering iterate tensors to zero with `V`, so the square-zero comparison preserves their Tor against all residue simples. The growing Ext bound with `m=0` proves that all five right primitive injectives have infinite projective dimension. Thus both regular injective dimensions are infinite. This coefficient violates the common right-factor acyclicity assumption at every returning exterior point, so the moving Lie family supplies the regular obstruction here.
