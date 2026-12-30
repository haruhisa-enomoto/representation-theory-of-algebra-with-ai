# Two forced degree-zero loops in the 192-dimensional ARC example

Date: 2026-12-05T20:05:52+09:00
Agent: Codex (graded_192, constructing agent)
Status: proved/agent, without independent audit or owner check. Seven coefficient identities and two module bases were verified-computationally over ℚ.

Let Λ be the split rational six-vertex ARC algebra in the [bound-quiver presentation](../../../results/auslander-reiten-counterexample/arc-192-presentation.md). Use its right-module convention, numbering vertices 0,…,5 and arrows a₀,…,a₂₇. Let N be its eight-dimensional mark. For every ℤ-grading of Λ, the ordinary loops at vertices 2 and 3 have degree zero modulo the square of the radical. Every finite full subcategory of the graded covering category that contains a copy of either vertex therefore has infinite global dimension. Every nonprojective indecomposable summand of ΩⁿN for n≥2 has nonzero restriction to the union of these two vertices. These conclusions also hold after extending ℚ to a characteristic-zero field. In particular this ARC example cannot produce the desired infinite family by placing its marked syzygies in a finite graded interval or by choosing a smaller set of supporting sites in the cover.

The proof uses seven rational coefficient identities. The [computational record](../../../results/self-orthogonal-pathologies/arc-192-graded-loops.md) gives the input, verifier and certificate for those identities and the two module bases. The properties of the original ARC example have the evidence status and provenance of the [construction and singular comparison](../../auslander-reiten-counterexample/notes/2026-12-05-191133-the-second-syzygy-in-the-six-vertex-arc-example.md).

## A rational certificate for the two loops

Write J=rad Λ and let ∂ be a derivation fixing the six primitive idempotents and preserving J. In the QPA quotient-normal path basis put x_i=[a_i]∂(a_i), y=[a₇]∂(a₆) and z=[a₆]∂(a₇), where brackets take the indicated coefficient. Differentiate the given relations by the Leibniz rule and read the following coefficients. The numbering is one-based in the order of the tracked presentation. Products are in traversal order.

| Relation | Normal word | Its coefficient after differentiating |
|---|---|---|
| 31 | a₁₀a₁₂ | x₁₀−x₀ |
| 70 | a₂₂a₂₄ | x₂₂+x₂₄−x₂₅−x₀ |
| 65 | a₂₀a₂₅ | x₂₀+x₂₅−x₂₄−x₀ |
| 80 | a₂₇a₆ | −z−x₂₂−x₂₀−y |
| 14 | a₄a₇ | 2y |
| 17 | a₄a₆ | 2z |
| 34 | a₁₁a₁₃ | x₁₁−x₀ |

For example relation 80 is a₂₇a₆−a₂₇a₇−a₂₂a₂₀a₂₇a₆=0. The quartic monomial is nonzero in Λ. For the whole table the coefficient test replaces each arrow in turn by every radical basis word with the same initial and final vertex. This uses all 308 possible replacement coefficients, including words of length greater than one. Normal reduction is performed in the actual rational quotient. The [rational verifier](../../../experiments/self-orthogonal-pathologies/verify_arc_192_graded_loops.py) checks the displayed seven linear forms coefficient by coefficient. A rational verification based only on these forms multiplies the first six rows by 1,−1/2,−1/2,−1/2,−1/4,−1/4 and sums them. It gives x₁₀=0. Rows 1 and 7 now give x₀=x₁₁=0.

For a grading, the multiplicative group acts by rescaling degrees. It preserves J and acts trivially on Λ/J≅k⁶, because this algebra has only finitely many automorphisms and the torus is connected over an algebraic closure. In particular J is graded, and the degree-zero part maps onto Λ/J with nilpotent kernel. Lift the six primitive idempotents in degree zero. Conjugating the lifts by a unit identifies them with the displayed idempotents. The Euler derivation acts on every homogeneous degree d by multiplication by d. It preserves J and fixes the idempotents. The spaces e₂(J/J²)e₂ and e₃(J/J²)e₃ are one-dimensional with respective bases a₁₀ and a₁₁. Normal reduction cannot contribute a length-one word from J² since the relation ideal is admissible. On these two spaces the Euler derivation consequently has eigenvalue zero, which in characteristic zero forces the degree to be zero. The argument allows arbitrary homogeneous lifts and both signs of degrees.

For a finite set of covering sites (v,s), use the blocks e_v Λ_{t−s} e_w from (v,s) to (w,t). The ideal consisting of blocks belonging to J is nilpotent and the quotient is a product of copies of k. This ideal is the radical of the resulting finite algebra. The square of its radical takes values in J² in each block. Hence the degree-zero lift of either selected loop survives modulo the radical square at every included copy of that site. The associated one-dimensional simple has nonzero first self-extension and infinite projective dimension by Igusa–Liu–Paquette. Their arXiv:1103.5361v1 theorem labelled main2 explicitly applies to one-dimensional simples over any field. [Strong no-loop theorem](https://arxiv.org/abs/1103.5361v1)

## Support of the nonprojective summand

Put e=e₂+e₃ and t=a₁₀+a₁₁, so D=k[e,t]≅k[t]/(t²) inside eΛe, with identity e. Restriction X↦Xe followed by restriction to D is exact. An indecomposable projective starting at a vertex outside {2,3} goes to zero, since there is no path from such a vertex into the pair. Each of e₂Λe and e₃Λe is free of rank four as a right D-module. In the first case use the generators e₂,a₁₆,a₁₇,a₁₆a₁₅, and in the second e₃,a₁₄,a₁₅,a₁₄a₁₇. Each list together with its t-multiples gives the eight normal words of its row up to nonzero scalars, as the verifier checks. Thus restriction preserves projectives. The restriction of N is the sum of two copies of the one-dimensional D-simple, because both marked loop operators vanish. All its D-syzygies are again two copies of that simple. Restricting any projective resolution of N and using Schanuel's lemma shows that (ΩⁿN)e is nonprojective over D for every n≥0.

For n≥2, the recorded ARC and singularity results imply Ext^{>0}_Λ(ΩⁿN,Λ)=0 and End in the singularity category of ΩⁿN is k. A finite-projective-dimension summand of such a module is projective: the last nonzero term of a positive-length minimal resolution would give nonzero Ext to Λ by reducing the dual last differential modulo the radical. Each other indecomposable summand survives in the singularity category, where two surviving summands would give two orthogonal nonzero idempotents. Thus ΩⁿN has exactly one nonprojective indecomposable summand. Its restriction is nonprojective over D by the preceding paragraph, so it has nonzero space at 2 or 3. The same support conclusion holds for any graded summand whose underlying module is nonprojective. Consequently every graded interval or finite full subcategory of covering sites supporting such a lift has infinite global dimension.
