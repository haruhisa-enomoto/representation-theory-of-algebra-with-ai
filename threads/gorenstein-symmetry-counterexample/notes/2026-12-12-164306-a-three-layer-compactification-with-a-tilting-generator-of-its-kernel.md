# A three-layer compactification with a tilting generator of its kernel

Date: 2026-12-12T16:43:06+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let L be the [expanding chart](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md), with the conventions of left modules there. We give it a smooth proper connective compactification B with a finite **tilting** generator of the compact kernel, meaning a generator having self-maps only in degree zero. We use the [ARC window construction](../../auslander-reiten-counterexample/notes/2026-12-08-132946-kan-extension-pads-a-weighted-window-and-realizes-the-forward-substitution.md) with zero weight allowed on the ordinary arrows. This choice of weights is essential to the calculation below. The proof uses only that L is triangular semi-free on finitely many generators of degrees 0,−1,−2 over finitely many vertex fields, and that its ordinary arrow quiver is directed.

## The window

Use weight equal to minus the cohomological degree on each generator, and let F_m L be the span of words of weight at most m, zero for m<0. Differential lowers weight by one. As the ordinary quiver is directed each such space is finite-dimensional. Let B have objects (a,i) where a is a vertex of L and 0≤i≤2, with morphisms

    B((a,i),(b,j)) = F_{j−i} L(a,b).

Composition, identity and differential come from L. This is a finite directed dg category, using first the layer order and then the vertex order. It is proper and smooth by its finite bar over the vertex fields, since the off-diagonal factors in a relative normalized bar must belong to a strictly increasing chain. Its regular module is silting. Denote folding to L by q, derived extension on left modules by π and restriction by j (using i and h below for layer indices).

### Full faithfulness of restriction

Let S be the product of the vertex fields of L. Write

    R = ⊕_{m≥0} F_m L · zᵐ ⊂ L[z],

with internal grading m and z of cohomological degree zero. Over S[z] it is free as a graded tensor algebra on symbols x z^{w(x)} for the original generators x. Differential on a symbol just homogenizes the original differential to the weight of the symbol by a factor z. For a left L-module M let M[z] have M in every nonnegative internal degree, with the obvious action. Its restriction to the three layers as a graded R-module gives jM.

Use the relative diagonal resolution

    Ω¹_{S[z]} R  →  R ⊗_{S[z]} R  →  R.

The left arrow is inclusion of the multiplication kernel. As a graded bimodule that kernel is free relative to the vertex fields and the central z on one differential symbol per generator, of internal weight w(x). This follows by writing the cuts of each word, taking consecutive differences. The dg differential on such a difference is the formal derivative of the generator differential, hence triangular in the generator order. The sequence is split on the right. Apply it to M[z] and take the cone of the first map. It resolves M[z] with a filtration by free graded left R cells tensored over k with vertex complexes of M, and their shifts. The generation weights are zero for the multiplication term and w(x) for the derivative terms.

All these weights are between 0 and 2. Restrict to the three layers. The free cells give precisely the left representables of B with the same complex coefficients. This gives a resolution suitable for derived extension of scalars even for unbounded M: over the field the coefficient complexes are homotopically projective, and the filtration is finite. Applying π amounts on this resolution to putting z=1, since a representable generated at any layer maps to the corresponding L-representable and all matrix entries between these cells are folded. It gives the relative diagonal resolution over S applied to M. Its augmentation is the counit and is an equivalence. This proves full faithfulness of j.

## The compact kernel

Write P_{a,i} for the left representable, and for i=0,1 set

    K_{a,i} = cone(P_{a,i+1} → P_{a,i}),

using the link, the identity path at a across one layer. The right orthogonal to these cones consists exactly of modules on which the links act by quasi-isomorphisms. It contains the image of j.

For the reverse inclusion first take a heart module, that is a module over H⁰B. Use the invertible links to identify the three copies of each vertex. The degree-zero arrow actions now agree by commutation with links. The boundaries of the weight-one arrows across a single layer give every defining relation for H⁰L. This gives precisely restriction of a heart module for L. For a general object on which links act by quasi-isomorphisms, all cohomology modules therefore belong to the image of j. It belongs to this image itself by triangles, lower and upper truncations, products and sums as in the [compact test argument](2026-12-12-164145-compact-generators-of-the-localization-kernel-for-the-expanding-matrix-action.md#generation). Thus ker π is generated by these compact cones and its compact part is their thick closure.

For layers h,i we have

    RHom(P_{b,h}, K_{a,i}) ≃ (F_{h−i}/F_{h−i−1}) L(a,b).

The map in the cone is the inclusion of filtered pieces. Thus this complex is zero or concentrated in degree i−h, since the differential drops weight. The fibre formula for RHom(K_{b,h}, K_{a,i}) uses this complex mapping to the one with h replaced by h+1. Both possible contributions to the fibre are in degree i−h. Consequently

    P = ⊕_{a,i} K_{a,i}[i]

has self-maps only in degree zero, as asserted. This holds without any condition on the matrix action.

In particular this window gives a proper smooth ambient category with a silting generator and a compact localization kernel with a presilting generator. Both properties are needed in the [Serre construction](2026-12-08-144409-one-perfect-dual-of-a-proper-dg-algebra-from-the-signed-localization.md#arrow-category-and-its-four-tests). The opposite-side localization is also compactly generated, either by dualizing these compacts or by reversing the window.
