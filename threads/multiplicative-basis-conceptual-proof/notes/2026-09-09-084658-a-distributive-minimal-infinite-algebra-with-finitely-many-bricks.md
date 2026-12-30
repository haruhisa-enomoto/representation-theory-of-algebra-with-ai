Date: 2026-09-09T08:46:58+09:00
Agent: Codex
Status: proved/agent; independent correctness and dependency audit passed

# A distributive minimal infinite algebra with only finitely many bricks

Work over an
algebraically closed field k of arbitrary characteristic and with right modules.
A brick means a module with endomorphism ring k.

## The example

Let Q have vertices c,e,x,b,f and precisely these six arrows:

c -> b, c -> x, e -> x, e -> f, x -> b, x -> f.

Let A=kQ/(all paths of length two), of dimension 11. Then A is distributive,
minimal representation-infinite, and brick-finite. Nevertheless it has explicit
Jordan-parameter families of indecomposables of dimension 6n for every n>=1.
Thus distributive minimal representation-infinite algebras do not necessarily
have infinitely many bricks. In particular a strategy requiring a full exact
embedding rep K_2 -> mod A for every such algebra cannot work.

This is an elementary node-gluing example. The investigation was prompted by
Mousavand--Paquette, *Biserial algebras and generic bricks*, arXiv:2209.05696v2,
local source `Biserial_algebras_and_Generic_Bricks--_Version_May_2025,_Accepted_in_MZ.tex`,
lines 450-514 and 1217-1218: their results distinguish minimal representation
infinity from brick infinity and explain the effect of gluing a source and
sink. No classification result or brick-infinity theorem is an input below.
No originality claim is made for the example.

## 1. Elementary separation for radical-square-zero algebras

For a split basic algebra with J^2=0, form its separated quiver: vertices i^+
and i^- for each original vertex, and an arrow i^+ -> j^- for every arrow
i -> j. For a module M set T_i=(M/MJ)e_i and R_i=(MJ)e_i. Each arrow gives a
well-defined map T_i -> R_j. The resulting separated representation has every
R_j spanned by incoming images. Conversely such a representation gives M by
putting M_i=T_i direct_sum R_i and sending T_i by the stated arrow map to R_j,
with all arrows zero on the R_i.

Choosing splittings of tops shows that every M is isomorphic to this
reconstruction. It also shows that

End_A(M) -> End_(separated quiver)(T,R)

is surjective with square-zero kernel: maps in the kernel send tops into the
radical and kill the radical. Isomorphisms of the separated representations
lift to module isomorphisms; decompositions correspond by the reconstruction.
Consequently M is indecomposable iff its separated representation is
indecomposable. In particular, if the separated quiver is a union of finite
paths and isolated vertices, the algebra is representation-finite.

The last implication uses only the elementary fact that representations of a
finite path with arbitrary arrow orientations have finitely many
indecomposables. Here are the required details. At a sink i, the map from the
sum of its neighboring spaces to its vertex space is surjective for an
indecomposable other than S_i; a nonzero cokernel would split off copies of
S_i. Replace the vertex space by its kernel and reverse the adjacent arrows.
At the resulting source, the inverse operation takes a cokernel. Kernel and
cokernel functoriality gives mutually inverse equivalences on the modules
without S_i as a summand; the source version is dual. Each such reflection
therefore preserves finiteness of the indecomposable set, with one simple
exception on either side.

Encode the orientations of successive edges by plus and minus signs.
Reflection at an internal sink or source swaps neighboring opposite signs;
reflection at an endpoint flips the end sign. Move a minus sign to the left
endpoint by adjacent swaps, flip it, and repeat. This gives finitely many
reflections to a linear orientation. For a linearly oriented path, regard its
sequence of linear maps as a graded nilpotent operator on the direct sum of
vertex spaces. Choosing homogeneous Jordan chains gives the interval
modules, of which there are only finitely many. Homogeneous chains can be
chosen by taking graded complements in the kernel/image filtration. This is
type-A linear algebra and holds in every characteristic. Exactness of the
separation construction is not asserted or used.

## 2. Distributivity and minimality

Every corner e_i A e_j is zero or one-dimensional: the diagonal is k e_i,
and off the diagonal only the six arrows survive. For any two-sided ideal I,
its corner subspaces therefore each have just two possibilities. As corner
decomposition preserves sums and intersections, the ideal lattice embeds as
a sublattice of a product of two-element chains. Hence it is distributive.

Every nonzero ideal contains an arrow. If one of its off-diagonal components
is nonzero, this is immediate. Otherwise it contains a primitive idempotent,
and every vertex is incident with an arrow, which also belongs to the ideal.

The nonisolated part of the separated quiver of A is the alternating hexagon

c^+ -- b^- -- x^+ -- f^- -- e^+ -- x^- -- c^+,

with arrows always from plus to minus. Killing any one arrow breaks the
hexagon into a finite path (the other separated vertices are isolated).
Section 1 implies that this arrow quotient is representation-finite. Every
proper quotient of A is its further quotient and is thus representation-finite.
Section 3 supplies infinitely many indecomposables, proving minimality.

## 3. Parameter families and their endomorphisms

For a vector space V with operator T, put V at c,e,b,f and V direct_sum V at x,
whose two summands are called the top and the radical summands. Define

c->b=id,  c->x=inclusion into the radical summand,
e->x=inclusion into the radical summand,  e->f=T,
x->b=projection from the top summand,  x->f=projection from the top summand.

Every product of two arrows is zero. The separated representation has one
copy of V at each of the six vertices of the hexagon, with five identity
arrows and the sixth arrow T. An endomorphism must have the same matrix C at
all six vertices, since deleting the sixth arrow leaves a connected path.
Its remaining condition is CT=TC. Thus its endomorphism ring is the
centralizer of T. The module endomorphism ring maps onto this centralizer with
square-zero kernel as in section 1. For T=J_n(lambda) the centralizer is
k[u]/(u^n), so the module is indecomposable. Any module isomorphism induces an
invertible intertwiner of T, so different lambda give nonisomorphic modules.
Their total dimension is 6n and their matrices are affine in lambda.

For n=1 the module has a nonzero nilpotent endomorphism from the top summand
at x to its radical summand. The parameter families therefore need not be
families of bricks.

## 4. Brick finiteness

A nonsimple brick cannot have both a nonzero S_x quotient and a nonzero S_x
submodule. If it did, their composite would be a nonzero endomorphism factoring
through the simple S_x, hence would have to be an invertible scalar, forcing
the whole brick to be S_x.

If either outgoing arrow at x acts nontrivially on M, then T_x is nonzero,
because all arrows kill MJ. If either incoming arrow at x acts nontrivially,
then R_x is nonzero and contains S_x, because J^2=0. Hence every nonsimple
brick has either both incoming arrows at x zero or both outgoing arrows at x
zero. In either case it is a module over one of two fixed proper quotients
of A. These quotients are representation-finite by section 2, and they
therefore supply only finitely many bricks. Adding the single simple S_x
still gives finitely many. This proves the assertion.

A full k-linear embedding of rep K_2 would preserve the scalar endomorphism
rings of its infinitely many regular simple representations. Its images
would be infinitely many bricks of A, contradicting section 4. Consequently
no such full embedding exists. This does not obstruct an ordinary (not
necessarily full) representation embedding: section 3 already gives one from
mod k[t], by the same top/radical argument.

## Program implication

The remaining distributive case cannot be reduced uniformly either to the
two-socle quotient construction or to a supply of bricks in the original
module category. The example does not refute more flexible extension
constructions, node separation, or module families whose endomorphism rings
retain a nilpotent ideal. It points to the latter generality as necessary if
one seeks a conceptual argument without the old covering theorem.

## A usable extension pair despite brick finiteness

The same example admits a non-brick replacement for a pair of orthogonal
bricks. Let U=S_b. Define V by setting V_b=0, putting k at c,e,f and k^2 at
x (top and radical summands), using the inclusions into the radical summand on c->x and e->x, the
identity on e->f, and projection from the top summand on x->f. In the
parameter convention of section 3 this fixes lambda=1.
Then length(V)=5, Hom(U,V)=Hom(V,U)=0, and

End_A(V)=k[epsilon]/(epsilon^2),
Ext_A^1(V,U)=k^2,
Ext_A^1(V,U) rad End_A(V)=0.

For the endomorphism assertion the separated graph is a connected path with
identity maps, so its endomorphism ring is k. The kernel consists of the
single top-to-radical map at x, of square zero. Thus V is indecomposable.

The projective cover of V is P_c direct_sum P_e direct_sum P_x, of length 9.
Its kernel is semisimple with constituents S_b^2, S_x, S_f: the two arrows
ending at b vanish in V, and the two pairs of arrows ending at x and f each
supply one difference relation. Because no projective in this cover has top
S_b, Hom(P_c direct_sum P_e direct_sum P_x,S_b)=0. Applying Hom(-,S_b)
gives Ext^1(V,S_b)=k^2.

The radical endomorphism epsilon has zero induced map on the top of V. Any
lift to its projective cover therefore sends that projective into its radical
(the cover identifies tops). As J^2=0, this lift kills the radical, hence
kills the kernel of the cover. Its induced action on Ext^1(V,U) is zero.
Thus the two-dimensional Ext space survives the radical of the endpoint
endomorphism rings. This verified pair suggests a broader extension criterion
which permits nilpotent endomorphisms of V; it does not assert that such a
pair exists in every distributive minimal representation-infinite algebra.

## Canonical implications

A strategy for the remaining distributive minimal representation-infinite case
cannot require infinitely many bricks or a full Kronecker embedding in the
original module category. The displayed non-brick extension pair is a checked
test object for a more flexible criterion. The [independent audit](2026-09-09-084658-independent-audit-of-the-distributive-boundary.md)
checked all proper quotients, the families, brick finiteness and the explicit
extension pair. No universal extension-pair detection theorem is established.
