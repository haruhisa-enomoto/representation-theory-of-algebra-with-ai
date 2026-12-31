# Why the global lattice needs paths and what can fail even in directed type

Date: 2026-12-30T21:19:40+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give two limits on the [lattice theorem](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md).
The first concerns a cyclic component. The second concerns an
acyclic component that lacks both closures. Both are in ordinary
right module categories over **any** field. These examples were
suggested by exploratory QPA runs. The proofs below use only
the indicated module descriptions and the one-exchange theorem,
and are independent of the computations.

## 1. Collapsing strongly connected components need not give a lattice

Take the oriented five-cycle, arrows i → i+1 with indices
modulo 5, and kill all paths of length three. Write Sᵢ, Mᵢ, Pᵢ
for the modules of lengths 1, 2, 3 with top Sᵢ. The composition
factors occur in increasing cyclic order. These are all
indecomposables. For example, the sum of the vertex spaces is
graded modulo 5 with a degree-one operator t satisfying t³=0.
Choose homogeneous bases of im t², extend inside im t ∩ ker t
and then inside ker t. Lift the first group twice and the
second once to obtain homogeneous Jordan chains. The Pᵢ are
projective-injective.

Use the following table. In each row x leaves, y enters, the
whole middle term must be kept, and the last column lists the
additional forbidden types among the kept summands.

    x      y         middle          forbidden
    Sᵢ     Sᵢ₊₁      Mᵢ              none
    Sᵢ     Mᵢ₊₁      Pᵢ              Sᵢ₊₁, Mᵢ
    Mᵢ     Sᵢ₊₂      Pᵢ              Sᵢ₊₁, Mᵢ₊₁
    Mᵢ     Mᵢ₊₁      Pᵢ ⊕ Sᵢ₊₁       none

To verify completeness, the first syzygies of Sᵢ and Mᵢ are
Mᵢ₊₁ and Sᵢ₊₂, respectively. For maps between the nonprojectives
the only nonidentity possibilities up to scalars are Mⱼ → Sⱼ,
Sⱼ₊₁ → Mⱼ and their composite from Mⱼ₊₁ to Mⱼ. In computing
Ext¹ from Sᵢ, the map Mᵢ₊₁ → Mᵢ extends to Pᵢ. The other two
nonzero targets Sᵢ₊₁ and Mᵢ₊₁ give the first two rows. From Mᵢ
both targets of nonzero maps out of Sᵢ₊₂ give the last two
rows. Each group has dimension one. The fourth row uses
inclusion and quotient on the left and the difference of the
two maps to Mᵢ on the right.

For the first and fourth rows all maps required by the
[mutation test](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands)
extend and lift by this same list. In particular Mᵢ₊₁ → Mᵢ
factors through Sᵢ₊₁. For the second row the failing maps are
Mᵢ₊₁ → Sᵢ₊₁ and Mᵢ → Sᵢ. For the third they are Sᵢ₊₂ → Mᵢ₊₁
and Sᵢ₊₁ → Mᵢ. Projective-injectives impose no conditions.
This proves the table.

Keep M₃,P₁,P₄,P₅ and write only the other three terms.
Denote Sᵢ by i and keep Mᵢ explicit. Consider

    X = {4,5,M₅},         Y = {2,3,5},
    Z = {2,4,5},          W = {2,3,M₁}.

In the reachability preorder X,Y have common upper bounds Z,W.
Indeed X → Z, and the only single exchanges from Y lead to Z,W.
Here is a path from X to W.

    {4,5,M₅} → {1,4,M₅} → {1,4,M₁} → {1,3,4}
             → {1,3,M₅} → {1,3,M₁} → {2,3,M₁}.

We have X ↛ Y, Z ↛ W and W ↛ Z even by paths. It suffices to
consider single exchanges by the lattice theorem. In all these
paths P₂,P₃ stay absent, so M₄ cannot enter. Thus 5 can never
be regained once lost. This rules out W reaching Z. To get from
X to Y one must retain 5, making it impossible to lose 4 by
either of the first two rows. To get from Z to W one cannot
acquire M₂, since it could never leave without P₂. Hence 2
must stay, and 3 cannot enter. The only ways to add 3 require
M₂ present or 2 absent.

Consequently the classes of X,Y after identifying mutually
reachable vertices have **no join**. Indeed a least common
upper class must lie below both Z and W. A path from Y to a
representative must start with Z or W since X cannot reach Y.
This contradicts their incomparability. The component is
therefore cyclic by the lattice theorem. It contains neither
closed vertex. In particular it matters that the lattice in
that theorem distinguishes paths, even if one is willing to
identify some of the original vertices.

## 2. An acyclic component can fail semidistributivity

First, if the ambient finite-type exact category is
representation-directed, **all** components are acyclic.
Choose a linear order of the indecomposables increasing along
nonzero nonisomorphisms. In an exchange y → r → x the middle
term is nonzero by exactness, and both components through each
of its indecomposable summands are nonzero by minimality.
Hence y precedes x, even though the composite of the two
maps in the row vanishes. The sum of the positions in the
linear order decreases at each exchange. Every nonidentity
arrow is a product of exchanges.

Even here the resulting lattice need not be join-semidistributive,
that is, it can fail

    a ∨ b = a ∨ c   ⇒   a ∨ (b ∧ c) = a ∨ b.

Consider 1 → 2 → 3 → 4 and use interval notation. Retain
R = {13,24,14} and write only the remaining pair. The following
table gives an entire component by its covers, listed in the
outgoing direction.

    vertex    pair       outgoing covers
      u       1,12          t, b
      t       2,12          p, c
      b       1,3           d
      p       2,23          d, a
      c       12,34         e
      d       3,23          e
      a       2,4           z
      e       3,34          z
      z       4,34          —

Here a ∨ b = a ∨ c = z but b ∧ c = u. Moreover the source
misses the quotient 2 of 24 and the sink misses the subobject
3 of 13.

Here are details verifying the entire table. Write ij for [i,j],
including the convention ii = i. Nonzero Hom from ij to lm
requires and suffices for l ≤ i ≤ m ≤ j, with dimension one.
The only possible nonsplit rows for replacing ij by pq are

    pq → iq ⊕ pj → ij,              i < p ≤ j+1 ≤ q,

with pj dropped when p = j+1. Indeed apply Hom(−,pq) to the
projective presentation (j+1)4 → i4 → ij when j < 4.
This gives the stated Ext¹ test and dimension one, realized by
the displayed inclusions and projections with one sign change.
Any map pq → ij factors through the middle term.

For an unchanged summand lm the extension and lifting tests
fail precisely in the following two respective rectangles.

    i < l ≤ p,   j < m ≤ q,        or
    i ≤ l < p,   j ≤ m < q.

For example a nonzero map pq → lm extends through iq if l ≤ i
and through pj if m ≤ j. The second rectangle follows by the
dual computation.

In particular 14 is fixed. Any attempt to remove 13 fails the
first test against 24, and 13 cannot enter by injectivity.
Dually 24 is fixed. With these three summands kept the entire
list on the other types, with conditions on the other free
summand, is

    1  → 2     needs 12              3  → 4    needs 34
    1  → 23    excludes 2,12         23 → 4    excludes 3,34
    12 → 23    needs 2               23 → 34   needs 3
    12 → 3     excludes 2,23         2  → 34   excludes 3,23
    2  → 3     needs 23.

For example 12 → 34 is forbidden by the retained terms. Reading
the list in both directions gives exactly the incident exchanges
in the first table. This proves the component assertion.

The failure distinguishes this lattice from any sublattice of
a torsion lattice of a length category. Indeed for torsion classes
U,V,W with U ∨ V = U ∨ W = Z, consider a shortest member of Z
outside U ∨ (V ∩ W). A filtration by members of U and V cannot
have two or more nonzero factors by minimality, applied to the
first factor and the remaining quotient. Thus the object belongs
to V, and similarly to W, a contradiction. Here the join is
filtration closure of the union since taking quotients preserves
such filtrations. In particular the example cannot occur in a
finite component with the two closed ends, by the
[stable torsion sublattice description](2026-12-30-162320-torsion-classes-and-the-defect-operation-on-any-interval.md#5-including-arbitrary-torsion-classes)
and [finiteness of the interval](2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md#2-the-label-read-at-the-current-vertex).

## Canonical implications

Taking the quotient by mutual reachability can lose joins.
Even when reachability itself is a lattice, its local torsion
lattices need not glue to a semidistributive lattice.
