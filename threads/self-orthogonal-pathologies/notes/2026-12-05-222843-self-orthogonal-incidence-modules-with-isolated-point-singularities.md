# Self-orthogonal incidence modules with isolated point singularities

Date: 2026-12-05T22:28:43+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let X be a finite triangulation of a connected closed k-oriented PL manifold of dimension d≥3 over a field k. Let P be a set of vertices, and consider covariant diagrams on the nonempty face poset of X that are local systems off P: every structure map with both endpoints outside P is invertible. In particular the face algebra has global dimension at most d. A family of distinct indecomposable diagrams of this kind has at most |P| members if its extensions in degrees d−1 and d vanish in every ordered pair, including self-pairs. The bound is sharp, already on diagrams supported at single points. If one member has nonzero restriction off P, they all do. In that case each member has scalar endomorphisms and is distinguished within the family by exactly one point where its stalk embeds with codimension one. No condition on the fundamental group, monodromy, rank or finite image of the local systems is required.

## The link and its top cohomology

First take P nonempty. Removing the marked vertices from the face poset leaves a space homotopy equivalent to the manifold with disjoint open balls removed at the points. Indeed in the barycentric subdivision each marked vertex has an open star which is a ball, and the omitted objects are incomparable. Equivalently shrink these neighborhoods first and retract their punctured collars to the subdivided links. The remaining manifold Y is connected. The supersimplices of each marked vertex have order complex its subdivided link, a sphere of dimension d−1. A local system on the complement restricts trivially to such a link. Choose paths and trivializations so that its fiber there is denoted V_{i,p}. An ordinary diagram Fᵢ consists of its complementary local system Vᵢ, point spaces W_{i,p} and maps α_{i,p}:W_{i,p}→V_{i,p}.

For H=Hom(Vᵢ,Vⱼ) the derived diagram Hom is the fiber of the difference of the two restrictions

    C*(Y,H) ⊕ ⨁_p Hom(W_{i,p},W_{j,p})
        → ⨁_p C*(S^{d−1}, Hom(W_{i,p},V_{j,p})).

On the first term this restricts to the links and precomposes with α_{i,p}; on the point terms it postcomposes with α_{j,p}. For a direct proof use the normalized diagram bar resolution: chains not meeting P give the complementary complex; an additional chain can start at exactly one marked point. The chains after that start comprise precisely the link cochains, with their degree shifted by one. Equivalently use the triangle for gluing the discrete point algebra to the complementary face algebra. The cohomology between complementary local systems is simplicial cohomology with Hom coefficients since every transition map is invertible.

Assume Vᵢ,Vⱼ are nonzero. Vanishing of Ext^{d−1} and Ext^d makes the following map an isomorphism:

    H^{d−1}(Y,H) → ⨁_p Hom(W_{i,p},V_{j,p}).

In particular every α_{i,p} is injective, by taking j=i: all maps from W_{i,p} to the nonzero fiber V_{i,p} must factor through α_{i,p}. Write C_{i,p}=V_{i,p}/W_{i,p}, with quotient q_{i,p}.

Under restriction the image of H^{d−1}(Y,H) inside ⨁_p Hom(V_{i,p},V_{j,p}) is the kernel of the boundary map to H^d(Y,∂Y;H). The latter is the space of coinvariants of one fiber of H, by relative top-dimensional duality. Explicitly, relative top cochains give one fiber per oriented top simplex. Coboundaries at interior facets identify neighboring fibers by parallel transport with the orientation signs, leaving their common coinvariants. The boundary map sends a link class to the class of its fiber in the coinvariants, with the boundary orientation. The dual map therefore takes a global local-system morphism g:Vⱼ→Vᵢ to its values at the boundary components. Here the trace pairing on the two oppositely ordered Hom spaces identifies the dual coefficients. The boundary map is onto: a single link component already maps onto the coinvariants.

Projection from the direct sum of the full fiber Hom spaces to ⨁_p Hom(W_{i,p},V_{j,p}) is onto with kernel ⨁_p Hom(C_{i,p},V_{j,p}). Its restriction to the image of the link restriction map is an isomorphism by the Ext calculation. Hence the boundary map restricts to an isomorphism on the indicated kernel. Dualizing gives the explicit isomorphism

    Hom_loc(Vⱼ,Vᵢ) → ⨁_p Hom_k(V_{j,p},C_{i,p}),    g ↦ (q_{i,p}g_p)_p.

An orientation sign for a chosen trivialization multiplies one whole coordinate by a fixed unit and does not affect the assertion.

## Recovering ordinary maps from the stalk quotients

An ordinary map Fᵢ→Fⱼ is a local-system map g:Vᵢ→Vⱼ preserving the W-spaces at every marked point. Its maps on stalks are then determined. In the preceding isomorphism for the reversed pair, the preservation condition says exactly that q_{j,p}g_p factors through q_{i,p}. All such maps are therefore specified freely and uniquely by linear maps C_{i,p}→C_{j,p}, independently at the different points. The specification is functorial under composition. In particular

    End(Fᵢ) ≅ ∏_{p:C_{i,p}≠0} End_k(C_{i,p}).

Its locality and the identity of the nonzero diagram force exactly one nonzero C_{i,p}, of dimension one. Two family members with the same distinguished point are isomorphic: the identity between their quotient lines lifts to a morphism and the inverse lifts as well, with composites determined on the lines. This proves the count for nonzero complementary local systems.

A diagram with zero complementary local system is a sum of point skyscrapers. A skyscraper at p as source and a diagram with nonzero local system as target have nonzero Ext^d by the top link term in the fiber formula. Distinct skyscrapers are mutually orthogonal in every positive degree, as is each skyscraper to itself. If P is empty then the local systems on closed X have top self-extension dual to their endomorphisms by the same oriented top cochain calculation, so the bound zero holds there too.

The bound can also be attained with nonzero complementary local systems. If X is a k-homology sphere and P is nonempty, let F_p be the constant rank-one diagram with its stalk at p replaced by zero. For a pair F_p,F_q the degree d−1 restriction is the projection from the boundary tuples of sum zero onto the coordinates other than p. It is an isomorphism, and Y has zero cohomology in degrees 1 through d−2. In degree zero of the fiber map, stalk morphisms fill every coordinate other than p and q. When p≠q the global scalar fills the remaining coordinate q, so the map is onto in every case. Thus these |P| diagrams have all positive extensions zero. Each has scalar endomorphisms, and ordinary Hom vanishes between different members.

## Odd dimension without an orientation

There is also a nonorientable version for odd d≥3 over an algebraically closed field. Assume the complementary local systems are semisimple and all positive diagram extensions vanish in every ordered pair. The same bound, description of the point defects and computation of ordinary Hom hold.

Write o for the orientation local system. Top relative duality now identifies the dual of the coinvariants with Hom_loc(Vⱼ,Vᵢ⊗o). Each complementary local system extends uniquely up to isomorphism across the point neighborhoods, since the links are simply connected. Its closed-manifold Hom cohomology vanishes in every degree strictly between 0 and d, on all pairs in the family. In degrees 1 through d−2 this follows from the fiber sequence since the links have no cohomology in those degrees and restriction from the closed manifold to Y is an isomorphism. In degree d−1 the composite from the closed manifold to the boundary is zero, while restriction to Y is injective and the link restriction from Y is injective by the same top extension test. These vanishings pass to direct summands of the local coefficient systems.

For each irreducible constituent L, the Euler characteristic of Hom(L,L) on the closed odd-dimensional manifold is zero by the cellular Euler formula. Only cohomology in degrees zero and d can contribute. Therefore Hom_loc(L,L⊗o) has the same dimension as End_loc(L), namely one, and L≅L⊗o. Choose one such isomorphism for each simple type. Taking that same isomorphism on every copy defines isomorphisms sᵢ:Vᵢ→Vᵢ⊗o that are natural for every map among the Vᵢ, by semisimplicity and the scalar endomorphisms of each simple. Trivialize o on each boundary sphere. The twisted top calculation now says f↦(q_{i,p}s_{i,p}f_p)_p is an isomorphism on ordinary local-system Hom. Naturality identifies each component with q_{i,p}f_p s_{j,p}. Precomposition on the target with the invertible s_{j,p} is invertible, so the untwisted quotient-map formula holds. The previous argument applies. When P is empty, the same closed-manifold Euler calculation on a nonzero local system precludes vanishing of all positive self-extensions in odd dimension.

## Canonical implications

On three-manifold face algebras, arbitrary changes of the stalks at finitely many points cannot turn mutually orthogonal local systems into an oversized ordinary family. The proof counts all possible local systems after these changes. The [punctured-manifold construction with two incidence comparisons](2026-12-05-155427-a-punctured-three-manifold-and-the-extension-groups-of-ordinary-poset-modules.md) uses additional strata and a different algebra.
