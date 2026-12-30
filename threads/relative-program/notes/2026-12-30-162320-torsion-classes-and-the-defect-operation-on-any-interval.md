# Torsion classes and the defect operation on any interval

Date: 2026-12-30T16:23:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The assertion in the original category

Fix a size-n component with both closed ends T,U as in the
[order theorem](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md).
Thus C is essentially small, idempotent complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Families are full, replete, additive and summand-closed.

For A≤B let J_AB be the greatest choice of maps b→a with the two
approximation systems. It is defined from just those two families.
Let N_AB be the torsion class in mod A annihilating J_AB by tensor,
and N'₍AB₎ the corresponding class in mod Bᵒᵖ. Equivalently take
quotients of sums of the common defects W_AB(b,−) and W_AB(−,a),
respectively. See the [duality theorem](2026-12-30-162033-the-common-defect-on-two-finite-families.md).
We use G_AB:N_AB→N'₍AB₎ for that contravariant equivalence and
G'_AB for its inverse. The defect operation is

    F_A M(a) = D Hom(M,𝔼_C(−,a)|A).

Throughout we can use C or the common biclosed hull to compute
this operation. On the modules used here this follows by evaluating
on a presentation by a deflation between members of A. The
kernel of the map on extension functors is the same quotient
of ordinary Hom in either category. This identification is
natural by completion of squares between presentations.

**Interval theorem.** For any A≤B, using only those two ends,

    [A,B]  ≅  {functorially finite torsion classes V⊆N_AB
                                        with F_A V ⊆ V},
     X    ↦  N_AX.                                               (1)

The order on the right is inclusion. For V and Z corresponding
to X and Y the arrows are exactly

    X → Y   ⇔   F_A Z ⊆ V ⊆ Z.

The opposite coordinate of X is N'₍XB₎. It corresponds to N_AX
by the order reversal of the duality theorem.

The functor F_A on N_AB is nilpotent of exponent at most n.
It vanishes precisely for a single arrow A→B. In that case (1)
identifies **all** functorially finite torsion classes contained
in N_AB with the rigid families of size n in the [hereditary
category H(A,B)](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#6-the-order-inside-one-arrow).

The proof explains how to restrict this description to
subintervals. Two successive applications of the duality theorem
give the change of coordinates. On objects this is ordinary
tensor product. The operations on defects commute with it.

## 2. Three families

Take three vertices A≤B≤E.
Write L=J_AB, K=J_BE and J=J_AE. We use just the following
facts about their compositions in addition to the two systems,

    L ⊗_B K ≅ J      by composition,
    L(b,a) = {h:b→a | h K(−,b) ⊆ J(−,a)}.                        (2)

In the first line the covariant B factor comes second.
More explicitly the tensor at e,a is the coend of
L(b,a)⊗ K(e,b). These are the [multiplication and division
rules](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md#5-all-choices-and-the-order)
for greatest choices. In particular

    N_AB ⊆ N_AE,           N'₍BE₎ ⊆ N'₍AE₎.

The functor Φ from N_AE to N_BE is given by

    ΦM(b) = M ⊗_A L(b,−).

It takes values in the indicated class by (2). Its kernel on
objects is N_AB. We claim there is a natural formula

    G_BE ΦM ≅ t G_AE M,              t = radical for N'₍BE₎.     (3)

The proof rests on one calculation at b in B,

    G'_AE (W_BE(−,b)) ≅ t₀ D L(b,−),        t₀ = radical for N_AE. (4)

By definition the left side before D, evaluated at a, is

    Hom(W_AE(−,a), W_BE(−,b)).

Use the conflations c_a→d_a→a and c_b→d_b→b from E for J
and K, respectively. A map of the covariant defects lifts
to a square giving a map of these conflations from the row
for b to the row for a. The last map h:b→a satisfies
h K(−,b)⊆J(−,a). Conversely any such h lifts and induces
the given type of map by pullback of extensions. Its induced
map vanishes precisely if h factors through d_a→a. Indeed
evaluate on the extension of the row for a. This gives,
naturally, the quotient of L(b,a) by all sums of composites
b→e→a with the last map in J.

As a functor of a this denominator is exactly the trace of
J(e,−) in L(b,−). Every such composite lies in L by (2).
Conversely any map J(e,−)→L(b,−) comes by precomposition
with a map b→e. Use the presentation of J(e,−) from the
other system for J and the weak kernel property. Dualize
the quotient by the trace.
The result is the intersection of kernels of all maps from
D L(b,−) into D J(e,−). This is exactly the N_AE-radical by
the tensor test. Indeed any submodule in N_AE lies in this
intersection and the intersection belongs to N_AE since its
dual is the quotient by the entire trace. For the latter
point the trace equals the radical for D(N_AE^⊥), since
the J(e,−) generate this torsion class by sums and quotients
by the [recovery calculation](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#2-classifying-the-choices-from-t).
That calculation only uses (1) of the duality theorem and
the change of basis. This proves (4).

For M in N_AE we now have

    ΦM(b) ≅ D Hom(M,D L(b,−))
          ≅ D Hom(M,G'_AE W_BE(−,b))
          ≅ D Hom(W_BE(−,b),G_AE M)
          ≅ D Hom(W_BE(−,b),t G_AE M).

The second equality uses (4) and the last uses that W_BE(−,b)
belongs to N'₍BE₎. This is (3) by duality.

## 3. Consequences of the change of coordinates

Since N_AB is the kernel of Φ on objects, (3) says

    G_AE(N_AB) = N'₍AE₎ ∩ (N'₍BE₎)^⊥.

Thus N_AB and N'₍BE₎ correspond under the torsion interval
anti-isomorphism for A,E. It follows that Φ restricts to
an exact equivalence

    N_AE ∩ (N_AB)^⊥  ≃  N_BE.                                    (5)

Indeed on the left G_AE lands exactly in N'₍BE₎, where t acts
as the identity, and the inverse in (5) is G'_AE G_BE.

The two order reversals for A,E and B,E induce an isomorphism
of entire intervals in the ordinary torsion lattices,

    [N_AB,N_AE]  ≅  [0,N_BE],             V ↦ ΦV.                (6)

To check the formula, put V*=G_AE(N_AE∩V^⊥), a torsion
class in N'₍BE₎. Then

    G_AE(V) = N'₍AE₎ ∩ (V*)^⊥.

Applying t cuts this down exactly to N'₍BE₎∩(V*)^⊥. This gives
(6) by (3) and shows that ΦV here is the actual essential image.
The preimage under Φ of ΦV in N_AE is exactly V.
Indeed G_AE M is right perpendicular to V* iff its t-radical
is, since maps from V* factor through that radical.
Functorial finiteness and stability correspond in (6) by the
duality theorem. For any X with B≤X≤E, (2) for A,B,X gives

    Φ(N_AX)=N_BX.                                                 (7)

In fact on N_AE there is a natural isomorphism

    F_B Φ ≅ Φ F_A.                                                (8)

For M in N_AE and Y in N_AE∩(N_AB)^⊥, apply the adjunction
of the duality theorem twice. Denote by F'_E the defect operation
on the opposite side at E. We get

    Hom(F_B ΦM, ΦY)
       ≅ Hom(F'_E G_AE Y, t G_AE M)
       ≅ Hom(F'_E G_AE Y, G_AE M)
       ≅ Hom(F_A M, Y)
       ≅ Hom(Φ F_A M, ΦY).

Here (3) and (5) give the first step, the second uses stability
of N'₍BE₎ under F'_E, and the last follows because t acts as
a right adjoint to inclusion and the two G's are contravariant.
Use (5) and Yoneda for (8).

## 4. Applying this to the component

Use the [coordinates at T](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#2-the-coordinates).
These identify the vertices with the functorially finite
F_T-stable torsion classes in N_TU, with X corresponding to
N_TX. Indeed N_TU is exactly the largest nilpotent stable class
there and the greatest choices give the nilpotent coordinates.
Here F_Tⁿ vanishes on N_TU.

In (6) take the triple T,A,U and restrict to the interval
ending at N_TB. Now (6) and (7) give exactly (1). The opposite
coordinate assertion follows by §3 for A,X,B. The arrow test
follows from (8) and the preimage assertion of (6), and (8)
gives nilpotence since Φ is essentially surjective. Vanishing of
F_A means J_AB=Hom by (7) of the duality theorem. This proves
all the claims of §1.

## 5. Including arbitrary torsion classes

Enlarge (1) to **all** F_A-stable torsion classes contained in
N_AB. This is a complete sublattice of the ordinary torsion
lattice on that interval. Intersections preserve stability.
For joins, F_A is right exact and the join consists of objects
filtered by members of the given torsion classes. Apply F_A
and use quotient and extension closure of the join. The preceding
change of coordinates identifies the enlarged intervals as well.

There is a directed graph here too. Use the same condition
F_A Z⊆V⊆Z. For V⊆Z the length of a shortest path from V to Z is

    min{ r≥0 | F_Aʳ Z ⊆ V }.                                    (9)

Necessity follows along any path. Conversely take the classes

    Z ∩ (F_Aⁱ)⁻¹(V),             0≤i≤r.

They are stable torsion classes, by right exactness and stability
of V,Z. They are increasing and each has an arrow to the next.
For the two endpoints of (1), the number (9) is precisely the
nilpotence exponent of F_A on N_AB, with zero for the zero class.
It is the same from either side by adjunction of the defect
operations under the duality.

Formula (9) concerns the enlarged graph. In general a subinterval
cut out by two ordinary vertices might contain torsion classes
without finite generators. We make no assertion here that the
displayed shortest path always consists of ordinary vertices.
For paths starting at T or ending at U in the full component
the [shortest path result](2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md#7-consequences)
does give ordinary vertices.

## Canonical implications

Each interval of the intrinsic order has the same kind of
torsion-class description as the whole component, based at its own
first vertex. The exact comparison (5) between defect categories
and the product of two dualities identify tensor with the change
of coordinates. It commutes with the defect operation and works
on the full torsion intervals. In the enlarged graph nilpotence
measures the shortest directed distance.
