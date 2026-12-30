# Two-term mapping cones of a compatible pair and their finite wedge

Date: 2026-12-07T00:10:02+09:00

Agent: OpenAI Codex, algebra families discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field. Fix compatible two-term presilting objects X,Y of K=K^b(proj A). All shifts are cohomological, with the original two-term window in degrees −1,0. The objects need not be indecomposable. For p,q≥0 call (p,q) feasible if some map f:X^p→Y^q has cone in the two-term window up to homotopy. Put W=Hom_K(X,Y). Take minimal representatives, so top maps in degree −1 depend only on the homotopy class. For each primitive projective vertex v let U_v and V_v be the multiplicity spaces of the indecomposable projective P_v in degree −1 of X and Y. Let W_v be the image of W acting by degree −1 top matrices U_v→V_v. Set

    σ=min_{v,0≠L⊂U_v} dim(W_v L)/dim L,    σ=+∞ if all U_v=0.

This is rational when finite, since only finitely many pairs of dimensions occur. The rational rays of feasible shapes, allowing positive multiples, are exactly p≤σq. For 0<σ<∞ the endpoint has a feasible positive multiple. If A is E-finite, the *entire real wedge*

    { q[Y]−p[X] : p,q≥0, p≤σq }

is contained in the union of finitely many two-term silting chambers of A. In particular it contains only finitely many indecomposable presilting rays of A, including rays not known to be mapping cones. When X and Y are linearly independent in K_0 this bounds both multiplicities of every indecomposable two-term presilting cone of a map X^p→Y^q. In all cases the number of isotypes of these indecomposable cones is finite.

The analogous result for several source and target types has a rational polyhedral feasibility cone. Its rational points are the shapes with two-term cones after a common positive dilation. On each such shape with an actual feasible map, the generic matrix between the objects is open under the source and target automorphism groups whenever A is E-finite. No finiteness of the *whole* polyhedral wedge in more than two variables is asserted.

## Feasibility

The cone has degree −2 term (X^−1)^p with differential into (Y^−1)^q⊕(X^0)^p represented by (f^−1,−d_X). Cancellation of the entire bottom degree is equivalent to this map being a split monomorphism, or to its maps on all projective tops being injective. The d_X part has zero top. The set of tuples giving these simultaneous injections is a Zariski open in W⊗Mat_{q,p}. It is nonempty exactly when each separate top test has a solution, since projection of W onto the coefficient space W_v is onto and the common parameter space is irreducible. For an individual test, the shrunk-space criterion for full column noncommutative rank after a matrix blowup (as in the Nov 28 15:59:05 test and Dec 6 22:01:20 semisimple extension note) is equivalent to

    q dim(W_v L) ≥ p dim L   for all L⊆U_v.

For an arbitrary subspace T⊂U_v^p take L to be the sum of its projections onto the separate copies. All coefficients are independently variable, so the span of the images of T is (W_v L)^q. Then dim T≤p dim L. Conversely test T=L^p. Take a common multiple of the finitely many blowup sizes. For several X_i,Y_j the same proof using L_i⊂U_{i,v} gives the inequalities Σ_i p_i dim L_i ≤ Σ_j q_j dim(Σ_i W_{ji,v} L_i). Every numerical signature is from a finite list, proving polyhedrality.

## Openness on the feasible locus

Write X',Y' for the repeated source and target and let X'→Y'→C→X'[1] be a cone triangle, with maps f,i,π. There is a surjection

    Hom_K(X',Y') → Hom_K(C,C[1]),    z ↦ i[1] z[1] π,

with kernel End_K(Y') f + f End_K(X'). Indeed apply Hom(−,Y'[1]) to the triangle using Hom(Y',Y'[1])=0. Apply Hom(C,−) to the shifted triangle using Hom(C,X'[2])=0, which follows from presilting. Finally every map C→X'[1] factors across π by Hom(Y',X'[1])=0. These give the surjection and kernel. Thus positive first self-Hom is exactly the tangent cokernel for the matrix problem of f. The computation holds whether or not the cone is two-term.

Fix a feasible f and choose linear representatives of all morphism classes by chain maps. In a neighborhood of f cancel the split bottom differential using pivot blocks on projective tops. This gives a family of differentials between fixed projective terms in the two-term window: to justify regularity, complete the split embedding at f by a fixed complementary projective summand and keep this completion invertible on the open, then invert it as a linear isomorphism. For the resulting point in the affine space of all differentials with those terms, the derivative coming from a variation z of the chain-map parameter represents i[1] z[1] π in the tangent cokernel. Before cancellation it is just the variation of the upper-right block of the cone differential; the derivative of the change of bases contributes a coboundary, and deleting the contractible identity block preserves homotopy classes. Thus varying the map together with automorphisms of the two remaining terms has surjective derivative. Both domain and target are smooth, and the resulting map dominates the entire affine space. In E-finite type that affine space has a rigid generic point (if the two terms have common projectives, append their contractible identity maps to a minimal rigid representative of the signed class). Some feasible f therefore has rigid cone, and by openness the same holds generically.

## Bisection

Suppose 0<σ<∞ and take a feasible endpoint (p₀,q₀). Choose f at that shape with rigid two-term cone C. Then Hom_K(Y,C[1])=0 by the shifted triangle and Hom_K(Y,Y[1])=Hom_K(Y,X[2])=0. Claim 2's one-sided-orthogonal bisection applies in A directly to Y,C. The cone spanned by [Y] and [C]=q₀[Y]−p₀[X] lies in finitely many silting chambers. This is the entire displayed wedge. In a fan, a ray in one of these finitely many cones is a face of that cone. If σ=0 there is just [Y]; if σ=∞ the pair Y,X[1] is two-term presilting at each endpoint and still has the required one-sided vanishing. If either endpoint is zero or they are collinear the same conclusion holds, with only the actual directions retained.

For a labelled irreducible family of algebra laws, this excludes a generic counterexample certificate formed from a fixed pair of compatible two-term objects on the geometric generic fibre and an unbounded sequence of pairwise distinct indecomposable two-term cones of matrices between their sums. There is no scalar-brick or subquadratic endomorphism assumption. The argument permits the two objects and the corner actions to depend on the family parameter. It does not apply to a shape-dependent pair of objects or to an embedding that only preserves brick images rather than the displayed triangulated cones.

## A hereditary quotient of the matrix problem in arbitrary rank

Fix a sign partition T_i (source), T_j (target) of a basic two-term presilting T, so the full finite family is compatible. Suppose that there is an idempotent-preserving algebra map from End_K(T) (with the composition-side convention taken consistently) to the additive category of projectives of a bipartite path algebra H on precisely these labels. Suppose that its maps on every source-to-target Hom space are onto the full arrow spaces, and that the induced actions on matrix tuples are the scalar row and column groups on the H side. The latter holds automatically for such an algebra homomorphism, since the same-side Hom spaces in the bipartite category consist only of scalars on each label. This includes quotienting by ineffective corner radicals but permits nonzero discarded cross coefficients and arbitrary radical homotopies upstairs.

Then for E-finite A the hereditary Euler form q_H is strictly positive on every nonzero real point of the two-term feasibility cone Π in this sign orthant, and q_H(x)≥ε‖x‖² there. In particular there are only finitely many feasible integral shapes whose image under this hereditary quotient is the dimension vector of an indecomposable real or isotropic H-root. This rules out persistent branches obtained from such hereditary indecomposable images even when the source and target lists each have multiple objects and the chain endomorphism algebras upstairs have quadratic growth.

Indeed each nonzero rational point in Π, after multiplying to an actual feasible shape, has an orbit open under automorphisms of the matrix terms in add(T) as proved above. Projection of its open orbit onto the affine H-arrow space is a nonempty open, since the cross map is a surjective linear map. Its image lies in one ordinary H-base-change orbit; alternatively the endpoint automorphism groups surject onto all separate scalar matrix groups. Therefore the H-arrow space at this multiple admits an open orbit. The scalar kernel contributes dimension ≥1, hence q_H>0 at the original rational point. By density, q_H≥0 on Π. If q_H vanishes at a nonzero real point of Π, the point lies in the relative interior of a rational face. On the linear span of that face, any directional derivative there vanishes and the Hessian is positive semidefinite, so the point lies in the nullspace of the rational symmetric form restricted to that span. That rational nullspace meets the relative interior of the face in a nonzero rational vector by density. Contradiction. Compactness of the normalized section gives the gap. A real root has q_H=1, an isotropic root q_H=0, proving the assertion.
