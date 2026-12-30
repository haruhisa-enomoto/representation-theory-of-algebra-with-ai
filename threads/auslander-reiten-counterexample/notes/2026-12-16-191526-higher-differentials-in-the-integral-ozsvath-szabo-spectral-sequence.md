# Higher differentials in the integral Ozsváth–Szabó universal coefficient spectral sequence

Date: 2026-12-16T19:15:26+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For every prime p there is a closed connected oriented three-manifold Y, with H₁(Y;ℤ)=ℤ^{8p} and c₁(s)=0, for which

    d_{2p+1} ≠ 0

in the Ozsváth–Szabó universal coefficient spectral sequence to HF^∞(Y,s), both **over ℤ and over 𝔽_p**. These are the ordinary fully twisted to untwisted coefficient spectral sequences, with the orientation system for which the fully twisted homology has trivial lattice action. Further, the untwisted HF^∞ and ordinary cup homology of this Y are nonisomorphic as Laurent modules with either choice of coefficient ring. One can use any Y with triple form the alternating matrix multiplication tensor below and any torsion spinᶜ structure.

This concerns a conjecture and a conflicting mod-two assertion in the literature. The proof below is an agent argument awaiting independent review. It relies on the precise chain inputs given in [the surgery argument](2026-12-16-191408-the-fully-twisted-infinity-complex-as-a-lattice-action.md). It does not rely on a filtered version of HF=HM or even on an isomorphism of the Heegaard and monopole groups.

## 1. The actual filtration

Put L=H¹(Y;ℤ), S=ℤ[L], R=ℤ[U,U⁻¹], u=U⁻¹ and a∈Λ³L* equal to the triple form. Give U degree −2 and L degree one in the exterior homological complex. Let C be the fully twisted infinity complex. The spectral sequence in question arises by taking a resolution of the augmentation ℤ over S, tensoring with C and filtering by resolution degree. Its E² page is

    Tor_i^S(ℤ,H_*(C)) = ΛⁱL ⊗ R.

See [Ozsváth and Szabó, On the Floer homology of plumbed three-manifolds](https://arxiv.org/abs/math/0203265v2), `references/items/arxiv/math-0203265v2/source/2003-5.tex` lines 2502–2511 and 2613–2646, and [Holomorphic triangles and invariants for smooth four-manifolds](https://arxiv.org/abs/math/0110169v2), `references/items/arxiv/math-0110169v2/source/floerpre.tex` lines 1213–1226. In keeping track of duals we use the group of the group ring in degree one of Tor. This is H¹, as in the conjecture. An expression with H₁ modulo torsion instead in the second source is abstractly of the same rank. Here H₁ modulo torsion acts by contractions.

By [the lattice calculation for C](2026-12-16-191408-the-fully-twisted-infinity-complex-as-a-lattice-action.md) and [the filtered normal form](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md#2-the-filtration), the spectral sequence from the Tor page is isomorphic, up to the uniform sign convention, to the one on

    Λ*L ⊗ R,        D = Σ_{j≥1} uʲ ι_{a^{∘j}},                                (1)

filtered by exterior length ≤i. The superscript denotes the insertion powers of [Lin and Miller Eismeier](https://arxiv.org/abs/2108.00984v3), explicitly the signed sums over incidence trees in [the tensor formula](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md#4-trees-and-addition). The sign convention in (1) allows replacing u by −u, a scalar automorphism of the Laurent ring. Indeed reversal of a word of 2j+1 contractions contributes (−1)^j, and the possible sign on the lattice parameter likewise has j-th power on that summand. The substitution does not change page nonvanishing or the isomorphism type of the resulting relatively graded Laurent groups. On groups, each parity is the Laurent extension of one coefficient group, so twisting the Laurent action in this way gives an isomorphic module.

For clarity, the key comparison in the filtered normal form has one set η of exterior variables in the resolution of the augmentation and another set θ in the normal form of C. It substitutes θ−η into (1), using the contraction order of that note. The linear Koszul parts of the two differentials cancel under that substitution. The leading η term in each word is the corresponding word times a homology generator of C, up to sign. This is what preserves the resolution filtration from its first cohomology page. The fully twisted homology lines and comparisons also reduce to every coefficient field by freeness over ℤ as in that note. In particular we have the same description of the universal coefficient spectral sequence taken over the group ring of the field.

In (1) the first possible differential is d₃ given by contraction by the triple cup product, with the indicated convention for u. Its homology is ordinary cup homology. All higher terms have definite larger filtration drop. The full homology is extended cup homology.

## 2. A nonzero higher differential

Use

    a=tr(ABC) ∈ Λ³L*,       A of size 2×2, B of size 2×(2p−1), C of size (2p−1)×2,

with the entries as distinct basis letters of L*. Here C inside the trace denotes a matrix, independent of the notation for the chain complex. Realize a as in [§5 of the surgery argument](2026-12-16-191408-the-fully-twisted-infinity-complex-as-a-lattice-action.md#5-realizing-and-transporting-the-form).

Choose an integral volume functional on Λ^b L*, b=8p. Exterior length h in ΛL* corresponds, by pairing complementary words to volume, to length b−h in ΛL. Under this identification the contraction in (1) becomes multiplication by a^{∘j}, with a possible sign depending on the parity of h and a sign change of u as above. The sign depending on the input parity is the same for all odd multipliers and changes no cycles, boundaries or vanishing of differentials. This is an identification of filtered groups with differentials up to units by degree. In particular no dualization of torsion groups on later pages is involved.

Apply [the trace computation](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md). Over ℤ localized at p and over 𝔽_p the page at 2p+1 is the ordinary cup page. On the multiplication side its differential is, up to sign and the unit uᵖ, induced by

    D_p(a) = Σ_v v γ_p(∂_v a),

where γ_p is the integral exterior divided power, ∂_v removes the letter v with exterior signs, and the sum is over the basis. The proof gives a cycle of exterior length 2p+1 with a nonzero image. Namely, in a top exterior component the test reduces to γ_p(Σ_{i=1}^{2p−1} aᵢ bᵢ) modulo the ideal of Σ_i aᵢ bᵢ, with a further single letter. Every (p−1)-subset admits p enlargements by one pair, whereas the total number of p-subsets is 1 modulo p. This detects the nonzero class. The p-local differential is killed by p. Returning to the contraction convention gives nonzero d_{2p+1} from length 6p−1 to length 4p−2. Localization is exact on every page, so the integral d_{2p+1} is nonzero. We do not assert that other primes have trivial earlier pages in the integral calculation.

Over 𝔽_p a nonzero differential strictly decreases the sum of the two parity dimensions (one degree per parity by U-periodicity). This proves nonisomorphism to ordinary cup homology over the field. The integral nonisomorphism follows by the universal coefficient argument in [the fourteen-plane example](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md#6-consequences-for-homology) applied to the free complexes (1) and its cubic part. Integral noncollapse here follows from the filtered comparison itself. A difference in the integral abutment alone could in principle have come from extensions.

## 3. Consequences and source boundaries

* This contradicts the **collapse** assertion of [Ozsváth and Szabó, Conjecture 4.10](https://arxiv.org/abs/math/0203265v2), with the source location in §1. The formula for d₃ holds up to sign. It also contradicts the corresponding collapse and group isomorphism conjectures in [Faulkner Valiente and Miller Eismeier](https://arxiv.org/abs/2507.00844v1), `references/items/arxiv/2507.00844v1/source/introduction.tex` lines 49–65.
* For p=2 the example has b₁=16. The [finite incidence certificate](../../../results/auslander-reiten-counterexample/matrix_trace_cup_f2.md) gives parity dimension sums 10,820 for ordinary cup homology and 10,804 for the full differential. This contradicts the assertion in [Lidman, Heegaard Floer Homology and Triple Cup Products](https://arxiv.org/abs/1011.4277v1), `references/items/arxiv/1011.4277v1/source/hfinfinitycomplete.tex` lines 49–64. [The filtration issue](2026-12-16-185301-the-two-filtrations-and-the-mod-two-cup-comparison.md) concerns a particular step of that version's proof. The numerical check computes the two exterior complexes, without computing holomorphic curves. Neither the certificate nor the diagnosis of the proof is needed for the mathematical nonvanishing.
* The comparison in [the monopole note](2026-12-16-183822-from-the-periodic-sphere-to-monopole-floer-homology-and-the-integral-cup-question.md) gives a separate route to the **groups**, via Lin–Miller Eismeier and Kutluhan–Lee–Taubes. It can use the same trace example in place of the affine planes. Conversely (1) identifies the Heegaard sequence without transferring a filtration through those comparisons. The warning there that the earlier comparison alone does not settle the integral spectral sequence remains applicable to that route.

All the obstructions arise from the same distinction as in the [polynomial torus calculation](2026-12-16-190036-the-torus-fibre-calculation-before-inverting-the-loop.md). Restriction of the lattice action uses ordinary exterior pullback in the additive parameter. Computing its homology uses the other coordinate A of that parameter, and in that coordinate a pure cubic need not stay cubic.
