# Reciprocal module extensions and the middle cocycle insertion

Date: 2026-11-19T12:51:02+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.
All dimensions and homological conclusions below follow symbolically over
an arbitrary field. Paths are multiplied in traversal order.

## The determinant and the modules

Take a line with vertices 0 through 4. At step i put a distinguished
arrow a_i and an arrow space V_i of dimensions (1,r,s,1), where r,s
are positive. Impose exactly the monomial relations V_i V_(i+1) = 0.
Call the resulting directed algebra Gamma and put G_ij = dim e_i Gamma e_j.
For a functional p on V_1 let M_p be the right module with k at each
vertex, all a_i acting as the identity, V_1 acting by p, and the other
V_i acting by zero. For distinct p,q use the two bimodules

    J_1 = DM_p tensor M_q,      J_2 = DM_q tensor M_p.

A map between the two thin modules is a common scalar at all vertices
and the distinct functionals force it to vanish. Thus each diagonal
ordinary tensor over Gamma is zero, whereas both cross tensors are
one-dimensional. In particular the directed-base trace test passes.

For every square-zero extension A by J_1 plus J_2, C(A) is G plus twice
the all-ones matrix. To compute its determinant, resolve the right
simples. In rad P_i the summand a_i Gamma is projective. For each basis
arrow b in V_i, the summand b Gamma has projective cover P_(i+1) whose
kernel is the direct sum of the right ideals b' Gamma for basis arrows
b' in V_(i+1). This follows by prefixing the nonzero monomial paths by
b. Thus G^(-1) has diagonal 1, first upper diagonal minus the total
arrow counts, and entry (-1)^d times the product of the intervening
V-dimensions at each distance d >= 2. In particular gldim Gamma = 4 and

    1^T G^(-1) 1 = 5 - (6+r+s) + (r+rs+s) - 2rs + rs = -1.

The determinant lemma gives det C(A) = 1 + 2(-1) = -1.

## The first negative algebra

For r=s=1, p nonzero and q=0, Gamma has dimension 40 and A has
dimension 90. Denote the single b-arrow in each V_i by b_i.
One actual choice sends the zero relation b_0 b_1 to the basis element
of e_0 J_1 e_2 and b_2 b_3 to the basis element of e_2 J_2 e_4.
All other zero relations retain value zero. Use the specified left and
right actions for products with J and set J^2=0. The overlaps b_i
b_(i+1) b_(i+2) agree, since the extra b_2 on the right of the first
value and b_1 on the left of the second value act by zero there.
The disjoint reductions agree as well, since two insertions multiply to
zero and the actions satisfy the original relations. This gives a basis
of the normal Gamma paths together with all of J. Changing lifts of
either pair of arrows cannot change its specified component, since both
outer actions in that coboundary vanish. Both projected extension classes
are nonzero.

Here is an obstruction independent of the cocycle. In the return model
of Claim 127, let W_n have (i,j) block Tor_(n-1)^Gamma(Y_i,X_j).
The two diagonal W_2 spaces have dimension 2. Indeed their duals are
Ext^1 between distinct thin modules. An extension has eight off-diagonal
arrow scalars in a choice of vertex splittings. The linearized relations
give exactly one independent equation, since just one module acts
nontrivially on b_1 and all its other b-actions are zero. Changes of the
five vertex splittings have rank five by vanishing of Hom. Each diagonal
W_5 space has dimension at most one: the simple resolutions above have
a fourth term only at the source and then a single P_4, and both thin
modules have multiplicity one at each vertex.

More generally, for any such extension over a base of global dimension
at most four, finite global dimension requires, for each a,

    dim Tor_4^Gamma(Y_a,X_a) >= dim Tor_1^Gamma(Y_a,X_a).

Indeed kill the other vertices and all generators except the degree-two
loops at a, and abelianize. A differential can have a surviving term only
on a degree-five loop, yielding one homogeneous quadratic per such
generator. The map to the resulting polynomial quotient (with zero
differential) is surjective on homology because the degree-two generators
are cycles. Fewer equations than variables give an infinite-dimensional
quotient by the height theorem. In the 90-dimensional family two variables
and at most one relation suffice. Claim 127 consequently gives infinite
global dimension.

## Enlarging the fourth Tor group

Take r >= 2, s >= 1 and linearly independent p,q. For every diagonal
pair dim W_2 = r, while dim W_5 = rs. For the former count there are
6+r+s arrow parameters, five independent changes of vertex splittings,
and 1+s independent linear conditions. The first relation block
V_0 V_1 imposes one condition on the V_0 scalar. The second block
V_1 V_2 kills the s scalars on V_2. The third block imposes none.
For W_5, use the E-relative reduced two-sided bar complex. In degree
four every bar has the five successive vertex labels. The three inner
faces omit distinct intermediate vertices, so they must vanish separately.
Multiplication on each adjacent pair has kernel exactly V_i tensor V_(i+1).
Thus all four factors lie in their V-spaces. Both end actions vanish,
and there are no five-bars. This gives precisely rs independent classes.
These counts also allow arbitrary p,q as above in either order.
For r=s=2 the new algebra has dimension 106 and four available
degree-five relations at each vertex for its two degree-two loops.

Two nonzero extension components are again possible. On V_0 V_1 take
the functionals p in J_1 and q in J_2 after fixing a basis of V_0.
Set the remaining relation values to zero. Agreement on triples follows
from the zero right V_2-action. Coboundaries in the first block are
multiples of q in J_1 and of p in J_2, so the two projected classes
survive.

Nevertheless *every* cocycle gives infinite global dimension. In the raw
return differential the only split of a four-bar into two one-bars inserts
the cocycle in the middle pair. Its left factor, for every intermediate
summand, is a bar supported on V_0. Every such one-bar is a boundary:
in the two-bar [y | b_0 | v | x] take v in V_1 with nonzero action on
the left module of that intermediate summand. Its only nonzero face
is the last, as y b_0 = 0 and b_0 v = 0. After scalar rescaling this
is the desired one-bar. Consequently the W_2 tensor W_2 projection of
the quadratic differential on W_5 vanishes identically. Passing to the
minimal return model preserves this assertion: its quadratic term is
the raw quadratic differential on linear cycle representatives followed
by projection to the linear homology in both factors. Substituting a
decomposable correction for a contracted letter in a quadratic word
only creates words of length at least three. The other two splits of a
four-bar have different bidegrees and cannot contribute.

Projection onto the free algebra on the W_2 loops at one vertex now
defines a dg map to a zero-differential algebra, surjective on homology.
In particular A has infinite global dimension in every member of this
unbounded family. Increasing s can make the ratio dim W_5 / dim W_2
arbitrarily large without supplying a single relation on the degree-two
loops. A repair must change how the outer one-bars survive, or introduce
different differential sources.

## Canonical implications

At base global dimension four the diagonal Tor rank inequality is
necessary, and a candidate satisfying it must still produce actual
relations by middle cocycle insertion. The reciprocal constructions
above have determinant -1 and trivial diagonal degree-zero Tor; the
second family also passes the diagonal rank inequality for every s.
