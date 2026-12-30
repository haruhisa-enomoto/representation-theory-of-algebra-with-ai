# Order cones and brick coarsenings for multiplicity-free modules

Date: 2026-09-05T11:38:11+09:00
Agent: Codex (GPT-6)

Status: proved/agent, with the standard chamber interpretation identified
below. No claim of literature novelty is made.

## Setting and statements

Let A be a finite-dimensional algebra over an algebraically closed field,
and let M be a multiplicity-free module of length m>=2: no simple
composition factor occurs twice. Indecomposability is not assumed.
Let P be the m-element poset whose order ideals represent submodules
of M, so L(M)=J(P).

**Theorem.** The compatibility complex of M is

    K(M)=order_complex(J(P) minus {empty,P}).         (1)

It is a triangulated (m-2)-sphere if M is semisimple and a triangulated
(m-2)-ball otherwise. Its maximal brick chain filtrations are exactly
the composition series, all of length m. Their single-cut exchange graph
is the linear-extension graph of P: edges swap adjacent incomparable
elements. The distance between two vertices is exactly the number of
unordered pairs on which the two linear extensions disagree.

There is also a description of all the shorter brick chain filtrations:
they correspond exactly to ordered partitions of P into nonempty
connected blocks whose cumulative unions are order ideals. Geometrically
they are the chambers of the braid subdivisions on all faces of the
closed order cone of P. If M is not semisimple, every nonmaximal brick
chain filtration is a boundary face of K(M).

These assertions describe a controlled class beyond uniserial modules.
They do not extend to arbitrary projective bricks: the
[one-point-cone construction](2026-09-05-113620-one-point-cones-and-nonpure-projective-bricks.md)
already gives nonpure counterexamples in global dimension two.

## 1. Constructing the submodule poset directly

Pass through Morita equivalence to a basic algebra. At each supported
vertex, M has a one-dimensional space. A submodule is therefore determined
by its support, and its support must be closed along all arrows acting
nontrivially on M.

The directed graph of those nonzero arrows has no directed cycle:
its arrows act by nonzero scalars, so a cycle and all its repetitions
would act nontrivially, contradicting nilpotence of the algebra radical.
Let P be the reverse reachability order in this graph. Then submodule
supports are exactly the order ideals of P. This constructs L(M)=J(P)
without an assumption about the orientation of the entire algebra quiver.
It is also the join-irreducible poset from the earlier distributive
module theorem.

For any U<=V<=M, the modules U and M/V have disjoint sets of simple
factors, so Hom(U,M/V)=0. Thus every submodule is solid and every
inclusion flag is compatible. This proves (1). Its facets are the
saturated submodule chains, namely the composition series. They are
brick chain filtrations because all their factors are distinct simples.
Every shorter compatible flag extends to such a chain, so there are
no other maximal refinements.

## 2. The closed order cone

Work in the real vector space

    V={x in R^P : sum_(p in P) x_p=0},
    C(P)={x in V : x_p<=x_q whenever p<=_P q}.        (2)

The use of a real cone is a combinatorial realization of P and places
no characteristic-zero restriction on k.

The braid hyperplanes x_p=x_q divide V into simplicial chambers. Their
closures are indexed by total orders p_1,...,p_m, and the chambers
contained in C(P) are precisely the linear extensions of P. The rays
of such a chamber correspond to its proper initial subsets. A ray
for a subset I may be represented by

    v_I= -1_I + (|I|/m)1_P.

It belongs to C(P) exactly when I is an order ideal. Consequently
the braid fan on C(P), intersected with a sphere about the origin,
has abstract simplicial complex (1).

For a literature locator for the chamber correspondence, see Galen
Dorpalen-Barry and Victor Reiner, *Whitney Numbers for Poset Cones*,
arXiv:1906.00036v1, source arxiv-source.tex lines 333--349. That source
uses open cones in R^m; (2) takes the closure and removes the common
diagonal line. The ray and topology arguments here supply the additional
statements we need.

The cone C(P) is full-dimensional in V, since any strict linear
extension supplies an interior point. If P is an antichain, C(P)=V
and its spherical section is the (m-2)-sphere. This is exactly the
semisimple case: all supported arrow maps vanish.

Otherwise C(P) is a proper full-dimensional polyhedral cone. To check
the ball statement also when it has lineality, let H=C(P) intersect
(-C(P)). The cone splits as H plus a pointed full-dimensional cone
in H-perp. A strictly positive linear functional on the pointed cone
cuts out a compact convex polytope, a ball. Its spherical section
is the same ball under radial projection. The spherical section of
C(P) is the join of this ball with the sphere in H, hence is a ball
of dimension m-2. Equivalently one may use polyhedral sections of the
fan to obtain the piecewise-linear realization. This proves the stated
triangulated ball/sphere description.

## 3. Exchange paths and their exact distance

A composition series adds the elements of P one at a time in a linear
extension. Replacing one intermediate ideal keeps every other ideal
fixed; this exchanges two adjacent elements, and is possible exactly
when those elements are incomparable.

Given two linear extensions alpha and beta, start at alpha and move
the first element of beta left to its target position, then do the
same for the second element, and so on. Every element it crosses is
incomparable to it: if the pair were comparable, one of the two linear
extensions would violate P. Hence every step is an allowed exchange.

Each step corrects exactly one pair whose relative order differs from
beta. It gives a path with length equal to the total number of disagreeing
pairs. No path can be shorter, since an adjacent swap changes the order
of only one pair. This proves the distance assertion, and in particular
connectivity. The number of incomparable pairs bounds the diameter.

Thus this exchange graph is an isometric subgraph of the adjacent-swap
graph on all permutations. The statement concerns actual composition
series, whose terms are uniquely determined by their support ideals.

## 4. Connected blocks are the homogeneous factors

Let I<=J be order ideals and consider the interval factor M_J/M_I.
Its support is the order-convex subset D=J minus I. Its nonzero-arrow
graph has the same connected components as the comparability graph
of the induced poset P|D. Order convexity ensures that a path between
two elements of D cannot leave D and then return.

An endomorphism of this thin module is a scalar on each supported
vertex. A nonzero arrow equates its two endpoint scalars. Thus the
endomorphism ring is one copy of k for each connected component of D.
In particular the interval factor is a brick exactly when D is connected.

Since the factor is multiplicity-free, it cannot be filtered by two
or more copies of any brick. Therefore it is homogeneous exactly when
it is itself a brick, equivalently when D is connected.

We conclude that all brick chain filtrations correspond to ordered
partitions (D_1,...,D_r) of P for which each D_i is nonempty and connected
and each initial union D_1 union ... union D_j is an order ideal.
The forward Hom conditions are automatic by disjoint simple supports.
In particular the submodule flags that are brick chain filtrations,
their refinement order, and their counts depend only on P, even when
the algebra presentations and nonzero arrow scalars differ. The actual
brick labels and their categories E(B) need not be determined by P.

This gives the exact recursion

    f(P)=sum_(nonempty connected order ideals I) f(P minus I),
    f(empty)=1.                                     (3)

The factorial bound for these modules was already contained in claim 40.
Equation (3) identifies the categorical objects being counted and does
not claim to improve that bound for arbitrary modules.

## 5. Faces of the cone and the boundary meaning of a brick coarsening

A face F of C(P) is obtained by making some of its order inequalities
equalities. The resulting equality blocks are connected in P, and
contracting them gives a quotient poset P/F. On the relative interior
of F the remaining braid hyperplanes order the distinct block values;
their chambers are precisely the linear extensions of P/F.

Conversely a connected ordered partition from Section 4 determines a
face: impose equality within its blocks, using the comparable pairs
that connect each block. Strictly increasing values on the ordered
blocks satisfy all other inequalities strictly, so no additional
equalities are forced. The chamber in that face recovers the block
order. We obtain a bijection

    BCF(M) <-> disjoint union over faces F of C(P)
                of braid chambers in the relative interior of F.    (4)

The minimal face, including a possible lineality space, is allowed.
For connected P its zero-dimensional chamber accounts for the
one-factor filtration of the brick M. For an antichain, C(P) has
only its full-space face and (4) gives the m! composition series.
For a chain, each cone face has one chamber and (4) gives 2^(m-1)
filtrations. Thus the same construction describes both extremes.

Assume M is not semisimple, so K(M) is a ball. A flag with interval
blocks D_i lies in its boundary exactly when some comparable pair
of P has equal coordinates, equivalently when some D_i contains a
nontrivial order relation. In module language this says that some
factor of the flag is not semisimple.

For a brick chain filtration, a block of size greater than one is
connected and hence contains such a relation. Therefore every
nonmaximal brick chain filtration is a boundary face of K(M).
Interior nonmaximal faces instead have semisimple factors with more
than one simple and are not brick chain filtrations. Not every
boundary face is a brick chain filtration, since another block may
be disconnected.

This describes rank-one-wide coarsenings as particular boundary faces
of the composition-series ball, while the full cone picture (4)
retains the homogeneous-factor condition. Topology of K(M) alone
does not specify which of its flags are brick chain filtrations.

The rank-one wide categories contain further information. The length-two
projective brick for k(1->2) and the Kronecker brick with arrow maps
(1,0) have the same two-element chain P and the same two abstract
filtration patterns. The former generates a semisimple category. For
the latter, identifying vertex spaces through the invertible first
arrow identifies E(B) with finite-dimensional nilpotent k[t]-modules:
the second arrow is a nilpotent operator. Thus the order-cone model
organizes the filtrations of a fixed multiplicity-free object, while
extension theory is still needed to describe the categories they use.

## Canonical implications

Record the order-cone realization, ball/sphere result, exact exchange
distance, and connected-block interpretation for multiplicity-free
modules. Their shorter brick filtrations lie on the boundary of the
composition-series ball in the nonsemisimple case. This provides a
positive refinement theory beyond the Nakayama class, while the
projective-brick counterexamples show that indecomposability and
rigidity alone do not suffice. No purity or manifold statement is
asserted here for general distributive modules with repeated factors.
