# Extending scalars in singularity categories and discarding small errors

Date: 2026-12-24T06:42:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite-dimensional k-algebra A on the left, over any
field. Write 𝒟_A,𝒮_A for the bounded dg derived and dg
singularity categories of finite left modules. We give a second
description of [singularities of families](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md), including
an upper bound on dimensions and a prescribed error.

## 1. Extending scalars

Let R be a unital k-algebra. Assume R and (A/rad A)⊗ₖRᵒᵖ are
von Neumann regular, meaning that every rectangular matrix f
has a partial inverse g with fgf=f. Let 𝓜_A(R) consist of left
A-modules with a commuting right R-action, finite projective as
right R-modules. Throughout, finite projective means finitely
generated projective. This is an abelian category. Kernels
and cokernels of maps between finite projectives over R are
finite projective by regularity. Equivalently it is the category
of finitely presented left modules over A⊗Rᵒᵖ. Indeed for an
object M take a surjection onto M from a finite free module
over this algebra. Its kernel is finite projective over R by
splitting, hence finitely generated over the larger algebra.
The converse follows by restriction and regularity. The
projectives are the ordinary finite projectives over the larger
algebra, and there are enough of them.

Denote the natural bounded dg derived and dg singularity
categories for 𝓜_A(R) by 𝒟_A(R),𝒮_A(R). Use perfect hull to
mean passage to shifts, finite sums, cones and retracts, with
dg maps, for instance by taking perfect dg modules. Denote this
by per_dg, and use a superscript ♮ for the corresponding
idempotent completion of a pretriangulated dg category.

**Theorem.** There are natural quasi-equivalences

    per_dg(𝒟_A⊗ₖR) ≃ 𝒟_A(R)^♮,              per_dg(𝒮_A⊗ₖR) ≃ 𝒮_A(R)^♮.  (1)

Here tensoring with R leaves the objects unchanged and tensors
the complexes of morphisms with R. The projective side of (1)
is covariant in algebra homomorphisms between such coefficient
algebras, using extension on the right. In particular it
depends only on the original dg singularity category.

For the proof use the models by bounded-above projective
resolutions and germs as in [the proof for finite modules](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).
They work also in 𝓜_A(R) by the proof there. Send P to P⊗ₖR
and a homogeneous map tensored with a coefficient to the same
map with left multiplication on R. This gives dg functors
including on germs. They induce isomorphisms on cohomology of
Hom complexes. For ordinary derived maps this follows using a
resolution of the source with a bounded target, hence finite
diagonals in computing Hom. For singular maps pass to Homs
on syzygies modulo projectives and take the colimit. For finite
modules X,Y all maps between the extended modules are
Hom_A(X,Y)⊗ₖR by finite presentation. The subspace of projective
factorizations is likewise extended, since it is the span of
products through the regular module. Resolutions extend and
tensor commutes with the colimit. This proves the assertion in
all shifts by truncating resolutions. In particular we have not
assumed tensor with R commutes with infinite products.

For generation take the filtration of M by powers of rad A.
The layers are finite projective over R by regularity, since
radical powers act by finite sums of maps. They are therefore
finitely presented over (A/rad A)⊗Rᵒᵖ by the same argument as
above. By the second regularity assumption they split off finite
sums of (A/rad A)⊗R. Thus the given objects generate under
finite triangles and summands. This proves (1) by the Yoneda
construction on perfect hulls. Extension to a new coefficient
algebra is exact here since all short exact sequences split
over R, and preserves projectives. On the displayed generators
it is ordinary scalar extension, giving the claimed compatibility.

## 2. The size bound

For positive integers n_i indexed by a set I use

    R₀=∏_i M_{n_i}(k).

Both regularity conditions hold by componentwise partial
inverses, using that A/rad A is semisimple. The category
𝓜_A(R₀) identifies with the families of finite left A-modules
of dimensions ≤C n_i for one C, with all families of maps.
Indeed finite projective right R₀-modules correspond to
families of k-spaces of that size by their defining idempotents,
the regular module corresponding to (k^{n_i}). Maps are all
families of linear maps by taking the corners of free matrices.
Add the finite-dimensional A-action. Under this description
projectives are exactly the families of projectives. Covers
exist componentwise, with a uniform linear size bound.

The natural functor H⁰𝒮_A(R₀)→T_I of the families note is fully
faithful by the same stable maps on syzygies. A family of
projective factorizations between objects with the bound can
use a projective cover of the target, still satisfying that
bound. The essential image consists of exactly those objects
represented by a family X_i in a common shift such that

    |Ω^d X_i| ≤ C n_i              for some common d,C.                 (2)

Indeed any fixed further syzygy satisfies a bound of this form.
An isomorphism in T_I gives stable isomorphisms at one common
cutoff, and one more syzygy gives ordinary isomorphisms. This
proves necessity, allowing for different shifts. Sufficiency
follows by replacing X by its indicated syzygy with shift.

No extra objects are introduced by idempotent completion here.
An idempotent on a family is represented by stable idempotents
after a common cutoff by the colimit formula. Splitting
coordinatewise at that stage works as in the finite case,
and dimensions of summands still satisfy the bound. The same
proof works in T_I without a size bound.

There is a formulation without fixing n. Take 𝒲=∏_I k-mod with
all finite-dimensional spaces allowed in each position. Then
the dg category of (1) of [the families note](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#1-what-the-comparison-tests)
is the perfect hull of 𝒮_A⊗ₖ𝒲. Indeed send (X,V) to the
family (X⊗ₖ V_i). The stable Hom comparison on syzygies is
the colimit of

    W_m ⊗ₖ (∏_i Homₖ(V_i,V'_i)),

where W_m is the fixed finite-dimensional stable Hom at stage m
between the given syzygies of X and X'. This holds because
tensoring with a finite-dimensional space commutes with products.
Pass to the colimit as in Section 1. The same radical filtration
gives generation. This identifies the coordinate functors with
the projections from 𝒲. In particular maps between two such
families are the matrices whose entries together lie in a
**single finite-dimensional subspace** of the indicated singular
Hom space, including when those Hom spaces are infinite-dimensional.

## 3. The error ideal

Take an ultrafilter ω on I and scales 1≤s_i≤n_i. Let

    R=R₀ / {matrix families of k-rank o(s_i) along ω}.

This includes literal agreement on a large set when s_i=1.
The regularity assumptions hold as in Section 2 of [the proof
for prescribed errors](2026-12-24-055354-exact-windows-and-ranks-with-prescribed-error-in-a-dg-quotient.md#2-the-rings-and-the-forward-construction).
The category 𝓜_A(R) is a Serre quotient of 𝓜_A(R₀) by the
families of dimension o(s_i). More precisely, extension to R
is this quotient functor, and

    H⁰𝒮_A(R) ≃ H⁰𝒮_A(R₀) / 𝒩,                                         (3)

where 𝒩 consists of the families, allowing a common shift, such
that for some d

    |Ω^d X_i| = o(s_i)                 along ω.                          (4)

The quotient in (3) is Verdier localization, before any additional
idempotent completion.

We spell out the lifting involved. Forgetting A, all objects
over R come from ones over R₀, by lifting an idempotent to
an idempotent family. One may restrict a representative y to
ker(y²−y) and set it zero on a complement. All maps are represented
by families and kernel and image are computed componentwise.
This follows by taking the corners for idempotents and ordinary
partial inverses. Zero means rank o(s_i), also for maps between
such corners.

A finite-dimensional algebra action lifts on an invariant
subspace of codimension o(s_i). Indeed lift the action linearly
on a finite basis and take the common kernel of the unit and
multiplication errors. It is invariant. For x there one has

    a(b(cx))=a((bc)x)=(abc)x=(ab)(cx)

on the lifted maps, and the unit acts correctly on cx. The
total codimension is negligible. Use zero outside the resulting
spaces, which amounts to replacing the family by these smaller
modules. This proves density. For a map between given objects,
lift it as linear maps and restrict the source to the common
kernel of the intertwining errors. This is again a submodule
of negligible codimension. Maps with zero image after extension
have images of negligible dimensions. This gives the Serre
quotient description directly by fractions.

In the bounded derived categories the corresponding quotient
is by the complexes with negligible cohomologies, equivalently
the thick subcategory generated by negligible modules by
truncation. Here is a verification to include the passage to
derived **maps**. A bounded complex lifts by the same correction
for a finite-dimensional algebra. Namely use A tensored with
the path algebra of the finite interval of degrees modulo paths
of length two. The orthogonal idempotents for the degrees can be
kept by lifting the underlying terms separately, the arrows as
blocks between them, and taking the common kernel for all the
relations. Alternatively restrict the last terms successively
toward the left to enforce products zero.

Between lifted bounded complexes, any chain map after extension
lifts after passage to a subcomplex of the source of negligible
termwise codimension. Choose linear representatives, impose
intertwining with A, and then impose the chain equations on
the source by kernels. The defects of the chain equations are
negligible and A-linear on the part where the maps are A-linear.
In doing this take preimages of the chosen restrictions in the
next degree under d, working from the largest degree down. This
costs only a finite sum of negligible codimensions. The same
argument works for a finite list of arrows with common source.
A roof for any derived map therefore lifts, with its denominator
having cone of negligible cohomology, proving fullness.

For faithfulness write a map in the proposed quotient as a
roof of bounded chain maps whose denominator becomes a quasi-
isomorphism. If its image vanishes, the numerator after extension
is null-homotopic after precomposition with a quasi-isomorphism
of bounded complexes, by the derived category calculus of
fractions. Lift the new complex and precomposition as just
explained. Lift the homotopy as linear maps. Restrict the new
source again to make these maps A-linear and the homotopy
equations exact, using preimages as above. This precomposition
is inverted in the proposed quotient, and the numerator now
vanishes there. This proves the bounded derived comparison.

Finally projective covers after extension can be taken by
extending the componentwise covers. They remain projective
epimorphisms with kernel in the radical times the source,
since that condition uses just a finite sum of images. Every
object over R has such a cover by density and so every projective
there is obtained in this way, since the cover of a projective
is invertible by nilpotence. This descends the derived comparison
to (3). A shifted module gives zero in H⁰𝒮_A(R) precisely for
finite projective dimension, equivalent to (4) by the same
compatibility of covers and the zero test. In particular 𝒩 is
also the thick closure in H⁰𝒮_A(R₀) of the negligible module
families.

## 4. Consequence for the choice of error

Under a k-linear equivalence of enhanced singularity categories
the comparison of 𝒮_A(R₀) to 𝒮_A(R) commutes up to isomorphism
after taking perfect hulls. This follows from (1) and the map
R₀→R. Hence the subcategory (4) inside the category for the size
bound (2) is intrinsic too. The comparison can be made for all
s and ω at once. Taking the idempotent completion on the quotient
side does not change the objects sent to zero.

More explicitly in the unrestricted category of families,
the full subcategory defined by (2) is the thick closure of
families (X⊗ₖ V_i) with X fixed finite, |V_i|≤C n_i. Under
the equivalence induced by tensoring a dg equivalence with 𝒲,
this goes to the analogous subcategory, by generation on both
sides. The further subcategory (4) is the thick closure of the
same pure families with |V_i|=o(s_i) and the same size bound.
Indeed one inclusion follows by (3), the other by reproducing
the radical filtration for the family of syzygies of negligible
dimension. Thus the common family equivalence preserves **all**
these subcategories simultaneously. This argument also gives
the forward inclusions for a dg quasi-functor without an inverse.
