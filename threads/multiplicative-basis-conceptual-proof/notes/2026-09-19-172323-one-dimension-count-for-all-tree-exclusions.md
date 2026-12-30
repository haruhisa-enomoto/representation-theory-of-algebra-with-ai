Date: 2026-09-19T17:23:23+09:00
Agent: Codex (GPT-6)
Status: proved/agent

# One dimension count for all the tree exclusions

The local ray appendix repeatedly constructs an infinite brick family for
a small oriented tree, sometimes after a sequence of reflections. For the
contradiction being used, an infinite set of isomorphism classes of modules
of one fixed dimension vector suffices. One dimension count supplies that
conclusion for every orientation of every tree used there.

This alternative uses the elementary algebraic-geometric facts that the
dimension of an orbit is the dimension of the group minus the dimension of
the stabilizer, and that a finite union of locally closed sets has dimension
the maximum of their dimensions. It introduces no quiver classification or
reflection theorem. Readers wishing to avoid these two dimension facts can
retain the existing explicit families. The point is to make that exposition
choice concrete rather than describe the alternative as cost-free.

## A uniform criterion

Let Q be a finite acyclic quiver and k an algebraically closed field. For a
nonzero vector d of nonnegative integers put

    q_Q(d)=Σ_v d_v² − Σ_(a:v→w) d_v d_w.

**Lemma.** If q_Q(d)≤0, then kQ is representation-infinite. In fact there
are infinitely many isomorphism classes of representations of dimension d.

**Proof.** All arrow matrices form an affine space of dimension
N=Σ_a d_source(a)d_target(a). The change-of-basis group ∏_v GL_(d_v)(k)
has dimension D=Σ_v d_v². Its simultaneous scalar subgroup fixes every
representation, so each orbit has dimension at most D−1. The hypothesis
gives N≥D. The affine space cannot therefore be a finite union of orbits.
If kQ had only finitely many indecomposable types, Krull–Schmidt would give
only finitely many modules of the fixed total dimension Σ_v d_v, a
contradiction. ∎

The number q_Q(d) depends only on the underlying unoriented graph. In
particular, if a positive vector satisfies

    2d_v = Σ_(w adjacent to v) d_w

at every vertex, then q_Q(d)=0 for every orientation. Sum the displayed
identities after multiplying by d_v to see this directly.

## The four tree vectors and crowns

Arm entries in the table are listed from the centre outwards. The tree
with two trivalent vertices has a single edge between them and two leaves
at each of them.

| Underlying graph | Positive vector d | Σ_v d_v² = Σ_edges d_v d_w |
|---|---|---:|
| Four-leaf star | centre 2, all leaves 1 | 8 |
| Two adjacent trivalent vertices | both central vertices 2, all four leaves 1 | 12 |
| Three arms of lengths (3,3,1) | centre 4; arms (3,2,1), (3,2,1), (2) | 48 |
| Three arms of lengths (2,5,1) | centre 6; arms (4,2), (5,4,3,2,1), (3) | 120 |

Each row satisfies the displayed vertex equations. These are precisely the
relation-free tree shapes appearing in the local ray arguments, including the alternate
six-vertex orientations in the proper-product restrictions. A crown with
n lower and n upper points has its bipartite cycle quiver, no relations,
and d_v=1 throughout; both sums equal 2n. It satisfies the same criterion.

No rank, field-characteristic or orientation cases need be added. The
orientation independence follows from the formula before any graph is selected.

## Two single-relation categories

The same dimension argument removes two further matrix families in
`local-ray-geometry.tex`. It uses the additional elementary fact that the
nonempty zero set of one scalar polynomial in N affine coordinates has
dimension at least N−1. In each of the following categories, the two
endpoints of the single relation have dimension one, so it imposes at
most one scalar equation.

For the unequal-endpoint-action diagram, use the vertices and arrows

    u0→u1→u2→u3,    u0→v0→v2,    u2→v2,    u1→v1,

with the equality of the two paths from u0 to v2. Put dimension two at
u1,u2 and dimension one at all five other vertices. The arrow-matrix space
has dimension 14, the change-of-basis group has dimension 13, and the
single relation leaves a representation variety of dimension at least 13.
Every orbit has dimension at most 12, giving the contradiction.

For the second opposite-controls diagram, use

    u→c→d,    u→u′,    l→c→r,    l_d→d,
    with the path l→c→r equal to zero.

Put dimension three at c, two at u,d, and one at the other four vertices.
The arrow-matrix space has dimension 22, the group has dimension 21, and
the single scalar relation leaves dimension at least 21. Every orbit has
dimension at most 20. Again the displayed module family is unnecessary.

## Replacement scope

In
local-ray-restrictions.tex,
retain the exact checks that the selected homogeneous corner or quotient
is the path category of the displayed tree. Then invoke the lemma and its
table. The explicit E7/E8 flag-and-plane families, the reflection-functor
construction, the lists of reflections for the displayed orientations, and
the repeated six-vertex brick calculations are no longer needed for these
contradictions. The same applies to the crown and four-leaf star exclusions
in local-ray-geometry.tex.
The two additional counts above replace that file's unequal-action and
second opposite-controls matrix families as well.

The proof needs representation infinity, not an explicit brick family.
Thus the weaker conclusion supplied by the dimension count is sufficient
at each of these uses. This change does not replace the checks of omitted
factorizations or the case distinctions that produce the diagrams. The two
radical-square-zero families in the proper-product argument remain outside
these counts; no replacement for them is asserted here.

The criterion combines directly with the
[homogeneous-transfer argument](2026-09-19-165652-direct-homogeneous-transfer-and-exceptional-certificates.md):
the selected finite homogeneous category inherits finite type; a checked
tree quotient would inherit it; the one dimension count contradicts it.
The local argument can therefore use a single general exclusion mechanism
and four small integer vectors, with no local cyclic-cover construction or
orientation-specific module construction.

## Canonical implications

This is an optional proved/agent replacement for the representation-infinity
witnesses used by the existing local restrictions. It does not strengthen
those restrictions, supply a new classification, or remove their factorization
analysis. No new computational certificate or manuscript edit is made.
