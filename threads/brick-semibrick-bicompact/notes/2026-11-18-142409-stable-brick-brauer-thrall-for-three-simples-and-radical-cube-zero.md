# Stable brick Brauer–Thrall for three simples and radical cube zero

Date: 2026-11-18T14:24:09+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** Let A be a finite-dimensional algebra over an algebraically
closed field with at most three isomorphism classes of simple modules
and (rad A)³=0. If A is brick-infinite, it has infinitely many ordinary
bricks of one dimension vector stable at one integral weight. Thus
Demonet's conjecture also holds on this class. No bound on the dimension
of the radical square or on the number of loops or relations is used.

More generally, for one sign partition of a basic algebra, put C=eAe,
B=fAf, H=fAe and U=(rad B)H+H(rad C). Suppose

    (rad B)U = 0 = U(rad C).

The first-layer quiver and the finite residual spaces below decide
finiteness or a missing integral vector on every compatible list of
at most three indecomposables of the first-layer quiver in the Dynkin
case. In arbitrary rank, the absence of a missing vector forces the
residual graph on each compatible list to be simple and directed acyclic.

## The residual spaces for an arbitrary semisimple radical

Use the [projective differential in the sign orthant](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md).
Its first-layer quiver Q₀ has arrows z→x indexed by bases of
e_z(H/U)e_x. Non-Dynkin type already gives a missing integral vector
by the hereditary Euler test. Suppose Q₀ is Dynkin and choose a list
F_h of distinct indecomposable representations with Ext¹(F_h,F_l)=0
for all pairs. Every direct sum on this list is the unique open orbit
for its vector. Conversely an open differential must lie over such a
sum, by projection. There are finitely many lists.

For a sum F=⊕ F_h⊗k^{m_h}, let Z(F) be the space of all U-valued
entries across its two projective terms. Choose the lift d(F) of F
in a vertexwise complement to U. Put

    L(F) = Z(F) / { u d(F) − d(F)v },

where u,v range over the radical matrices on the two projective
terms. The sign in this formula is immaterial to the subspace.
Under the displayed annihilations these are precisely the translations
of the fibre under identity-plus-radical changes of bases: higher
products and all changes involving a U-entry vanish. Vertex changes
of bases preserve the splitting, so Aut_{Q₀}(F) acts linearly on
L(F). Its orbits classify lifts, and such a lift is presilting
exactly when its orbit there is open, by the orbit-dimension argument
in the sign-partition proof.

This quotient separates into blocks

    L(F) = ⊕_{h,l} L_lh ⊗ Homₖ(k^{m_h},k^{m_l}).

To compute L_lh take U-entries from the negative terms of F_h to
the positive terms of F_l and divide by u d(F_h)−d(F_l)v, with
arbitrary radical maps between the corresponding terms. Such maps
are independently available in every multiplicity block. This
construction is a bimodule on the additive category of the F_h:
precomposition and postcomposition by their quiver morphisms
preserve the translation subspaces by the commuting-square
equations. In particular every map F_a→F_b acts in the matrix
problem by sending L_ac into L_bc on the left and L_cb into L_ca
on the right. The subgroup of independent vertex matrices at the
multiplicities k^{m_h} acts in the usual way on these blocks.
Direct sums of blocks lift to direct sums of differentials by choosing
representatives blockwise.

## Loops, double edges and directed cycles

Assume all integral vectors in this sign orthant have open-orbit
differentials. First L_hh=0, since the scalar automorphisms of the
Dynkin indecomposable F_h act trivially on L_hh. On a list with just
two indices, a map between the distinct first-layer objects acts by
zero on their residual entries: any resulting composition lies in a
zero diagonal block or starts from one. At multiplicity one at both
indices the two scalar groups thus have orbits of dimension at most
one. Therefore dim L_lh+dim L_hl≤1.

Draw h→l for L_lh≠0. If there is a directed cycle take a shortest
one. Its vertices induce just the cycle, since a chord in either
direction yields a shorter directed cycle. Each induced vertex has
only one incoming and one outgoing arrow. Precomposition or
postcomposition by a morphism between distinct F_h then acts by
zero on the entire induced matrix space: it would require a second
arrow with the same terminal or initial vertex. The only remaining
action at multiplicity one is the vertex torus, whose common scalar
is trivial. It has dimension too small for an open orbit on the
cycle. This contradicts the hypothesis because every sublist still
has open first-layer orbit. Thus there are no directed cycles.

## Reducing the transitive triangle

For at most three indices, a residual graph with no undirected cycle
is Dynkin. The subgroup consisting of vertex matrices already gives
finite indecomposable type there, since the usual Dynkin decompositions
lift blockwise. The sole remaining graph is an undirected triangle
with acyclic orientation. Write its entries

    A₁:V₁→V₂,       B₁:V₂→V₃,       C₁:V₁→V₃.

If all nonisomorphisms between the distinct F_h act by zero, the
only effective action is that of the vertex matrices. At dimension
(1,1,1) this has no open orbit by the triangle Euler value zero.
Otherwise a nonzero off-diagonal first-layer morphism acts between
two arrow lines with common source or common target. These are the
only possible changes because all diagonal residual spaces are zero.
For a fixed ordered pair of first-layer indices there is at most
one such change on the triangle: the only other possible simultaneous
change would require two arrows in opposite directions between the
third index and a fixed index. With a map α in that Hom space and
an arbitrary multiplicity matrix u, the automorphism 1+α⊗u
therefore adds u times one arrow to the other, or does the
corresponding column operation. The quadratic conjugation term
factors through a zero diagonal block. The nonzero scalar coefficient
of the operation can be absorbed into u.

For a common-source operation denote the fixed arrow by A:V→W
and the modified one by C:V→Y. The third arrow B joins W and Y
in either direction. The available changes include C↦C+uA for
all u:W→Y. With K=ker A and I=im A⊂W, the residue of C is
exactly its restriction K→Y. Using vertex bases and these changes,
isomorphism classes under this subgroup are parametrized by

    I ↪ W,       B between W and Y,       K → Y.

Indeed normalize V=K⊕I and A to the inclusion on I, zero on K.
The shear removes every value of C on I. A change of basis preserving
I in W lifts to V with its prescribed action on I and any independent
change on K. Changes on Y are independent, and any discrepancy on I
is removed again by a shear. The displayed diagram is an orientation
of the Dynkin path A₄. Its decompositions preserve injectivity of the
first arrow and lift by V=K⊕I to decompositions of differentials.
Thus all indecomposables already form a finite list under this
subgroup, and allowing the full group preserves the finite bound.
For a common-target shear take vector-space duals to obtain the same
argument. This settles every compatible list of size at most three.

When (rad A)³=0 both radical annihilations hold on every sign
partition. With at most three ordinary simple labels, each compatible
list contains at most three objects: its sum is a partial tilting
module over the hereditary algebra kQ₀, and the number of its distinct
summands is at most the number of vertices by tilting completion.
If no integral vector is missing, there are thus only finitely many
indecomposable presilting differentials over the finitely many lists
and orthants. This implies brick-finiteness. The [common-weight
stable family theorem for a missing vector](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)
proves the ordinary assertion.
