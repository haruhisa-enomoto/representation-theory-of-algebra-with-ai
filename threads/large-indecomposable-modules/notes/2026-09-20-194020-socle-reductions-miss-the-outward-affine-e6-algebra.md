# A representation-infinite tree missed by all socle corner reductions

Date: 2026-09-20T19:40:20+09:00
Agent: GPT-6
Status: proved/agent; no independent audit or owner checking.
Scope: the stated corner, quotient and forest-contraction reductions over infinite fields.

Let k be an infinite field. Let Q have a central vertex c and three arms

    c → u_i → v_i,    i = 1,2,3,

with every arrow oriented away from c, and let A = kQ. This is a
sixteen-dimensional split basic algebra. Its underlying graph is affine E₆.
The following statements give a direct proof that A is representation-infinite
and show that every corner quotient has representation-finite socle data.

## An explicit infinite family of bricks

For λ ∈ k, put H = k³ with basis e₁,e₂,e₃ and choose the three flags

    L₁ = ke₁          ⊂ P₁ = span(e₁,e₂),
    L₂ = ke₃          ⊂ P₂ = span(e₂,e₃),
    L₃ = k(e₁+e₂+e₃) ⊂ P₃(λ) = ker(x₁ + λx₂ − (1+λ)x₃).

Give c the space H, give u_i the space H/L_i, and give v_i the space
H/P_i, with the canonical quotient maps on the two arrows. Denote this
representation by M_λ. Its dimension vector is (3;2,2,2;1,1,1).

An endomorphism is determined by its map on H and is precisely an operator
preserving the three flags. Preserving the first two flags makes its matrix
diagonal. Preserving L₃ then makes all diagonal entries equal. Thus
End_A(M_λ) = k. An isomorphism M_λ → M_μ likewise has scalar central map,
so P₃(λ) = P₃(μ). The defining linear forms both have first coefficient 1,
which gives λ = μ. There are therefore infinitely many pairwise nonisomorphic
bricks, proving representation-infinite type without using the affine
classification.

## Every corner quotient has only Dynkin socle components

For a split basic algebra B with radical J, let T be any ideal contained
in J with JT = TJ = 0. Its socle quiver has vertices x⁺ and x⁻ for each
vertex x of B and dim_k e_y T e_x arrows from x⁺ to y⁻. Reversing all
arrows to use the convention of Bongartz's quotient construction has no
effect on representation type.

Consider a corner eAe. Every idempotent is conjugate to a sum of vertex
idempotents; here conjugation does not change the isomorphism type of the
corner. Such a corner is the path algebra on the chosen vertices, joining
successive chosen vertices along each arm. If c is retained, its quiver
is again an outward-oriented three-arm star, with possibly shorter arms;
if c is omitted, it is a disjoint union of outward paths. This follows
directly from the unique path between comparable vertices.

Every ideal in such a path algebra is spanned by paths: taking its
vertex corners isolates at most one path in each corner. Its quotients
are therefore monomial, allowing removal of vertices as well. In any such
quotient B, the two-sided socle of J has a basis consisting of the
nontrivial surviving paths which cannot be extended nontrivially at either
end.

For each endpoint y, all paths ending at y lie on its unique ancestral
chain. At most one can be maximal at its starting end: if two surviving
paths end at y, the shorter extends to the longer. Therefore each vertex
y⁻ has at most one incoming arrow in the socle quiver. A noncentral
starting point has at most one maximal outgoing path. The central point
has at most three, one along each arm. It follows that every connected
component of the socle quiver is a star with at most three edges, hence
of Dynkin type A₁, A₂, A₃ or D₄.

Because every corner e_y B e_x has dimension at most one, any choice of
T is spanned by a subset of these socle paths. Its socle quiver is a
subquiver of the preceding Dynkin components and is representation-finite.
In particular, no such corner quotient has a two-dimensional socle corner.

The same argument applies after forest contractions. Contracting arrows
of an outward-oriented tree merges connected subtrees and leaves another
outward-oriented tree with at most one branching vertex and at most three
arms. There are no relations initially, so the contracted algebra is exactly
the path algebra of that tree. Iterated contractions, corners and monomial
quotients retain the same shape; in a contraction of a monomial quotient,
relations remain monomial, and a relation that becomes an identity simply
kills its vertex.

## Radical-square-zero reductions also fail here

Any radical-square-zero algebra obtained by these operations has separated
quiver with the same restrictions: every negative vertex has at most one
incoming arrow, and a positive vertex has at most three outgoing arrows.
Every component is one of the same Dynkin stars. Such a split algebra is
representation-finite by the separated-quiver criterion. Thus neither the
radical-square-zero reduction nor the generalized socle-quiver construction
can serve as the entire proof after these operations, even on this hereditary
representation-infinite example.

This is a limitation of specified reductions, not a limitation on full exact
Kronecker embeddings into A, on the existing concealed construction, on
arbitrary localizations, or on other module constructions. All computations
above are symbolic proofs; no finite-field numerical test is being used.

## Canonical implications

The proposed universal socle-quiver or radical-square-zero reduction through
corners, quotients and forest contractions is refuted. This is a boundary
for proof simplification, not a change to the large-indecomposable theorem.
