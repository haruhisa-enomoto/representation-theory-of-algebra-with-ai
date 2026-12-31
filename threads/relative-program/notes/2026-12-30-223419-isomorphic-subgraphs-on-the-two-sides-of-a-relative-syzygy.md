# Isomorphic subgraphs on the two sides of a relative syzygy

Date: 2026-12-30T22:34:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

The [single exchange](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md#2-fix-n1-summands)
replaces x by y using one conflation. What if one changes
some of the other summands while keeping x? This is possible
on the y side too. The following isomorphism of two directed
graphs also describes the vertices a single arrow away.

Use the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
in an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. All families are full, additive and
closed under isomorphism and summands. Fix a finite size n
and a finite family F. Work with vertices containing F.
Use the structure making F projective and injective by the
two lifting and extension tests. All arrows between our
vertices survive unchanged, since all their witnessing rows
already pass those tests. Write E′ for the retained extensions.
Compute the one-sided hereditary categories and neighbourhoods
in this structure throughout.

Fix a conflation in this structure

    y → f → x,       f in F,       E′(x,x)=0,                    (1)

where x,y are indecomposables outside F. A single exchange
satisfies these hypotheses when F contains the middle term
and is contained in the unchanged summands. Indeed both
approximation tests are then automatic and all maps y → x
factor through f. More generally (1) gives

    E′(x,z) ≅ C(y,z)/[F],           E′(z,y) ≅ C(z,x)/[F],          (2)

where we divide by maps through F. In particular y is rigid
as well. Use the two induced subgraphs on

    L = {V | F,x ⊆ V and E′(x,V)=0},
    R = {U | F,y ⊆ U and E′(U,y)=0}.

Here F,x means the additive closure of F and x. No vertex is
in both graphs since (1) is nonsplit.

**Theorem.** These directed graphs are isomorphic. The
isomorphism and its inverse are

    φ(V) = least outgoing neighbour containing y,
    ψ(U) = greatest incoming neighbour containing x,

using the local orders O(V) and J(U), including identities.
For the families A,B of a single exchange in (1) one has
φ(A)=B.

The union of the outgoing neighbourhoods of L is equal to
the union of the incoming neighbourhoods of R. The common
set is the **disjoint** union

    ⨆_{V in L} L(V,φ(V)),                                         (3)

where L(V,U) denotes the local interval of the arrow V → U,
not a reachability interval. Thus each vertex M in this set
determines just one such arrow. Its endpoints are the greatest
incoming neighbour of M containing x and the least outgoing
neighbour of M containing y.

For V → W in L the four vertices V,W,φ(V),φ(W) are in the
local order of the single arrow V → φ(W). In this order

    W ∨ φ(V) = φ(W),                W ∧ φ(V) = V.

The theorem places no finiteness condition on the
neighbourhoods or on the component.

## 2. The isomorphism

For V in L the object y is in H⁺(V) by (1) and (2). Its
copresentation is (1) itself. Write E for the extensions of
H⁺(V). Every E′-extension ending at an object of H⁺(V) and
starting at y is a V-relative extension, since every map
y → V factors through f and f is injective for E′. Thus

    E(z,y) = E′(z,y)       for z in H⁺(V).

In particular y is rigid there. Let U be its [least completion](2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md#1-at-one-family).
It contains F by the rigid bound, since F is projective and
injective in H⁺(V). Thus U belongs to R. The dual argument
defines ψ with values in L.

We claim that V is the only member of L(V,U) containing x.
For such a member Z, rigidity gives E(x,Z)=0. For each v in
V the universal row of the completion is

    yᵃ → u → v             with u in U.

Every map yᵃ → Z extends along the sum of copies of (1),
by E(x,Z)=0. It therefore extends to u since f is injective.
Now E(U,Z)=0 gives E(v,Z)=0. Thus V ≥ Z in the local order,
forcing Z=V. Since V ≤ ψ(U) in J(U), the claim gives
ψ(U)=V by [agreement on subintervals](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories).
Duality proves φψ=1. At an exchange the local interval has
two elements and B contains y, giving φ(A)=B.

Suppose V → W with V in L and W still containing x.
The copresentations w → v₀ → v₁ defining this arrow give
E′(x,W)=0, by lifting from x and using E′(x,V)=0.
So W is in L. Every map y → V factors through f and hence
through W. Apply [the join with a least completion](2026-12-30-223204-carrying-a-rigid-family-along-a-path-and-two-obstructions-to-a-detour.md#1-a-join-which-needs-only-one-factorization-test)
to get the square in §1, with its join, and in particular
φ(V) → φ(W). The reversed argument for ψ proves the graph
isomorphism and the meet assertion. For the meet use the
same local interval L(V,φ(W)).

## 3. Why the intervals are disjoint and exhaust both unions

If M belongs to L(V,φ(V)), its greatest incoming neighbour
containing x exists by dual completion, since x is rigid
and belongs to H⁻(M). That neighbour lies between V and M
in J(M), hence between V and φ(V) in the common local order.
It must be V by §2. The dual assertion at y follows as well.
This proves disjointness.

Conversely take an arrow V → M with V in L. In J(M) take the
greatest neighbour Z containing x. It lies in L(V,M) so
belongs to L by §2. We show

    M ≤ φ(Z)   in O(Z).

If Z=M this is immediate. Otherwise every atom of L(Z,M)
removes x, since Z was greatest among the members containing
x. In the [torsion-class description of O(Z)](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow)
let T_M be the class belonging to M. The simple modules in
T_M are exactly the labels of these atoms. So each member of
T_M is generated by the representable at x, by taking a
projective cover. It vanishes on F since these are retained
projectives. Thus every member of T_M is a quotient of copies of

    (Z/[F])(−,x) = E_{H⁺(Z)}(−,y)|Z.

This defect belongs to the torsion class of φ(Z) since y
is in that family. This proves the desired comparison.
It follows that M is in L(Z,φ(Z)). Duality gives the
other equality of unions in (3).

## 4. Consequence for a detour

Take a single exchange A → B as above and a path between
its endpoints keeping the middle term f throughout. One
can take F = add f. Suppose the component is acyclic.

Take the longest initial part of the path keeping x, and
the longest final part keeping y. These are paths inside
L and R respectively by §2 and its dual. Write V for the
last vertex of the initial part and U for the first vertex
of the final part. The parts do not overlap.

**Unless the path is just the given exchange up to identities,
the portion from V to U has at least three nonidentity arrows.**
This includes the case f=0. In fact if the portion has one
or two arrows, write it as V → M → U by allowing identities.
By (3), M belongs to L(Z,φ(Z)) for some Z in L. By the two
extremal descriptions, V → Z and φ(Z) → U. Applying φ to the
initial part and to V → Z now gives a path

    B = φ(A) → … → φ(V) → φ(Z) → U → … → B.

Acyclicity and the isomorphism give V=Z=A and U=φ(Z)=B.
Thus M lies in the two-element interval L(A,B), proving the
assertion. The same argument only needs that B itself lie on
no directed cycle.

This conclusion concerns the gap between the two specified
parts of the path. It does not say that a missing summand
can never return in an arbitrary acyclic component.

## Canonical implications

A relative syzygy at one rigid object pairs two induced
subgraphs. Their adjacent neighbourhoods agree in the
specified directions and are partitioned by the intervals
between paired vertices. Even inside a component with no
closed vertex this produces local joins and meets and an
obstruction to detours preserving the middle term.
