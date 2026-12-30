# Marking the common penultimate module preserves regular finiteness on each side

Date: 2026-12-04T21:27:17+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent using the established rational penultimate module

Let R be the rational 336-dimensional algebra. Use right R-modules, let W be the common indecomposable penultimate summand, and write 0→τW→E→W→0 for its almost split sequence. Let G be any finite generator that contains I₀,I₁,τW,E in add G and omits W. Put B=End_R(G) and C=End_R(G⊕W). For each side separately, the regular injective dimension is finite over B if and only if it is finite over C. A genuine Gorenstein-symmetry failure cannot first appear in the passage between these algebras. An infinite-depth pd-one witness over B would force the specific simple right C-module at W to have projective dimension two and infinite injective dimension.

The [penultimate-module calculation](2026-12-04-210011-a-fixed-penultimate-module-and-the-injectives-at-its-almost-split-sequences.md) gives the projective presentation of W and its recurring summand in the ordinary lowering resolutions.

## Exact tests for deleting a self-orthogonal simple

Let C be a basic finite-dimensional algebra over any field. Let f be primitive, let e=1−f≠0 and B=eCe, and put N=fCe as a right B-module and L=eCf as a left B-module. Assume the simple right C-module S at f has finite projective dimension and Extⁱ_C(S,S)=0 for all i>0. Then

    id(_C C)<∞   ⇔   id(_B B)<∞ and id(_B L)<∞,
    id(C_C)<∞   ⇔   id(B_B)<∞ and pd(_B L)<∞.                  (1)

In particular, a failure over C descends to a failure with the same finite side over B. Indeed over an algebra of finite left regular dimension, all left projectives have finite injective dimension, so finite projective dimension implies finite injective dimension. Over an algebra of finite right regular dimension all left injectives have finite projective dimension, so finite injective dimension implies finite projective dimension. If B is Gorenstein these two classes coincide. The two conditions in (1) then agree.

In a minimal right projective resolution of S the projective fC occurs only in degree zero. Multiplicities are detected by applying Hom_C(−,S), which kills the radical differentials. Thus in all positive degrees the projectives lie in add(eC). Restricting by X↦Xe gives a finite projective B-resolution of N. The same argument applies to the minimal left resolution of the simple DS, since vector-space duality preserves the vanishing of positive self-Ext. After restriction, all its terms from degree one onward are projectives over B and resolve L. The differentials between these terms remain radical, since the corner radical equals e(rad C)e, and no nonzero term is lost. Consequently DS has finite left C-projective dimension precisely when L has finite left B-projective dimension. If L≠0,

    pd(_C DS) = 1 + pd(_B L),                                   (2)

allowing infinity. If L=0 then DS is projective. These minimal-resolution facts are also the restriction calculation of Ingalls and Paquette, local source `references/items/arxiv/1405.5429v2/source/arxiv-source.tex`, lines 201–211, 345–351, applied on the indicated side. Their global-dimension comparison is at lines 411–429; our finite-dimensional proof of the restriction facts works with arbitrary residue division algebras. [Ingalls–Paquette, arXiv:1405.5429v2](https://arxiv.org/abs/1405.5429v2)

For any bounded finite right C-complex X, perfection over C is equivalent to perfection of Xe over B. One implication holds because Ce=B⊕N is perfect over B. Conversely, if Xe is perfect, the induced complex F(Xe)=(Xe)⊗ᴸ_B eC is perfect over C and has a natural map to X. The cone is bounded, and its restriction to e is zero because (eC)e=B. Every cohomology module of the cone is filtered by S. Since S is perfect, bounded truncations and finite filtrations make the cone perfect. The identical argument on the left applies when L, equivalently DS, has finite left projective dimension.

Right C-injectives restrict to the ordinary right B-injectives at retained labels and to DL at the omitted label. The criterion on right complexes therefore gives the first line of (1). Suppose next that id(C_C)<∞. The simple S has finite right projective dimension, so it also has finite right injective dimension by its finite projective resolution. Thus DS has finite left projective dimension and (2) gives finite pd of L. Restricting left projective resolutions of the left C-injectives now gives finite projective dimension of every left B-injective. Conversely suppose id(B_B)<∞ and pd(_B L)<∞. We may use the perfection test on left complexes. The left C-injectives restrict to the left B-injectives and DN. The latter has finite injective dimension since N has finite projective dimension, and consequently finite left projective dimension since id(B_B)<∞. This proves the second line.

The previously established [one-vertex perfect-column descent](../../gorenstein-symmetry-proof/notes/2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md) gives the asymmetric descent implication once N is known perfect. Formula (1) adds the converses characterizing finiteness on each individual side.

## The W vertex

We may pass to a basic representative of add(G⊕W). Write H_C(Y)=Hom_R(G⊕W,Y). The right simple at W has a minimal resolution

    0 → H_C(τW) → H_C(E) → H_C(W) → S → 0.

The right almost split map provides the radical of the represented projective and its kernel is represented because the functor is left exact. The maps are radical on the marked category. The marks W and τW are nonisomorphic by their dimension vectors, and W is not a summand of E since a noninvertible endomorphism of an indecomposable finite-length module is never irreducible (factor it through its image). Thus S has positive self-Ext zero and projective dimension exactly two. The omitted primitive is not a node: the epimorphism E→W and the old monomorphism W→P₂ give a nonzero product of radical maps through it.

Here N=Hom_R(G,W) has projective dimension one. Write H(Y)=Hom_R(G,Y). From the old minimal presentation 0→P₀→P₁→W→0, field duality and the Nakayama adjunction give

    0 → H(τW) → H(I₀) → H(I₁) → D Hom_R(W,G) → 0.

Indeed Hom_R(−,G) applied to the presentation is left exact and D Hom_R(P,G)=Hom_R(G,νP) for each old projective P. The first kernel is represented by ker(νP₀→νP₁)=τW. Each of τW,I₀,I₁ is marked, so id of the left B-module L=Hom_R(W,G) is at most two. Now (1) gives the stated equivalence for the left regular sides. If id(B_B)<∞, L has finite left projective dimension since it already has finite left injective dimension. The right regular equivalence follows as well.

## Exactly which opposite module must fail

In B, dualize the projective presentation of N obtained from the almost split sequence. Its transpose is the simple left module Q at τW, since the left almost split map τW→E accounts for all radical maps from this mark. We have the ordinary minimal beginning of the left resolution

    0 → L → Hom_R(E,G) → Hom_R(τW,G) → Q → 0.                 (3)

The left map is induced by E→W. Right minimality of the incoming map and left almost splitness give the projective cover and the radical differential. The kernel L is nonzero since W embeds in an old projective. Its inclusion into Hom_R(E,G) has image in the radical: the maps E→W→G, componentwise on indecomposable summands, are radical since E→W is radical. Thus (3) is minimal and pd(_B Q)=2+pd(_B L). Combining with (2) gives

    pd(_B Tr N) = 1 + id(S_C).                                  (4)

For a finite right module N, stable transpose takes Ω to the left adjoint Σ of Ω on the opposite stable module category. If N is a stable summand of an h-th syzygy, Tr N is a summand of an object of the form ΣʰY. By adjunction the identity of Tr N then factors through the counit ΣʰΩʰTr N→Tr N: factor the split epimorphism ΣʰY→Tr N through this counit and precompose with its section. Consequently finite pd(_B Tr N)=t precludes membership in add Ωᵗ for a nonprojective N, since ΩᵗTr N is zero stably. By (4), arbitrary syzygy depth for N forces infinite injective dimension of the explicitly known right simple S of projective dimension two in C. [Stable syzygy and transpose](../../gorenstein-symmetry-proof/notes/2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md)

There is an exact cutoff that holds for all further markings in a finite enlargement of this family. Append the two terms E′ and τ⁻¹W of the almost split sequence starting at W. It exists because W embeds into a projective without splitting and hence is not injective. Neither new term has W as a summand. This follows from irreducibility for E′ and from τW≄W for τ⁻¹W. Keep W omitted. Left almost splitness gives

    0 → Hom_R(τ⁻¹W,G) → Hom_R(E′,G) → L → 0.

This is a minimal projective presentation with nonzero projective kernel. Surjectivity follows because W is omitted. Radicality follows from the maps in the almost split sequence. Thus pd(_B L)=1, pd(_B Tr N)=3 and N cannot be a stable summand of any third syzygy. It is a second syzygy by the copresentation 0→W→I₀⁸→I₁³⁰ (or by W→E′→τ⁻¹W), and pd N=1. For every further finite marking excluding W the depth is therefore exactly two. In particular the left regular dimension of every algebra in this enlarged family is at least three since the finite left module Tr N has projective dimension three.

## Finite-global-dimension completions

Every prescribed finite marking G as above has a further marking G′ still omitting W for which End_R(G′) has finite global dimension. One may first append the outgoing almost split mesh if exact depth two is desired. Run Ringel's refinement of Iyama's construction from the prescribed module X=G, taking X₁=X and Xᵢ₊₁ to be the sum of the images of radical endomorphisms of Xᵢ. The direct sum A₀ of its nonzero terms has endomorphism ring Γ of global dimension at most length(X). Ringel treats left modules with the opposite convention on composition; applying his result to the opposite of the old algebra and using equality of left and right global dimension gives the assertion in our conventions. [Ringel, Theorem 5, arXiv:0912.5001v1, local TeX lines 159–169 and 422–435](https://arxiv.org/abs/0912.5001v1)

Delete every W summand from A₀. If there is none, take A₀ itself. Otherwise the only extra projective of Γ restricts to copies of Hom_R(G′,W), of projective dimension one over End_R(G′) by the retained almost split pair. Every right module Y over the remaining corner eΓe is the restriction of the finite module Y⊗_(eΓe)eΓ. A finite Γ-projective resolution restricts to an exact resolution by modules of projective dimension at most one. Thus gldim End_R(G′)≤length(X)+1. In particular, starting from the first marked sum in the 336-dimensional construction one gets a definite algebra by this recipe, of global dimension between 3 and 679. Its old generator has length 336+91+130+48+73=678 since the old algebra is split basic. For the lower bound, a stable second-syzygy summand of projective dimension one has nonzero first regular Ext. Over a ring of global dimension at most two this is impossible by dimension shifting from a second syzygy. These finite-dimensional completions cannot retain N at unbounded depth.

## A defect in the actual old lowering tails

The old lowering tails do not transfer literally even before a finite-global-dimension completion. Put pₘ=4+2m and Yₘ=Ω^(pₘ−2)Nₘ. For every m≥2, testing its old projective cover P→Yₘ on E already misses at least m−1 independent maps. Indeed Hom_R(τW,R)=0 by the committed finite calculation. As Yₘ is torsionless, every map E→Yₘ factors uniquely through E→W, and the same is true with target P. Thus the cokernel after testing on E is the stable Hom_R(W,Yₘ). Auslander–Reiten duality identifies its dual with Ext¹_R(Yₘ,τW)=Ext^(pₘ−1)_R(Nₘ,τW).

Write aₘ for the latter dimension. The [established lowering triangle](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md) has middle term of projective length at most four and first term Nₘ₋₁⊕Nₘ₋₁[1]. In degree pₘ−1≥7 for m≥2, its long exact sequence therefore gives aₘ=aₘ₋₁+dim Ext^(pₘ₋₁)_R(Nₘ₋₁,τW). The top group is Ext¹_R(W,τW) by the actual penultimate decomposition. Its dimension is one by Auslander–Reiten duality and stable End_R(W)=k (stable transpose and the brick Tr W). Consequently aₘ=a₁+m−1≥m−1. This cokernel is the failure of exactness at the next projective after the first two terms of the transported coresolution beginning with W⊕P₀ᵐ. The test applies to every marking containing E. It does not decide the existence of other relative predecessors.

## Scope

The arbitrary marked-generator family therefore contains members with finite left regular dimension and members with infinite left regular dimension. Every known symmetric full cover C yields a symmetric B here, and finite-global-dimension completions cannot transport the all-depth witness. Existence of a different marking G with one finite regular side remains open; if the pd-one module N witnesses it at all depths, the full cover C has the same pattern, with a specified exceptional right simple of infinite injective dimension.
