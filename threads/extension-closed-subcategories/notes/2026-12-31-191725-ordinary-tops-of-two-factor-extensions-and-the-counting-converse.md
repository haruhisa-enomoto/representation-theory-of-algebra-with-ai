# Ordinary tops of two-factor extensions and the Jordan–Hölder counting converse

Date: 2026-12-31T19:17:25+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent for a finite sufficient criterion and necessary obstructions. The unrestricted converse remains open. No independent audit or owner check.
Question: infinite-exact-counting-converse

Serves: the count implication with a projective generator in arbitrary representation type. Comparing competing last quotients of a syzygy should either force their kernels to have the same multiplicities or identify a concrete defect on the given intrinsic simples.

## A finite test

Let E be a Hom-finite Krull–Schmidt exact k-category with a basic finite projective generator P, and assume equality of the numbers of intrinsic simple and indecomposable projective types. Use the [resolving realization and first-syzygy theorem](2026-12-02-213839-simple-counts-first-syzygies-and-the-radical-cube.md). Thus E is realized as a resolving subcategory C of finite left modules over Γ=End(P)ᵒᵖ. Write J=rad Γ. The intrinsic simples Δᵢ have pairwise distinct simple ordinary tops Tᵢ, exhausting the ordinary simples. Put πᵢ:Δᵢ→Tᵢ.

**Theorem.** The count hypothesis implies Jordan–Hölder provided both of the following conditions hold.

1. End(Δᵢ)→End(Tᵢ) is onto for each i. This holds in particular for split Γ.
2. Every nonsplit extension of one intrinsic simple by another, possibly the same one, has simple ordinary top.

Condition 2 is the finite list of injectivity tests

    Ext¹(Δⱼ,Δᵢ) → Ext¹(Δⱼ,Tᵢ)                              (1)

induced by πᵢ, for all ordered pairs. In fact pushing an extension out to Tᵢ gives a split extension exactly when πᵢ extends to a map from its middle to Tᵢ. This happens precisely when the copy of Δᵢ contributes a nonzero summand to the ordinary top of the middle, making its top have length two. Here and throughout, extensions between C-objects are ordinary module extensions by extension closure.

## What goes wrong in a minimal counterexample

Suppose Jordan–Hölder fails. By the first-syzygy theorem choose a minimal first syzygy K of least ordinary length among such syzygies with a failure, and write

    0 → K → R → X → 0,        R projective, K⊆JR, X∈C.

Choose two series with different multiplicities and last epimorphisms f:K→Δᵢ and g:K→Δⱼ. Every proper kernel H of a surjection from K to a nonzero object of C is again such a syzygy and has Jordan–Hölder. Indeed H∈C by resolving closure, H⊆JR and R/H is an extension of X by K/H.

The combined map (f,g) cannot be onto. Otherwise its kernel belongs to C by resolving closure, and series through this common kernel show that the two multiplicity vectors coincide, since ker f and ker g have Jordan–Hölder. The same comparison applies to either map against any other epimorphism onto an intrinsic simple with independent map on tops. By Nakayama's lemma it follows that i=j and πᵢf and πᵢg differ by an automorphism of Tᵢ. Moreover all last epimorphisms have this same index and the same top map up to an automorphism. Otherwise a third epimorphism would compare independently with both.

Assume now condition 1 at this i. Every lift of a top automorphism is invertible by Nakayama's lemma. After adjusting g by an automorphism of Δᵢ we have

    u=g−f: K → JΔᵢ.

**The composite of u with the inclusion JΔᵢ→Δᵢ cannot extend to R.** In fact such an extension w:R→Δᵢ would identify the modules R/ker f and R/ker g. To see this, let e_g:Δᵢ→R/ker g be the inclusion induced by g. The map

    R → R/ker g,      r ↦ r+ker g − e_g w(r)

restricts on K to e_g f. It induces the identity on the quotient X and on the submodule identified with Δᵢ. Thus it induces an isomorphism from R/ker f onto R/ker g. Both quotient maps from R are projective covers because their kernels lie in JR. Uniqueness of projective covers now identifies ker f with ker g. Their series are unique in multiplicity by the choice of K, a contradiction.

Consequently the class obtained by pushing the syzygy sequence out along u and then into Δᵢ is nonzero in Ext¹(X,Δᵢ), but is killed by pushout along πᵢ. In particular Δᵢ is not ordinary simple. The argument controls the last label in the discrepant series, which need not itself have different multiplicities.

## Descent to two intrinsic simples

Fix this i. For a finite module Y consider the pair of conditions

    Hom(Y,πᵢ) onto,      Ext¹(Y,πᵢ) injective.              (2)

Together they are preserved by extensions. For 0→L→Y→N→0, apply the two Hom–Ext sequences with targets Δᵢ and Tᵢ. To lift a map Y→Tᵢ, first lift its restriction to L. The obstruction to extending the lift dies under Ext¹(N,πᵢ) and hence vanishes. Correct the difference on N by Hom(N,πᵢ). For injectivity, a class killed by πᵢ vanishes on L and comes from a class on N. The image of that class on N with target Tᵢ is the boundary of a map L→Tᵢ. Lift that map and subtract its boundary. Injectivity on N then proves vanishing on Y.

For every intrinsic simple Δⱼ the Hom condition follows from distinct tops and condition 1 at i. If (1) were injective for every Δⱼ occurring in one fixed series of X, extension propagation would give (2) for X. This contradicts the nonzero class above. Thus **each** intrinsic series of X must contain some Δⱼ admitting a nonsplit extension by this Δᵢ whose ordinary top has length two. This proves the theorem and the stated local restriction on a failure.

Equivalently, under condition 1, condition 2 says that every map from an object of C to any Tᵢ lifts along πᵢ. One direction is (2). Conversely apply this lifting to a map on a two-factor extension restricting to πᵢ. The lifted restriction is invertible and splits off the intrinsic subobject.

## Comparison and scope

The local catalog and a short public check on the projective/simple count and Jordan–Hölder located [Enomoto's Grothendieck-monoid criterion](https://arxiv.org/abs/1908.05446v3) and the earlier [source and scope comparison](2026-11-10-001746-infinite-type-counting-converse-and-cartan-obstruction.md). We use the [minimum-quotient argument](../../resolving-pic/notes/2026-10-21-035159-jordan-holder-counting-and-minimum-quotients.md) and the first-syzygy reduction as previously recorded. The extension propagation is also the lifting property used in the [simple-family criterion](2026-12-31-190538-recognizing-intrinsic-simple-families-by-lifting.md). No novelty claim is made.

Condition 2 is sufficient. A nonsplit two-factor object with top of length two need not itself violate Jordan–Hölder. In fact the earlier two-factor theorem rules out any such direct failure. What remains is whether a radical-valued difference u with the necessary nonzero extension class can produce different multiplicities in the two kernels.
