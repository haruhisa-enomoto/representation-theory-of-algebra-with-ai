# A globally Euler-isometric charge transfer with a singular fibre

Date: 2026-12-02T18:55:25+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

The [charge-wall construction](2026-12-02-185158-koszul-continuation-and-the-charge-wall-of-the-weyl-rectangle.md) can be realized by an ordinary bimodule over a rational finite-dimensional algebra. With an additional coefficient at infinity its action is an integral Euler isometry on the full ordinary Grothendieck group, including the curve direction. The singular affine fibre still forces infinite right regular injective dimension. The displayed split realization has infinite left dimension as well.

Take d=2 and four levels (s,j)=(0,0),(1,0),(0,1),(1,1) in that order. Over the projective line with coordinates [s₀:s₁] impose s₀(A−r u)=s₁u at each spatial input r. Each path component of the resulting sheaf algebra is the quotient of a trivial space of uncharged paths by the same space one vertical degree lower, twisted by O(−1). The displayed element is regular in every fibre of the uncharged algebra, including u at infinity. Multiplication is compatible with the spatial shifts of the charge. Thus these quotients are vector bundles. In particular they give the charged path spaces before and after restriction to the four vertices.

Use the graph of [s₀:s₁]↦[s₀:s₁+s₀]. For each (s,j) take the equal-slice column (c·id,μ) from the preceding note with k=1 and c=−(s₁+s₀). Give the source and the second target summand the bundle twist O(j), and give the first target summand twist O(j+1). The source and first target spatial index is s and the second target has index s+1. In both cases the vertical index before the twists is j+1. The output z′ acts diagonally. Both u′=cu and the ∂′ formula in the preceding note are homogeneous, since j increases by one when ∂ acts; its lower-left correction is −u a_i. The global charge equation on a target pair is the image of −s₀u a under the column. Thus the cokernel has the required left action. The nonzero section c makes the column injective as a map of path bundles on the curve. Its derived fibre at c=0 still uses the two-term complex.

Here is the full numerical check. Write P_v for the left projective bundle at vertex v and ΔP_v=[P_v(1)]−[P_v]. In vertex evaluation coordinates use ranks followed by degrees. The base change matrix from the ordered classes P_v, ΔP_v is the block matrix P=((C,0),(L,C)). The values below follow from the ordered Weyl monomials and the single regular equation. At displacement (x,y), the rank is h(x,y)=(x+y+1)(y+1) when y≥0 and x+y≥0, and zero otherwise. The degree is Σ_(0≤b<y) h(x,b). For the four ordinary projective bundles and for the displacement (1,1) their rank and degree matrices are
```
C  = (1 0 0 0; 2 1 0 0; 4 2 1 0; 6 4 2 1)
L  = (0 0 0 0; 0 0 0 0; 1 0 0 0; 2 1 0 0)
C+ = (6 4 2 1; 8 6 3 2; 12 9 6 4; 15 12 8 6)
L+ = (2 1 0 0; 3 2 0 0; 8 5 2 1; 11 8 3 2).
```
The rank matrix for the displacement (0,1) is
```
C′ = (4 2 1 0; 6 4 2 1; 9 6 4 2; 12 9 6 4).
```
Put J=diag(0,0,1,1). The column functor evaluated on the source basis has coordinates Q=((C+,0),(L+ + J C+ + 2 C′, C+)). Indeed the two copies of the first path row occur with twists differing by one, giving the rank contribution 2 C′ to the degrees. The projective-basis Euler matrix is D=((C+L,C),(−C,0)), where the upper left denotes the sum of the original C and L. This uses χ(O(n))=1+n and projective evaluation. Hence E=P⁻ᵗDP⁻¹ is the Euler matrix on evaluation coordinates. Direct multiplication gives det C+=1 and (Qᵗ E Q−D)₀₀=−16. The uncorrected transfer is invertible on the class lattice but fails the necessary Euler isometry.

At the fixed base point at infinity add a kernel supported on the pair (∞,∞). As a bimodule of the two fibre algebras, take simple left/right exterior products of the following multiplicities (both radicals act by zero):
```
N = (3I−J)C+ − 2 C′ = (10 8 4 3; 12 10 5 4; 6 6 4 4; 6 6 4 4).
```
On an input projective bundle it contributes zero rank and exactly column v of N to the output degrees. The corrected evaluation matrix is therefore Q_new=((C+,0),(L+ + 3 C+, C+)). The four displayed matrices give Q_newᵗ E Q_new=D. As P and Q_new are integrally unimodular, the corrected ordinary class transformation passes both graded reciprocal comparisons. The uncorrected and corrected comparisons here both include the full curve Euler term. Nothing at infinity changes the affine −1→0 transfer.

For ordinary realization take the sum of two consecutive line-bundle twists of each induced vertex projective. Choose their starting twists to decrease sufficiently rapidly in the path order (for instance an appropriate large negative multiple of s+2j). Higher Ext between these summands vanishes by projective evaluation and the line-bundle cohomology on the curve, including on the diagonal pair of consecutive twists. They generate: vanishing of all derived Hom from the two twists at a vertex forces the vertex sheaf complex to vanish. Equivalently resolve each vertex-supported complex using the finite directed filtration and the two generators of the projective line. The resulting endomorphism algebra, with the opposite convention for left modules, is finite dimensional and directed on the vertices with their twists. Every projective-bundle input to each displayed graph kernel gives an ordinary output sheaf. A common sufficiently positive post-twist makes all evaluations against the finite tilting sum have no higher cohomology. Its tilted functor is then tensor by an ordinary bimodule: apply the functor to the tilting sum with its right endomorphism action. This common twist is itself an integral Euler isometry, and may be applied before or after the numerical test. The skyscraper correction remains an ordinary direct summand.

The graph kernels are perfect over the base and over the two module sides. This follows locally from the finite directed relative projective resolutions and the smooth base. Their right adjoints on point pushforwards are those of the derived fibre functors, by tensor base change and restriction adjunction. Hence the [singular charge test](2026-12-02-185158-koszul-continuation-and-the-charge-wall-of-the-weyl-rectangle.md) applies, including with the common post-twist. For the uncorrected summand either finite side would force its invertible class action to be an Euler isometry. The (0,0) discrepancy excludes both. Finally the ordinary coefficient-summand implication of [Claim 59](../CLAIMS.md) transfers both infinities to the split correction. The affine right-side argument also excludes any graph modification at infinity preserving the stated affine kernels, regardless of whether it splits.

[Exact rank-degree verifier and its output](../../../results/gorenstein-symmetry-counterexample/charge-wall-euler.md).
