# Duality by taking tails of complexes of vector spaces

Date: 2026-12-24T06:30:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Denote
by 𝒟_A and 𝒮_A the natural dg derived and singularity categories
of finite left A-modules, using the bounded derived category.
Write rep_dg for the dg category of quasi-functors, that is
the full dg subcategory of derived diagrams on the source with
values in right dg modules over the target which are objectwise
quasi-isomorphic to representables. Compute it using homotopically
projective diagrams. Equivalences below are k-linear dg quasi-
equivalences, allowing zigzags. The key case of this note is

    𝒮_{Aᵒᵖ} ≃ rep_dg(𝒮_A,𝒢).                                           (1)

Here 𝒢 is independent of A. Take complexes of finite k-vector
spaces with **no** cohomology bound, and retain maps up to
agreement in all sufficiently negative degrees. On objects in
(1) the pairing is derived tensor, read sufficiently far down a
resolution. In particular the enhanced singularity category on one
side determines the other, even for inseparable residue algebras.

## 1. A general formula

Let 𝓕 be any proper filter on I×ℤ invariant under all translations
of the second coordinate as in [the calculation of arrays](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md#1-the-positions-and-the-invariant).
Use families indexed by i∈I of complexes P_i of **finite** right
projective A-modules with no uniform dimension or boundedness
condition. Define a dg category 𝒦_𝓕(Aᵒᵖ) by taking for each
degree r the families of homogeneous maps

    u_i^j:P_i^j → Q_i^{j+r}

modulo vanishing on a member of 𝓕, called a large set. Use ordinary
composition and Hom differential. This is well defined because
translations and finite intersections preserve largeness. Write
𝒢_𝓕=𝒦_𝓕(k), so 𝒢 in (1) uses one index i and the filter of
negative tails. A family is called exact on a large set if
Hʲ(P_i)=0 at the positions of a large set.

**Theorem.** There are equivalences

    𝒦_𝓕(Aᵒᵖ) ≃ rep_dg(𝒟_A,𝒢_𝓕),
    𝒦_𝓕(Aᵒᵖ)_{exact on a large set} ≃ rep_dg(𝒮_A,𝒢_𝓕).                 (2)

On ordinary bounded tests X the diagrams are the families
P_i⊗_A X and maps are given by tensoring, followed by Yoneda.
Restriction to any further dg quotient of 𝒟_A is equivalent to
requiring exactness on a large set after tensor with each bounded
test being killed. Each test can have its own large set. In
particular these statements commute with passage from a filter
to a finer one. They respect the labels of positions and families.

For one index and negative tails, a complex exact on a large set
is isomorphic in the germ category to its brutal truncation at
any sufficiently negative position. This has bounded cohomology
and is bounded above. The full subcategory of such representatives
is the [dg model by maps on tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions)
of 𝒮_{Aᵒᵖ}, proving (1) from (2). Equivalences on the input of
rep_dg give equivalences on the output by free attachment
resolutions. Thus the [uniform comparisons for resolutions](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md)
and all the invariances there apply on **both sides** whenever
the dg singularity categories on one side are equivalent over k.
The [Morita type criterion](2026-12-24-062438-enhanced-singular-equivalences-and-equivalences-of-morita-type-with-level.md) itself requires the
separability hypothesis there.

## 2. Vector spaces on a filter

Work first with the full subcategory 𝒱 of 𝒢_𝓕 of families
with zero differential. The inclusion is a quasi-equivalence.
Indeed one can split off contractible pairs in each complex of
vector spaces. This also shows that a family in 𝒢_𝓕 is zero
in H⁰ precisely for exactness on a large set. Shifts and mapping
cones are represented. For a closed degree-zero morphism one can
restrict to a large set on which it commutes with the differentials
and give the termwise block cone there, as follows. Use the
ordinary block differential on all positions. Its square vanishes
on a large set of starting positions. Delete the terms outside
that set and the crossing differentials. This yields genuine
complexes with the required graded and differential data on large
sets. Idempotents in H⁰ split since for zero differential they
are families of idempotents on a large set, which split there.
Thus 𝒱 is pretriangulated with idempotent complete H⁰.

For the graded category 𝒱 consider graded right 𝒱-modules
with a commuting right action of a finite-dimensional k-algebra C.
For every family P of finite right projective C-modules P_i^j,
viewed without differential, we have a graded module

    H_P(V)=𝒱(V,P),

using the underlying vector spaces and the action by postcomposition.
It is a summand of a single h_W⊗ₖ C. Indeed choose a finite
free module in each position admitting P_i^j as a summand and
use its multiplicity space for W_i^j. No uniform bound on the
multiplicities is needed. Conversely a graded summand of such a
module is of this form, since graded Yoneda gives a family of
C-linear idempotents on a large set. Homogeneous maps between
H_P and H_Q respecting C are exactly the degree-r maps of
families modulo vanishing on a large set. By Yoneda the equations
for a finite basis of C hold simultaneously there. This calculation
uses no cohomology.

When C is semisimple, any graded module with C-action which is
representable upon forgetting C is of this form. Transport the
action to h_V. The finitely many linear, product and unit equations
on a basis of C are all true on a common large set. There we
obtain finite right C-modules, necessarily projective. Set them
zero elsewhere. In particular this graded module is projective
for the two actions together even if C is inseparable.

## 3. Lift the differential without changing the Hom complexes

Use the [dg diagram equivalence](2026-12-24-062832-a-tensor-description-of-dg-diagrams-over-an-arbitrary-ground-field.md) for 𝒞=𝒱.
For a family P of complexes as in Section 1, form H_P as in
Section 2 with C=A and give it the differential by postcomposition
with the differentials of P. This gives a dg functor to 𝒫(A,𝒱)
in that theorem. It is fully faithful **on Hom complexes** by
the graded Yoneda calculation. Graded projectivity was just
proved, and the reduction is the module given by the complexes
P_i⊗_A S with S=A/rad A. These complexes split over S into
cohomology with zero differential and a contractible part.
The former gives a graded projective over S and 𝒱 with zero
differential, hence is homotopically projective by lifting
along the differential of an acyclic. This proves the reduction
condition. On bounded A-complexes X the module H_P⊗_A X identifies
with the representable of the family P_i⊗_A X restricted to 𝒱.
The usual signed tensor comparison is an isomorphism on graded
terms. This follows for free modules and their summands in each
position, since X has finitely many terms of fixed finite
dimension, so only finite sums, tensor relations and translates
enter. It also respects the differentials. The same comparison
works on maps.

For the converse let M in 𝒫(A,𝒱) give a quasi-functor. Write
J=rad A. Its reduction M/MJ represents the value on S. Therefore
its graded cohomology is representable as a graded 𝒱-module.
By Section 2 it is graded projective for the two actions
of S and 𝒱. The reduction is homotopically projective for
these actions by definition. Consequently it splits as the
cohomology with zero differential and a contractible summand.
Indeed lift cohomology to cycles by graded projectivity. Its
cone is acyclic and homotopically projective and therefore
contractible. A homotopy inverse retracts the cohomology
strictly.

For clarity, cancel the contractible part over A. Since 𝒱
has zero differential, write the reduction on graded modules
as H⊕L⊕Z with H the cohomology and d taking L isomorphically
to Z in degree one, otherwise zero. Lift the decomposition of
graded projectives using nilpotence of J. Graded endomorphisms
of the reduction lift by projectivity and the kernel ideal is
nilpotent. The component between the lifts of L and Z remains
invertible by lifting its inverse. Thus the lift of L and its
image under d give a contractible dg submodule split on graded
modules. The quotient M' has graded projective underlying
module and reduction H with zero differential. The projection
is a homotopy equivalence by lifting a contraction on the
reduced cone, as in Section 3 of the diagram equivalence.

The underlying graded module of M' comes from a family of
finite projective right A-modules. To see this, write H as a
summand of h_W⊗S as in Section 2. Lift the graded idempotent
to h_W⊗A. Its image and the underlying module of M' are
isomorphic since an isomorphism of reductions lifts between
graded projectives, again by nilpotence. Now Section 2 applies.
The differential of M' is a degree-one map of this family with
square zero on a large set. Delete terms outside that set and
all crossing maps as in Section 2. This gives genuine complexes
without changing the object or differential in the coefficient
category. This proves density for the first line of (2).

## 4. Restriction to quotients and change of filter

Here is the dg version of the quotient step. Let q:𝒰→𝒬 adjoin
contracting homotopies on a set of objects, and take diagrams
valued in right dg modules over any fixed target. On resolved
diagrams over 𝒰 killing those objects up to acyclicity, extension
of scalars along q is a quasi-equivalence to derived diagrams
on 𝒬. Indeed it preserves free attachments. The adjunction unit

    F → q* q_! F

is an objectwise quasi-isomorphism for these F. In the ordinary
extension of scalars 𝒬(−,X)⊗_𝒰 F, filter by the number of
adjoined arrows. The zero step is F(X). Each higher quotient
is a sum of tensor products of complexes of k-spaces with
F(Y) where Y is killed, by contracting the initial ordinary
representable with F. The differential of an adjoined arrow
reduces the filtration. These quotients are acyclic over k,
and the union is exact on taking filtered colimits. Adjunction
gives quasi-full faithfulness. To get density, resolve a restricted
diagram and take the counit. Its restriction is a quasi-isomorphism
by the unit calculation, and q has all the objects. This proof
works on the full subcategories of quasi-functors by the unit
comparison.

For the second line of (2), killing A suffices by generation
of the perfects and exactness. This is precisely exactness of
the P_i on a large set by Section 2. Other quotients work by
the same argument. For a finer filter the maps on germs give
a dg functor of the target categories. On diagrams this is
postcomposition, computed on the representable values of
the tensor diagram on bounded complexes by the corresponding
representables for the finer filter. Indeed extension over
the target can be computed after resolving the diagram, and
the resolution there is an objectwise homotopy equivalence
to the representable values. This comparison is natural for
families and their maps. It identifies the change of filter
with the evident operation on (2), by restriction along the
quotients. This proves all assertions.
