# All higher mesh terms realize finite windows

Date: 2026-12-16T16:23:55+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The two conclusions

Use a finite species over a field k as in
[the flatness theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). Give the ordinary arrows
weight one and the meshes weight two. Write P for the unmatched
ends, I for the unmatched starts. Include specified empty meshes.
Denote the uncompleted homogeneous dg mesh by Γ. Write * for
k-duality. Assume

* H^•Γ is finite dimensional, in degrees 1−d through 0, with d ≥ 1,
* there is a bijection p ↦ i(p) from P to I with isomorphisms in
  the derived category of right dg modules

      Γ(−,i(p)) ≅ Γ(p,−)*[d−1].                                      (1)

Use the completion A with **arbitrary** terms of length ≥ 3 in the
mesh differentials, preserving the given bimodule actions. Write

    Λ = A(P,P),             X_x = A(P,x)

using P also for the sum of these vertices.

**Window theorem.** The dg algebra Λ is proper with the same
cohomological bounds. Restriction induces an additive equivalence

    add H⁰A ≃ C_d(Λ) := D_fd(Λ)^{[1−d,0]},       x ↦ X_x.             (2)

It realizes the specified full AR data, including the zero-middle
meshes, with projectives P and injectives I. Moreover A maps
by restriction to a model for the connective endomorphism dg
category of these modules by a quasi-equivalence. The associated
graded cohomology with all products is H^•Γ. One can take a
finite-dimensional dg model by cutting after the greatest weight
of cohomology of Γ. If P = I the corner is d-self-injective.

For example the assumptions hold for every
[configuration construction](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md). They also hold for
the homogeneous full AR data of any finite window over an algebraically
closed field, with the all-one tensors, by the recognition results
specified in §4. In particular the following application includes
non-Frobenius windows.

**Application to characteristic two.** Fix the labelled full AR
quiver of an **existing** finite window over an algebraically
closed field k of characteristic two. On its periodic components
take the available binary correction words of
the mark theorem,
§§3–4. Then **every subset** of those marks occurs. With r such
components there are exactly 2^r labelled possibilities for the
connective endomorphism enhancements up to quasi-equivalence
respecting the objects. All have split finite-dimensional dg models
over the prime field. The resulting windows over the prime field
extend bijectively on indecomposables to **every** field extension.
In particular the basic projective corner of the original
enhancement has such a model.

This assertion does not decide which lists of components occur
in full AR quivers in the first place.

## 2. Lifting the dualities

By [flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md), A is proper with the stated bounds
and has the asserted finite cutoff. Its associated graded
cohomology is H^•Γ. Choose in (1) a map of **one weight**.
Indeed by Yoneda such a map is a functional on
H^{1−d}Γ(p,i(p)). Decompose it into its components by weight
and compose each map with the inverse of (1). Their sum is a
unit of the local endomorphism ring of the representable, so one
component is a unit. Denote its weight by m_p.

Lift this functional to H^{1−d}A(p,i(p)), making it zero above
weight m_p. This means first defining it on F^{m_p} by passage
to the graded piece and then extending linearly. Composition
gives perfect pairings

    H^j A(p,x) × H^{1−d−j} A(x,i(p)) → k.                            (3)

Indeed filter the dual by the reversed filtration shifted by m_p.
The associated graded map is the perfect pairing in (1) by
multiplicativity. Filtrations are finite, so it is an isomorphism.
Represent the functional by a map of complexes, extending from
cycles and killing boundaries. Derived Yoneda now gives

    Q_{i(p)} ≅ A(p,−)*[d−1],              Q_x = A(−,x).              (4)

This is the weight argument in the flat two-layer proof,
§6 (Codex, proved/agent). Here flatness includes every negative
degree even for arbitrary d.

## 3. Recognition without a Frobenius assumption

We detail why the [configuration proof, §5](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md#5-recognizing-the-whole-window)
applies to the new pair P,I. The vertex simples s_y are perfect,
using last generators of series, so D_fd(A) = per A. For an end y
outside P, with a = τy, there is duality on per A

    Hom^j(s_y,W)* ≅ Hom^{2−j}(W,s_a).                                (5)

Pair by composition and a nonzero k-functional on the rank-one
degree-two space. The last-generator resolution has neither
constant terms in the entries between generators nor linear terms
in the relations. Only the **quadratic** part of a relation
contributes to the product of two classes of degree one.
In detail, a functional on the last arrows lifts on a relation
generator by contracting the expression split by last arrow
and factoring the remaining radical by last arrows once more.
The result modulo the radical is precisely contraction with
the quadratic tensor. The second degree-one class evaluates this,
so the pairing on simples is perfect. Degrees zero and two use
rank one. This includes an empty generator, with no degree-one
pairings at that mesh. Extend by triangles and summands to obtain
(5).

Restriction to P has right adjoint J given by

    JY(x) = RHom_Λ(X_x,Y).

It restricts back to Y. For Y in the window this has finite
cohomology in each degree and no cohomology below 1−d, by
successively resolving the tops of the bounded-above X_x and
using the t-structure. Explicitly one maps finite sums of shifted
free modules onto the highest cohomology and repeats on the
cone. The upper bound falls each time, so for any fixed Hom degree
into Y only finitely many steps enter.

For every x the cone of Q_x → JX_x has zero restriction to P.
There are no maps from s_y for y outside P into that cone
in degrees ≤ 0, by adjunction and (5). The cone is bounded below,
so a lowest nonzero cohomology in such a degree would give a map
from one of those simples by taking a simple subobject. Hence

    Q_x ≅ τ^{≤0} JX_x.

This proves the comparison of morphisms in all degrees ≤ 0.
For the dg assertion take a functorial module resolution of the
A–Λ bimodule of the X_x, for instance its bar resolution on
the right over k, and truncate the Hom complexes at cycles in
degree zero. The action of A realizes precisely this comparison.

Conversely put W = τ^{≤0} JY for Y in the window. This object is
perfect and restricts to Y. The truncation triangle and adjunction
give Hom^j(s_y,W)=0 for y outside P and j < 2. By (5) it follows
that W has no positive maps to simples outside I. If a positive
degree of maps to simples remains, take the highest such degree n,
which exists by perfectness. Every map W → s_{i(p)}[n] lifts to
Q_{i(p)}[n]. The fibre of the projection to the simple is
nonpositive and of finite total cohomology, so there are no maps
to it in degree n+1 by truncations and the choice of n. But (4)
gives

    Hom^n(W,Q_{i(p)}) ≅ H^{1−d−n}(Y(p))* = 0.

Thus W is a sum of representables, by lifting a projective cover
of H⁰W and testing on shifted simples as in
[the cover proof](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md#3-cohomology-on-a-finite-interval).
This proves (2).

The projectives are precisely the X_p. Indeed maps from Λ in
degree one vanish on the window, and a map onto H⁰ of a window
object from a finite sum of copies of Λ has fibre in the window.
Dually the injectives are the summands of Λ*[d−1], giving I by
(4). The window is extension closed in the derived category.
Evaluating the resolutions of s_y for y outside P at P gives
triangles with terms X_{τy}, X_M, X_y for the specified meshes.
Their maps are minimal sources and sinks, by their irreducible
components and radical nilpotence. They are therefore the AR
conflations, including those with M zero. If P = I restriction
of (4) gives Λ ≅ Λ*[d−1] as right dg modules.

## 4. Occurrence of the labelled marks

We use the following results from the repository, each proved/agent
by Codex with the dependencies there, without an owner check here.

* For a finite window over an algebraically closed field, its
  standard inverse realization
  has the homogeneous full dg mesh as its connective enhancement.
  This is extended-module-categories:3,8. See the
  fixed-layer proof,
  in particular (11) and the subsequent boundary identification,
  and the all-one normalization.
  We use the direction starting with a known window.
* The mark theorem,
  §§3–5 and 7, identifies the only possible supports, the precise
  leaf words and the classification for supports that occur, in
  characteristic two. In particular detecting the nonzero local
  class uses [intrinsic marking](../../multiplicative-basis-conceptual-proof/notes/2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md),
  §§2–3, and [the leaf representatives](../../multiplicative-basis-conceptual-proof/notes/2026-09-07-162346-leaf-presentations-of-characteristic-two-marks.md),
  §§1–5. The earlier [binary forms result](../../multiplicative-basis-conceptual-proof/notes/2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md)
  covers ordinary module categories and is the precedent for
  the prime-field claim.

In fact (1) follows directly from the standard inverse. For the
corresponding standard window with algebra Λ₀, the projectives
are the summands of Λ₀, and the injectives those of Λ₀*[d−1].
The duality pairing of maps from a projective through each X to
the matching injective is evaluation on that summand, shifted
by d−1. Both factors are confined to degrees 1−d through 0.
Thus the connective enhancement retains this entire duality.
Its Hom groups in degrees below 1−d vanish by the t-structure.
These are precisely the assumptions on Γ.

In characteristic two the available components are as follows,
with the path conventions of the cited mark theorem. Use its
leaf correction a w b, with the centre return w of length 2s.
Here the periodic component has form ℤΔ/⟨τ^sρ⟩.

* D_n with s+1 ≤ n−2 < 2s, ρ the identity for odd s and the
  short-arm exchange for even s.
* Reflected E₆ with s = 4, and E₇ or E₈ with s = 7 or 13,
  respectively.

Add those higher paths with coefficient one on any chosen subset,
and leave all other relations unchanged. By §§2–3 this realizes
a finite window with the given full AR data. The resulting marks
are **exactly** the chosen ones. Indeed deleting all vertices
outside one periodic component in degree zero gives its local
completed presentation. To see this, series avoiding the deleted
vertices are unchanged under projection, and differentiating
commutes with the projection. Every ordinary series through deleted
vertices is in their ideal modulo boundaries, since all sufficiently
high weights are boundaries by [flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md).
Thus the same argument applies to arbitrary subsets of vertices.
By the cited local classification the remaining component has a
nonzero mark precisely when the indicated word was inserted.
The cited exhaustive theorem now gives the count, with labels
fixed throughout.

## 5. The prime field

In this last application use the same all-one homogeneous mesh
over the prime field. Its cohomology in each weight extends to
that over k, hence is proper with the stated bounds. For every p
the perfect functional in (1) can be chosen homogeneous and
defined over the prime field. Indeed express a perfect one over k
in a homogeneous basis of the dual cohomology defined over the
prime field. At least one such basis vector gives an isomorphism
over k, by the local-ring argument of §2, and so gives one already
over the prime field by faithful scalar extension.

Thus (2) holds over the prime field with any of the chosen binary
corrections. Apply the same proof over any extension, where
the same perfect functionals work. The finite cutoff commutes
with scalar extension, and by flatness computes the completed
models over all these fields. So the comparison is by actual
scalar extension of the finite dg models and their indicated
modules. The X_x remain indecomposable with residue endomorphism
field the ground field by (2). They exhaust the indecomposables
before and after extension. Restriction to P gives the result for
the basic projective corner, as claimed.

## Canonical implications

All higher terms yield genuine finite windows whenever the
homogeneous pairing criterion holds. The classification by realized
supports for a fixed characteristic-two window quiver therefore
has no additional occurrence constraint. No existence assertion
is made for a proposed quiver without the stated input.
