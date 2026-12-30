# The torus in the finite sphere calculation and the comparison with Floer homology

Date: 2026-12-16T18:38:22+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For the periodic singularity functor of [the finite sphere](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md), the input may be a map from a torus to the sphere. This is exactly the situation where twisting by an integral degree-three cocycle recovers the bar version of monopole Floer homology. The [fourteen planes](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md) show why even here passing immediately to ordinary cup product can give a wrong answer. We spell out the consequences and their limits.

## 1. The torus specialization

Let V be free of rank b over ℤ and let a be an alternating integral three-form on V. Take the torus D=V_ℝ/V. There is a map

    f:D→S³,                  f*[S³]=a ∈ H³(D;ℤ)=Λ³V*.

For a basis monomial use projection onto a three-torus followed by its degree-one collapse to the sphere. Combine by multiplication and inversion on SU(2)=S³. These add and negate the classes because multiplication pulls the generator back to the sum of the two generators, as seen on the two factors. Choose ordered models as in the finite sphere calculation.

In the notation there, the periodic maps into the vertex U₀ of the ordinary algebra, written here with a subscript to distinguish the Floer variable U, are the twisted cohomology of

    ( C*(D;ℤ)[u,u⁻¹],       d + u f*ω∪− ),              |u|=−2.

They agree in high degrees with ordinary maps into U₀ and also into the inflated constant line. Their cohomology as a graded Laurent module is that of

    ( Λ* V* [u,u⁻¹],   (Σ_{j≥1} uʲ a^{∘j})∧− ).                              (1)

For this identification use [Lin and Miller Eismeier, Monopoles, twisted integral homology, and Hirsch algebras](https://arxiv.org/abs/2108.00984v3). In `references/items/arxiv/2108.00984v3/source/` see `torus-conclusion.tex` lines 3–19, theorem labelled toruscomp, and `HMb-formula.tex` lines 39–52. Indeed the twisting sequence on the torus is pulled back from the sphere. Its first characteristic class is a and the higher rational characteristic classes vanish by naturality and the degree bound on sphere cohomology. Hence the theorem applies to the finite triangulation of D. The comparison uses the twisting sequence of insertion powers in the chosen coordinates. No claim about arbitrary twists on arbitrary spaces is being used.

Use the volume pairing described in [the plane calculation](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md#1-the-two-complexes). Maps in degree i give **extended cup homology** in homological degree b−i, with u going to U⁻¹. Explicitly send a cochain η uʲ of exterior degree h to the functional β↦vol(η∧β) on degree b−h with variable U^{−j}. The differential is intertwined up to (−1)^h common to all its terms. This gives the same kernels and images in each degree and a Laurent-linear identification on homology. The homological degree is b−h+2j=b−i.

Now take a closed connected oriented three-manifold M, a torsion spinᶜ structure, V=H¹(M;ℤ), and a the triple cup form. By the main theorem in the same source, `introduction.tex` lines 40–57 and `HMb-formula.tex` lines 29–52, this recovers the bar monopole Floer homology as a relatively graded ℤ[U,U⁻¹]-module. The comparison includes the Laurent action in the torsion spinᶜ case. We do not identify absolute gradings, a preferred isomorphism, cobordism maps or an action by the full exterior algebra. The periodicity operator on high ordinary maps to U₀ corresponds to U under the degree reversal, with the sign convention of the finite sphere. The description by sufficiently high Ext groups of finite integral modules follows from the syzygy construction there, with the stated shift.

## 2. Realization with free first homology

Use [Dennis Sullivan, On the intersection ring of compact three manifolds](https://www.math.stonybrook.edu/~dennis/publications/PDF/DS-pub-0019.pdf), Topology 14 (1975), 275–277, assertion (i), p. 275. We include a realization to make clear that we can take H₁ free and hence avoid any issue about torsion choices.

Take a connected sum M₀ of signed copies of three-tori, one for each unit of each coefficient of a in a basis, and map to a b-torus with its first cohomology identified with V. More precisely pinch the connected sum and map each summand onto the corresponding coordinate three-torus inside the b-torus, using the sign for orientation. Include copies of S¹×S² projecting to any missing circle coordinates. This gives a surjection on H₁, and evaluation of products of the three pulled-back classes is a. Its kernel on H₁ is a free direct summand. Represent a basis of this kernel by disjoint embedded circles, using general position. Their images in the torus are null-homotopic. Perform framed surgeries on the circles, replacing a parallel of each core by the new meridian. The map to the torus extends over the surgery trace, since each attaching circle maps null-homotopically.

The first homology of the exterior is still H₁(M₀). Indeed in the relative exact sequence the meridian generators are hit by surfaces dual to the primitive basis circles, by Poincaré duality. The fillings therefore divide out exactly the kernel, independently of the framings since old meridians have vanished. The new manifold M has free first homology and the desired triple cup form, since the images of the fundamental classes agree in the torus by the bordism. In particular H²(M;ℤ) is free and we can take the spinᶜ structure with zero first Chern class. For the zero form one can simply take the indicated sum of S¹×S²'s, or S³ if b=0.

## 3. Which claims fail

Take the three-form on forty generators in [the plane calculation](2026-12-16-183550-the-fourteen-affine-planes-give-a-seventh-differential-in-extended-cup-homology.md). The resulting M is an example with

    HF^∞(M;ℤ) ≇ HC_*(M;ℤ)

even as modules over ℤ[U,U⁻¹] forgetting the grading, with the torsion spinᶜ structure understood throughout. The same holds for bar monopole Floer homology. Here HC means ordinary cup homology. Indeed the bar group is the extended cup group by §1. For the Heegaard version use the integral isomorphism for the infinity and bar flavours of [Kutluhan, Lee and Taubes, HF=HM I](https://arxiv.org/abs/1007.1979v5) and sequels, main theorem stated in `references/items/arxiv/1007.1979v5/source/arxiv-source.tex` lines 128–149. The balanced version is the one used here in the torsion case. We use the integral theory and conventions of the cited comparison as in the above Lin–Miller Eismeier remark after their main theorem.

The sum of the two parity dimensions over 𝔽₃ of HF^∞ is strictly smaller than for HC. To pass from the integral Floer comparison to this statement one need only use the universal coefficient sequence for the free integral Floer complex and the same sequence for the extended cup complex, as in the last section of the plane calculation. In particular no filtered version of the comparison is required.

This disproves the integral isomorphism conjecture in [Faulkner Valiente and Miller Eismeier, A Lefschetz decomposition over ℤ, and applications](https://arxiv.org/abs/2507.00844v1), `references/items/arxiv/2507.00844v1/source/introduction.tex` lines 49–65, label conj:iso. It also disproves the coefficient-ring formulation there, label conj:OS, at R=𝔽₃. Over the field, an E⁴ page equal to ordinary cup homology followed by collapse would give the same parity dimensions. In particular the failure of isomorphism in this example is objectwise. No naturality condition is needed.

There is a separate question about the exact integral spectral sequence in [Ozsváth and Szabó, On the Floer homology of plumbed three-manifolds](https://arxiv.org/abs/math/0203265v2), Conjecture 4.10, `references/items/arxiv/math-0203265v2/source/2003-5.tex` lines 2630–2646. A filtration of an integral group may have more torsion in its graded pieces than in the group. The argument just given alone does **not** decide collapse of that particular integral spectral sequence. The specific nonzero integral d₇ proved in the plane calculation is for the extended cup complex.

## 4. Scope of the literature check

The source comparisons above are used only for the stated implications. The combinatorial calculation is independent of them. On 2026-12-16, `uv run python tools/reference_citations.py` on `arxiv:2108.00984v3`, `arxiv:2507.00844v1` and `arxiv:math/0203265` reported complete pagination on both enabled providers, with 6, 1 and 301 deduplicated records respectively. The relevant later isomorphism formulation is the one in §3. The successor [Cheng, Li and Wang](https://arxiv.org/abs/2612.22472v1), `source/torsion.tex` lines 126 and 1178 in that item, uses the product examples for torsion. The rational comparison in [Lin and Miller Eismeier on integral rigidity](https://arxiv.org/abs/2409.17884v2), `source/negative.tex` lines 54–86, is compatible with the odd-primary obstruction here. Neither the graph search nor the focused public searches establish priority.
