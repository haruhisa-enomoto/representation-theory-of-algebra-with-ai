# Moving inside any interval by changing one summand

Date: 2026-12-30T16:24:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. What a single exchange sees

Use an essentially small idempotent complete extriangulated category
C, Hom-finite over a commutative Artinian ring with bilinear
extensions. Take the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
with a size-n component having both closed ends T,U. Equip it with
the [intrinsic order](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md).
Call an arrow a single exchange if it replaces one indecomposable
type with another.

**Theorem.** The covers are precisely the single exchanges.
For every A<B there is an outgoing single exchange at A still
in [A,B], and dually one arriving at B from within this interval.
There are at most n outgoing and at most n incoming covers at
any vertex. Given A and the summand to remove there is at most
one outgoing exchange for it, and dually for incoming exchanges.

If [A,B] is finite then it is a lattice. Any succession of
outgoing single exchanges staying in this interval, continued
while possible, ends at B. In particular for finite type one
can start at T, make arbitrary outgoing exchanges and recover
U at the end. This gives the original matching.

For infinite type the universal rule of taking s, or dually q,
still reaches the appropriate end in at most n steps. It can
be essential to allow arrows beyond single exchanges. We give
a full component of order type ω+ωᵒᵖ in §3.

## 2. The label read at the current vertex

Use the [interval theorem](2026-12-30-162320-torsion-classes-and-the-defect-operation-on-any-interval.md).
We have the torsion class N_AB in mod A given by the common
defects on A,B for their greatest choice of maps. The vertices
of [A,B] are the functorially finite torsion classes V⊆N_AB
stable under the nilpotent right exact operation F_A. Denote
the simple contravariant A-module at a by S_a.

**The allowed labels for outgoing covers of A inside [A,B] are**

    a in ind A  with  S_a in N_AB  and  F_A S_a=0.               (1)

Indeed take any nonzero stable torsion class V inside N_AB, with
no finiteness assumption. For any nonzero module in V keep
applying F_A until the last nonzero term. Its simple quotient
S_a belongs to V and is killed by F_A by right exactness.

The entire class D_a of modules supported at a belongs to V by
extension closure and is killed by F_A by right exactness.
It is functorially finite since it is the module category of
the quotient of A by the other summands. The quotient of the
representable at a generates it by sums and quotients. There
is no proper nonzero torsion class inside D_a since there is
only one simple type. Thus these D_a are precisely the atoms,
with or without the functorial finiteness condition.

Let X be the vertex for D_a. Since F_A kills N_AX=D_a, the
interval theorem gives the arrow A→X. All c in ind A other
than a belong to X. Indeed the common defect W_AX(−,c)
vanishes by evaluation on c. This includes the class of the
conflation from X ending at c in the two systems, so that
conflation splits. This proves that the cover removes a.
Conversely suppose A→X is a single exchange removing a.
For each c shared with A the identity on c lifts through the
deflation from X in the two systems, since the choice is
the whole Hom. Thus W_AX(−,c)=0 and N_AX is supported entirely
at a. Being nonzero, it equals D_a. This proves the description
of covers and their uniqueness for each label. The exchange
itself can be calculated in C by the [minimal approximation
of a](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand).
All assertions for the other direction follow by taking opposites.

**What happens to the larger lattice?** If [A,B] has finitely
many vertices, every stable torsion class V⊆N_AB is functorially
finite. Indeed take a maximal vertex X with N_AX⊆V. If this
inclusion is strict, the [change of coordinates](2026-12-30-162320-torsion-classes-and-the-defect-operation-on-any-interval.md#3-consequences-of-the-change-of-coordinates)
at X sends V to a nonzero stable torsion class in N_XB.
It contains an atom just constructed, contrary to maximality.
Thus the whole interval agrees with the complete sublattice of
stable torsion classes. In particular the shortest path formula
there gives actual paths of ordinary objects on finite intervals.

One also has the equivalence

    [A,B] is finite
       ⇔ there is no infinite sequence of outgoing single
         exchanges from A staying in [A,B].

Indeed if there is no such sequence, repeatedly moving toward
any X in [A,B] by the first assertion must reach X after finitely
many steps. Since the tree of these paths has finite branching
and no infinite branch, it is finite. The reverse implication
uses strict increase. There is a dual statement starting at B.

## 3. A component where the cover graph is disconnected

Consider representations of two arrows 1⇉2 over a field.
Write P_i for the representation with spaces of dimensions
(i,i+1) and maps given by the first and last i coordinates as
inclusions. Write I_i for its dual with the vertices interchanged,
of dimensions (i+1,i). Take i≥0. Put

    A_i = add(I_i,I_{i+1}),            B_i = add(P_i,P_{i+1}).

Take the arrow from the injectives A₀ to the projectives B₀.
Its hereditary category is the given module category. The
component has order

    A₀ < A₁ < A₂ < ⋯              ⋯ < B₂ < B₁ < B₀,

with A_i<B_j for every i,j. Indeed by the [rigid interval
description](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#6-the-order-inside-one-arrow)
we need just the rigid pairs and the direction of extension
vanishing. The endpoints are closed since the algebra is
hereditary.

Here are elementary details. For a representation of dimension
(a,b) and one of dimension (c,d), Hom and Ext¹ are the kernel
and cokernel of the map from changes of the two vertex maps
to the two arrow squares. This follows by splitting extensions
at each vertex. Thus their dimension difference is

    ac+bd−2ad.

A rigid indecomposable has a≠b by taking both representations
equal. When b>a and the representation is not the simple at
2, the combined map from two copies of the first space to
the second is onto. Otherwise a complement gives a simple
summand. Replace the second space by the kernel, use its two
projections and relabel to keep the orientation. This takes
(a,b) to (2a−b,a), with the same positive difference and smaller
total size. It preserves indecomposability since the inverse
on pairs with injective combined map takes the cokernel of
that combined inclusion. Both operations respect sums, and
their composites are naturally isomorphic to the identity on
the indicated pairs. Thus the process ends at (0,1) and gives
at most one indecomposable in each possible dimension (i,i+1).
Duality treats a>b.

For the displayed P_i one obtains

    dim Hom(P_i,P_j) = max(0,j−i+1).

For i>0, successive columns of the first matrix are right shifts
of the preceding column with a zero at the top and the old
bottom entry required to vanish. The second matrix is forced.
For i=0 the second matrix is arbitrary. In particular P_i is
indecomposable and rigid. The dimension formula and duality give
rigid pairs exactly for consecutive indices within each list.
No mixed pair is rigid because the Euler pairing of I_i against
P_j is −i−j−2. Also Ext¹(P_j,I_i)=0. For j=0 this is projectivity,
and for i=0 it is injectivity. Otherwise a map P_j→I_i is given
by an (i+1) by j matrix whose consecutive columns agree on their
overlapping i coordinates, the second matrix being forced.
This gives dimension i+j, the Euler pairing.

It follows that all the vertices and all comparisons are exactly
as claimed by the extension test for the order. All comparisons
in this interval are arrows since the entire interval belongs to
one arrow. No chain of covers goes from A₀ to B₀ even after
forgetting directions.

## Canonical implications

Edges replacing one summand are exactly the covers. At either
end of every strict comparison there is such a move toward
the other end, found by a simple killed by the defect operation.
Finite intervals contain every stable torsion class and are
lattices. Even for the Kronecker algebra the cover graph of a
component need not be connected.
