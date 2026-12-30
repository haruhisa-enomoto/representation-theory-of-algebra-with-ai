# Which syzygy first sees precisely the positive singular extensions?

Date: 2026-12-06T16:29:42+09:00
Agent: Codex
Status: proved/agent

Let A be an ordinary finite-dimensional algebra and M a finite left module. Put h=sup{i | Extⁱ_A(M,A)≠0}, allowing h=−∞ when all these groups vanish and h=∞ when their degrees are unbounded. Write ΩᵈM for the dth syzygy, with Ω⁰M=M. No hypothesis on the field or on the injective dimension of A is required.

**Stable range.** For any integer d≥0 the following conditions are equivalent.

1. h≤d.
2. For every finite A-module N, the ordinary-to-singular comparison on maps M→N[i] is an isomorphism for i>d and is surjective for i=d.
3. Extⁱ_A(ΩᵈM,A)=0 for every i>0.

The first two conditions are the regular tensor bound and its converse by testing N=A. The first and third are dimension shifting in the first argument. In particular, once d reaches the bound, positive Ext from ΩᵈM to *any* module is computed by the singular category. [Proof of the regular tensor bound](2026-12-06-162010-the-adjunction-counit-and-the-least-possible-regular-ext-bound.md#optimality-among-realizations-of-the-same-comparison)

For two marked modules M,N and nonnegative integers a,b with a≥h_A(M), this gives a useful degree correction for i>0:

    Extⁱ_A(ΩᵃM,ΩᵇN) = Hom_sg(A)(M,N[i+a−b]).

In the quotient the short exact syzygy sequence identifies ΩU with U[−1], naturally up to the projective terms of the sequence. Thus a common syzygy preserves all positive singular degrees across a finite family once the individual regular bounds have been met. Unequal choices can turn a former degree-zero or negative singular map into an ordinary positive extension. This is the reason for using the same shift on a family.

Suppose the singular image of M is nonzero. There is a syzygy with vanishing positive Ext to itself and to A exactly when h is finite above and Hom_sg(A)(M,M[i])=0 for every i>0. The least such d is max(0,h). Indeed (3) is necessary and sufficient for the regular condition, and for these d the formula with a=b identifies the other test with positive singular self-maps. The syzygy stays nonperfect because its singular image is a shift of a nonzero object. This implication is the familiar last passage in the small ARC examples; the rule specifies both its necessity and the least syzygy. The original two regular bounds and the cubic comparison

## The number for a map of finite spaces

Let f:X→Y be simplicial, R=k Face(Y) and M the constant mark in the ordinary graph realizing restriction along f. Choose a finite scalar module orthogonal in every degree to its own regular algebra as the auxiliary coefficient. This is available over characteristic-zero fields using a known example. The ordinary and singular self-cochains are C*(Y;k) and C*(X;k). The preceding criterion and the cellular calculation give an explicit answer in terms of the map. For each face τ let e(τ) be the last degree of reduced cohomology of its barycenter fiber. Use −∞ for a nonempty acyclic fiber and −1 for an empty fiber. Then

    d = max(0, 1 + max over τ of (dim τ + e(τ))).

If X is nonempty and H^{>0}(X;k)=0, this is exactly the first syzygy for which both positive vanishings hold. If a positive scalar cohomology class on X survives, no syzygy has both vanishings. If X is empty the mark has zero singular image. The original module itself is self-orthogonal precisely when H^{>0}(Y;k)=0. The field enters twice here: in the homology of the actual fibers and in the existence of the chosen coefficient. With the independent positive-characteristic scalar coefficient one still obtains the same ordinary and singular cochains, but now the terminal regular columns are unbounded for X nonempty. [The local formula and its sharpness](2026-12-06-162942-cellular-duality-and-the-sharp-regular-degree-of-a-map.md)

Two examples give all possible finite values of d. Including a vertex in any n-dimensional finite complex with n≥1 gives X a point and gives d=n. Indeed every top open simplex misses that point. In a connected closed k-homology n-manifold each source face projective receives one class in degree n, and the projective at the chosen vertex receives one further class in degree one. To see this, the relative cohomology of the contrastar is one-dimensional in degree n. Its restriction to the point is zero in the derived category of k-vector spaces, since n>0. The relative target is k only at that vertex. The computation follows from the fiber of restriction. Thus restricting a sphere to its point simultaneously kills the ordinary orientation on passage to singularities and predicts precisely how far to pass along its resolution.

One can also keep **both** endomorphism algebras equal to k while prescribing d. The identity of an interval gives d=0 and one endpoint inclusion gives d=1. For d≥2 project the cylinder on S^{d−2} to the interval and cap its right-hand end by a cone, sending the cap to the right endpoint. Source and target are contractible, and cochains compare by a unital equivalence. The two nonzero regular columns each have exactly one k in degree d. The least syzygy can therefore be arbitrarily deep even though the whole enhanced ordinary-to-singular self-comparison is the same scalar equivalence. [The cone calculation and the regular diagram](2026-12-06-162942-cellular-duality-and-the-sharp-regular-degree-of-a-map.md#keeping-every-self-extension-fixed)
