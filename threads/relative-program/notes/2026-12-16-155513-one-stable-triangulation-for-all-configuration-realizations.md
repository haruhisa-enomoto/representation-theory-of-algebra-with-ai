# The configuration realizations have one stable triangulation

Date: 2026-12-16T15:55:13+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Independence of the configuration

Take a finite triangulated category D and a (−d)-Calabi–Yau
configuration A with exactly the hypotheses and conventions
of the [dg realization](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md). Work on one shift orbit
of components, with labels V. Use the AR species, including its
relation bimodules, over the indicated residue field k. Let Γ
be its dg mesh and Γ⁺ the extended dg mesh with extra labels
p_a for a in A. Put P = ⊕ p_a and Λ = Γ⁺(P,P). All modules are
right dg modules. Write H for the separated hereditary slice and
B for the derived reflection changing the cut.

**Theorem.** There are triangle equivalences

    stable CM Λ  ≃  D_fd(Λ)/per Λ
                 ≃  per Γ / D_fd(Γ)
                 ≃  Dᵇ(H) / B.                                     (1)

Under them the object X_x = Γ⁺(P,x), x in V, goes to the
representable at x and then the image of the sink simple v_x.
The action on degree-zero maps is the identification by the
ordinary mesh, with the given arrows. Thus every realization in
the dg theorem, even for **different d**, gives the very same
triangulation of the graded additive category, up to a triangle
equivalence respecting the labelled mesh. Subcategories coming
from [the fixed partitions](2026-12-16-154246-thick-subcategories-as-fixed-noncrossing-partitions.md) agree as well.

This identifies the triangulations of the constructed categories.
It leaves open comparison with a triangulation supplied in advance
on D. In particular the comparison in (1) does not require that
input to be algebraic.

The first equivalence is the dg Cohen–Macaulay equivalence of
[Jin](https://arxiv.org/abs/1812.03737v3) in the setting there,
lines 172–200, 321 and 665–676.
We give the argument for the present arbitrary field. The last
equivalence is [the hereditary orbit theorem](2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md) for
the whole triangulated input. All finite-cohomology objects over
Γ are perfect: the vertex simples have the finite last-generator
resolutions of [§5 of the dg realization](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md#5-recognizing-the-whole-window),
and H⁰Γ is finite dimensional with nilpotent positive-weight ideal.
Use truncations and composition series. It remains to explain
why taking the corner Λ leaves exactly this orbit after passing
to the singularity category.

## 2. The two sets to be killed

Write R = per Γ⁺ = D_fd(Γ⁺) and Q_x = Γ⁺(−,x). The equality
uses properness and the simple resolutions from the dg realization.
Inside R take the thick subcategories

    L = thick{Q_p : p new},       S = thick{s_y : y in V},

with s_y the vertex simples. We claim

    R/S ≃ D_fd(Λ),                R/L ≃ per Γ.                         (2)

Under the left equivalence the Q_p generate per Λ. Under the
right equivalence the s_y become the ordinary vertex simples of
Γ. Quotienting by both thus gives the middle equivalence of (1).
The order of passage to Verdier quotients is immaterial by their
universal property. One may take the thick closure of each image
before the second quotient, since an exact functor killing some
objects kills their thick closure.

### First kill the old simples

Restriction r to P is exact and kills exactly S in R, by
truncating complexes and taking composition series. It has a
fully faithful right adjoint on the unbounded derived categories

    (JY)(x) = RHom_Λ(X_x,Y).

For Y in D_fd(Λ) the cohomology of JY is bounded below and
finite dimensional in each degree, as in the coinduction
argument in [§5](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md#5-recognizing-the-whole-window).
Thus τ^{≤n} JY belongs to R. For n at least the upper bound
of Y it restricts to Y, giving density. If X is in R with
cohomology in degrees ≤ n, the unit X → J r X factors uniquely
through τ^{≤n} J r X, by the t-structure. This factor is an
isomorphism modulo S. For X,X′ with this bound we have

    Hom_R(X, τ^{≤n} J r X′) ≅ Hom_Λ(r X,r X′).

Hence every map after restriction lifts in the quotient. A map
in R killed by r becomes zero on composing with the indicated
unit into the truncation of its target. This proves faithfulness
as well, applying the same argument to the numerator of any
roof. This proves the first equivalence.

### First kill the new projectives

The quotient of Γ⁺ by paths through the new vertices is exactly
Γ. Indeed dropping the new two-arrow path in each affected
differential restores the old mesh relation. Use π for this dg
quotient and for extension of scalars. In the unbounded derived
category of Γ⁺ there is a natural triangle

    j_! r Y → Y → π* π Y → (j_! r Y)[1],                              (3)

where π* is restriction and j_! is derived tensor over Λ with
Q_P. We verify the triangle to account for paths crossing a
new vertex more than once.

Multiplication gives a bimodule isomorphism onto the ideal of
paths through P by cutting at the **first** visit to a new
vertex, allowing a length-zero initial part. In detail, from u
to v this ideal is

    Γ⁺(P,v) ⊗_Λ Γ⁺(u,P).

As a left module the second factor is graded free on the pieces
ending at their first visit, with the appropriate vertex
summands. Differential terms on such a piece either have a
strictly earlier first visit by weight or have the same weight
there and fewer relation generators. Order the generators first
by weight up to the first visit and then by the number of such
generators. This gives a semi-free filtration with projective
vertex summands over the division rings. It computes the derived
tensor. Multiplication respects the differential by the Leibniz
rule. Tensor the bimodule sequence with Y, using a semi-free
replacement, to obtain (3). This also shows π is a localization
on unbounded categories. Equivalently tensor that sequence with
Γ on the first argument and the ideal term vanishes.

We include the restriction to perfect objects. For Y in R
approximate rY by a perfect Λ-object F_n → rY with cone in
degrees ≤ −n. To construct it, use finite shifted projectives
onto top cohomology and iterate on the cone. All terms have
finite cohomology in each degree and the upper bound falls.
Applying j_! preserves this bound since Q_P is nonpositive
and Λ connective. Complete j_! F_n → Y to a triangle with third
term Y_n, in R. The map Y → Y_n is invertible modulo L.
By (3) the resulting comparison Y_n → π*πY has cone of upper
bound at most 1−n.

For X perfect, maps from X and X[±1] to objects with sufficiently
negative upper bound vanish. This is immediate on representables
and passes through the finite construction of X. Thus for large n

    Hom_R(X,Y_n) ≅ Hom_{Γ⁺}(X,π*πY) ≅ Hom_Γ(πX,πY).

Again this proves fullness and shows each map killed by π dies
in R/L. Its kernel on objects is then precisely L.

The image generates per Γ even without adjoining new summands.
Here are details. For a nonzero perfect Γ-object X choose the
highest degree j with nonzero cohomology. Map a sum of shifted
vertex projectives onto its H^j by a projective cover over H⁰Γ.
This is realized by a map F → X with F a sum of representables
shifted by −j. The cone has strictly smaller upper bound.
The total dimension of maps to all shifts of the vertex simples
is finite on perfect objects. The comparison from Hom*(X,s) to
Hom*(F,s) is onto and an isomorphism at the unique possible
degree −j of the latter, by the cover and the t-structure.
Thus the total dimension strictly decreases on passing to the
cone. This proves by induction that the uncompleted triangulated
span of the representables is per Γ. All of them are in the image.

Lastly πs_y is the simple at y. Indeed pushing its last-generator
resolution through π removes the terms at new vertices and
deletes the extra summand of the mesh relation. Equivalently
use (3) and r s_y = 0. This finishes the proof of (2).

## 3. Passing from the window to singularities

Recall that Λ is proper, nonpositive and d-self-injective,
that is Λ ≅ DΛ[d−1] as right dg modules in the derived category.
The category CM Λ is the Frobenius window in degrees 1−d
through zero, with projective-injectives add Λ. The natural
functor to D_fd(Λ)/per Λ induces an exact functor on its stable
category. Indeed each conflation is a triangle and an inflation
into a projective-injective identifies its stable suspension with
the shift in the quotient, naturally by maps of conflations.

For X,Y in this window write Σ for the stable suspension. Choose
conflations Σ^j X → P_j → Σ^{j+1}X with P_j projective-injective.
We obtain denominators

    X_n = (Σ^n X)[−n] → X_{n−1} → ⋯ → X₀ = X.

For every perfect L, Hom(X_n,L) vanishes for n large. For shifts
of Λ this follows from Hom(Z,Λ[i]) = 0 for i > 0 and Z in the
window, by d-self-injectivity. Extend over finite cones and
summands. Thus as in [the localization calculation](2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md#5-recovering-the-orbit-from-the-ordinary-dg-mesh)
the maps in the singularity category are the colimit of
Hom(X_n,Y). The first transition is onto with kernel the maps
factoring through P₀, precisely the projective-injective ideal
by injectivity. Every further transition is an isomorphism.
Both assertions follow from the triangles and
Hom(P_j,Y[i]) = 0 for i > 0. This proves full faithfulness.

All simple H⁰Λ-modules are in the window and generate D_fd(Λ)
by truncations. Thus the exact functor is dense. The equivalence
respects the indicated maps since Q_x restricts to X_x and
maps to Γ(−,x) under π. This establishes (1).

## Canonical implications

The stable categories in the dg construction are canonically
compared through two orders of killing the same objects. The
choice of a configuration and the length of its window disappear
in the stable triangulation. The common model is the orbit of
the change of cut.
