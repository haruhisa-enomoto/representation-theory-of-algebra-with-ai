# Realizing ranks without a dg assumption when the radical has cube zero

Date: 2026-12-24T07:13:41+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over **any** field k. Put
J=rad A, S=A/J and assume J³=0. Take a thick subcategory B of
D=Dᵇ(A-mod) containing all perfects and let T=D/B with quotient
map q and natural dg quotient 𝒯. We write modules on the left.

**Theorem.** The following rank descriptions need only the ordinary
k-linear triangulated category T.

* The face of ranks vanishing on B in [the dg face theorem](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md).
  Use all k-linear covariant homological functors from T into the
  category of finite projectives over each matrix rank ultraproduct,
  measuring the size of the image of each map.
* The ranks with prescribed error in [the calculation of integer
  and smaller scales](2026-12-24-055354-exact-windows-and-ranks-with-prescribed-error-in-a-dg-quotient.md). Use the same description with the
  indicated coefficient ring and size, keeping all parameters fixed.
* The arrays for filters and position bounds in [the theorem on
  whole windows](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md). Use k-linear homological functors
  into the category of families of finite k-spaces there, equipped
  with a natural isomorphism H(X[1])≅τH(X) for the translation
  (τV)_{ij}=V_{i,j+1}. Measure the dimension array of the image.

The equality is on **all arrows**. For each functor one can use
a single dg module giving all these ranks. We do not require the
functors to be isomorphic. In particular the uniform comparisons
and transfers in [the theorem on resolutions](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md) apply on the
**right** to any ordinary k-linear triangle equivalence between
the **left** singularity categories of two such algebras. This
includes infinite-dimensional Hom spaces. If A alone satisfies
J³=0 and a k-linear triangle functor out of its left singularity
category has thickly generating image in that of some algebra C,
the one-way comparisons (1) and (5) of that theorem still hold
from right C-modules to right A-modules.

## 1. The coefficient categories

In the first two cases use R as in the respective theorem, L=R
concentrated in degree zero, and put

    H*(X)^j=H(X[j]).

For the third case take the strongly graded ring L of
[Section 2 of the window calculation](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md#2-graded-coefficients),
with R=L⁰. Put H*(X)=M(H(X)), the graded right L-module
corresponding to H(X) there. In particular the translation
isomorphism identifies H*(X[1]) with H*(X)[1], and all
degree-zero morphisms on the H values are transported. The same
compatibility in the first two cases is tautological. We have
long exact sequences in graded modules in all cases, with the
connecting map induced by the triangle.

Call a graded right module over L, or S⊗ₖL, finite here when each
component is finitely generated over R. We use only the following
facts, proved by matrices in [the ungraded calculation](2026-12-24-055354-exact-windows-and-ranks-with-prescribed-error-in-a-dg-quotient.md#2-the-rings-and-the-forward-construction)
and [the graded one](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md#2-graded-coefficients).

1. Finite graded projectives over L form a split abelian category
   with ordinary kernels, images and cokernels. All H* values lie
   there.
2. The same holds for S⊗L, and a module for both actions finite
   projective as a graded L-module is such a projective for both.
   This holds even for inseparable S.
3. A finite graded projective V over S⊗L lifts to a graded
   projective Q over A⊗L, finite projective over L, with
   Q/QJ≅V. Indeed lift the idempotent through the nilpotent
   ideal, separately in each degree in the ungraded case, and
   in degree zero before inducing to the graded ring in the
   strongly graded case.

For dg modules in these settings taking cohomology gives the
homological functors of the theorem. It remains to realize ranks
in the other direction.

## 2. First extensions prescribe the first part of a differential

Suppress q when applying H*. Write V=H*(S) with the commuting
right S-action from right multiplication. For any semisimple
left module U we have canonically H*(U)=V⊗_S U by additivity
and passage to summands. Choose Q as above. Write

    L₁=J/J²,         W=J².

For the short exact sequence L₁→A/J²→S write the image of
its connecting morphism as a homogeneous map of degree one

    a:V → V⊗_S L₁.

This is right S-linear by naturality. Its values determine the
images of **all** first extensions between semisimple modules.
Indeed if the quotient is S the extension is a pushout of this
one by a map on L₁, by lifting A into the middle term. Then use
sums and summands. In particular the connecting map of
W→J→L₁ gives

    b:V⊗_S L₁ → V⊗_S W,

obtained by applying a to the first factor and then multiplying
the two radical layers. This last assertion can also be seen
by pulling back along S→L₁ with 1 sent to y. Use right
multiplication by a lift of y on A/J² to obtain the map into
J and on the kernel use x↦xy.

Use the convention on cones in which the connecting map of a
degreewise split short exact sequence of complexes acts on
cohomology by **minus** the off-diagonal differential. Indeed
in the cone of the inclusion, with the projection to the
shifted subcomplex, a lifted cycle in the middle term is
paired with minus its differential. All formulas may equally
be used with the other common connecting convention by changing
the corresponding signs.

Choose a graded right A⊗L-linear map d of degree one on Q with
image in QJ inducing −a from V to QJ/QJ². This is possible by
graded projectivity. Tensoring with the radical layers identifies
QJ/QJ² with V⊗_S L₁ and QJ² with V⊗_S W by projectivity over A.
On QJ the differential factors through QJ/QJ² and induces −b
to QJ² by right linearity. Now ba=0, since a factors through
the connecting map V→H*(J)[1] of J→A→S and then projection,
and the next connecting map is b. It follows that d²=0.

## 3. Making the regular module vanish

So far d has only been prescribed modulo QJ². Changing it by
a map V→QJ² of degree one does not change the differential on
QJ or the equation d²=0. We use this freedom to make (Q,d)
acyclic.

The triangle for W→J→L₁ gives a short exact sequence

    0 → coker b[−1] → H*(J) → ker b → 0.                               (1)

Here b is viewed as a degree-zero map into a shift. The same
sequence holds with H*(J) replaced by H*(QJ,d), by the calculation
of the differential on QJ. Both sequences respect the right A
action. On H*(J) this action factors through S since

    σ:V → H*(J)[1]

from J→A→S is an isomorphism of right A-modules, as H*(A)=0.
On the other middle term it also factors through S. Indeed for
z∈J, right multiplication on J factors as

    J → L₁ → W → J,                   x mod J² ↦ xz.

On both middle terms this acts by projection onto ker b, the
same induced map ker b→coker b[−1], then the inclusion. The
induced map is zero by the first sequence. This proves the
assertion. In particular all terms of both sequences are finite
graded projectives for S and L together by Section 1. Splitting
gives an isomorphism of these sequences identical on the ends.

Transport σ by this isomorphism. It has the same projection to
(V⊗_S L₁)[1] as the connecting map

    σ_d:V → H*(QJ,d)[1]

of QJ→Q→V, namely a. The difference factors through the shifted
left end of (1). Lift this difference to (V⊗_S W)[1] by
projectivity of V for S and L. Subtract the lift from d using
Q→V and QJ²→Q. This adds the prescribed difference to σ_d
by the cone convention. Thus σ_d is now an isomorphism and
(Q,d) is acyclic.

## 4. All arrows

On bounded complexes take (Q,d)⊗_A− with the tensor rule for
the grading on L. As in the cited dg constructions, bounded
acyclics have acyclic values by termwise projectivity over A.
Acyclic values are contractible since cycles split in graded
L-modules. For bounded tests all underlying graded L-modules
are finite projective. Hence the diagram extends to the dg
derived category and through the quotient by perfects.

On semisimple modules the cohomology values are V⊗_S−. On all
connecting maps between them the induced maps are the required
ones by Section 2. In particular this is true simultaneously on
every shift, using the translation isomorphisms. The [rank
formula for two layers](2026-12-24-071105-a-rank-formula-for-arrows-between-two-layer-modules.md) now proves equality of every
rank on the singularity category. It applies with sizes in the
groups in the statement, first for H pulled back to the
singularity category, and then for the cohomology of our diagram.
Every member of B therefore has zero cohomology in all shifts by
faithfulness of the sizes, and we may adjoin contractions for B.
Equality on T follows by roofs. This proves all three descriptions.

For the final assertions on resolutions, precomposition by the
given triangle functor preserves the ordinary description of the
arrays on the source. On the target one may always pass from
the dg arrays to the ordinary description. This is all that is
used in [Sections 2–4 of the comparison proof](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md#2-an-intrinsic-description-with-no-normalization)
for finite modules. In the equivalence case apply this in both
directions. The big test already transfers by the ordinary
criterion there. The same proof using [the least middle term
calculation](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md#5-the-least-middle-dimension-of-a-totally-exact-window)
gives the window bounds for an ordinary equivalence of the
quotients by projectives and injectives when both algebras have
radical cube zero.
