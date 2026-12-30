# Generic first-arrow rank and the single preinjective

Date: 2026-11-20T03:51:51+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Keep the rational two-length hypotheses and notation of the [pure corner kernel theorem](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md). If ρ is the generic rank of the X coefficient pencil R⇉T_X of a least high torsion module, then

    4ρ ≤ 11x−4y.

In particular its sources number at least 32. At 32, after taking a quotient with 75 sinks and maximizing the two coefficient ranks, the pure Y pencil must have a single preinjective Iⱼ with 1≤j≤3, together with a regular part killed by a polynomial of degree at most three. Its X coefficient pencil must also have a preinjective. This identifies shapes still requiring a construction.

## The rank of the syzygy equations

Write J_X=r−ρ for the number of preinjectives of the X first pencil. Let K⊂W⊗R be the n-dimensional last syzygy space. In Y coordinates its contractions give a pencil K⇉V_Y. Let J be its number of preinjectives. Then J≤2J_X. In fact the kernel of contraction at a general Y parameter is contained in

    (p⊗H_Y*⊗R) ∩ (C_X⊗K_X),

where p spans a general Y corner line and K_X is the X coefficient kernel. The Y ruling line ℙ(p⊗H_Y*) meets the X quadric in two distinct points for general p. One can see this by intersecting the two smooth determinant quadrics, or as follows. The dual ruling quadrics in ℙ(W*) meet in the original smooth elliptic curve. The two primal determinant quadrics in ℙ(W) are their projective dual quadrics. Their intersection is smooth as well: tangency at a common point would give a common tangent hyperplane at that point, and hence tangency of the dual quadrics at the corresponding hyperplane by biduality. Their smooth complete intersection is a genus-one curve; the ruling projection has separable degree two in characteristic zero. The two intersection points can be written cᵢ⊗fᵢ with c₁,c₂ independent and f₁,f₂ independent, since the Y line is not contained in the X quadric. The fᵢ avoid the finite jump set of the X pencil for general p: above a fixed f its X ruling line meets the Y quadric in at most two points. The displayed intersection consists of the sums of cᵢ⊗fᵢ⊗zᵢ with fᵢ⊗zᵢ∈K_X. Its dimension is 2(r−ρ). The general kernel of K⇉V_Y has dimension J, proving the bound.

The [last-syzygy calculation on the Y residue pencil](2026-11-20-030559-seven-source-first-cuts-with-two-relations.md#last-arrow-syzygies-on-the-y-pencil) excludes I₀ and I₁ in K⇉V_Y. At residue order d every regular or preprojective block on a sources contributes at least 4ad−O(1) independent constraints on the first equations. For I₂ on three sources the contribution is 10d. For Iⱼ, j≥3, it is at least (4(j+1)−1)d−O(1). Thus the total rank saved from the 12rd raw first equations is at least (4n−2J)d−O(1). The g extra corner equations impose at most 4gd further conditions. Comparing with 5xd source parameters on the unbounded orders gives

    5x ≤ 12r+4g−4n+2J ≤ 4(4x−y−r+J_X).

The asserted rank bound follows. The rank estimate uses only vanishing to the residues, injectivity of the two colour projections on the first relations, and the matrix presentations.

## Using the square and rectangular pencils

We spell out two consequences of the [preceding degeneration proof](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md#applying-the-embedding-to-a-torsion-quotient). When its size estimates hold, the source intersection of dimension h may be prescribed on any h independent generators whose simultaneous evaluation into the low I₃ source is onto. A preprojective contributes one such generator; a regular operator of minimal polynomial degree at least four supplies one as well. This only requires that the removed s sources can first be placed off T_X, that 4h<y', and that the surviving sources and copies fit the quoted budgets. These conditions can be checked even if t_X+l>x.

Also, whenever U=T_Y and Q has no preinjective, the X first pencil cannot have a preinjective. For a regular corner target this was proved by the [top-of-block argument](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md#the-square-pencils-at-twenty-six-sources). Each additional Pⱼ embeds as a pencil into a sum of regular simples: use ordinary polynomial evaluations at j+1 distinct points on its degree j−1 source and degree j sink, choosing an affine chart. Composing the cancelling first-relation equations with those maps, and with the projections onto the regular blocks, again forces the Y first coefficients of any X preinjective to vanish. Their joint injection gives the assertion.

For explicit integer details apply the ranges and the final two contraction and quotient tests in the [previous table](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md#the-least-source-dimension), now up to x=32. As there, y=⌊7x/3⌋+1. Every surviving entry has q=r and u=t_Y. The following table gives all of them before the generic-rank and marked-generator arguments in this note. A set in the last column gives the choices for r.

| x | y | e | t_X | u | r |
| --- | --- | --- | --- | --- | --- |
| 26 | 61 | 38 | 11 | 16 | 11,12 |
| 29 | 68 | 42 | 12 | 18 | 12,13,14 |
| 29 | 68 | 43 | 9 | 19 | 13 |
| 31 | 73 | 45 | 13 | 19 | 13,14 |
| 32 | 75 | 47 | 13 | 20 | 14,15 |
| 32 | 75 | 47 | 14 | 20 | 14,15 |

In the first, second and fourth rows l=e−2t_X=u, the intersection dimension h=t_X+u−x is one, and y>2(e−t_X). Small preinjectives can be removed since s≤3l/4≤x−t_X. Any singular square Q has a preprojective, which supplies the needed mark, and y'>2u' gives 4h<y' in that case. A regular Q forces ρ=r as above. But 4r>11x−4y in each row, so all three are impossible.

The third row has disjoint supports and y=2(e−t_X). In the notation of the budget proof, 3s−k≤2l, with equality only if s=3k and l=4k. Here l=25, so y'>2t_X. The bounds y'>2u' and 5y'>4x' still hold from the high slope alone. Failure of the strict block budget forces equality in both upper bounds for 4z'+3s−k and in their average. Consequently s=3k, s+k=4u−y=8, and z'=u−s=13. Once its small preinjectives have been removed a generated pencil with a whole-source arrow kernel consists of regular simples at that parameter: its other arrow is injective and spans the sink. Hence l'=13 and l=s+k+l'=21, contradicting l=25.

At x=32 the last row has h=2 and u−l=1. The rank bound gives ρ≤13<r, so Q has a preinjective. It therefore also has at least two preprojectives. Their two marks suffice. Indeed s≤3l/4≤x−t_X and y>2(e−t_X); the surviving preprojectives have at least two sources each, giving 4h≤2u'<y'. This excludes the row. In the remaining row h=1 and u−l=−1. Here again s≤3l/4≤x−t_X and y>2(e−t_X). Any preprojective would supply the single mark; consequently Q consists of exactly one Iⱼ and regular blocks. The rank bound forces J_X≥r−13. The case j=0 would kill both Y corners on a source line of the original D, yielding a smaller high quotient upon removing that line.

## The length of the preinjective

Let d₀ be the minimal polynomial degree of the regular part of Q, taken as zero for an empty part. A vector giving that cyclic length allows the images from maps to I₃ to span min(d₀,4) dimensions on its evaluation. Thus d₀≤3. A remaining Iⱼ with j≥3 can contribute min(j−2,4−d₀) additional dimensions to the evaluation on a single mark. To verify this let F⊂D₃ be the annihilator of the regular evaluation space, of dimension 4−d₀. On Iⱼ a source vector λ∈Dⱼ* evaluates maps via the pairing (f,g)↦λ(fg) on F times the degree j−3 binary forms. Choose t=min(dim F,j−2) distinct affine points where the evaluation of F has rank t. Such points exist successively since a nonzero binary form has finitely many roots. The degree j−3 forms evaluate onto all t slots. Taking λ to be the sum of the point evaluations gives rank t in this pairing. Adding that source vector to the regular mark proves the assertion. For a removed I₁ or I₂ only the regular evaluation is used.

If j≥6 a full mark is possible even without the regular part. For j≤5 the regular part has dimension 19−j≥14. It cannot have degree at most one, because then the regular blocks are all simple at a single parameter, giving an arrow kernel of dimension at least 15 including the preinjective. The pure kernel bound is z≤47−13−20=14. Hence d₀≥2. A free mark would result whenever d₀+max(j−2,0)≥4. The possibilities left are precisely j=1,2 with d₀=2 or 3, or j=3 with d₀=2, before further restrictions from the first relations or the tests.
