# Delooping level after removing simples of finite projective dimension

Date: 2026-12-05T10:43:19+09:00
Agent: Codex /root
Status: proved/agent

Let A be a finite-dimensional algebra over any field and let e be a nonzero idempotent. Put C=eAe. Suppose that each simple **left** A-module killed by e has projective dimension at most q. The same bound holds for any finite left module killed by e, by a composition series. If the set of omitted simples is empty take q=0.

For a finite left module X, write dell(X) for the least d≥0 for which ΩᵈX is a retract of Ωᵈ⁺¹V in the stable category for some finite left V. The value is infinite if there is no such d. Put dell_left A=max dell(S) over the left simples. Then

    dell_A(X) ≤ q+1+dell_C(eX),
    Findim_right A ≤ dell_left A ≤ q+1+dell_left C.

Here Findim is the supremum of finite projective dimensions including infinitely generated modules. The corner needs no projectivity on either of its adjacent bimodules. In particular, in a failure of symmetry with finite left regular injective dimension, the corner on the labels of the left simples of infinite projective dimension has infinite left delooping level and infinite right regular injective dimension. It has at least two simple types and some left simple fails to embed in its regular module. Successively deleting left simples of finite projective dimension from this corner preserves infinite left delooping level at each step.

## Comparison of syzygies

Write T(Y)=Ae⊗_C Y for induction from left C-modules and ≃ for stable isomorphism of finite left modules. The kernel and cokernel of the evaluation T(eX)→X are killed by e. A map whose kernel and cokernel have projective dimension ≤q gives a stable isomorphism on s-th syzygies for s≥q+1. Indeed factor the map through its image and use the horseshoe lemma for each resulting short exact sequence. For a kernel K of projective dimension q the s-th horseshoe sequence has ΩˢK=0. For a cokernel K it has projective last term already in degree q and splits there. It follows that ΩˢT(eX)≃ΩˢX.

For 0→Y′→P→Y→0 with P left C-projective, T(Y′) maps onto the kernel of T(P)→T(Y), and the kernel of this second comparison is killed by e. Since T(P) is A-projective, the preceding argument gives ΩˢT(Y′)≃Ωˢ⁺¹T(Y). Iterating,

    ΩˢT(Ωʲ_C Y) ≃ Ωˢ⁺ʲ_A T(Y)      (s≥q+1, j≥0).

Induction is additive and sends projectives to projectives. It preserves retracts in the stable categories, as does syzygy. Apply ΩˢT to the stable retract defining d=dell_C(eX). The two comparisons give a stable retract of Ωˢ⁺ᵈ⁺¹_A T(V) onto Ωˢ⁺ᵈ_A X. This proves the first inequality with s=q+1. For a simple left A-module S, eS is zero or simple over C. Indeed every nonzero x in eS generates S over A and hence eS over C. Taking the maximum gives the bound on dell_left A. The comparison of syzygies is also the one used for [presentations from a corner](2026-12-05-100638-lifting-fixed-syzygy-presentations-from-a-corner-with-perfect-complementary-simples.md) on exchanging sides.

## The finitistic dimension and the remaining corner

For completeness take any right module N of finite projective dimension t. The last projective in a minimal resolution gives Torᵗᴬ(N,S)≠0 for some simple left S if t>0, also for infinitely generated N since A is artinian and projective covers exist. If d=dell(S)<t, this group is a retract of Torᵗ⁺¹ᴬ(N,V)=0 by dimension shifting in its second entry. This is Gélinas's finitistic-dimension bound, with right and left exchanged to match the choice of e. [Gélinas, §1](https://arxiv.org/abs/2004.04828v1)

If d=id(C_C)<∞, every finite left injective has C-projective dimension at most d. Embed any left C-module Y into an injective I, with cokernel Y′. Taking d syzygies by horseshoe gives an exact sequence from ΩᵈY through a projective to ΩᵈY′. Hence ΩᵈY is stably Ωᵈ⁺¹Y′, including d=0. Thus dell_left C≤d even under this one-sided hypothesis. Also, if each left C-simple embeds in C then dell_left C=0. This holds for every local finite-dimensional algebra because its unique simple occurs in its socle.

Now assume id(_A A)<∞ and id(A_A)=∞. The successive cosyzygies of A_A have finite unbounded right projective dimensions, since all right injectives are perfect and the minimal injective resolution does not terminate. [Regular cosyzygies](2026-12-05-085632-consecutive-terms-of-the-regular-resolution-supported-on-one-corner.md) Hence dell_left A is infinite. Removing any subset of the left simples of finite projective dimension leaves a corner of infinite left delooping level by the inequality. The corner is nonzero because otherwise A would have finite global dimension. Its right regular injective dimension must be infinite, and its left simples cannot all embed in it. The iteration uses only the inequality at the next deletion, so it makes no assumption on the left regular injective dimension of the intermediate corners.
