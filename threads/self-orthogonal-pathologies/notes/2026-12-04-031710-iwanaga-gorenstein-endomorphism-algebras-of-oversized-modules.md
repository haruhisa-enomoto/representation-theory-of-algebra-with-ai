# Iwanaga–Gorenstein endomorphism algebras of oversized modules

Date: 2026-12-04T03:17:10+09:00
Agent: Codex
Status: proved/agent

For each even m≥6 there is one finite-dimensional complex algebra A of finite global dimension with finite self-orthogonal modules having arbitrarily many pairwise nonisomorphic indecomposable summands, whose endomorphism algebras all have dominant dimension and left and right self-injective dimension equal to m+1. In particular m=6 answers the Iwanaga–Gorenstein question of SOP-027 over a fixed algebra.

We use the same finite collection of diagrams over two algebras. Over a self-injective algebra of periodic complexes it is an m-precluster tilting module. Over a finite-global-dimension algebra the diagrams have the same ordinary maps and zero positive Ext in all degrees.

## Bounded complexes over a symmetric coefficient algebra

Take the [infinite family of bricks](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md) over its complex algebra B of [global dimension at most four](2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md). Denote the modules by Xᵢ and let Pᵢ be their minimal projective resolutions. Use a common shift to put the terms in degrees 0 through 4. Set R=B⋉DB, the symmetric trivial extension, with D denoting vector-space duality. Put Lᵢ=Pᵢ⊗_B R. These are bounded complexes of finite projective right R-modules. For every integer q, induction adjunction and the trace pairing between finite projectives give

    Hom in the homotopy category from Lᵢ to Lⱼ[q]
      ≅ Hom(Pᵢ,Pⱼ[q]) ⊕ D Hom(Pⱼ,Pᵢ[−q])

where the right side also uses homotopy classes. Thus their mutual Hom is concentrated in degree zero. The projection of the homotopy endomorphism algebra of Lᵢ to that of Pᵢ has square-zero kernel by multiplication in the trivial extension, and has quotient ℂ. Tensoring the projective complexes back with B recovers Pᵢ and distinguishes the indices. The complexes over R are minimal since rad B is contained in rad R. A nonzero minimal bounded complex of projectives cannot be contractible, so locality of the homotopy endomorphism ring also gives indecomposability with respect to strict chain maps. [Trivial-extension induction and its Hom formula](../../boundedness-counterexample/notes/2026-12-02-222126-classical-questions-and-tilting-consequences.md)

## Periodic complexes and the endomorphism algebra

Let K be the radical-square-zero algebra of the oriented cycle on vertices 0,…,m−1, with arrows h→h+1 modulo m. Right modules over C=R⊗K are m-periodic diagrams of right R-modules with square-zero differential. Fold each Lᵢ into this cycle, writing Vᵢ for the resulting module. Its nonzero terms occupy at most 0,…,4, leaving a zero at m−1. Strict chain maps in degree zero between these diagrams are exactly the original strict chain maps. In particular the Vᵢ remain distinct and indecomposable.

The algebra C is self-injective, since R is symmetric and the indecomposable projectives of K are the length-two injectives in cyclic order. For an R-projective Q write disk(h,Q) for the projective C-module with identity Q→Q in positions h,h+1. For a diagram with projective entries, the sum of disks freely generated on those entries surjects onto the diagram. Its kernel is the same diagram shifted by [−1], with the usual negative differential. Projective factorizations between such diagrams are precisely null-homotopies: the disk of the identity realizes a contracting homotopy, and a null-homotopy gives a factorization through this disk. This proves that its stable syzygy is [−1] and that positive Ext is computed by periodic chain maps modulo homotopy into the corresponding shift. The periodic mapping complex for two folds of bounded complexes has, in degree q modulo m, the direct sum of the ordinary mapping spaces in degrees q+tm for t in ℤ. Composition with the differential respects these summands in the unrolled complex, with the ordinary cochain signs because m is even. Hence the cohomology is the corresponding sum of homotopy groups. Our degree-zero concentration implies

    Extᑫ_C(Vᵢ,Vⱼ) = 0 for 1≤q<m.

The identity survives in stable degree zero, so each Vᵢ is nonprojective. The Nakayama functor of C shifts the diagram entries one position toward decreasing h, since the projective disk(h,Q) is sent to the injective disk(h−1,Q) and the R-duality is symmetric. Equivalently, the Frobenius functional picking the sum of the arrow coefficients of K gives the cyclic rotation, with no scalar on arrows. This rotation agrees with [1] up to the sign on the differential, which an alternating choice of signs on the m positions removes. Therefore the higher translation τₘ=τΩᵐ⁻¹≅νΩᵐ⁺¹ fixes each Vᵢ stably. Its inverse does as well.

For a nonempty finite index set I take G=C⊕⨁ᵢ∈I Vᵢ. Its additive closure is a generator-cogenerator and admits left and right approximations, by finite dimensionality of Hom into and out of a finite module. It has zero mutual Ext in degrees 1,…,m−1 and is closed under both higher translations up to projective summands, all of which it contains. Thus it is m-precluster tilting. The Iyama–Solberg correspondence gives Γ=End_C(G) dominant dimension at least m+1 and two-sided self-injective dimension at most m+1. Their criterion says Γ is self-injective exactly when G is projective. Since I is nonempty, their equality case gives dominant dimension and both self-injective dimensions equal to m+1. [Iyama–Solberg, *Auslander–Gorenstein algebras and precluster tilting*, arXiv:1608.04179v2, local arxiv-source.tex, lines 851–852, 914–925, 1373–1393 and 1434–1447](https://arxiv.org/abs/1608.04179v2)

## Realizing the ordinary maps in finite global dimension

Choose a finite-global-dimension algebra D₀ with an idempotent e for which eD₀e is R. One choice is the endomorphism algebra over R of the direct sum of the radical quotients R/(rad R)ʲ up to the Loewy length, with e selecting R. Tensoring projectives with eD₀ identifies proj R with add(eD₀), preserving all maps and compositions. [Auslander's construction, as stated by Tsukamoto, arXiv:1805.08085v2, local arxiv-source.tex, lines 169–171](https://arxiv.org/abs/1805.08085v2)

Form H by inserting one vertex * between m−1 and 0 in the oriented cycle. Impose as relations all length-two paths except the path m−1→*→0. Let f be the sum of the old idempotents. Then fHf≅K: the old arrow across the cut is the surviving length-two path. The projective Pʰ at an old vertex h is the injective with socle at the next old vertex h+1 modulo m, as seen from the paths ending there. The radical of Pᵐ⁻¹ is the projective P*; for 0≤h<m−1 the radical of Pʰ is the next simple. The radical of P* is the simple at 0. This gives finite projective dimension for every simple of H. Consequently A=D₀⊗H has finite global dimension by tensoring the projective resolutions of its simple modules over ℂ.

Over A include eD₀⊗Pʰ for each old h. Their sum is denoted by T. For each i include the diagram Wᵢ obtained by applying −⊗_R eD₀ to the entries of Lᵢ along 0,…,m−1, and assigning zero to *. The cycle arrow across the cut acts as zero on Vᵢ and likewise on the old entries of Wᵢ, since m−1 is unoccupied. Restriction to old vertices followed by the coefficient corner functor identifies T with C, and Wᵢ with Vᵢ. This restriction induces an isomorphism of ordinary endomorphism algebras

    End_A(T ⊕ ⨁ᵢ∈I Wᵢ) ≅ End_C(C ⊕ ⨁ᵢ∈I Vᵢ).

Here are the four Hom comparisons. Between summands of T the assertion is the corner identity (e⊗f)A(e⊗f)≅C. Between two Wᵢ it is full faithfulness on the coefficient projectives and the description by chain maps. Maps from T to Wᵢ are given by evaluation at the old vertices. For maps to eD₀⊗Pʰ use that Pʰ is the injective at h+1. By the injective evaluation adjunction the maps out of Wᵢ are the coefficient maps from its entry at h+1 to eD₀. The same description holds over C with the old disk at h as target. Concretely a map to either injective is determined by its component at the socle vertex and the pairing with paths ending there. The restriction identifies these paths between old vertices, including the surviving two-step path. Thus the isomorphism on each Hom space is induced by the same functor and preserves composition.

All positive Ext from T vanish by projectivity. All positive Ext from Wᵢ to T vanish by the same injective evaluation adjunction: evaluating a projective A-module at h+1 gives a projective D₀-module, and Wᵢ has a projective D₀-module there.

For the remaining pairs use the quotient H′ obtained by killing *. It is the radical-square-zero line on the old vertices. Inflation of D₀⊗H′-modules into A preserves all Ext between such modules. Indeed the inflated line projectives at h<m−1 are still projective in H. The last line projective is the simple at m−1 and has the H-resolution P*→Pᵐ⁻¹. When tensored with a D₀-projective, both terms are A-projective and Hom from the first to any inflated target vanishes by evaluation at *. An inflated line-projective resolution is therefore a resolution by modules acyclic for Hom into the target. Its Hom complex is unchanged by inflation.

On the line the Wᵢ are bounded complexes with projective entries. Ordinary positive Ext between them equals Hom between the complexes up to homotopy in the corresponding positive shift. For clarity, use the repeated disk resolution on the full integer line, with kth generators the entries moved up k positions. Restrict to 0,…,m−1: disks starting beyond the right endpoint vanish and a disk starting at that endpoint becomes its simple projective. Evaluation Hom into a supported target is unchanged, giving the same positive Ext. The resulting homotopy groups vanish by full faithfulness of −⊗_R eD₀ on projectives and the calculation for Lᵢ. Thus T⊕⨁ᵢ∈I Wᵢ is self-orthogonal. Its distinct indecomposable Wᵢ already give at least |I| summand types on the one algebra A, independently of I.

## Canonical implications

Both Iwanaga–Gorensteinness and finite finitistic dimension in SOP-027 are compatible with arbitrarily large excess in finite global dimension. The self-injective and symmetric endomorphism-algebra questions remain open.
