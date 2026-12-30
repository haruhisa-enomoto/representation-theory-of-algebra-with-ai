# Lifting fixed syzygy presentations from a corner with perfect complementary simples

Date: 2026-12-05T10:06:38+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional basic algebra over any field, e a sum of primitive idempotents, and C=eAe. Suppose every simple right A-module S satisfying Se=0 has projective dimension at most q. By a composition series, pd_A U≤q for every finite right module with Ue=0. The complementary set of simples may be empty, in which case take q=0. If e=0 the hypothesis gives finite global dimension, so assume e≠0.

Say that the n-th syzygies have fixed presentations of length m if there is a finite module V such that each ΩⁿX has an exact resolution of length m by members of add V. Length zero means syzygy-finiteness, and length one is the n-Igusa–Todorov property. The module V may include the regular module. If right C-modules have such presentations, so do right A-modules, in syzygy degree n+q+1, with the same length m. For m=0 or 1 the analogous transfer for left modules holds under exactly the same hypothesis on the complementary **right** simples. In particular, if C has the Igusa–Todorov property on either side then A satisfies Gorenstein symmetry in both orientations.

## Presentations of right modules

For a right C-module V put T(V)=V⊗_C eA. Evaluation T(Xe)→X induces an isomorphism after applying (−)e. Both its kernel and cokernel therefore have projective dimension at most q. Write ≃ for isomorphism up to finite projective summands. A map whose kernel and cokernel have projective dimension at most q gives Ωᵏ of its source and target stably isomorphic for k≥q+1. To see this, factor through the image and apply projective resolutions to the two short exact sequences. For a short exact sequence 0→U→M→W→0, horseshoe gives 0→ΩᵏU→ΩᵏM⊕P→ΩᵏW→0 for a projective P, and a projective last term splits off. In particular ΩᵏX≃ΩᵏT(Xe).

Suppose 0→U→V→W→0 is exact over C. There is an exact sequence

    0 → L → T(V) → T(W) → 0,

where T(U)→L is onto and its kernel is killed by e. Consequently ΩᵏL≃ΩᵏT(U) for k≥q+1. If V is C-projective, T(V) is A-projective, giving Ωᵏ⁺¹T(W)≃ΩᵏT(U). Iteration gives

    Ωᵏ⁺ⁿ X ≃ Ωᵏ T(Ωⁿ_C(Xe))       (k≥q+1).

For arbitrary V, horseshoe applied to the displayed short exact sequence gives a presentation of ΩᵏT(W) with middle term in add(ΩᵏT(V)⊕A) and kernel stably isomorphic to ΩᵏT(U). Apply this statement to the short exact sequences in a fixed length-m presentation of Ωⁿ_C(Xe) and splice. At each splice an isomorphism up to projectives can be made an actual one by adding a split sequence of projectives. A projective summand in the final target can then be split off its preimage. Thus all terms in the resulting resolution of Ωᵏ⁺ⁿ X belong to add(ΩᵏT(V₀)⊕A), where V₀ is the chosen C-module generating the presentation terms. This proves the right assertion at k=q+1, including m=0.

## Presentations of left modules

Choose a minimal left A-projective resolution P of any X and write Z_j=ΩʲX. For j>q each P_j belongs to add(Ae), since a summand at an omitted vertex would give nonzero Torⱼᴬ(S,X) for its corresponding right simple S. Set i=n+q+1. Applying e to the resolution makes eZ_i an n-th C-syzygy up to a projective summand: all the terms with indices from i−n onward are sent to C-projectives. In particular the terms with indices i,i+1,i+2 give

    Ae⊗_C eZ_i ≅ Z_i,            Tor₁ᶜ(Ae,eZ_i)=0.

Indeed induction restores these three original A-projectives and their maps, so that the presentation and its first homology agree with those over A. This argument applies to every X. An additive-generator assertion for eZ_i therefore induces the corresponding assertion for Z_i. An exact length-one presentation for eZ_i also induces an exact presentation of Z_i, by the displayed Tor vanishing. This proves the left assertion for m=0,1.

A one-sided Igusa–Todorov property suffices for both orientations of Gorenstein symmetry. On that side it bounds the finite projective dimensions by the Igusa–Todorov inequality. If instead it is the side of the high projective resolution of the dual regular module, its presentations give a uniform bound on the finite injective dimensions of those syzygies, by dualizing and rotating the presentations. In a failure the latter dimensions grow at least as the syzygy index. [The regular syzygy argument](2026-12-05-085632-consecutive-terms-of-the-regular-resolution-supported-on-one-corner.md)

## Radical quotients

If A/(rad A)ˢ has finite right projective dimension, take e to be the sum of the labels of all right simples of infinite projective dimension. The [radical-power support calculation](2026-12-05-094820-support-of-a-radical-power-after-two-consecutive-tor-zeros.md) gives (rad A)ˢe=0, hence (rad C)ˢ=0. For s=2 the first syzygies over C are semisimple on both sides, so A is syzygy-finite on both sides. For s=3 those syzygies have two radical layers. Their projective covers over C/(rad C)² have semisimple kernels, so A is Igusa–Todorov on both sides. In particular its two little finitistic dimensions are finite. These conclusions also hold with left in place of right in the initial assumption.

Huard, Lanzilotta and Mendoza bound the finitistic dimension using three layers supported on simples of infinite projective dimension (v2, §§3–4, especially the theorem at the end of §4). Yang, Ma and Liu study Igusa–Todorov distance under recollement. Their idempotent corollary assumes that eA is projective on the left over eAe (v2, source lines 300–319 and 1065–1081). Here bounded projective dimension of modules killed by e absorbs the kernels of induction after q+1 syzygies. [Huard–Lanzilotta–Mendoza](https://arxiv.org/abs/0709.4253v2) · [Yang–Ma–Liu](https://arxiv.org/abs/2601.12702v2)
