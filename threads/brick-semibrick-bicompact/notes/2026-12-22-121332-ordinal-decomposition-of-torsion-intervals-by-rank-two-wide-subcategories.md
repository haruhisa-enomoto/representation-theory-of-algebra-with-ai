# Ordinal decomposition of torsion intervals by rank-two wide subcategories

Date: 2026-12-22T12:13:32+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over any field.
In an interval J=[a,b] of tors A put H=b∩a^⊥, with all
modules finite. Call a point x of J a cut if it is
comparable with every point of J, allowing the endpoints.
On the brick types of H form the undirected graph Γ(J)
by making the bricks of each Filt(B,D) a clique, for
every orthogonal pair B,D of bricks in H. Thus two
distinct bricks are adjacent iff they belong to a common
rank-two wide subcategory contained in H. Include all
vertices, also those on no such pair.

Write P for the labels occurring on every maximal chain
in J, ordered by C≤D when Hom(D,C)≠0. Use the
[common-label theorem](2026-12-22-050023-two-valued-lattice-maps-and-bricks-on-every-maximal-chain.md)
and [pair filtration](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
Recall that the order is transitive, incomparability means
orthogonality, and the map J→Lower(P) by membership is onto.
Every brick of H is obtained from these labels by repeated
filtration by orthogonal pairs. Every object of H admits a
filtration by bricks in H.

## Components

The components of Γ(J) are in canonical bijection with the
components of the **orthogonality graph on P**. They are
linearly ordered, with

    Hom(Y,X) ≠ 0,     Hom(X,Y) = 0                              (1)

for **all** bricks X in an earlier component and Y in a later
one. A brick of H lies in a given component iff it has a
filtration by common labels in that component.

In fact the incomparability components of any poset are
linearly ordered, with all comparisons across components
in the same direction. An outside point cannot be strictly
between two neighboring incomparable points. For nonzero
objects filtered in two different components, (1) follows
at once. For the nonvanishing use a last quotient of Y, a
first subobject of X and the comparison between their labels.
In particular a brick cannot admit filtrations in two
different components.

Every brick is filtered inside one component of P by
induction along the pair construction. The two factors of
any step must have been in the same component by (1).
Thus every clique in the definition stays inside one
component, and every constructed brick is joined to that
component. This proves the assertions.

## Cuts

The cuts of J are in bijection, in order, with **all lower
sets of the component order**, including those without a
greatest element. If L is the union of the corresponding
components in P, the cut is

    c_L = a ∨ tors L = b ∩ {}^⊥(P∖L).                          (2)

Moreover c_L∩H has precisely the brick types in the selected
components, and b∩c_L^⊥ those in the other components.

To see the equality in (2), the left side is contained in
the right by (1). Inside the right side remove the torsion
part at a. The resulting object is still in that torsion
class and lies in H. There it has a brick filtration **in
the intersection**, by applying the pair theorem's brick
filtration argument to the interval from a to that right
side. Each such brick is filtered by labels of L since
otherwise it maps onto a label in P∖L. This proves equality.
The same filtration statement and (1) give the two brick
lists, since a brick filtered in an unselected component
receives no maps from a or L.

For x∈J either it contains no label in P∖L, so x⊆c_L by
the common-label test, or it contains all L and c_L⊆x.
Conversely if x is a cut, its membership set in Lower(P)
is comparable with every lower set. Hence it cannot
separate two incomparable labels. So it is a union L
of components, and the common-label test and (2) give
x=c_L.

Between the cuts just before and just after a component
we get an interval whose brick list is precisely that
component. Its graph is connected and it has no interior
cut. To check connectedness, every defining clique of
that component from Γ(J) still belongs to the smaller
interval by the two lists. Its endpoints are consecutive
cuts and any cut of that smaller interval is a cut of J.
These intervals with their cuts exhaust J, since the
membership set of any point can be partial in at most
one component and if partial in none gives the cut (2).
This is an ordinal sum description with the limiting
cuts included.

## Functorially finite endpoints

Suppose A is E-finite and a,b functorially finite. Then
P is finite by the [common-label theorem](2026-12-22-050023-two-valued-lattice-maps-and-bricks-on-every-maximal-chain.md).
There are only finitely many cuts and **each is functorially
finite**, since the left expression in (2) is finitely
generated as a torsion class. Therefore each non-functorially
finite point of J is strictly between two consecutive cuts,
in a subinterval with functorially finite endpoints and a
connected graph. These conclusions do not require that J
itself be wide.
