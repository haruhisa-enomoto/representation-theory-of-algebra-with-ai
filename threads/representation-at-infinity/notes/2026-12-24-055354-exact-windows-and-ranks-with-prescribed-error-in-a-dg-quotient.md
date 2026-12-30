# Specifying the size of the error before taking a Verdier quotient

Date: 2026-12-24T05:53:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Keep D=Dᵇ(A-mod), B thick, T=D/B and 𝒯 the natural dg quotient,
for a finite-dimensional algebra over any field k. We refine the
[recovery from the dg quotient](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md).
The issue is that even on the same face there are different ways
for homology to vanish. We keep its size to a prescribed accuracy.

## 1. Sizes and the statement

Fix a family of positive integer scales n_i tending to infinity
along an ultrafilter ω and a second scale 1≤s_i≤n_i. All estimates
and limits below are along ω. Set

    L = {integer families of order O(n_i)} / {families of order o(s_i)},
    R = (∏ M_{n_i}(k)) / {families of rank o(s_i)}.

Use the order on L from the ultrafilter. The denominator for L is
a convex subgroup. Every nonnegative element has a nonnegative
representative. In particular for s_i=1 we retain actual integers
modulo equality on a large set, and for s_i=n_i the value is just
the limit after division by n_i. For every s there is a map to
the latter real size by division and passage to the limit.

A family P_i of bounded complexes of finite projectives over A
is admissible if on each X in D the numbers dim Hom_D(P_i,X)
are O(n_i), separately for each X, and on each X in B they are
o(s_i). Record on every arrow f of D

    λ(f) = [rankₖ Hom_D(P_i,f)] ∈ L.                                    (1)

**Theorem.** Pullback from T identifies exactly the following
functions, keeping n,s,ω fixed.

* The records (1) of admissible families.
* The functions on T taking f to the L-size of im H⁰F(f), for
  k-linear dg modules F on 𝒯 with values in complexes of right
  R-modules and with every cohomology on each object finitely
  generated projective over R.

In particular the **whole record**, before passing to real sizes,
is intrinsic to 𝒯 up to dg quasi-equivalence. This includes ranks
on all shifts and the simultaneous sizes of any further tests on
T. In the reverse direction a single family P_i works for *every*
arrow. The proof treats nonsplit algebras without a change of field.
In the case s_i=1 this matters because dividing a size by the degree
of a splitting field could otherwise lose integral information.

For Δ=D/thick(A⊕DA) and s_i=1 we obtain the exact finite windows
of the [four tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md). After taking
all scales and ultrafilters and passing to real sizes these functions
give exactly the closed cone E there. For s_i=n_i we obtain the
larger cone R of that note. The smaller cone F of the same note
is already intrinsic to the ordinary triangulated category. Thus
all three cones and both inclusions are intrinsic to the enhanced
quotient by projectives and injectives.

## 2. The rings and the forward construction

The category of finite projectives over R is equivalent to the
category of families of finite k-spaces of size O(n_i) with maps
modulo rank o(s_i). Its size in L is the class of the dimensions.
Kernels, images and cokernels are componentwise and agree with
those on modules over R. Indeed partial inverses work, and an
idempotent lifts by restricting a representative p to ker(p²−p)
and extending by zero on a complement. These arguments are as
in [the rank calculation](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md#2-the-coefficients),
now with a smaller admissible error. Size in L is faithful.

Here are two useful extensions. For a finite-dimensional algebra
C, matrices over C⊗ₖR can be computed as families of maps between
finite sums of copies of the regular right C-module, modulo rank
o(s_i) over k, with each multiplicity bounded by a fixed multiple
of n_i. For free modules over C⊗R take the multiplicities to be
the corresponding multiples of n_i. Indeed expand the entries
in a basis of C. The coefficient matrices have rank at most that
of the full map by restricting to unit vectors with scalar entries
and projecting onto the coefficient in question. The sum of their
ranks times dim C bounds the full rank. If C is semisimple,
C⊗R is von Neumann regular, with the same property for rectangular
matrices, since partial inverses exist over C before passage to
the quotient. A module over C⊗R finite projective over R is then
finite projective over C⊗R. Take a finite free surjection, whose
kernel is finitely generated even over R by splitting. This gives
finite presentation over C⊗R, hence projectivity by the matrix
property.

Given an admissible family, choose minimal representatives P_i.
The number of indecomposable summands of each fixed term divided
by n_i stays bounded, by testing shifts of S=A/rad A. The projective
duals form a complex Q over A⊗R as in Section 3 of the cited rank
calculation. Its terms are fixed right projective types with
multiplicities in the coefficient category, hence finite projective
over A⊗R. On bounded complexes take Q⊗_A−. Every evaluation is
termwise finite projective over R, with the L-ranks of (1) by finite
diagonals. On acyclics and then on B the values are contractible,
since they are acyclic complexes of finite projectives over R and
all cycles split. Thus the dg module extends to the dg quotient
by choosing contractions. Cohomology on roofs gives the same ranks
as before localization, since denominators become invertible.
The [dg module observations](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#1-two-facts-about-dg-modules)
give both the Verdier interpretation here and invariance of the
records under quasi-equivalences.

## 3. Recovering a complex over a nonsplit algebra

Given F, pull it back to the enhancement of D. We construct a
complex Q of finite projectives over A⊗R whose tensor functor on
bounded complexes computes its cohomology on all arrows of D.
We include the details because a splitting of S inside A is not
assumed.

Use the unnormalized absolute bar construction in place of the
relative one in [the dg module calculation](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#2-a-model-with-explicit-degree-one-arrows).
Explicitly take the free tensor algebra E on A^* in degree one,
with differential on generators (df)(a,b)=−f(ab). For bounded
complexes X,Y of finite left modules use the mapping complex

    E ⊗ₖ Homₖ^•(X,Y),

with signed tensor composition and differential

    ∂v = d_E v + u_Y v − (−1)^{|v|} v u_X,
    u_X = 1⊗d_X + Σ_a a^∨⊗X(a),

where a runs through a basis of **all** A. The same calculation
as in the relative case gives ∂²=0, and the length-zero homogeneous
A-linear maps give the original dg category of complexes. Filtering
by word length gives acyclicity of maps to or from bounded acyclics,
by finite filtrations in each total degree. Shifts and cones of
chain maps have the ordinary block formulas. On modules the
mapping complex is the Hom complex of the free bar resolution
with terms A⊗ₖA^{⊗r}⊗ₖX, with contraction by insertion of the unit
on the underlying vector spaces. Thus it computes Ext. Comparison
is the identity in degree zero and respects the connecting maps
by cones, so is an isomorphism in every degree by dimension
shifting. Filtration by terms gives the same comparison on bounded
complexes. This is a model of the enhancement as in the cited
calculation.

Work on that model and replace the pulled back dg module by a
successive free attachment resolution F₀ as in Section 1 of that
calculation. Use evaluation at the regular module to put

    Q₀=F₀(A),                  Q₀⊗_A X → F₀(X).

The right A-action is given by right multiplications. A homogeneous
x in X specifies the map j_x:A→X sending 1 to x. The displayed
map sends q⊗x to (−1)^{|q||x|}F₀(j_x)q, hence is a chain map by
the dg differential rule. It is an isomorphism of graded modules
since it is so on each shifted free piece
Hom(Y,−)⊗ₖR. Indeed the graded maps of the bar model use all
k-linear coordinates, so replacing A by X in the graded codomain
is precisely tensoring over A. The attachments split on graded
modules. In particular Q₀ has projective terms over A⊗R, possibly
of infinite rank.

Now reduce modulo I=(rad A)⊗R. The reduction is F₀(S). It has the
projective homotopy property over S⊗R, meaning all maps into
acyclic complexes are null-homotopic. On each successive free
piece the evaluation before tensoring with R is a complex of
right S-modules, hence split into disks and shifted projectives
by semisimplicity. Tensor with R and use the inductive extension
of homotopies over the attachments. Its cohomologies are finite
projective over S⊗R by Section 2 and the hypothesis on F. Thus
the reduction splits into those cohomologies with zero differential
and contractible disks. Indeed lift the cohomology to cycles by
projectivity. The cone is acyclic with the projective homotopy
property, hence contractible, and a homotopy inverse retracts
the zero-differential complex strictly.

Lift the resulting decomposition H⊕L'⊕B' degree by degree, with
the differential taking L' isomorphically to the next B' before
lifting. This is possible on arbitrary projectives since endomorphisms
lift onto those of the reduction by projectivity, with nilpotent
kernel. For an idempotent lift start with y and iterate
3y²−2y³, squaring the error ideal at each step. Split the three
summands successively. Each lifted H is finitely generated since
its reduction is, by nilpotence. The projection of the differential
of the lifted L' to the next lifted B' is still invertible by lifting
the inverse and using the nilpotent ideal. The lifted L' and its
differential therefore form a contractible subcomplex split on
graded modules. Its quotient Q has the finite projective terms
lifting H. Tensoring with a bounded X preserves this cancellation
and its natural comparison on chain maps. This proves the required
tensor description, including all ranks of roofs.


## 4. One family for all tests

Every finite projective over A⊗R has representatives by finite
projectives over A of dimensions O(n_i). Reduce its defining
idempotent modulo I, represent the resulting idempotent over S⊗R
as in Section 2, and make it strictly idempotent over S by the
same kernel argument using S-linear complements. Lift each such
idempotent to A by the nilpotent radical argument above. The resulting
projective is isomorphic to the one prescribed, since an isomorphism
of reductions of projectives lifts to an isomorphism. Sandwiching
matrices by the idempotents also gives representatives for all the
arrows, and rank o(s_i) over k still detects zero.

Choose representatives degree by degree for Q and its differential.
Thus there are genuine A-linear maps d_i^j on right projectives,
with each fixed consecutive product of rank o(s_i). For a fixed
interval [−m,m], the downward correction of
[Section 4 of the rank calculation](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md#4-replacing-a-finite-window-by-actual-projectives)
gives an actual bounded complex by passing to projective summands
in this interval. The sum of the codimensions is at most C_m
times the sum of the ranks of the internal consecutive products.
Indeed a codimension-r submodule contains a projective summand
of the original projective of codimension ≤C_A r, by changing
scalar bases among copies of each indecomposable. Starting at
the last term, require the next image to land in the chosen
summand and the old consecutive product to vanish. Iterating
this bound gives the asserted C_m, with no uniformity in m needed.

For each m≥1 the total loss is ≤s_i/m on a large set. At index i
choose the largest m≤n_i with that bound, taking zero if necessary.
The chosen radius tends to infinity along ω. The resulting right
projective complexes agree with Q in the coefficient category in
every fixed degree and on every fixed differential. Thus their
left projective duals P_i have exactly the record of F in (1),
simultaneously on all arrows. Each individual bounded roof uses
only finitely many positions. In particular at any fixed shift of
any object in B the L-size is zero, which proves admissibility.
This proves the theorem.

## 5. Exact windows and an additional test

For s_i=1, vanishing on each fixed shift of A and DA means actual
exactness there on a large set. This gives all finite windows
simultaneously in the sense of a radius tending to infinity
along ω. Conversely exactness in those windows gives vanishing
on the thick closure in L, by the long exact sequences. Thus real
sizes give points of E. For the converse approximate any point
of E using the defining finite windows on increasing finite lists
of tests with increasing precision. Use direct sums for rational
scalings with arbitrarily large denominators. An ultrafilter on
these choices containing the tails gives the required family.
The same finite list argument with no exact constraints gives
the assertion for s_i=n_i by the common cone theorem.

For any second object X in T one can now impose, for example,
a bound of order n_i^α on its value **within exact windows**,
for a fixed 0≤α≤1. This is intrinsic to the enhanced quotient
with X specified, since it can be read on the integer record.
It is independent of a choice of representative of X. The same
holds for any finite set of arrows and any comparison of their
integer sizes. This is a different condition from allowing errors
of order o(n_i^α) on B itself. The theorem with s_i=n_i^α also
handles the latter. No assertion of convexity at an intermediate
scale is needed. Amplifying a family can change its error relative
to such a scale.
