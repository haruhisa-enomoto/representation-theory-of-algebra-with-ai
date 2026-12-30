# What the two filtrations can say about the mod-two cup claim

Date: 2026-12-16T18:53:01+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [matrix trace example](2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md) has d₅≠0 for the explicit extended cup differential at p=2. The [binary incidence calculation](../../../results/auslander-reiten-counterexample/matrix_trace_cup_f2.md) gives the parity dimension sums

    ordinary cup     10,820              extended cup     10,804.

The example therefore exposes an inconsistency between statements in the literature. Here we separate the proved algebra, the implications of the Floer comparisons, and a problem with a filtered-complex argument. We make no assertion that the three-manifold Floer chain groups were independently computed.

## 1. The discrepancy

Take a three-manifold with this form and free first homology by [the torus realization](2026-12-16-183822-from-the-periodic-sphere-to-monopole-floer-homology-and-the-integral-cup-question.md#2-realization-with-free-first-homology). Use its spinᶜ structure with zero first Chern class. The following assertions cannot all hold.

1. Integral bar monopole Floer homology is the extended cup homology as in [Lin and Miller Eismeier](https://arxiv.org/abs/2108.00984v3), TeX `introduction.tex` lines 40–57.
2. Integral HF^∞ identifies with that bar group as in the main theorem of [Kutluhan, Lee and Taubes](https://arxiv.org/abs/1007.1979v5) and sequels, TeX `arxiv-source.tex` lines 128–149, with the conventions of assertion 1.
3. HF^∞ over 𝔽₂ is ordinary cup homology over 𝔽₂ as in [Tye Lidman, Heegaard Floer Homology and Triple Cup Products](https://arxiv.org/abs/1011.4277v1), `hfinfinitycomplete.tex` lines 49–64, theorem labelled maintheorem.

Indeed the first two imply the smaller dimension over 𝔽₂ by the universal coefficient sequences, using the free integral complexes. The third implies the larger one. The parity comparison requires no agreement of filtrations or of absolute degree conventions. In particular the mod-two agreement taken as a premise in `introduction.tex` line 60 of the first source fails for the stated algebraic complexes. The analogous implication for odd primes uses only the first two statements, as in the [comparison note](2026-12-16-183822-from-the-periodic-sphere-to-monopole-floer-homology-and-the-integral-cup-question.md#3-which-claims-fail). The algebraic nonvanishing over every prime is independent of which topological statements one uses.

## 2. Where an extra argument is needed

In the arXiv version of the third source, inspect `references/items/arxiv/1011.4277v1/source/hfinfinitycomplete.tex`, especially lines 781–792, 805–835 and 841–878. The proof following the lemma at lines 816–818 considers the two sides of a mapping cone, denoted 0* and 1* in the paper. The original filtration has a page with differential d₃. A part d₃ᴷ crosses from one side to the other. By induction the original total sequence is assumed to have collapsed after this differential. There is also a filtration of length one separating the two sides.

One can filter the **page complex** by the two sides. Its differential across the sides on the resulting homologies is induced by d₃ᴷ. One can instead filter the **original complex** by those sides. Its map on side homologies is induced by the entire crossing. The argument identifies the two maps. Collapse for the first filtration provides no such identification for the second. There can be terms of larger drop in the first filtration still crossing just once in the second. Even if collapse gives the right rank on each of two separate crossings, one needs compatible identifications to compute the rank after combining them.

## 3. A filtered example with both leading contractions distinct

Here is an elementary counterexample to that inference from filtered complexes. Work over 𝔽₂ and dualize contractions to exterior multiplications. Periodic variables may be reinserted by exterior degree. Take

    V=Λ(x,y,z,r,s,t),              R=r s t,

with one copy of V on each side and zero side differentials. Give the target side an extra one in the exterior filtration, so a crossing by multiplication of degree two has filtration increase three. On each of two copies of the setup use the identity for the positive map and 1+Fᵢ for the negative map, with

    D₁=xy,          D₂=xz,         F₁=(x+R)y,          F₂=xz

denoting multiplication. The negative maps are commuting involutions, and the positive ones already agree. The total crossing on the i-th cone is Fᵢ. In the exterior filtration both cones have leading map Dᵢ as specified. Both collapse after the leading differential. In fact the substitution x↦x+R is a filtered algebra automorphism acting trivially on associated graded, conjugating D₁ to F₁. The other cone needs no change.

With the common identification of the two sides the crossing of the combined maps in the final calculation of that source is

    1 + (1+F₁)(1+F₂)⁻¹ = (F₁+F₂)(1+F₂)⁻¹.

Its rank is the rank of multiplication by x(y+z)+Ry. This is **strictly larger** than the rank obtained using the two leading maps Dᵢ. Indeed y+z lies in the kernel of x(y+z) and maps to Ryz, which is nonzero and is not a multiple of x. Thus the correction sends this kernel element outside the leading image. More explicitly, choose homogeneous inputs whose leading outputs form a basis of the leading image. Their full outputs are still independent, with span having associated graded the leading image. The new output Ryz increases the rank.

This is precisely the problem with using separately chosen identifications inside the sum and inverse. There cannot be a simultaneous conjugation giving the two leading maps, since it would preserve the combined rank. This example tests the filtered inference. It does not claim realization of these six letters as a surgery hypercube or rule out additional geometric restrictions. A claim that the crossing is determined by the leading map needs a compatibility argument beyond the collapse cited at that step.

## 4. Source boundary

The forward citation check on arXiv:1011.4277 on 2026-12-16 returned nine distinct records with both providers paginated. The author's [research page](https://sites.google.com/ncsu.edu/tlid/research) points to that preprint. The 2012 UCLA dissertation [Triple Cup Products in Heegaard Floer Homology](https://escholarship.org/uc/item/5t67h1jg) is a distinct source cited in the literature. The relevant proof pages were not available for comparison in this check. The specific diagnosis in §§2–3 is restricted to the arXiv text. The algebraic conflict in §1 uses the assertion as stated there and requires no inference about the dissertation proof.
