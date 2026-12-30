# Positive self-extensions from the two tails of a local resolution

Date: 2026-12-05T12:56:27+09:00
Agent: OpenAI Codex, lead, extending the ordinary-module assignment.
Status: proved/agent.

Let A be a finite-dimensional local algebra over a finite field k. Let X be a nonprojective indecomposable Gorenstein-projective A-module with minimal complete projective resolution P. Thus Xᵢ=ΩⁱX is defined for every integer i and is the image of Pᵢ→Pᵢ₋₁. Write tr(Xᵢ) for the sum of the images of A-module maps Xᵢ→A. The sums of these two-sided ideals for |i|≥N stabilize as N grows. Denote the resulting ideal by J.

If J³=0, then Extⁿ_A(X,X) is nonzero for infinitely many n>0. More generally the conclusion holds if J²Xᵢ=0 at arbitrarily negative indices i. This includes self-injective local algebras without a symmetry assumption. Even over an arbitrary field, the same argument through the Betti-ratio calculation shows that eventual self-Ext vanishing under this hypothesis forces constant Betti ranks on both tails.

## Moving the target in a complete resolution

Suppose Extⁿ_A(X,X)=0 for all n>N₀. All projectives in the complete resolution are nonzero and free. Write bⱼ for their ranks. Use the conventional stable category of finite Gorenstein-projective modules. Its syzygy is an autoequivalence, projectives are injective in its exact structure, and stable Hom from ΩⁿX to X computes ordinary Ext in positive degree. These assertions also follow directly by using the short exact syzygy sequences of the totally acyclic resolution. For the complete Hom complex with target Xᵢ one obtains

    Hʲ Hom_A(P,Xᵢ) = stableHom_A(Xⱼ,Xᵢ) = 0 whenever j−i>N₀.

In particular negative values of j are allowed when i is more negative. In the first equality the projectively factoring maps out of Xⱼ extend across its inclusion in Pⱼ₋₁ by Ext¹_A(Xⱼ₋₁,A)=0.

Fix B so that tr(Xⱼ)⊆J for |j|≥B. Every entry of the differential Pⱼ→Pⱼ₋₁ belongs to tr(Xⱼ), by applying the coordinate projections from the latter free module to A. Thus all differentials on both sufficiently far tails have entries in J. Also Xᵢ⊆JPᵢ₋₁ whenever |i|≥B, so J³=0 suffices for the asserted J²-annihilation. The ideal J lies in the radical: the syzygies have no projective summands and a map with image containing a unit would split off A.

For any of the chosen arbitrarily negative i, put Uᵢ=Xᵢ/JXᵢ and Vᵢ=JXᵢ. Both are annihilated by J. The first is nonzero by Nakayama's lemma. Applying Hom_A(P,−) to 0→Vᵢ→Xᵢ→Uᵢ→0 shows that

    bⱼ dimₖ Uᵢ = bⱼ₊₁ dimₖ Vᵢ

whenever j−i>N₀ and the differentials adjacent to degrees j and j+1 lie in the two tails. Indeed the corresponding two cohomology groups with target Xᵢ vanish, and on Uᵢ and Vᵢ the cochain differentials there are zero. Taking j large and positive shows Vᵢ≠0. Fix one positive j beyond the differential threshold and restrict to increasingly negative i. The displayed equality makes every ratio dimₖ Uᵢ / dimₖ Vᵢ equal to the same positive rational number c=bⱼ₊₁/bⱼ for these i.

Now take any sufficiently remote j of either sign. Choose an allowed i negative enough to have j−i>N₀. The very same equality forces bⱼ₊₁=c bⱼ. Positive integer ranks on the positive tail exclude c<1, and positive integer ranks on the negative tail exclude c>1. Thus c=1. Bounded positive Betti ranks bound the k-dimensions of the syzygies. Over a finite field two positive syzygies are isomorphic, because the algebra has only finitely many module structures in any bounded dimension. The resulting positive period in the stable category supplies a nonzero stable identity in every multiple of the period. This contradicts eventual self-Ext vanishing. The argument uses only positive self-Ext information; shifting the target arbitrarily far to the left supplies the estimates at negative indices.

## The one-sided condition for ordinary modules

Let M be a nonprojective indecomposable finite A-module with Extⁱ_A(M,A)=0 for every i>0 and with Extⁱ_A(M,M)=0 for all sufficiently large i. Use its ordinary minimal projective resolution and define J₊ as the stabilized sum of tr(ΩⁱM) for i≥N as N tends to infinity. If J₊³=0, then there are an integer c≥2 and an index m with bⱼ₊₁=c bⱼ at every j≥m. The same holds if even one nonzero late syzygy is annihilated by J₊².

All positive syzygies have no projective summands: a projection onto one would extend across the preceding projective by regular Ext vanishing, contrary to minimality. A finite positive projective dimension would force a nonzero top regular Ext, so every bⱼ is positive. Fix the indicated late syzygy Y=ΩⁱM. Its cohomology Extʲ_A(M,Y) vanishes for large j by dimension shifting in the target and the regular Ext hypothesis. The preceding computation with U=Y/J₊Y, V=J₊Y proves that bⱼ₊₁/bⱼ is the constant positive rational c=dimₖ U / dimₖ V on the entire sufficiently late tail. If c had a nontrivial denominator in lowest terms, its arbitrarily high powers could not multiply the fixed integer bₘ into integers. Hence c is a positive integer. If c=1, the finite-field argument repeats a syzygy. Syzygy is fully faithful on stable maps between modules in the left Ext-perpendicular of the regular module, by lifting across projective covers and Ext¹(−,A)=0. The ensuing periodic stable identity gives nonzero positive self-Ext of M in arbitrarily large degrees. This contradiction proves c≥2.

The [symmetric local case](2026-12-05-125014-a-cubic-two-sided-trace-obstruction-in-the-local-case.md) also detects arbitrary fixed targets with bounded complete cohomology. A separate theorem of Zhang and Zhou gives a uniform positive self-extension bound for split algebras with cube-zero algebra radical under regular Ext vanishing ([arXiv:2609.08679v1](https://arxiv.org/abs/2609.08679v1), source lines 141–151). The conditions above concern the trace of the resolution and can be imposed without a bound on the algebra radical.
