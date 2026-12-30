# Two star quivers at missing weights

Date: 2026-11-27T18:37:49+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed of any characteristic. For m=4,5 take the hereditary algebra Aₘ on m leaves, with one arrow from each leaf to the center. Each two-sided vertex space has dimension at most one. Any nonzero two-sided ideal contains an arrow: isolate a nonzero path-basis component by the vertex idempotents, and if it is a vertex idempotent multiply by an incident arrow. Killing any single arrow leaves an isolated vertex and the star on the other m−1 leaves.

In both cases below, at a specified missing real weight θ the multiplication map

    Aₘ ⊗ₖ Hom_{Aₘ,R}(P,Q) → Hom_R(P,Q)

is injective for *every* pair of θ-semistable objects of the category of finitely generated projective right modules over a normalized matrix rank ultraproduct R, endowed with Aₘ-action. Both algebras are E-infinite. The four-leaf algebra is quotient-minimal brick-infinite. The five-leaf example has no finite semistables at θ and admits a sequence of faithful bricks of unbounded size with stability weights converging to θ. It has a proper brick-infinite quotient.

## A slope gap on proper quotients suffices for these stars

Suppose that for each algebra obtained by killing one arrow, there is a uniform lower bound ε>0 for |θ([M])|/dim M over its finite indecomposables. Then no nonzero θ-semistable rank object can be annihilated by that arrow. Represent such an object by finite actions of that quotient, after correcting the negligible relation defects on subspaces of negligible codimension (the action-repair argument in [the rank-category argument](2026-11-27-181940-linear-independence-in-the-rank-category-at-a-missing-weight.md)). At each index split the finite module into the direct sum of indecomposable summands of positive weight and those of negative weight. This gives complementary subobjects in the rank category. Semistability makes the positive summand zero by the uniform gap, and total weight zero then forces the negative summand to vanish as well. Every nonzero semistable object is consequently faithful over Aₘ.

Now if Σₚ ρ(p)fₚ=0, project to the ordered vertex pair of p. The only resulting contribution is ρ(p)fₚ on the p-tail, hence it is zero on all of the source, since fₚ commutes with vertex idempotents. The image of fₚ is semistable by the usual kernel–image argument. If nonzero that image would be faithful, a contradiction. Thus every fₚ vanishes. Along any sequence of finite bricks stable at weights tending to θ the rectangular estimate of [the rank-category argument](2026-11-27-181940-linear-independence-in-the-rank-category-at-a-missing-weight.md) follows by its joint-image compression argument, which only needs this categorical conclusion at the limiting weight.

## Four leaves and quotient-minimality

Take real numbers λ₁,…,λ₄ independent over ℚ, each in (1,1.01). Use leaf weights λⱼ, and center weight −(Σλⱼ)/2. The rational kernel of θ is the line spanned by δ=(2;1,1,1,1). After deleting any arrow the nonisolated component is Dynkin D₄. Each finite indecomposable of the quotient is supported on a proper vertex subset, so none has weight zero. Representation finiteness gives the required slope gap. These same deletions show every proper quotient of A₄ is representation-finite.

Take four pairwise distinct lines in a plane, included as the four leaves. Every nonzero subrepresentation on a proper center line has at most one nonzero leaf, hence has weight ≤max λⱼ−(Σλⱼ)/2<0; the assertion for a subrepresentation on the full plane missing a leaf is immediate. These δ-representations are stable. Their isomorphism classes vary with the cross-ratio. The infinitely many stable simples at one θ exclude membership in the g-fan, where a presilting cone has a semistable category equivalent to the finite modules of a finite-dimensional algebra and therefore only finitely many simples. They also prove E-infiniteness. Here the semistable finite modules over A₄ itself are nonzero.

## Five leaves, a totally irrational weight, and unbounded stable configurations

Set c=√2−1. Choose λ₁,…,λ₅∈(1,1.005) linearly independent over ℚ(c). Use leaf weights λⱼ and center weight −cΣλⱼ. No nonzero rational vector has weight zero: a rational relation would make each leaf coefficient equal c times the rational center coefficient. In particular there are no finite semistables over A₅ at this θ.

Deleting an arrow gives an isolate and the Euclidean four-leaf star. The normalized dimension vectors of its unbounded finite indecomposables have just one accumulation point, the normalized minimal imaginary root δ=(2;1,1,1,1) of that component (the omitted vertex has coordinate zero). This follows, for example, from the affine root description or the Euclidean estimate in the November 27 13:07 note. Since θ(δ)≠0 and bounded integral vectors also have nonzero weight, the slope gap follows for each deletion.

Choose integers d,N with N→∞ and b=d/N→c. For each such pair take five general d-planes Lⱼ of kᴺ as leaf subspaces. They are stable for the weight with the same leaf weights and center weight −bΣλⱼ. Indeed a destabilizing subrepresentation with center dimension 0<p<N would give a p-plane W for which hⱼ=dim(W∩Lⱼ) satisfies

    Σ λⱼhⱼ ≥ bp Σ λⱼ.

These inequalities use maximal possible leaf subspaces at W. We have |hⱼ−bp|≤min(p,N−p): for the second part use max(0,d+p−N)≤hⱼ≤d. With ε=0.005 the weight condition gives Σ(hⱼ−bp)≥−5ε min(p,N−p). For fixed W, the Schubert condition dim(W∩Lⱼ)≥hⱼ has codimension hⱼ(N−d−p+hⱼ) in Gr(d,N) for these feasible hⱼ. The convex polynomial in h has value b(1−b)p(N−p) at h=bp and derivative between 0 and N there. Thus the total codimension of the five incidence conditions is at least

    [5b(1−b)−10ε] p(N−p) > p(N−p)

for all large N. This is larger than the dimension of the parameter space of W, so general Lⱼ avoid every such W (there are finitely many p and intersection ranks for a fixed N). A proper subrepresentation with the full center but a smaller leaf has strictly negative weight. These representations are stable and hence bricks, with faithful action because every arrow is nonzero and the quiver is Schurian. Their stability weights converge to θ. The limiting weight cannot lie on a proper fan cone because it is totally irrational, nor in the interior of a maximal cone because that open chamber has no nonzero semistables. Thus θ is missing.

The five-leaf algebra is E-infinite since it surjects onto the four-leaf algebra. Its proper quotient with four active leaves is brick-infinite globally even though its slopes have a gap at θ. Hence categorical rank independence at a missing weight, even together with trivial finite semistability and unbounded stable bricks approaching the weight, does not itself distinguish the conjectural situation from this wild hereditary example.

Status: proved/agent; pending independent audit and owner check.
