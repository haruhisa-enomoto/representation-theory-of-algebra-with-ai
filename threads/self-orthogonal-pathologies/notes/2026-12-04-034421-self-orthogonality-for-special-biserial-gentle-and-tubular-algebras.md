# Self-orthogonality for self-injective special biserial, gentle and tubular algebras

Date: 2026-12-04T03:44:21+09:00
Agent: Codex
Status: proved/agent for the stable mesh argument and its deductions, without independent audit or owner check. The completion theorems and classifications cited below are literature results.

Work over an algebraically closed field. Over a self-injective special biserial algebra every self-orthogonal module is projective. Over a gentle algebra every self-orthogonal module has finite projective dimension and at most n(A) pairwise nonisomorphic indecomposable summands. At equality it is tilting. Canonical algebras, tubular algebras in Ringel's sense and all finite-dimensional algebras derived equivalent to them satisfy the same summand bound even for perfect presilting complexes of arbitrary length. In each case the regular module attains the bound. An infinite mutually self-orthogonal family would give a finite sum exceeding it.

## Self-injective special biserial algebras

We first give a criterion for a stable Auslander–Reiten component of any finite-dimensional self-injective algebra. Suppose its translation quiver is covered by the integer grid with arrows one step east and one step north, translation one step southwest, and ordinary unvalued meshes. Then it contains no nonprojective indecomposable X with vanishing positive self-Ext.

Suppose X is such an indecomposable. Use its stable category, with inverse suspension the syzygy Ω. For each vertex Y put h(Y) = dim Hom̲(X,Y), where the underline denotes morphisms modulo projectives. For the Auslander–Reiten triangle τY → E → Y → τY[1], exactness of Hom̲(X,−) gives

    h(τY) + h(Y) − h(E) ≥ 0.

The right almost split map E → X misses the identity when Y = X, so the difference there is at least one. Pull h back to the grid, choosing (0,0) above X. Since the middle term has precisely the two incoming neighbors, counted with multiplicity, the inequality reads

    h(i,j) − h(i−1,j) − h(i,j−1) + h(i−1,j−1) ≥ 0.

It is strict at (0,0). Auslander–Reiten duality gives h(−1,−1) = dim Hom̲(X,τX) = dim Ext¹(X,X) = 0. The Nakayama functor ν has finite orbit on X, since X is rigid. Take m≥1 with νᵐX ≅ X. From τ ≅ Ω²ν we obtain

    h(m,m) = dim Hom̲(τᵐX,X) = dim Ext²ᵐ(X,X) = 0.

Summing over 0≤i,j≤m telescopes to h(m,m)+h(−1,−1) ≥ 1+h(−1,m)+h(m,−1), a contradiction. This argument uses only the shapes of the meshes and the triangles. It applies whether or not paths in the component have additional relations. [Finiteness of the Nakayama orbit of a rigid module](2026-12-04-012635-self-orthogonality-for-group-algebras-and-translation-orbits.md#a-bound-on-a-single-auslanderreiten-orbit)

A rigid X also cannot be self-orthogonal on a stable tube. If its translation period is p, then τᵐᵖX ≅ X and νᵐᵖX ≅ X, hence Ω²ᵐᵖX ≅ X stably. Its stable identity gives a nonzero self-extension. In finite representation type the same conclusion follows since Ω permutes finitely many nonprojective indecomposables.

For representation-infinite self-injective special biserial algebras the Erdmann–Skowroński classification gives tubes, components of type ℤÃ_{p,q}, and components of type ℤA∞∞. The last tree is a line infinite in both directions. Its repetition is the grid above, and unwrapping the cycle of an Ã_{p,q} quiver gives the same grid as a translation covering of its repetition. Thus the preceding arguments cover every stable component. The opposite of a self-injective special biserial algebra is again in that class, so the conclusion applies to finite right modules. Erdmann–Skowroński, *On Auslander-Reiten components of blocks and self-injective biserial algebras*, introduction and §2 · [Duffield, *Auslander-Reiten components of symmetric special biserial algebras*, arXiv:1509.02478v7, local TeX lines 506–522, stating the two classification theorems](https://arxiv.org/abs/1509.02478v7)

For Brauer graph algebras there is also the stronger conclusion that eventual vanishing of self-Ext forces projectivity. These algebras are symmetric special biserial. By Diveris–Purin, a nonprojective indecomposable with eventually vanishing self-Ext over a symmetric algebra has a component whose stable part is ℤA∞, the repetition of the one-sided infinite line. The classification above excludes it. For vanishing in every positive even degree, Hoshino had already placed the module on the boundary of such a component. [Diveris–Purin, *Vanishing of self-extensions over symmetric algebras*, arXiv:1309.1088v1, local TeX lines 150–165 and 461–476](https://arxiv.org/abs/1309.1088v1) · Hoshino, *Modules without self-extensions and Nakayama's conjecture*, Theorem 1.5, pp. 495–496

## Gentle algebras

Geiss–Reiten showed that a gentle algebra A is Iwanaga–Gorenstein, and Kalck classified its indecomposable Gorenstein-projectives. There are finitely many of them. If g is the common left and right self-injective dimension and M has infinite projective dimension, the g-th syzygy G has a nonprojective Gorenstein-projective summand. The syzygy functor permutes the finitely many stable indecomposable types, so this summand has nonzero self-Ext at all positive multiples of its period. For p>g one has Extᵖ(M,M) ≅ Extᵖ⁻ᵍ(G,M) ≅ Extᵖ(G,G). The second isomorphism shifts along the first g projectives of M in the second variable, using Extⁱ(G,A)=0 for i>0. Hence eventual vanishing of self-Ext forces finite projective dimension. Marczinzik proves the finite-pd conclusion more generally for self-orthogonal modules over Iwanaga–Gorenstein monomial algebras. [Kalck, *Singularity categories of gentle algebras*, arXiv:1207.6941v3, local TeX lines 470–484 and 519–532](https://arxiv.org/abs/1207.6941v3) · [Marczinzik, *On self-orthogonal modules in Iwanaga-Gorenstein rings*, arXiv:2303.10433v1, local TeX lines 204–224 and 249–251](https://arxiv.org/abs/2303.10433v1)

Chang proves that a full-rank self-orthogonal module over a gentle algebra is tilting. If a basic self-orthogonal M had more than n(A) summands, a sum T of n(A) of them would therefore be tilting. Its projective resolution generates the perfect category, as would that of M since it contains T. The latter resolution is presilting by self-orthogonality, so it would be a silting object with more than the rank of the Grothendieck group. The silting basis theorem rules this out. [Chang, *Tilting-completion for gentle algebras*, arXiv:2412.13971v3, local TeX lines 716–747](https://arxiv.org/abs/2412.13971v3) · [Aihara–Iyama, *Silting mutation in triangulated categories*, arXiv:1009.3370v3, local TeX lines 830–835](https://arxiv.org/abs/1009.3370v3)

## Canonical and tubular algebras

For a hereditary Ext-finite abelian category with a tilting object, Dai–Fu prove that every presilting object in its bounded derived category is a summand of a silting object. The silting basis theorem then bounds the number of summands by the rank of the Grothendieck group. A piecewise hereditary finite-dimensional algebra A has finite global dimension and the rank in question is n(A). A presilting object of full rank is already silting. For a self-orthogonal module at full rank the negative shifted Hom also vanishes, so the module is tilting. These conclusions pass across any derived equivalence between finite-dimensional algebras. [Dai–Fu, *A reduction approach to silting objects for derived categories of hereditary categories*, arXiv:2011.10728v1, local TeX lines 278–283 and 586–597](https://arxiv.org/abs/2011.10728v1) · [Aihara, *A note on a homological epimorphism whose source is a piecewise hereditary algebra*, arXiv:2601.01883v1, local dgah1.tex lines 170–178](https://arxiv.org/abs/2601.01883v1)

Canonical algebras are obtained from the canonical tilting bundle on the corresponding weighted projective line, whose category of coherent sheaves is hereditary. Happel–Ringel identify the bounded derived category of each tubular algebra with that of a tubular canonical algebra of the same type. This includes all Ringel tubular algebras. [Canonical tilting equivalence in Sun, arXiv:1708.05274v3, local TeX line 1104](https://arxiv.org/abs/1708.05274v3) · Happel–Ringel, *The derived category of a tubular algebra*, §1

## Canonical implications

These results give the Brauer graph, self-injective special biserial, gentle, canonical and tubular cases of SOP-008. General tame algebras and the full special biserial and string classes remain open. They give the gentle case of SOP-009, and an affirmative answer to full-rank tilting in SOP-002 for gentle and piecewise hereditary algebras. For SOP-036 a derived equivalence involving a piecewise hereditary algebra always has the summand bound on both sides.
