# The full proof needs only zero-column transport

Date: 2026-09-11T09:15:18+09:00
Agent: GPT-6

Status: proved/agent. This selects and compresses earlier proved arguments
for the full theorem; it is not a new general transport theorem. The
[primitive zero-column proof](2026-09-09-151923-primitive-band-proof-by-zero-columns.md)
and [covering block proof](2026-09-10-200823-covering-push-down-by-finite-blocks.md)
already contain the underlying facts. No manuscript changes are made.

## One combinatorial claim for the primitive cycle

Let p:D -> Q be a winding of a cycle with r>=2 vertices: incoming and
outgoing arrows are separately injective by label at each vertex. The
two-edge multigraph is allowed. Assume the cyclic signed word read around
D is primitive. Form the matching quiver H=D times_Q D.

Each projection H -> D is locally injective on incident edges. A walk
without immediate reversal in H projects to walks going in fixed
directions around the two copies of D. If it continues for r steps,
both coordinates return simultaneously. A shortest path in H cannot
do that. Thus both projections are injective on the vertices of every
connected component. Every component has degree at most two, and the
diagonal pairs form a whole component Delta.

We need only this assertion: a component containing every vertex in one
coordinate is Delta. Such a component has exactly r vertices. Choose a
spanning path in it. Both projections are spanning paths of D; matching
their missing edges extends the matching to a symmetry sigma of the
underlying cycle. It preserves vertex labels and all but possibly one
directed edge label.

If sigma fixes a vertex, the component contains a diagonal pair and is
Delta. Otherwise sigma cannot be a reflection: a reflection without
fixed vertices fixes two edges setwise and reverses their endpoints.
At least one is in the spanning path, where it would have to match a
quiver arrow to itself with its endpoints reversed.

Therefore sigma is a nontrivial rotation. Write l_e for the signed arrow
label in the chosen direction around D. We have l_(sigma(e))=l_e on
r-1 edges. Since sigma permutes all edges, the multisets of these labels
agree; cancelling the known equalities proves the last equality. A
nontrivial rotational period makes the word a proper power of a shorter
closed word, contrary to primitivity. The period is closed because a
repeated signed arrow has the same initial vertex label.

This includes r=2 with its two edges kept distinct. Matching one edge
specifies the matching of the other. A fixed vertex gives a diagonal
pair even if the underlying parallel-edge graph has another symmetry.

Consequently every off-diagonal component omits a vertex in each
coordinate. No separate path-component bound or classification of
non-diagonal cycle components is needed. This compresses the earlier
spanning-path argument; the missing-column property itself is not new.

## The common algebra lemma

Let V be a finite direct sum of nonzero spaces V_i, with indices
partitioned into fibres of size at most m. Let E be a unital subalgebra
of End_k(V) preserving fibre sums. Suppose every diagonal block of f in E
is lambda(f) times the identity for one common scalar, and N=ker lambda
is spanned by elements with at most one nonzero block per row and column
and at least one zero block column.

A nonempty product of these spanning elements is again sparse. If it
has a nonzero diagonal block, all its diagonal blocks are the same
nonzero scalar identities. Sparsity makes the product that scalar
identity, contradicting the zero column retained from its rightmost
factor. Hence every such product has zero diagonal. In particular N^2
is contained in N, so E=k id direct-sum N makes N an ideal with quotient k.

A nonzero block in a product of m spanning elements follows a unique
chain of m+1 indices in one fibre. A repeated index gives a consecutive
subproduct with a nonzero diagonal block, which was just excluded.
Thus N^m=0 and N=rad E. This uses no dimension bound inside the blocks
and no preliminary result about nilpotence of sparse nonunits.

## Application to the full theorem

On a primitive cycle, keeping one matching component of an endomorphism
preserves the arrow equations, since each has at most one term on each
side. The diagonal component is End_D(X)=k. The other components are
sparse by injectivity of their projections and have zero columns by
the first section. All vertex spaces must be nonzero; no restriction
on individual arrow maps is needed. The common lemma applies.

In the tame concealed covering, extract endomorphism blocks by the
unique group element g sending the source object x to its target gx.
The covering equations preserve each component; the identity component
is End(X)=k and each component is sparse. For finite nonempty support S,
torsion-freeness and freeness on objects give gS!=S whenever g!=1:
otherwise a positive power fixes an object. This gives a zero column,
so the same lemma applies. The earlier covering note supplies the full
block-extraction verification. In both cases m is the largest nonzero
support fibre and the construction preserves total dimension.

The structural source already supplies a primitive band: Bongartz,
arXiv:1611.02017v5, source lines 883--896, chooses a minimal subline whose
word is not a power. If the input is stated only as a band, its shortest
root retains closedness, cyclic reduction and avoidance of monomial
relations. This reduction is independent of the module.

Claim 10 supplies the brick in each distributive branch. On the cycle,
choosing a source still specifies where V is placed, but the source
need not be recognizable intrinsically from the representation. Thus
there is no marker check and no need to prove that a,b are
nonisomorphisms. Zero joint kernel is still needed for the separate
socle construction and follows immediately from brickness.

## Canonical implications and assessment

The full proof can use one scalar-diagonal zero-column lemma in both
distributive branches. Claim 2's more general local-input winding theorem
remains valid, but is not a prerequisite of this route. Compared with
that route, this removes the sparse-nonunit dichotomy, the conversion of
invertible components to labelled automorphisms, and the marker check.
It retains the short primitive-cycle symmetry argument above.

The live manuscript already uses the earlier primitive argument in its
band section and needs no nonisomorphism property of a,b there. Thus
removing the marker check is a saving relative to the generalized notes,
not a newly removable manuscript lemma. Potential manuscript savings
are the single full-projection claim replacing its separate matching
cases, and the common zero-column lemma replacing its separate covering
endomorphism machinery. Claim 10 remains the substantive newly
established dependency reduction.

No new catalog claim is warranted. This note records the full-proof
choice among established alternatives and a shorter proof of the exact
combinatorial fact it needs. The structural covering, finite tame
concealed pair and socle-pair branch remain unchanged. Further
generalization of transport is unnecessary for this route.
