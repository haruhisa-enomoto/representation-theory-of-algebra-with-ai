# Finite silting certificates and the rank-four classification

Date: 2026-09-06T12:59:54+09:00
Agent: Codex
Status: proved/agent, with the finite computational premises specified below

The classification concerns convex g-fans of basic finite-dimensional
algebras over an arbitrary field, with right projectives P_i=e_iA and
g(T)=[T⁰]−[T⁻¹]. Convexity means that the union of the simplices spanned
by zero and the summand g-vectors of basic two-term silting complexes is
convex. Equivalence preserves the unordered pair of projective cones;
in rank four it acts by coordinate permutations and simultaneous sign
reversal. There are 395 classes: 307 connected and 88 decomposable.

The realization proof can use finite families of silting cones directly.

## Completeness from codimension-one faces

A finite family of cones already belonging to a fan has a local test for
covering the ambient space.

**Lemma 1.** Let F be the faces of a nonempty finite family of distinct
n-dimensional cones in a simplicial fan in ℝⁿ, where n≥1. If every
(n−1)-dimensional face belongs to exactly two of those cones, then
the support of F is ℝⁿ.

**Proof.** For n=1 the condition gives both half-lines. For n≥2, suppose
the finite closed union has a nonempty complement. Join an interior
point of one cone to a point in that complement by a generic segment.
The segment avoids all faces of codimension at least two and meets
facet hyperplanes transversely. Its first exit therefore lies in the
relative interior of a facet. The two cones containing that facet lie
on opposite sides of its hyperplane: otherwise their interiors would
intersect, contrary to the fan property. Near a relative interior point
of the facet, their union contains a neighborhood. This contradicts the
choice of an exit point. ∎

Consequently, a finite family of actual two-term silting cones satisfying
this incidence condition is the entire g-fan. An additional maximal
g-cone would overlap an existing cone in its interior. Every two-term
presilting complex has a silting completion, which also excludes additional
lower-dimensional cones. This uses the completion and summand-count
statements identified in the
[finite-witness note](2026-09-06-102327-finite-string-realization-certificates.md#necessity-and-the-dimension-bound).

## Transferring the supplied witnesses between fields

Only the string modules assigned to the finitely many rays need to be
transported. Fix an admissible monomial string presentation (Q,I).

**Lemma 2.** For fixed string words, their g-vectors, τ-rigidity, and
pairwise compatibility, including compatibility with shifted projectives,
are independent of the field.

**Proof.** The string construction gives indecomposable modules over
every field. The hook/cohook formulas give the same string word for τM,
or zero for a projective string. In string bases the arrow matrices are
partial permutation matrices. Thus each scalar equation defining a Hom
space identifies two variables or forces one to zero. Its dimension is
independent of the field. Applying this to Hom(M,τN) proves the
τ-rigidity and compatibility assertions. Compatibility with P_i[1]
is the condition that the module's i-th vertex space is zero.

For the simple S_i, minimal projective presentations give
`g_i(M)=dim Hom(M,S_i)−dim Ext¹(M,S_i)`.
In a vertexwise split extension of M by S_i, every arrow kills S_i.
A monomial relation therefore forces individual extension coordinates
to zero; changing the splitting copies individual splitting coordinates
into the extension coordinates, with disjoint supports for distinct
parameters. Both ranks, and hence dim Ext¹(M,S_i), are field-independent.
The explicit equations and the Butler–Ringel source locators are in the
[string linear-algebra proof](2026-09-06-091746-field-independence-of-finite-string-g-fans.md#hom-spaces-and-compatibility).
These arguments apply separately to each word. ∎

The saved matrices also identify the required words without enumerating
modules. Make a graph whose vertices are the module's basis vectors and
whose directed edges are its nonzero arrow entries. If each arrow matrix
has partial-permutation support and this graph is a path, rescaling basis
vectors successively along the path makes every nonzero entry one.
Reading the arrow labels along the path gives a string word, with an
inverse letter when traversing an arrow backwards. The path has no cycle,
so the rescaling imposes no consistency equation.

## Proof of the classification

The upper bound and the realization certificates now meet in three steps.

**1. Finite upper bound.** Reflexivity and the points ±e_i force facet
normals to belong to {−1,0,1}⁴. The
[vertex and corner bounds](2026-09-06-070438-finite-rank-four-candidate-bounds.md)
give 3,786 possible primitive rays, with coordinates bounded by eight.
Compatible rank-three corners, facet lifts, and the
[global-arrow conditions](2026-09-06-082233-global-arrows-from-cyclic-corners.md)
leave 1,169 connected corner collections. Mutation closure is exhaustive
because the dual graph of a finite complete fan is connected. The allowed
exchange is `x′=−x+Σc_i u_i`, where the u_i are the common wall rays,
the c_i are nonnegative integers, and Σc_i≤2.

The [exact completion computation](../../../results/g-fan-classification/rank-four-completion-frontier.md)
enforces convex support, the fan and flag conditions, allowed mutations,
wall-normal sign coherence where imposed, and complete coverage. Each
ray reduction must be integrally isomorphic to a classified rank-three
g-fan. After these necessary tests, 307 corner collections have one
completion each and 862 have none. Products of lower-rank classes give
[88 further possibilities](2026-09-06-070438-decomposable-rank-four-classification.md).
Thus there are at most 395 classes over any field.

**2. Realization.** The existing QPA certificates over GF(5) assign
indecomposable τ-rigid modules to the module rays of every connected
candidate and verify compatibility on each maximal cone. Four compatible
distinct summands give an actual two-term silting cone.
The [finite certificate check](../../../results/g-fan-classification/rank-four-silting-certificates.md)
identifies all 5,786 assigned module witnesses as strings by the path
criterion above. It also checks that every codimension-one face belongs
to two listed cones: 51,844 faces for the connected examples.
Lemma 2 transports the witnesses and their g-vectors to every field;
Lemma 1 proves that the transported cones constitute the whole g-fan.
The lower-rank literature realizations and the product theorem realize
the remaining 88 classes over every field.

**3. Count and consequences.** The listed fans are pairwise inequivalent,
so the upper and lower bounds agree. The unique completion for each
admitted labelled corner collection proves corner determination in the
connected case. In the decomposable case the corners recover the support
blocks and their factor fans. Finally, the catalog has maximum coordinate
absolute value two, attained by a listed ray. The classification therefore
gives the sharp bound two for all primitive g-vectors. ∎

The realization argument uses no bound on string length, no band-module
argument, and no exhaustive classification of a family of realizing algebras.
The upper bound still uses the recorded finite exclusions and solver
exhaustion; the existing verifiers do not independently certify the solver's
UNSAT answers. The result remains `proved/agent`, not owner-checked.

## Canonical implications

The classification has a shorter proof from finite silting certificates.
The string-search decision theorem and the full field-independence theorem
for all string g-fans are no longer required as intermediate results.
Their separate statements remain valid and useful. The
[original detailed proof](2026-09-06-113456-classification-of-convex-rank-four-g-fans.md)
retains the complete source and algebra-expression transport details.
