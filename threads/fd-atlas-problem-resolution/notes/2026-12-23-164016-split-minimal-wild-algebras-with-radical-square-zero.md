# Minimal wild algebras with radical square zero and a split semisimple quotient

Date: 2026-12-23T16:40:16+09:00
Agent: Codex
Evidence: proved/agent. Input to [FDA23-024](../status/FDA23-024.md).

Let k be **any** field. We work up to Morita equivalence, so take A basic
with A/J a product of copies of k and J²=0. Then A=kQ/(all length-two
paths), by lifting idempotents and choosing arrow bases. Wildness means
the k-linear exact-functor definition in Atlas §2.2. In testing Nagase
minimality we can allow even additive full faithful exact functors without
imposing k-linearity. We first settle ordinary quotient minimality.

## Two facts about embeddings

Call a module generic if indecomposable, of infinite ordinary length
and of finite length over its endomorphism ring. A generically tame
algebra has finitely many generic isoclasses at each endolength.
Over every field this excludes wildness, by the representation-embedding
argument in [Tang, hexagon:2612.00517v1](https://hexagonmath.org/2612.00517v1),
TeX 2155–2352, used with the three-arrow Kronecker algebra. See the
[existing proof audit and preprint declaration](2026-12-06-105454-four-hexagon-preprints.md#00517-iii-minimal-wild-algebras-over-the-ground-field).
In particular no assumption on perfection is involved.

If mod B embeds fully faithfully and exactly into mod C and C is
generically tame, then B is generically tame. Here is the detail for
an abstract embedding. Put P=F(B). The isomorphism of rings
Bᵒᵖ ≅ End_C(P) supplies a central k-action on B by scalar maps on P,
finite-dimensional for this action. It need not coincide with the
given one. Endolength and the class of finite-length modules are ring
notions. After this change F is k-linear by presentations, and is
P⊗_B−. It extends exactly to all modules by filtered colimits and is
still fully faithful. Indeed the adjunction unit is an isomorphism on
finite modules by full faithfulness and Hom_C(P,−) preserves filtered
colimits. An infinite chain of submodules is preserved and the
endomorphism rings agree. The new endolength is at most a fixed multiple
of the old one by a finite right generating set for P. This proves the
assertion, including for different scalar conventions in the two
categories.

At the opposite extreme a strictly wild algebra has a full exact
embedding from a one-simple wild algebra. Take
`L=k⟨x,y,z⟩/(x,y,z)²`. The triple of maps 1,X,Y from one copy of V
to a second copy, zero on the second, gives wildness. Morphisms have
a common diagonal commuting with X,Y and arbitrary lower off-diagonal,
a square-zero error ideal. To embed mod L into the free two-generator
category one may use Brenner (Atlas Theorem 2.12), or any direct encoding
of a triple by a pair. Conversely, a one-simple algebra cannot be
strictly wild since any two nonzero modules admit a nonzero map through
the common simple. Thus no strictly wild algebra is Nagase-minimal
**for wildness**.

## Splitting and gluing

For later use start with any finite acyclic quiver H and identify
disjoint source-sink pairs, imposing exactly the zero compositions through
the identified vertices. Write C for the resulting algebra. This
includes A, via the separated quiver of Q, with i⁺ a source, i⁻ a sink,
and one i⁺→j⁻ for each i→j. Delete all isolated copies and identify
i⁺ with i⁻ when both occur. Isolated original vertices just give simple
blocks.

Gluing adds the two spaces at each pair. Conversely, at a glued vertex
split off the sum of the incoming images as the minus space and take
a complement as plus. All outgoing maps kill the minus space. This
works also in arbitrary dimension. Except for possible simple summands,
an H-module has the incoming images spanning each paired sink and
the outgoing maps jointly injective at each paired source, since
otherwise a simple summand splits off. On such objects the two
constructions are inverse up to isomorphism. A map on glued
representations preserves the incoming sums. Its diagonal part is a
map upstairs and its arbitrary extra blocks go from plus spaces to
minus spaces. They form a square-zero ideal. In particular gluing is
exact, preserves nonsimple indecomposables and reflects their isomorphism
classes. For any indecomposable infinite-length module downstairs its
split representative is indecomposable. If the former is endofinite,
each space of the latter is of finite length over its endomorphism
ring, since it is a subquotient for the downstairs ring acting through
the diagonal projection. These projections and the block splittings
also apply when a glued vertex has a loop.

Consequently C is generically tame if all components of H are Dynkin
or Euclidean. A representation-finite algebra has no generics, and a
connected tame hereditary algebra over any field has a unique generic
[Angeleri Hügel–Hubery–Krause, v2](https://arxiv.org/abs/2604.27528v2),
`generic-ART-revision-appendix.tex` lines 395–403 and 1054–1062. We use
the ordinary split Dynkin/Euclidean graph classification (Dlab–Ringel).
If the form

    q_H(x) = Σ xᵢ² − Σ_{arrows i→j} xᵢ xⱼ

is negative somewhere, kH is strictly wild as detailed below. Its
embedding composed with gluing proves k-wildness of C. We can ensure
the images have no simple summands by the construction with disjoint
supports below. Thus this criterion gives a dichotomy between
k-wildness and generic tameness for these C.

### Split hereditary inputs

For clarity, the strict assertion can be seen directly. An indefinite
connected graph contains either a triple edge or a Euclidean subgraph
and an incident edge to a new vertex. For a double edge or a shortest
cycle take that affine graph and one edge out of it. A graph on just
the shortest cycle has no chord. For trees use the degree-four star,
the two forks joined by a path or the one-fork arm test as in the
[graph bound](2026-12-23-162942-tame-monomial-algebras-and-labelled-trees-on-ten-vertices.md).
For a triple edge use 1,X,Y. In the other case discard unused arrows.
On the affine graph take an indecomposable with endomorphism ring k
and dimension ≥3 at the attachment. Using direct sums of this object
and the simple at the new vertex, the single edge can encode three
arbitrary maps by three independent vectors or covectors at the
attachment. Morphisms restrict on the two disjoint supports to scalar
block matrices. This gives a full exact copy of the three-arrow
Kronecker category.

Here and below use the elementary reflection functors at sinks and
sources. Replacing the space by the kernel of the incoming map, or
cokernel of the outgoing map, gives inverse exact equivalences on
the extension-closed subcategories with no summand the indicated
simple. This follows from the surjectivity or injectivity condition and
the kernel-cokernel sequence. On dimension vectors this is the simple
reflection, preserving the Euler pairing when orientation is reversed
at that vertex, by substitution.

On the affine graph start at a simple projective at a sink and reflect
at sources in repeated admissible full rounds. The defect ⟨x,δ⟩,
for the Euler pairing and positive null vector δ, remains positive,
while a simple at a source has negative defect. Thus one is never
stopped. The dimensions are unbounded. Otherwise the invertible round
action on the integer vectors has a periodic orbit, whose sum is fixed
and has positive defect. A fixed vector lies in the radical, since each
coordinate is changed just once per round so every reflection must fix
it. This contradicts positive defect. At round ends all coordinates
grow along a common subsequence by positive definiteness modulo δ and
q_H(x)=1. This proves the assertion at the original orientation.

We also record the finite analogue. For a Dynkin graph the positive
integral roots (nonnegative vectors of value one) are exactly the
indecomposable dimension vectors, one object per root, each with
endomorphism ring k and without self-extensions. Indeed repeated sink
rounds kill every indecomposable, by the same finite-orbit argument
with positive definite form. Conversely a root stays nonnegative
under sink reflection unless it is the simple being killed (a mixed
sign vector has value at least two). It reaches such a simple by
the same argument, and reversing reflections realizes it. Earlier
steps cannot give a forbidden simple on reversal, by nonnegativity
before that reflection. Ordering indecomposables by killing time,
nonzero Ext¹(X,Y) requires X killed strictly later than Y, since
reflection preserves extensions until a simple projective is reached.

## The thirteen graphs

Ordinary quotient minimality for A amounts to the separated graph
after omitting isolated copies being a single edge-minimal wild
bipartite multigraph, and to there being no isolated original vertices.
Indeed deletion of any arrow is a quotient. Conversely a nonzero ideal
in a connected nonsimple such A contains a nonzero arrow combination
with fixed ends. For an element outside the radical use multiplication
by an incident arrow and vertex projections, and within the radical
just use vertex projections. A change of arrow basis reduces to an
edge deletion. The preceding generic tameness assertion handles
arbitrary further quotients.

Here is the list up to undirected isomorphism.

* Triple edge, or a double edge with one extra leaf.
* Stars with arm lengths (1,1,1,1,1), (1,1,1,2), (1,2,6), (1,3,4)
  or (2,2,3).
* Two trivalent vertices at distance h=1,2,3,4, with two pendant arms
  at each, three of length one and the fourth of length two.
* An even cycle of length four or six with one extra leaf.

For completeness, a multiple edge gives the first alternatives.
A shortest simple cycle must have just one edge out by minimality,
and length ≥8 would leave a wild star of type (1,3,4) on cutting
the cycle. For trees of degree at least four the result follows
from adjoining one edge to the four-leaf star. For one trivalent
vertex minimize the three reciprocal arm sum below one, using arm
length plus one for each denominator. With two or more trivalent
vertices, start with a closest pair, their joining path and their four
additional neighbors. This affine D must be extended by exactly one
edge at one leaf. Distance ≥5 leaves a proper (1,2,6) star. These
tests give exactly the graphs displayed. Conversely they are negative
by enlargement of an affine graph, and cutting any edge leaves only
Dynkin and Euclidean components. For the cycles, a cut in the cycle
leaves arms of lengths 1,a,b with a+b≤5, omitting a zero arm. In the
two-fork case deleting a short leaf leaves either a path with a fork
of type (1,1,c), or a three-arm tree bounded by (1,2,5). Cutting an
internal path edge leaves at worst (1,2,3) on one side and (1,1,c) on
the other. The other deletions follow by shortening arms.

Orient each graph from one color to the other. Choose any partial
matching of sources to sinks and glue its pairs. This recovers every
minimal wild A. Repetitions are exactly graph isomorphisms preserving
the orientation and the matching, since separating again recovers both.
In particular no geometric scalar parameters are needed.
