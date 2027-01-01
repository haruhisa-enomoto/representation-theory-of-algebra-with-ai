# Why the Auslander–Reiten conjecture fails

Status: active — all-field ARC refuted and Lean-verified; conceptual proof under investigation.
Publications: [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) (integral ARC, Palomar `PALOMAR-2026-12-24-000158`) and [`hexagon:2612.03868v1`](https://hexagonmath.org/2612.03868v1) (topological ARC).

**ARC fails over every field, including 𝔽₂.** One [finite free augmented ℤ-algebra](CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field)
gives a one-dimensional injective simple M over each field fibre A. Its projective
dimension is infinite, yet RHom(M,M)≃k and RHom(M,A)=0. These identities
and infinite projective dimension persist over every nonzero commutative
base. The algebra itself need not be commutative.

The 8-vertex projective-line integral construction of [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) (Theorems A and C: ARC over every nonzero commutative ring and symmetric Tachikawa/Nakayama consequences over every field) is **formally verified in Lean 4** in `integral-arc-formalization` and registered on Palomar as [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (Lean + `con-ron` + `NanoDa` verified). The earlier 6-vertex commutator-leaf Lean formalization is dormant/legacy (superseded 2026-12-17). The [December 8 audit](notes/2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md) covers the earlier field construction, and the conceptual char-0 / infinite-order-unit notes of December 16–26 remain `proved/agent`.

In characteristic zero start with [the proof from a graded
self-injective algebra](notes/2026-12-26-175142-two-periodic-complexes-and-the-auslander-reiten-conjecture.md).
It uses projective resolutions. The final tensor product vanishes
by the action on the socle. For the general theory see
[exact functors on periodic complexes](notes/2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md).
For fields with a unit of infinite order, including positive characteristic,
see [relative extensions with a scalar action](notes/2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#4-odd-spheres-and-fields-with-a-unit-of-infinite-order)
or the [one-arrow proof](ONE-ARROW.md).

[Claim catalog](CLAIMS.md) · [Eleven questions](QUESTIONS.md) · [Current answers](STATUS.md) · [Reading map and related applications](notes/2026-12-16-201713-reading-map-for-the-integral-arc-construction-and-its-surroundings.md)

The reading map uses the claim numbers at its December 16 checkpoint. Its proof links remain direct.

## The two tests

For finite left modules over a finite-dimensional algebra A, ARC predicts
that vanishing of Extⁱ(M,M) and Extⁱ(M,A) for every i>0 forces projectivity.
The first test concerns self-extensions. The second concerns the regular
dual. In the [singularity category](CLAIMS.md#7-arc-in-the-singularity-category-with-bounded-regular-dual) one must still restrict to objects with
bounded regular dual. [Adding a source](CLAIMS.md#10-changing-the-regular-test-while-preserving-the-singularity-category) can change that restriction while
preserving the category.

For an ARC brick M (so End(M) is a division ring), put M*=Hom_A(M,A). The [negative singular self-maps](CLAIMS.md#8-negative-singular-self-maps-of-an-arc-brick)
in degree −1−j are Torⱼᴬ(M*,M). We call the witness Type II if they all
vanish and Type I otherwise. The augmentation above has M*=0. The same
line over the symmetric trivial extension gives Type I. A separate
[rank-two symmetric example](CLAIMS.md#2-a-symmetric-integral-order-with-a-rank-two-witness) has dual numbers as its stable endomorphism ring.

## Why two circles work

A circle here has just a scalar identity and one degree-one self-extension.
In the characteristic-zero construction, a [mapping torus](CLAIMS.md#24-the-mapping-torus-takes-the-fibre-of-the-return-map-on-ordinary-singular-and-perfectly-factoring-self-maps) supplies the
circle. The [join](CLAIMS.md#26-self-extensions-and-the-regular-dual-of-a-join) of two circles has one positive class in degree
1+1+1=3. A [Hochschild lift](CLAIMS.md#28-the-exact-hochschild-characteristic-image-on-a-join) on either circle suffices to lift that class.
In the [ordinary path construction](CLAIMS.md#30-the-periodic-quotient-and-the-exact-syzygy-test-for-joins-of-spheres) the successive coefficients are
the positive integers. In characteristic zero they remove the cubic and its repetitions.
In characteristic p the p-th coefficient vanishes. In fact
[no syzygy of any nonzero inflation](CLAIMS.md#33-an-ordinary-periodic-quotient-with-the-regular-coefficient-has-no-arc-inflation-or-syzygy-in-positive-characteristic) along these regular periodic
quotients can violate ARC there.

The [path fibre](notes/2026-12-16-164217-what-is-the-path-space-in-the-auslander-reiten-construction.md)
explains what remains when positive self-extensions disappear.
[Every rigid join](CLAIMS.md#41-every-rigid-join-has-a-finite-ordinary-path-cover) admits a finite surjection killing them.
For the [eight-dimensional module](CLAIMS.md#37-the-fixed-path-fibre-of-the-handbook-cubic-admits-both-zero-and-unbounded-regular-ext) on the 112-dimensional join,
varying the cover leaves the path fibre fixed and the inflation exceptional.
Over 𝔽ₚ(t), parameter 0 gives zero regular dual. At parameter 1 the
first nonzero regular Ext occurs in degree 2p+1 and the groups recur
indefinitely.

## How the integral construction avoids division

1. **Find the circles.** For a rational function H, substitution H(z²)
   and squaring H(z)² agree on every delay H(z)=zⁿ. The [cotangent equation](CLAIMS.md#54-comparing-substitution-and-squaring-by-a-cotangent-equation)
   supplies the missing directions in this comparison. The delays are
   constant lines in different weights of a [mapping torus of doubling](CLAIMS.md#55-the-delays-are-graded-local-systems-on-the-mapping-torus-of-doubling).
   They give mutually orthogonal circles in every characteristic.
2. **Separate successive syzygies.** Filling one circle at a time gives
   the boundary of D²×D², a three-sphere. Changing both weights gives
   [zero derived maps](CLAIMS.md#57-the-missing-faces-of-a-simplicial-complex-determine-orthogonality) because the simultaneous filling is missing.
   [Two restrictions](CLAIMS.md#58-two-restrictions-reflect-positive-degree-q-to-degree-2q) move the remaining degree-three class to degree −1.
   A [successor with a returning adjoint](CLAIMS.md#59-an-integral-orbit-on-one-punctured-square) makes this motion visible in
   [ordinary syzygies](CLAIMS.md#53-actual-ordinary-syzygies-and-their-betti-numbers-in-a-returned-family). The adjunction controls the regular dual.
3. **Remove the last self-extensions.** In the scalar construction the
   exterior generator in degree −1 becomes a polynomial generator in
   degree two by [Koszul duality](CLAIMS.md#12-koszul-duality-between-a-witness-and-the-simple-of-infinite-grade).
   The [integral polynomial input](notes/2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md)
   has infinite grade, meaning zero full regular dual. The [two axes](CLAIMS.md#16-from-a-polynomial-simple-to-the-two-axes-and-an-exceptional-simple)
   replace its polynomial ring by two endpoints with mixed maps governed
   by k[x,y]/(xy). Every function on the axes is a pair of polynomials
   agreeing at zero. The difference map (f,g) ↦ f(x)−g(y) is onto with
   kernel the common scalars. These are precisely the self-maps left on
   the middle term. Adjoining a source with that radical gives the line.
   The [general wedge construction](CLAIMS.md#17-gluing-two-copies-of-any-self-extension-algebra-along-a-line) needs only evaluation at a line.

The link between the proofs is the [same differential](CLAIMS.md#20-one-q-de-rham-algebra-for-the-axes-and-the-cubic-path-construction) on the derived
endomorphisms of the middle term, d(tⁿ)=(1+q+⋯+qⁿ⁻¹)c tⁿ⁻¹.
The classical path calculation has q=1. The axes have q=0, so every
coefficient is 1 even over ℤ. The [topological interpretation](CLAIMS.md#22-the-join-of-two-circles-reappears-in-the-last-extension) recovers
the same three-sphere in the final extension. The [divisor criterion](CLAIMS.md#19-a-quadratic-divisor-controls-existence-and-uniqueness-of-the-exceptional-extension)
explains why the exceptional extension is unique up to shift.

A different way to separate the two ARC tests uses the [grid of modules](CLAIMS.md#61-a-module-violates-arc-exactly-when-every-positive-iterate-changes-a-nonface).
On a single algebra the regular test holds throughout. With the motion
(x,y) ↦ (y+1,x+1), even |x−y| gives an ARC witness. Odd |x−y| gives a
finite band of self-extensions that can start arbitrarily late.

## Changing the period of a complex

An exact functor on modules can be extended in many ways to periodic
complexes while agreeing on modules in position zero. The
[classification](CLAIMS.md#95-all-changes-of-period-induced-by-exact-functors)
gives a simple operation on self-extensions. For even period d one
can replace t by a t+c for any automorphism a and d-extension c
of the functor. On a [quiver of such functors](CLAIMS.md#96-changes-of-period-on-a-quiver-of-exact-functors)
one can tell exactly when the result has no self-extensions and
only scalar endomorphisms. The original diagram must have just
one extra class, in degree d+1. The changes of the local periods
must give that class. The action λ of the linear parts on that
line must have 1+λ+⋯+λ^{m−1} nonzero for every m≥1. The regular
dual keeps its degree bound, and for this diagram the top degree
of the interior drops by d−1.

The [Gysin sequence](CLAIMS.md#98-the-gysin-sequence-and-changes-of-local-periods)
computes the comparison on arbitrary pairs. Its boundary measures
the disagreement of the local periods. Translating those periods
at the vertices preserves the category generated by stalks. For a
[graph of copies of one category](notes/2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#5-a-graph-of-copies-of-the-same-category)
only the sums around the cycles matter. For singular maps add the
[negative powers](CLAIMS.md#103-negative-powers-give-the-remaining-singular-maps)
using the same substitutions but maps of finite support as
coefficients. The inverse change of basis follows by taking the
coefficient of t⁻¹. On a pair of functors this gives a test of
[full faithfulness by composition with one extension](notes/2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#4-testing-a-functor-by-composition-with-one-extension).

The [comparison of the two constructions](CLAIMS.md#100-one-period-determines-two-supported-categories)
identifies the supported derived and singular categories for
translations and the older periodic quotient for the same class.
It applies to all modules from the base. Maps to the ambient
regular module can differ, with an [exact formula](notes/2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#5-regular-duals-and-maps-through-projectives)
for their highest degree.

The [Kronecker application](notes/2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#7-tensor-products-and-the-characteristic-zero-arc-example)
uses the two exterior tensor functors, a product of first extensions
and the second syzygy. This recovers the earlier [ordinary period
argument](ORDINARY-ARC.md). The criterion explains why pure translations
fail in prime characteristic, even with different quivers and inputs.

To vary λ use [relative extensions](CLAIMS.md#97-relative-extensions-with-a-scalar-action).
An exact functor P gives a comparison of self-extensions before and
after applying P. One module realizes the difference, shifted by
any prescribed n≥1, with every scalar weight available. Applied to
evaluation at a line in the two-circle join, this gives a proof with
λ of infinite order, period four and the fourth syzygy.
The [singular calculation](notes/2026-12-26-164037-what-the-suspension-does-in-the-singularity-category.md#2-the-precise-threshold-for-a-sphere)
shows exactly why this suspension needs at least two steps and
why it cannot work on a single circle.

For [families of pointed spheres](CLAIMS.md#104-pointed-sphere-families-and-all-representations-of-the-base)
the same calculation applies to every module on the base. The
relative orientation class gives full faithfulness on bounded
derived categories. The extra singular maps use the orientation
lines and their inverses. A [reflection over a circle](notes/2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md#5-detecting-the-twisting)
changes those maps. Their [products in pairs](notes/2026-12-26-175829-how-much-of-the-singular-category-is-seen-by-the-periodic-regular-module.md#3-products-for-the-relative-orientation-construction)
are zero. A projective of the base gives ARC failure.

For a geometric input take [a cut of a finite space](CLAIMS.md#99-periods-on-a-cut-of-a-finite-space).
In characteristic zero any triangulated homology sphere of odd
dimension ≥3 suffices. Cut off the top simplices. Translate on
their boundaries using a top cocycle. The [Euler characteristic
zero realization](notes/2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#2-putting-the-category-in-a-singularity-category)
on the whole space ensures that the ordinary calculation still
holds in the singularity category. It uses a substantial cover
theorem, avoidable in the direct two-circle example.

[Several periods](CLAIMS.md#102-several-periods-and-finite-h-spaces)
work together. In characteristic zero a connected finite H-space
with H¹=0 and some positive cohomology supplies an example, including
SU(n) for n≥2. The ordinary path calculation with polynomial forms
is older. Here [tensoring corresponding blocks](CLAIMS.md#101-tensoring-corresponding-blocks-over-a-poset)
and inserting coefficients realize these same forms on local systems
also after passage to the singularity category. The [general proof](notes/2026-12-26-170931-several-changes-of-period-and-the-cohomology-of-an-h-space.md)
uses the ordinary construction of an individual Hochschild class.
For the constant the [shorter proof](notes/2026-12-26-172028-two-maps-to-and-from-a-product-of-odd-spheres.md)
uses classical maps to and from products of odd spheres. It needs
only the explicit join calculation and the covers by polygonal
arcs, avoiding both general existence theorems.

## Other constructions and their inputs

* For a proof starting with one Kronecker point, see the [one-arrow
  guide](ONE-ARROW.md) and the [general result](CLAIMS.md#87-tests-on-a-graded-object-and-two-ways-to-glue-in-degree-three).
  The last cone has a singular self-map in degree −1 as well as its
  identity. The same resolution gives mutually orthogonal high syzygies
  in positive degrees after a change of grading. The [input over every
  field](notes/2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md)
  uses the projective line and requires extra work.
* The [elementary proof from a cycle](CUBE.md) uses a tensor cube.
  [Changing a period](ORDINARY-ARC.md) instead gives a comparison of
  powers. [Diagrams and extensions](CLAIMS.md#diagrams-and-extensions)
  include the gluing criterion, local systems on spaces of Euler
  characteristic zero and the passage from generalized ARC over the
  same field.
* [Infinite grade from representation theory](CLAIMS.md#infinite-grade-from-representation-theory)
  uses a shift with a missing predecessor. The [construction guide](../representation-at-infinity/REALIZATION.md#5-what-would-make-auslanderreiten-fail)
  includes Coxeter functors of non-Dynkin quivers. The
  [hereditary orbit classification](../representation-at-infinity/CLAIMS.md#53-returned-orbits-inside-a-hereditary-category)
  concerns shifts within the original derived category.
* [Changing the field](CHANGING-FIELDS.md) and [varying the multiplication
  table](MOVING-THE-TABLE.md) explain the [classification of failure
  loci](CLAIMS.md#fields-and-families).

## Scope and consequences

* **Orders.** The [Cohen–Macaulay Nakayama conjecture](CLAIMS.md#77-infinite-cm-dominant-dimension-without-a-gorenstein-order) fails over every complete Cohen–Macaulay local base with canonical module (`proved/agent`). Over a Gorenstein base, including the p-adic integers, one integral endomorphism algebra suffices by scalar extension.
* **Earlier implications.** Over each fixed field the universal equivalences
  of ARC with Tachikawa II and I predate the refutation. See
  [Enomoto’s two-fold transfer](../homological-implications/CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences)
  and [Marczinzik’s three-fold transfer](../homological-implications/CLAIMS.md#90-marczinziks-three-fold-witness-proves-universal-tc1-implies-arc)
  (`proved/literature`). They change the algebra. The
  [fixed-algebra statements](../homological-implications/CLAIMS.md#11-fixed-algebra-tachikawa-relations)
  have different hypotheses. The [determinant construction](CLAIMS.md#18-from-a-module-of-infinite-grade-to-an-injective-simple-arc-witness) takes any
  specified Strong Nakayama witness to an injective simple ARC witness
  over the same field ([universal consequence](../homological-implications/CLAIMS.md#97-strong-nakayama-and-arc-over-each-fixed-field), `proved/agent`).
* **Size.** In characteristic zero the recorded [path-space construction](notes/2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md) gives dimension 192 (and symmetric trivial extension 384). A [760-dimensional example](CLAIMS.md#5-a-760-dimensional-example-over-fields-with-a-unit-of-infinite-order)
  works over every field with an infinite-order unit. These are upper bounds.
* **Freedom.** A [one-dimensional simple](CLAIMS.md#66-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness) can carry any proper connective
  singular dg algebra with scalar H⁰. Even on one symmetric algebra,
  [mixed maps between ARC bricks](CLAIMS.md#72-all-bounded-dimensional-cochains-over-one-symmetric-algebra) can carry the cochains of every
  finite simplicial complex of a prescribed dimension bound.

**[Tachikawa II fails even for symmetric cellular algebras](notes/2027-01-01-074706-a-symmetric-cellular-algebra-violating-tachikawa-ii.md)**
over every field with a unit of infinite multiplicative order.
This includes characteristic two subject to the field
condition. One can require a split basic algebra, semisimple
cell modules and invariant symmetrizing trace (Claim 75,
proved/agent by /root). A complex of two projective modules
can be tested from an exceptional simple with the reverse
tensor vanishing.

**[ARC fails for Graham–Lehrer cellular algebras](notes/2027-01-01-065324-the-auslander-reiten-conjecture-fails-for-cellular-algebras.md)**
over every field with a unit of infinite multiplicative order,
including in characteristic two. The example is split basic,
has 32 simples and allows semisimple cell modules (Claim 75,
proved/agent by /root, pending review). A high bimodule syzygy
moves the two contributions from opposite arrows in opposite
directions in degree.

[Symmetric split basic algebras with a simple-fixing
anti-involution](notes/2027-01-01-073024-a-symmetric-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md) can fail Tachikawa
II over every field with a unit of infinite order. This
sixteen-simple example uses two different involutions to
remove the reverse contribution in all degrees. Its Cartan
matrix has rank eight (Claim 75, proved/agent by /root).

[Split basic algebras with a simple-fixing anti-involution](notes/2027-01-01-063144-a-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md)
can also fail ARC over every characteristic-zero field (Claim 75,
proved/agent, pending review). Two opposite arrows and one extra
projective make the graded Jordan point the restriction of an
exceptional module. In the resulting thirteen-simple example
the second syzygy of an eight-dimensional module is a witness.
[Cellular failure](notes/2027-01-01-063901-when-a-square-zero-extension-can-be-made-cellular.md) in characteristic
different from two is equivalent to failure in the split basic
simple-fixing class with nonsingular Cartan matrix. The
thirteen-simple example has rank one.

[A category with a full exceptional collection](notes/2027-01-01-075951-a-cellular-embedding-criterion-for-categories-with-a-full-exceptional-collection.md)
admits an enhanced embedding into the bounded derived category
of a split basic quasi-hereditary cellular algebra iff its
Euler pairing is symmetric, with the properness and completion
hypotheses of Claim 105 (proved/agent by /root).
With [polynomial coefficients](notes/2027-01-01-080458-full-embeddings-with-polynomial-coefficients-into-quasi-hereditary-cellular-algebras.md)
as in Claim 106, every finite directed dg algebra gives
such an embedding on finite-cohomology objects with
all classes zero (proved/agent by /root).

## Current opportunities

Here pure-boundary means RHom_A(X,A)⊗ᴸ_A X=0. The [status by question](STATUS.md) distinguishes direct constructions from
applications of existing witnesses. Open problems include a small uniform
integral presentation (Q08), a small direct shifted Serre orbit (Q06),
finite covers for arbitrary pure-boundary cubics over ℚ (Q03), and the
commutative local case (Q11). The minimum rational
dimension and numerical evaluation of the [integral extraction](notes/2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md)
also remain open.

## Owner direction

The [December 8 campaign](CAMPAIGN-FINITE-FIELDS.md) records the finite-field mandate and its outcome. On December 5 the owner described the conceptual question behind the dimension searches:

> I mean "consider and do real math about what you can learn from this counterexample or theoretical explanation of why this example work so that human can feel Aha moment for ARC counterexample".

Owner direction (2026-12-08, curation of this thread’s claims):

> If some claims are useful as "general theory or examples explaining ARC failure", then keep it. Retire claims if you think it is just a technical details which does not help our understanding of ARC failure.

Owner direction (2026-12-16, conceptual theory of the integral example)

> Good. And the aim is that we want "hidden theory" behind ARC refutation. Of course it is important that we can refute ARC via this Z algebra, but we are not sure why this exist at all. For example, for our char 0 ARC discussion, it seems that we have a general theory analogous to topology: circle, join of two spaces, path space fibrations, all motivated and interesting analogue theory to rational cohomology of topological spaces, which I think is interesting. But currently our Z model and our refutation is a kind of "engineer lot so that we only can find countereaxmple, without noticing any surrounding new mathematics or hidden beautiful theories or natural connection to other areas". So I want to "conceptualize" (or Grothendieck-alize) our counterexamples, because we are blind at general mechanisms or related theories around this counterexamples. This is open-ended. So explore freely and seek for new interesting "Aha" math as you like, as mathematician usually prefer and do, instead of one-shot huge countereaxmple constructions. So enjoy math!

Owner direction (2026-12-16, pause of this exploration at the checkpoint)

> clean-up and ckpt please. Pause further research for now

Owner direction (2026-12-26, scope of ARC research)

> Good. Then move natural things about ARC arguments (claims especially) to auslander-reiten-counterexamples thread from rep-at-infinity thread (because I suspect most of recent work in rep-at-infinity is not so related to your theory of rep-at-infinity), then in ARC counterexample thread, try hard to meet my standard for ARC refutation at least for char 0 or infinite multiplicative order element case.

Interpretation (agent): resume the conceptual question for fields with
an infinite-order unit, in particular characteristic zero. Seek a
construction that answers a natural representation-theoretic question
independently of ARC. Keep the verification of bounded regular dual
and of the singular self-maps explicit.
