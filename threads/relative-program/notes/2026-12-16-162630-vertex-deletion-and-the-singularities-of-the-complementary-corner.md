# Deleting vertices computes the singularities of the complementary corner

Date: 2026-12-16T16:26:30+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The two orders of taking quotients

Let A be a **proper** completed dg mesh over a field as in
[the deformation theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md), with finitely many
generators, ordinary weights one, mesh weights two and arbitrary
higher terms. Work with right modules. For **any** subset P of
vertices write U for its complement, and form two dg algebras

    Λ = A(P,P),             B = A / P.

The first uses all paths between vertices of P. The second erases
every vertex of P and every generator incident with one, in
particular retaining a dashed arrow when both endpoints remain
even if its differential becomes zero. Project all differentials
in this way. The projection on completed path spaces is a dg
functor, sending the removed objects to zero. In formulas involving
matrices of objects we freely take sums. In particular P also
denotes the sum of the removed objects.

Denote the right representables by Q_x and vertex simples by s_x.
Let fd mean finite total cohomology and per the thick span of the
representables. We have D_fd(A) = per A, and D_fd(B) ⊆ per B.
Put

    R = per A,      L = thick(Q_p : p ∈ P),        S = thick(s_u : u ∈ U).

**Deletion theorem.** There are triangle equivalences

    R / S ≃ D_fd(Λ),                     R / L ≃ per B,                (1)

    D_fd(Λ) / per Λ ≃ R / thick(L,S) ≃ per B / D_fd(B).                (2)

A(P,x) corresponds in (2) to B(−,x), taken to be zero for x in P.
The arrows on either side are the actual restrictions and
projections. There is no need to take a further summand closure.
In particular finite cohomology of B is equivalent to vanishing
of the singularity category on the left of (2).

For earlier constructions compare [Kalck–Yang, *Relative singularity
categories I: Auslander resolutions*](https://arxiv.org/abs/1205.1008v4),
lines 1243–1260, 1387–1452 and 1773–1784
for the double quotient, dg Auslander algebra and relative category
in their settings. The [homogeneous configuration proof](2026-12-16-155513-one-stable-triangulation-for-all-configuration-realizations.md)
used the first visit of a path to the removed set. Here that
argument would encounter completed tensors. We give a proof
by simples which avoids them and works for all P.

## 2. The simple test

The simple resolutions by last generators work in both algebras,
including for series, by [the presentation argument](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#3-why-the-quotient-already-consists-of-the-vertices).
The heart algebra H⁰B is the quotient of H⁰A by the ideal of P.
Indeed the projection is onto on ordinary series and on series
having one dashed generator. A degree-zero class mapping to zero
can therefore be represented by an ordinary series through P.
Such classes factor through finite sums of P since sufficiently
large weights in H⁰A vanish by [flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md).
In particular H⁰B is finite dimensional. The finite resolutions
and truncations give both claims about fd in §1, using properness
for A. In each algebra the only simples are the indicated ones.

Write r for restriction to P, π for derived extension along the
projection to B, and π* for restriction along that projection.
For each u in U the adjunction unit

    s_u → π* π s_u

is an isomorphism. Indeed the last-generator resolution simply
loses its summands with generator starting in P. Its coefficients
become exactly the projected ones, giving the resolution of the
simple of B. If a mesh starts in P it has no term left. If its
middle is deleted the term from its surviving start remains.
Thus the same unit is invertible for any bounded-above A-object
Z of degreewise finite cohomology with rZ = 0. Each cohomology
module has a composition series using just those s_u. Use first
finite truncations and then let their lower bound go to −∞.
The error stays below that bound after extension since the dg
algebras are nonpositive.

For Y in R use the left adjoint j_! of r on unbounded derived
categories, derived tensor over Λ with Q_P. We have r j_! ≅ 1
and π j_! = 0. Take the cone Z of the counit j_! rY → Y. It is
bounded above with finite cohomology in every degree. Indeed rY
admits approximations by finite cells with cones in arbitrarily
negative degrees, by mapping onto successive highest cohomology
modules. The functor j_! preserves upper bounds and takes each
finite cell to a proper object. Now rZ = 0. The unit just proved
identifies Z with π* π Y. Thus we have the triangle

    j_! rY → Y → π* πY → (j_! rY)[1].                                (3)

In particular each B(−,u) has finite cohomology in each degree.

## 3. Restricting to finite constructions

For the first equivalence in (1), r kills precisely S on R by
truncations. Its derived right adjoint J satisfies

    J W (x) = RHom_Λ(A(P,x),W),               r J W ≅ W.

For W in D_fd(Λ) this is bounded below and degreewise finite,
by the same finite-cell approximation. Truncating J W above any
upper bound of W lifts W to R. For X,Y in R of upper bound n
the map Y → τ^{≤n} J rY has cone in S and

    Hom_R(X,τ^{≤n} J rY) ≅ Hom_Λ(rX,rY).

This proves fullness, and any numerator of a roof killed by r
becomes zero on composing with this map. Thus the quotient is
fully faithful.

For the second equivalence approximate rY by F_n → rY with F_n
perfect and cone in degrees ≤ −n. Take Y_n the cone of the induced
map j_! F_n → Y. Then Y → Y_n is invertible modulo L, while
Y_n → π* πY has cone in degrees ≤ 1−n by (3). Hence for fixed
X in R and large n,

    Hom_R(X,Y_n) ≅ Hom_A(X,π* πY) ≅ Hom_B(πX,πY).

Indeed sufficiently negative upper bounds are invisible from X
and its two adjacent shifts, first for representables and then
by passing to the thick span. This gives full faithfulness after
quotienting as before. To see density, the B-representables
generate per B by finite triangles and shifts alone. As in
[the double quotient proof](2026-12-16-155513-one-stable-triangulation-for-all-configuration-realizations.md#2-the-two-sets-to-be-killed),
take a projective cover of the highest cohomology, lift from a
shifted sum of representables and pass to the cone. This strictly
decreases the total dimension of maps to shifted simples since
it induces an isomorphism into simples at that top. The dimension
is finite on perfect objects, and any nonzero remainder has a
simple quotient at its highest cohomology. This proves (1).

The Q_p restrict to the generators of per Λ. The s_u become the
simples of B and generate D_fd(B). The two further quotients
therefore give (2), by the universal property. The last claim of
§1 follows because D_fd(B) is thick and contains all representables
exactly when B is proper.

## 4. Application to a configuration on the original category

Suppose D is a finite triangulated category over k with separable
residue division rings. Take a configuration A₀ of parameter d in
the sense of [the count theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md). On each shift
orbit of components choose a completed presentation B for D as
in [the lifting theorem](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md). The ordinary category of B
is D with its **actual** composition. On isolated vertices use
the given shift to specify the empty generator bimodules.

Insert one vertex p_a for each a in A₀, as in
[the homogeneous construction](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md), with arrows

    a → p_a → σa.

Add the two-arrow term to the corresponding differential.
One can also allow any further higher terms through the inserted
vertices. This gives A, with P the new vertices, so that B is
its projection. The homogeneous construction and the
[window theorem](2026-12-16-162355-all-higher-mesh-terms-realize-finite-windows.md) give a d-self-injective corner Λ
and a finite Frobenius window CM Λ. We obtain

    stable CM Λ ≃ D_fd(Λ) / per Λ ≃ per B / D_fd(B).                  (4)

The first equivalence is by [the singularity argument](2026-12-16-155513-one-stable-triangulation-for-all-configuration-realizations.md#3-passing-from-the-window-to-singularities),
valid for this d-self-injective corner. The second is (2).
On ordinary maps this is the identification by the chosen B,
including its deformed relations. Under the resulting equivalence
of additive categories with D, the labels of the suspension agree
by [the first sign change](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#2-the-first-sign-change-without-an-input-triangulation).
The simple at p_a has label Σa, since the resolution on the
extended mesh evaluated at P gives the triangle

    X_a → X_{p_a} → simple at p_a → X_a[1].

This follows from the unique last arrow and absence of a relation
ending at p_a. Shifts through d−1 stay in the window and agree
with stable shifts by the zero-middle triangles. Thus they give
exactly the labels Σⁱa, 1 ≤ i ≤ d. The associated graded
composition pairings and bidegrees are those of the homogeneous
calculation.

If D has a dg enhancement, (4) identifies its **given
triangulation**, by the prescribed lifting theorem. For D without
a supplied enhancement, (4) gives a common algebraic triangulation
on the original additive category for every choice of configuration
and d. Even different completed presentations give equivalent
triangulations through the chosen additive identifications, since
both are enhanced and their isolated suspensions agree. We make
no identification with a possibly unenhanced choice of triangles.

Compare [Fushimi](https://arxiv.org/abs/2609.10396v1),
lines 39–56, 565–569 and 739–749,
for a reconstruction starting from a simple-minded system in an
algebraic category. Here we use the numerical and orthogonality
test on the separated slice, and construct the specific completed
AR presentation and its corner.

## Canonical implications

Projection away from vertices is the relative quotient on perfect
objects even for the completed dg mesh. The complementary corner's
singularity category is its further quotient by the surviving
simples. For configurations this recovers the original filtered
stable category and, in the enhanced case, the supplied triangles.
