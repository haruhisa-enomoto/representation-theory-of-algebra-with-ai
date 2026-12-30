# A string algebra whose geometric models all have red punctures
# without any of the three proposed configurations

Constructing author: /root, 2026-09-28.
Status: proved/agent; symbolic counterexample, not independently audited
or owner-checked. No computation is a mathematical dependency.

## Exact target and conventions

Zheng Xin and Lingchun Zhang, *On Geometric Models of String Algebras:
Uniqueness of Surfaces and Existence of Red Punctures*, arXiv:2608.14360v1,
ask in Question4.17 whether the sufficient condition in their Theorem4.16
is necessary. The question occurs at `source/main.tex:3146–3148`; the
theorem is at3134–3137. In the source's terminology, the condition is the
presence of an essential cycle, a shuttle cycle, or a multi-coupled cycle.
All geometric models in the paper are reduced (494–495) and saturated
(566–572). The question
was already recorded, without allocation, in the repository's
paper-conjecture-resolutions ledger before this construction.

We use the definitions literally as bound-subquiver configurations. In
particular, the arrows specified in a shuttle or coupled cycle are arrows
of Q, not arbitrary positive-length paths. This distinction is explicit
in the formulas at2540–2550 and2680–2701 and is indispensable below.
A version allowing subdivisions of those configurations is a different
statement and is not refuted by this example.

Let k be any algebraically closed field; one may take k=C. Paths are
written in traversal order, as in the source: ab first follows a, then b.
The argument concerns algebras and their geometric models and uses no
module-handedness convention.

## The algebra

Let Q have six vertices

    u, v, x₁, x₂, y₁, y₂

and the following eight arrows, for i,j in {1,2}:

    a_i : u → x_i,       b_i : x_i → v,
    c_j : v → y_j,       d_j : y_j → u.

Thus there are two disjoint length-two paths from u to v and two
disjoint length-two paths from v to u. Let

    I = ( b_i c_j, d_j a_i : i,j in {1,2} ),    A=kQ/I.

These are eight monomial quadratic relations. Every length-three path
contains one of them. The only length-two paths not in I are

    a₁b₁, a₂b₂, c₁d₁, c₂d₂.

Consequently I is admissible, rad(A)³=0, and the residue classes of the
six vertex paths, eight arrows and these four length-two paths form a
basis of A. In particular dim_k A=18.

The quiver is connected. Each vertex has at most two incoming and two
outgoing arrows. Each arrow has at most one allowed predecessor and at
most one allowed successor modulo I: the only allowed pairs are the
four displayed pairs. Thus A is a string algebra by the source's
Definition at275–284.

At u and v, all four incoming–outgoing compositions are in I, so both
vertices are non-gentle of Type(I) (source731). Each x_i and y_j has
exactly one incoming and one outgoing arrow, whose composition is not
in I, so these four vertices are gentle.

## Every saturated geometric model has a red puncture

We first identify every saturated locally gentle cover kQ/J of A.
At v, the locally gentle conditions force each incoming b_i to have
exactly one permitted successor among c₁,c₂: at most one composition
can be outside J and at most one can belong to J. The predecessor
condition similarly requires exactly one permitted b_i for each c_j.
Thus the permitted pairs are exactly

    b_i c_{σ(i)}   (i=1,2)

for a permutation σ in S₂. At u, the same argument gives exactly

    d_j a_{τ(j)}   (j=1,2)

for a permutation τ in S₂. At x_i and y_j, the compositions a_i b_i
and c_j d_j cannot belong to J because J⊆I. There are no other
length-two paths or higher minimal relations to consider.

Conversely, each pair (σ,τ) gives a locally gentle monomial quadratic
ideal J⊆I by retaining the two complementary relations at each of u,v.
It is saturated: adding any other quadratic relation of I would give
an incoming arrow two forbidden successors (and also an outgoing arrow
two forbidden predecessors). Therefore these four choices are exactly
the saturated locally gentle covers.

For every such J, every arrow has exactly one J-permitted successor
and one J-permitted predecessor. More explicitly, following permitted
successors from a_i gives

    a_i b_i c_{σ(i)} d_{σ(i)} a_{τ(σ(i))} ... .

The return permutation on the index i is τσ. If τσ is the identity,
there are two primitive permitted cycles of length four, one for each i.
If τσ is the transposition, there is one primitive permitted cycle of
length eight, traversing all eight arrows. In either case these cycles
are primitive because their arrows are pairwise distinct, and their
closing compositions are permitted by construction.

The source's geometric correspondence identifies red punctures with
primitive J-permitted cycles up to cyclic rotation (1785–1787). Its
admissible-deletion correspondence accounts for every saturated model
(909–936). Hence every saturated geometric model of A contains a red
puncture. In fact the four cover choices give two red punctures when
σ=τ and one red puncture when σ≠τ. Passing from covers to equivalence
classes of labelled models cannot remove this existence property.
The deleted relations are distinct quadratic minimal monomial generators,
so their labels are nonredundant. Each displayed permitted cycle crosses
u and v and hence contains deleted relations. Its red puncture therefore
carries labels, as required in the definition of a labelled tiling algebra.

## None of the three configurations occurs

Every positive-length oriented closed walk in Q contains both u and v.
Indeed, after leaving u, any walk reaches v in exactly two arrows; after
leaving v it reaches u in exactly two arrows. Starting at one of the
other vertices merely starts partway along such a path.

An essential cycle requires every vertex on it to be stable
(source2405–2407). A stable vertex must be gentle or non-gentle of
Type(II), by the exhaustive alternatives at2244–2250. Since every
oriented cycle contains the Type(I) vertices u and v, no essential
cycle occurs.

A shuttle cycle requires antiparallel arrows between consecutive
vertices (2540–2550). Q has no pair of antiparallel arrows, so it has
no shuttle cycle.

We prove that Q has no coupled skeleton at all. Such a skeleton starts
from two primitive oriented cycles with the overlap pattern of the
coupled-cycle definition (2680–2701); its shared vertex set is denoted
P={v₁,...,v_k}. The construction of a skeleton relaxes only the
stability condition on the non-shared vertices (3016), not the overlap
pattern.

If k=1, the two cycles would share exactly one vertex. This is
impossible, since both contain the two distinct vertices u and v.
If k≥2, the first two shared vertices v₁,v₂ must be joined either
by two distinct parallel arrows, in Case(C1), or by antiparallel
arrows, in Case(C2). This follows directly from the two displayed
cycle formulas; the distinctness of the shared-path arrows is explicit
after those formulas. But Q has neither parallel arrows nor
antiparallel arrows. Thus k≥2 is also impossible.

Finally, a multi-coupled cycle is built from a nonempty finite family
of coupled skeletons (3015–3018), followed by the additional conditions
at3051–3066. Since no coupled skeleton exists, no multi-coupled cycle
exists.

## Conclusion

The connected 18-dimensional radical-cube-zero string algebra A has
red punctures in every saturated geometric model, but its bound quiver
contains no essential cycle, shuttle cycle or multi-coupled cycle in
the source's definitions. This gives a negative answer to Question4.17
as stated in arXiv:2608.14360v1, over every algebraically closed field.

The construction subdivides all four arrows of the two-vertex quiver
with two arrows in each direction. Subdivision retains the permitted
cycle mechanism at the two non-gentle vertices, while eliminating the
literal parallel and antiparallel arrows needed for a shared region
of size at least two. This is the obstruction to the proposed
necessity statement. No claim is made about necessity after enlarging
the three configurations to allow their subdivisions.
