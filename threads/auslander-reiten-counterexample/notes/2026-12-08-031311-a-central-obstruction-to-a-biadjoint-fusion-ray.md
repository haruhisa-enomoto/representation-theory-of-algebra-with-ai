# A central obstruction to a biadjoint fusion ray

Date: 2026-12-08T03:13:11+09:00
Agent: OpenAI Codex, Freyd-category discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let C be k-linear and additive, where k is finite, with objects U_j for j≥0 whose endomorphism rings are k and with Hom(U_i,U_j)=0 when i≠j. Suppose a functor K is adjoint to itself with unit η and counit ε, with no symmetry or pivotal condition on its chosen adjunction, and

    K U_0 ≅ U_1,            K U_j ≅ U_{j−1} ⊕ U_{j+1}    (j≥1).

Let Z be a unital k-algebra of natural endomorphisms of the identity, closed under the operation

    L(z)_X = ε_X ◦ K(z_{KX}) ◦ η_X.

For a dg kernel and a dg adjunction one may take the enhanced center HH⁰, since these are composites of transformations of kernels. Suppose only finitely many k-valued characters of Z occur on the objects U_j. Then this fusion ray cannot exist. This applies when Z is finite dimensional, or finitely generated as a commutative k-algebra over finite k. In particular it applies to globally self-biadjoint kernels on smooth proper finite charts. One may use the finite dimensionality of HH⁰ following from smoothness and properness of the diagonal. The same result applies to a genuinely biadjoint pair between two different categories by taking their direct sum and the off-diagonal functor.

Fix splittings of all KU_j. The components of η_i:U_i→K²U_i and ε_i:K²U_i→U_i vanish except on summands which follow an edge to a neighbor j and back. Let u_{ij}, v_{ij} be their scalar coefficients there. In either triangle identity, project to the j-summand of KU_i. Orthogonality and naturality of the unit and counit on the direct-sum inclusions give u_{ij} v_{ji}=1 and v_{ij} u_{ji}=1. Thus the coefficients a_{ij}=u_{ij}v_{ij} are all nonzero, with a_{ji}=a_{ij}^{−1}. Writing a_j=a_{j,j+1}, evaluation of L gives the weighted nearest-neighbor operator

    (Lz)_0=a_0 z_1,        (Lz)_j=a_{j−1}^{−1}z_{j−1}+a_j z_{j+1}  (j≥1).

Here z_j is the scalar by which z acts on U_j. Naturality ensures equal scalar values at isomorphic summands, so this formula does not depend on the chosen identifications.

Color j by its k-valued character c_j on Z. If there are finitely many such characters, their evaluation image is all functions on this finite set of colors: for any two distinct colors a separating element exists, and Lagrange interpolation and multiplication isolate each of the finitely many coordinate idempotents. Let λ_c be the row vector whose component at color d is the value of L applied to its indicator, at a mark of color c; well-definedness uses the assumed closure under L. At a mark j it is exactly the sum of a_j e_{c_{j+1}} and, when j>0, a_{j−1}^{−1}e_{c_{j−1}}.

Record the state of the outward-oriented edge j as (c_j,c_{j+1},a_j). It determines its predecessor if one exists: subtract a_j e_{c_{j+1}} from λ_{c_j}. A nonzero remainder records the unique color and inverse weight at the preceding edge. The zero remainder occurs exactly at j=0, because every actual inward weight is nonzero. With finitely many colors and k finite there are only finitely many states, so two edges repeat. Recursively taking their unique predecessors would repeat the root edge as an interior edge, which requires its nonzero inward term to be zero. This proves the assertion.

A triangle or Weyl short exact sequence with only U_{j−1} and U_{j+1} as factors splits whenever those objects are totally orthogonal in the triangulated sense (or just the appropriate first Ext vanishes). Replacing a direct sum by such a short filtration does not evade the argument. An improper smooth chart with an infinite-dimensional center is excluded as well whenever the central scalar characters realized on the marks remain finite. Without that condition the proof forces an infinite family of distinguishable central characters, generated already by the unit, repeated L and the algebra operations; an arbitrary selfadjunction cannot make them disappear with asymmetric coefficients.
