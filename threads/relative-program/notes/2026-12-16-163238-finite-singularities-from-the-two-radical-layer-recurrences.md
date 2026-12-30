# Finite singularities from the two radical-layer recurrences

Date: 2026-12-16T16:32:38+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A graph attached to the complementary mesh

Take a completed dg mesh B over a field as in
[the flatness theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md), with finitely many generators,
ordinary weights one, mesh weights two, arbitrary higher terms and
finite-dimensional H⁰. Use the full pairs, including empty ones.
Let E = add H⁰B. Write Q_x for the right representable and use
the same letter x for its image in E. Write

    Q = per B / D_fd(B),              q : E → Q.

For a proper ambient mesh A and any subset P take B = A / P.
Then [deletion](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md) identifies Q with the singularity
category D_fd(Λ)/per Λ of Λ = A(P,P). This includes ordinary
endomorphism algebras of sums of selected indecomposable modules
over a split representation-finite algebra, as explained in §6.

Use **multiplicities** in each column. Let e_x be the coordinate
vector and c_x the k-dimension of the residue division ring.
Put M_{xy} = dim_k Irr(x,y)/c_x. Set U e_y = e_{τy} when paired,
zero otherwise, and form

    K(z) = 1 − zM + z² U,
    H(z)_{xy} = Σ_j z^j dim_k gr^j E(x,y) / c_x,
    T(z) = K(z) H(z) − 1,        T = T(1).                            (1)

All are polynomials. H needs only the valued quiver. Its coefficients
start with 1,M and continue by taking the entrywise positive part
of M times the current matrix minus U times the preceding one.
This is [Iyama, §7.2](https://doi.org/10.1007/s10468-005-0968-5)
as in [the layer calculation](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md#2-degree-zero).
An empty pair has no effect on this recurrence since the row of
M at its start is zero. The coefficientwise nonnegative T(z) records
exactly what the positive part discarded.

Draw T_{xy} arrows from **y to x**, each with the weight of the
corresponding monomial in T(z)_{xy}. The directions are those of
syzygies. Call a vertex dead if there is no path from it to a
directed cycle. Call it cyclic if it lies on a directed cycle.
These are cycles of T, not necessarily cycles of AR translation.

**Theorem.**

1. qx = 0 precisely on dead vertices. Thus Q = 0 iff T is
   nilpotent.
2. The following conditions are equivalent.
   * Q is Hom-finite.
   * Q is a finite triangulated category.
   * The entries of T^r are bounded independently of r.
   * After deleting the dead vertices, every cyclic vertex has
     just one outgoing arrow counting multiplicity.
3. In that case q identifies the cyclic vertices with all
   indecomposables of Q, without repetitions. The surviving arrows
   on the cycles give inverse suspension. The functor q restricted
   to these vertices is full, with the same residue division rings.
   Its kernel consists exactly of maps eventually killed by the
   truncated negative shift defined below. All dimensions and
   products in this quotient can be found by finite linear algebra.
4. On a cycle let its mean be the sum of the weights of its arrows
   divided by their number. Nonzero maps between cyclic vertices
   in Q require **equal means**. Filter Q on these labels by the
   images of the radical powers of E. Its associated graded is the
   correspondingly graded Q for the homogeneous dg mesh. This is
   an identification including products. The filtration is the
   one from E, which can count paths through noncyclic labels.

The graph mechanism is the one in the Hom-finiteness test for
radical-square-zero algebras in [X.-W. Chen](https://arxiv.org/abs/1104.4006v1),
lines 780–827.
For stabilization of ordinary syzygies see [Chen's survey](https://arxiv.org/abs/2511.15387v1),
lines 97–171, 320–349 and 464–478.
The matrix of the negative shift and the tensor algebra of negative
cohomology have been studied in
extended-module-categories:2,
§§1–2, with the projective-shift argument,
§§1–3 (Codex, proved/agent). We give the details needed for the
valuations, deformations and singularity category here.

## 2. The second recurrence is a functor

On the representables and their sums in per B put

    ωQ = τ^{≤0}(Q[−1]).

This again belongs to add B. Indeed for every simple s and t > 0
the triangle

    ωQ[1] → Q → H⁰Q → ωQ[2]                                          (2)

identifies Hom(ωQ,s[t]) with Ext^{t+2}(H⁰Q,s), zero by the finite
last-generator resolutions of the simples. For t = 0 the latter
group is finite dimensional. Negative maps to simples vanish by
the t-structure. This detects add B by lifting a projective cover
of the top cohomology and testing the cone on shifted simples.
Even before knowing finiteness of H⁰ωQ, its top is finite by
these Hom spaces and lifts of that top generate by nilpotence.
Iterating gives

    ω^r Q = τ^{≤0}(Q[−r]),       H⁰ω^r Q = H^{−r}Q.

In particular B has degreewise finite cohomology. The functor ω
acts on E by the identification with add B.

Its matrix on objects is T. In the Grothendieck group of perfect
modules the projective classes are independent by pairing with
simples, giving the diagonal c_x. The columns of K(1) give the
classes of the simples by the last-generator resolutions. The
columns of H(1) are the simple multiplicities of H⁰Q_y.
Equation (2) gives the assertion.

For the homogeneous Γ this proof also works with weights.
To be precise, the ordinary mesh H⁰Γ is finite dimensional by
[flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md), since it is the associated graded of H⁰B.
Work with graded modules, keeping internal weight independent
of cohomological degree. The finite composition series and
resolutions can be chosen graded. Take maps to all weight shifts
of simples. The projective cover argument gives a finite sum
of weight translates of the Q_x as ωQ_y. Recording the weight
of each generator by a power of z gives exactly T(z) in (2).
In particular generators of H^{−1}Γ(−,y) as a right H⁰Γ-module
occur with these weights. One may also use the uncompleted Γ,
since the argument gives only finitely many weights of cohomology
in any degree.

For B choose lifts of those homogeneous generators, using
[flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). They give filtered isomorphisms

    ⊕_{x,w} H⁰B(−,x) with generator weights w  →  H^{−1}B(−,y),       (3)

where the multiplicity is [z^w]T(z)_{xy}. They are isomorphisms
because this holds on the associated gradings, which have finite
support. They describe ω on maps as well. For f : y → y′, apply
postcomposition by f on H^{−1} and write its matrix in (3).
A component from a chosen summand of weight w to one of weight w′
raises a lower bound t for the weight of f to t + w − w′.
Its term in exactly that weight is obtained from the homogeneous
calculation. Use zero graded pieces at negative weights. The
same holds for ω^r, with weights added along paths of length r,
by iteration of this assertion for filtered maps.

## 3. Stabilization

For any perfect Y, the object F_n = τ^{≤0}(Y[−n]) belongs to
add B for all large n. Its top cohomology is finite by §2.
For t > 0 use the triangle

    F_n → Y[−n] → Z,                   Z in degrees ≥ 1.

Maps from Z to s[t+1] vanish for each simple s. Indeed Z has
finite total cohomology since Y is bounded above and degreewise
finite, and the required Ext degrees on its cohomology are at
least three. Also Hom(Y[−n],s[t]) vanishes for n sufficiently
large uniformly for t > 0, by perfectness. Projective detection
gives the assertion. Since Z is in fd, Y ≅ F_n[n] in Q.

For X,Y in add B we have

    Hom_Q(qX,qY) ≅ colim_n E(ω^n X,ω^n Y).                            (4)

The denominators ω^n X[n] → X from truncation have cones in fd.
They are cofinal by vanishing of maps from ω^n X[n] to any fixed
finite-cohomology object and its shifts for n large. More explicitly
each denominator lifts after precomposing by one of these, and
any two lifts agree after a further such precomposition. In the
numerators use

    Hom(ω^n X[n],Y) = Hom(ω^n X,τ^{≤0}(Y[−n])),

by the t-structure. Naturality of truncation gives ω as transition,
and composition is obtained by taking representatives at a common
stage. Since qωX ≅ qX[−1], (4) and shifts compute all maps.

Consequently qx is zero exactly when ω^n x eventually vanishes,
proving 1. Any idempotent in Q is an idempotent at some finite
stage of (4), after increasing the stage until the equation holds.
It splits there and therefore in Q.

## 4. The cyclic labels

The live part of a column of T^n counts summands which remain
nonzero in Q. Their number is at most dim_k End_Q(qx) if that
dimension is finite. Indeed their mutually orthogonal projections
remain nonzero, and shifting identifies the endomorphism groups.
If a cyclic vertex has a second live successor arrow, one can go
around the cycle arbitrarily often before taking that arrow and
then continue indefinitely. Counting those choices violates a
uniform bound.

Conversely, if each cyclic vertex has just one live successor
arrow, every sufficiently long live path ends on a cycle after
a bounded initial part. The numbers of live paths of length n
are uniformly bounded. A path once dead has bounded remaining
length, so the same is true counting all paths. Now (4) and the
finite type of E imply Hom-finiteness, including after shifts.
For example to compare qX[i] and qY[j], place them at a common
shift using ω^{r−i}X and ω^{r−j}Y with r ≥ i,j.

Modulo dead summands, ω permutes the cyclic vertices, and all
objects of Q are finite sums of their images by §3 and the path
description. Choose a common multiple h of the cycle lengths
so large that ω^h kills all dead vertices. At each cyclic x write

    ω^h x = x ⊕ D_x,                       D_x dead.

For cyclic x,y let Φ_{xy} take f in E(x,y) to the x-to-y component
of ω^h f. Then one can replace (4) on these labels by the direct
limit of the **single** finite-dimensional space E(x,y) under Φ.
Indeed at positive multiples of h the chosen decompositions can
be repeated, since ω^h D_x vanishes. The transition on whole
matrices first projects to the indicated component and then applies
ω^h. Projection onto that component identifies the two limits,
with inverse given by applying ω^h one step later.

It follows by stabilization of images and kernels of a linear
endomorphism that q on E(x,y) is onto with kernel

    ⋃_{r≥0} ker Φ_{xy}^r = {f : ω^n f = 0 for some n}.                 (5)

Only the direct limit as a vector space was needed. The quotient
itself has ordinary composition, since q is a functor. In particular
each nonzero qx is indecomposable with the same residue division
ring, for x **cyclic**, by locality of E(x,x). Distinct cyclic
vertices stay distinct since inverse isomorphisms would lift to
maps whose composites are units modulo the radical, hence units
already. This proves 2 and 3.

## 5. Comparing gradings at infinity

Use the filtered decompositions (3) for the chosen h. Write w_x
for the total weight on the unique length-h path staying on the
cycle from x. This is h times the mean at x. By (3),

    Φ_{xy}(F^t) ⊆ F^{t+w_x−w_y}.

If w_x > w_y then Φ_{xy} is nilpotent. Hence a nonzero q-map
requires w_x ≤ w_y. In a finite triangulated category, every
irreducible belongs to an oriented closed walk. Indeed rotate
the arrow about the mesh, obtaining y → σx from x → y, and
continue until τ returns. The translation exists by the finite
Serre argument in [the lifting proof](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation).
Thus the means agree across each irreducible, and hence across
every nonzero map of indecomposables, by radical nilpotence.
This holds also for the quotient built from the homogeneous mesh.

If w_x = w_y, Φ_{xy} preserves the filtration. Its associated
graded is exactly the corresponding operator Φ⁰_{xy} for the
homogeneous mesh. The associated graded of the eventual kernel
is contained in the eventual kernel of Φ⁰_{xy}. These subspaces
have the same dimension, because the characteristic polynomial
of a filtered endomorphism equals that on its associated graded
and the dimension in question is the multiplicity of the factor
at zero. Thus they are equal. When the means differ both quotient
spaces are zero. This proves 4 by (5), with products since (5)
is a quotient by a categorical ideal on the cyclic labels.
It also shows the dimensions of the maps in Q do not depend on
the higher terms. No claim of standardness follows.

One numerical consequence in the bounded case is

    det K(z) det H(z) = ∏_C (1 − (−1)^{|C|} z^{w(C)}),                (6)

where C runs over cycles of T and w(C) is the sum of its weights.
This is det(1+T(z)) by (1), using the cycle blocks and all
remaining diagonal blocks one-dimensional with zero T-entry.
Thus the two determinants separately have only roots of unity.

## 6. Ordinary corners

Let R be a representation-finite finite-dimensional k-algebra
with separable residue division rings for the indecomposable
modules. Take a basic generator of mod R, and let X be the sum
of any subset P of its indecomposable summands. The completed
mesh model on all of mod R gives a dg algebra A quasi-isomorphic
to the ordinary Auslander algebra, respecting these labels.
Indeed use [Iyama's mesh theorem](https://doi.org/10.1007/s10468-005-0968-5),
lines 1742–1800,
and the lifting of the presentation in
[§4 of the filtered proof](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation).
The same lifting uses just the separable ordinary mesh grading
there, without the full pairing hypothesis. At a projective
the sink is monic, and at every other vertex there is a short
exact AR sequence. Thus K(1) H(1) = 1 by the ordinary projective
resolutions of the simples. Equation (2) gives zero negative
cohomology, so A → H⁰A is a quasi-isomorphism.

Hence Λ identifies up to quasi-isomorphism with End_R(X), and
all assertions hold for its ordinary singularity category. In
particular finite global dimension is the no-cycle test, by
vanishing of the singularity category. The latter criterion uses
that the finitely many simples are all perfect exactly in finite
global dimension. Hom-finiteness and the number of indecomposables
in the finite case require only the complementary valued mesh,
with empty pairs retained. These corner conclusions concern
Auslander algebras, within the general level-two corner setting
of [the second-syzygy bound](../../corner-global-dimension/notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
(Codex, proved/agent).

## Canonical implications

The positive-part recurrence gives both ordinary layers and the
syzygy graph of the complementary mesh. Its branching at cycles
detects Hom-finiteness. In the finite case, equal mean weights
and a finite quotient recover the associated grading of the
singularity category under higher perturbations.
