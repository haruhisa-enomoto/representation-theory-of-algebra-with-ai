# Invariant row and column spaces give exact expansion inequalities on both diagonal modules

Date: 2026-11-18T16:05:55+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [matrix test for full Asai](2026-11-18-160103-disjoint-tensor-extensions-test-the-row-and-column-spaces-of-one-unrestricted-matrix.md). Thus L,R commute on a finite space E, S⊆E⊗P is L-invariant, T⊆E⊗Q is R-invariant, and (S⊗Q)∩(T⊗P)=0. We may take P,Q nonzero. Appending an unused one-dimensional direct summand to either test space does not change any of its intersections. Put D_S=(E⊗P)/S as an L-module and D_T=(E⊗Q)/T as an R-module.

**Theorem.** Finite witness existence is equivalent to a pair of simultaneous full-column expansion inequalities for some finite lists of R-modules and L-modules. With the two lists prescribed, the possible multiplicity vectors up to common amplification form an explicit rational polyhedral cone. This includes witnesses at every special rank of the unrestricted tuple. Over the algebraic closure, if the sum of the dimensions of the distinct indecomposable types on one diagonal is at most d, the cone has a nonzero witness using at most 1+d(dim P+dim E dim Q) types in total when this is the R diagonal, and with P,Q exchanged on the L diagonal. The retained lists are sublists of the original witness's lists.

## Passing to the two module actions

For an unrestricted witness g:U→E⊗V put X=R im g and Y=L row g, where row g is obtained using all of V*. These are an R-module and an L-module. Write y(l,φ) for l times the row of φ∈V* and x(r,u) for r times the column at u∈U. Define an E-valued pairing by

    b(y(l,φ),x(r,u)) = l r (1⊗φ)g(u).

This extends to a well-defined bilinear map on Y×X. A zero combination of columns stays zero after applying φ and l. A zero combination of rows evaluates to zero on u and stays zero under r, using commutation. It is L-linear in Y and R-linear in X. The following two maps are injective:

    X⊗P → Hom_L(Y,D_S),       x⊗p ↦ [y↦b(y,x)⊗p mod S],
    Y⊗Q → Hom_R(X,D_T),       y⊗q ↦ [x↦b(y,x)⊗q mod T].

Indeed test the first on all the unmultiplied rows of φ. Vanishing puts the element of X⊗P in S⊗V and the incoming witness equality makes it zero. For the second use all the unmultiplied columns at u and the outgoing equality. This direction is valid in arbitrary dimensions.

Conversely, with X,Y finite and nonzero, an E-valued pairing linear for these two actions and satisfying both injections gives a finite witness. Use U=X and V=Y*, with the tuple obtained from the pairing. Its columns and rows are already R- and L-invariant, respectively. Since P,Q are nonzero the column and row maps themselves are injective. The two displayed maps are exactly the two intersection tests. In this converse finite dimensionality identifies all the rows with Y. For an infinite original witness the preceding direct construction of its pairing used the full row space.

## The two polyhedral inequalities

Let X_i be a finite list of nonzero R-modules and Y_j a finite list of nonzero L-modules. Let G_ij be the space of pairings Y_j×X_i→E that are linear over L and R in the respective arguments. For h∈G_ij write

    A_ij(h): X_i⊗P → Hom_L(Y_j,D_S),
    B_ji(h): Y_j⊗Q → Hom_R(X_i,D_T)

for the two maps above. For H=(H_i⊆X_i⊗P) and J=(J_i⊆Hom_R(X_i,D_T)) define

    r_j(H) = dim Σ_i A_ij(G_ij) H_i ,
    k_j(J) = dim {v∈Y_j⊗Q : B_ji(h)v∈J_i for all i and all h∈G_ij} .

For multiplicities a_i,b_j≥0 the conditions are

    Σ_i a_i dim H_i ≤ Σ_j b_j r_j(H)        for all H,
    Σ_j b_j k_j(J) ≤ Σ_i a_i dim J_i        for all J.

To see this take X=⊕X_i^(a_i), Y=⊕Y_j^(b_j) in integral multiplicities. Each pairing is given by independent matrices of elements of G_ij. For a subspace in ⊕(X_i⊗P)^(a_i) sum its coordinate projections at each type to get H_i. Its span under the incoming block operators is the direct sum of b_j copies of the respective Σ_i A_ij(G_ij) H_i. Its dimension is bounded by Σ_i a_i dim H_i, attained by taking the full coordinate powers of H_i. Thus the first inequality is exactly the condition that the incoming operator space have no shrunk subspace. In the second direction one can start with arbitrary subspaces K_j⊆Y_j⊗Q and their image spans J_i at the target. They satisfy K_j⊆the space defining k_j(J). Conversely taking those maximal inverse-image spaces gives the displayed inequality from the ordinary expansion condition. Unused coordinates on the R side may be omitted; in the inverse-image formula take their J_i to be the full target when testing the strongest bound.

The [matrix blow-up theorem](2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md#why-equality-of-the-bounds-suffices) now gives injectivity at some common amplification for each of the two block spaces. At a common multiple both injective loci are nonempty opens of the same affine space of actual pairings, since each evaluated block comes from an element of its G_ij. They intersect over the algebraic closure. Positive mass on either side forces positive mass on the other by the inequalities on the full domains. For rational multiplicities, first clear denominators. Geometric witnesses descend after a finite extension as in the unrestricted matrix test. There are only finitely many integer dimension tuples for the fixed lists, so these linear inequalities give a rational polyhedral cone. Any finite witness gives a point by the pairing construction applied to its actual invariant spans. This explains why special ranks missed by the [unrestricted generic functions](2026-11-18-160150-two-piecewise-linear-rank-differences-for-the-unrestricted-witness-matrix.md) are included.

## Bounding the support of a ray

Choose a nonzero extreme ray of the feasible cone on the original two finite lists. Work on its strictly positive support, with s R-types and t L-types. It is still an extreme ray of the problem on these lists since zero extension preserves feasibility. The coefficient rows of the tight inequalities have rank s+t−1: otherwise one can perturb in two directions independently of rescaling while remaining in the cone, since all other distinct rows have strict slack.

For incoming inequalities r_j is submodular on the product lattice of the H_i. Images add on sums and the image of an intersection is contained in the intersection of the two image spans. The coordinates dim H_i are modular. The positive weights b_j on the ray imply that its tight H form a lattice and every r_j is modular on that lattice. On the outgoing side k_j is supermodular, since the inverse-image spaces intersect on meets and their sum lies in the inverse-image space for the join. The same reasoning gives a tight lattice with every coordinate modular. Each contains zero as a tight element; on the outgoing side feasibility at J=0 forces k_j(0)=0 for positive b_j.

For a modular vector on either tight lattice all its rows are subset sums of increments along a maximal chain from zero. Intersect an arbitrary tight element with each chain term, then add the preceding term. This lies between successive terms and equals one of them by maximality. Modularity identifies the increment of the intersected chain with zero or the corresponding full increment. [The one-diagonal chain argument](2026-11-18-124715-bounding-old-summand-types-and-source-multiplicities.md#a-vertex-uses-few-old-types) The two chain lengths are at most the respective sums of the ambient subspace dimensions, giving

    s+t ≤ 1 + Σ_i (dim X_i dim P + dim Hom_R(X_i,D_T)) .

The reflected argument bounds s+t by 1+Σ_j (dim Y_j dim Q+dim Hom_L(Y_j,D_S)). These estimates use the retained lists and hence also the original ones. They prove the dimension-only bounds in the theorem.

## A necessary size condition at specialization

For any fixed d,b, a hypothetical infinite-only test has one dense arithmetic open on which no finite geometric witness has both the sum of the dimensions of its distinct R-types at most d and all its L-indecomposable dimensions at most b. The same holds with the sides exchanged. This excludes even arbitrarily many different bounded L-types against a bounded list on the R side.

Indeed the ray bound leaves only boundedly many types and all retained dimensions are bounded. Every integer entry of every defining row is bounded in terms of d,b and the fixed data: use the dimensions of X_i⊗P, Y_j⊗Q and the two Hom targets. Maximal minors of s+t−1 independent tight rows therefore bound the primitive integral coordinates of the retained ray, uniformly in the field. For those bounded shapes the required common amplification can itself be bounded uniformly. Parameterize the fixed-size algebra actions, test data and retained modules by their matrices. Stratify into finitely many locally closed sets on which the G_ij and the evaluated targets have constant matrix ranks. Through each stratum the spaces of pairings are vector bundles. For each common amplification the image of the two full-rank conditions is open on the stratum. The opens for factorial amplifications are increasing by direct sum, and stabilize by Noetherianity. Every feasible point belongs to their union by the blow-up proof. Taking the maximum over the finitely many shapes and strata gives a uniform finite witness-size bound. The finite-field specialization criterion in a failure excludes this bound on a smaller open. [Witness dimensions at specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion)

## Canonical implications

Fixing the two diagonal module types gives full-column tests on a free affine space of pairings. The finite-type support estimate and specialization condition concern the actual invariant column and row spans and remain effective when one diagonal has arbitrarily many distinct indecomposables of bounded dimension.
