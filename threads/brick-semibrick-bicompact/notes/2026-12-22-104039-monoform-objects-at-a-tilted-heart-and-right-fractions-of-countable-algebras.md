# Monoform objects at a tilted heart and right fractions of countable algebras

Date: 2026-12-22T10:40:39+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over a field k. Work in
the large tilted heart H_t=Ind h_t or one of its finite-type
localizations. Where there is a surviving infinite family, let
L be its center field and write 𝒝 for its
[category B_s(t)](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
in ordinary modules. Its inclusion by shift is full exact,
preserves colimits and is closed under all subquotients.
This still holds in the localization by
[the subcategory argument](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md).
We use κ=|k|^ℵ₀.

## Atoms and injectives

We use the terminology of
[Kanda](https://arxiv.org/abs/1810.04306v2)
(source lines 641–647, 1152–1180). A nonzero object H is
monoform if every nonzero map from a subobject to H is
monic. Equivalently H has no common nonzero subobject up
to isomorphism with any H/H′ for H′ nonzero. Two monoform
objects represent the same atom if they have isomorphic
nonzero subobjects. A monoform object is uniform, by applying
the map test to a projection from a direct sum. All its
nonzero subobjects are monoform and have the same injective
envelope up to isomorphism. Uniformity makes the atom
condition equivalent to isomorphism of those envelopes.

Recall the description by Kanda in the locally noetherian
case, including Storrer's module precedent, in
[Extension groups between atoms and objects](https://arxiv.org/abs/1205.3007v3)
(source lines 252–298, 430–484). We need the following
argument in a general Grothendieck category. For a uniform
injective E put

    D=End(E)/rad End(E),         V=⋂_{a∈rad End(E)} ker a.

An endomorphism of E is invertible iff monic, and the
nonunits form the radical. Indeed each nonunit has essential
kernel and the identity minus any left multiple of it
is monic. Every monoform subobject H is contained in V.
If a nonunit has nonzero image on H, the kernel on H is
nonzero and the image meets H nontrivially, violating the
definition. Conversely V, if nonzero, is monoform. Any
map from a subobject of V into E extends to an endomorphism
of E, so is zero or induced by an automorphism. As V is
fully invariant, End(V)=D in that case. We call D the
residue division ring. This is also the ring of classes
of maps on nonzero subobjects of any monoform representative,
where equality is tested on a further nonzero subobject,
by [the essential subobject calculation](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md).

In particular any embedding as above preserves monoformness
in both directions, is injective on atoms, and preserves D.
These assertions follow from the descriptions by subobjects
and their maps, without requiring preservation of injective
objects. The indicated description by essential maps for
uniform objects also applies when V=0.

## Gabriel steps and atoms

Write q_α for the quotient by D^α in the
[Gabriel filtration](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md), using the
superscript to distinguish the subcategory from a division
ring. An object H is critical at step α if it has no nonzero
subobject in D^α and q_α H is simple. All such objects are
monoform. Indeed each nonzero subobject gives the full
simple in the quotient, so any nonzero map from it to H
is monic by passage to the quotient. The residue division
ring of this atom is End(q_α H). By fractions, endomorphisms
there are precisely the maps to H from nonzero subobjects
up to further restriction. There is no need to divide
out anything in the target.

Say an atom occurs at step α if it has such a representative.
This is intrinsic. For an indecomposable injective E, if
there is a nonzero subobject in any D^δ, take the least
such δ. It is a successor by the limit test, say α+1.
Lift a simple subobject in the quotient at α from the
given subobject. This gives a critical representative,
so E belongs to an atom. Conversely a critical representative
for E forces this same first step by essentiality. At
step α the atoms in question correspond bijectively to
simple types of the quotient. Use the right section to
lift simples, and to see injectivity intersect two critical
representatives inside the section of the same simple,
which is itself critical. Other atoms have no step.
We have made no assumption identifying the filtration
with a topological derivative in nonnoetherian categories.

## A necessary condition on division rings

In the heart or any such localization, the residue division
algebra D of **every atom** is the division ring of right
fractions of a k-domain of at most countable dimension.
Here the precise condition is that D contain a unital
k-subalgebra R of that dimension with

    D={a b⁻¹ | a,b∈R, b≠0}.                                  (1)

In particular any two nonzero elements of R have a common
nonzero right multiple in R. For 𝒝 the corresponding
condition holds over L. Also **every finitely generated
monoform object is a brick**. Indeed its endomorphism
ring has no zero divisors by monoformness, and is locally
finite-dimensional by [the finite generation bound](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md),
hence division. In particular every atom has a finitely
generated representative which is a brick, since an
embedding into a module category with all subobjects gives
a nonzero cyclic subobject.

To prove (1), embed the heart or localization into U_k-Mod
by the [matrix theorem](2026-12-22-100654-one-matrix-algebra-detects-e-finiteness-and-entire-hearts-in-one-family.md). One may also
embed 𝒝 there. Compute E,V and D anew in U_k-Mod on the
same atom. The ring D acts on the left on V, commuting
with U_k. Take a nonzero cyclic submodule X⊆V over U_k.
In a left D-basis of V, take the coordinates of the
members of a countable k-basis of X and generate R from
them. For 0≠d∈D choose 0≠x∈X with dx∈X by uniformity.
Any nonzero coefficient b of x yields coefficients b,db
in R, proving (1). For a finite list of d's one can in
fact use a single b by intersecting the finitely many
translates. The algebra R has at most countable k-dimension.
For 𝒝 the residue D has the central L-action by the formula
on essential subobjects. Adjoin L to R inside D, retaining
the dimension bound. This proves necessity.

## Sufficiency in one family, even beyond all steps

For every L-division algebra D satisfying (1) over L there
are κ atoms in 𝒝 with residue D which **occur at no step**.
They have representatives that are bricks with endomorphism
D, and can be chosen pairwise Hom-orthogonal in ordinary
A-modules. This also gives sufficiency in the whole heart
or localization when L=k. For commutative D the condition
is exactly countable generation as a field extension.
One can take a countable list of generators and use the
algebra they generate, and conversely take a basis of R.

Use the [dense-order construction](2026-12-22-101022-observable-persistence-after-every-gabriel-step.md)
before quotienting. Put D at each rational vertex, with
scalar vertex action and right multiplications by R for
strict arrows, i.e. arrow algebra R^op. Denote the
resulting object by X. A subobject Y has increasing
L-subspaces Y_i of D and Y_i R⊆Y_j for i<j. Its union
is a right R-submodule. Every map Y→X induces a right
R-map on the union by the arrows labeled 1 and r∈R.
It is determined by that map. For Y≠0 any such map is
left multiplication by one d∈D. Indeed for x,y nonzero
in the union write x⁻¹y=a b⁻¹ with a,b∈R nonzero. The
equality xa=yb gives f(x)x⁻¹=f(y)y⁻¹. Conversely each
left multiplication defines a map. This proves monoformness
and the assertion on End and residue. No nonzero subobject
is ephemeral, so X contains no nonzero subobject at any
stage of the Gabriel filtration by the dense-order result.

The diagram category embeds with all subquotients into
U_L-Mod, and hence in 𝒝. Use
[disjoint copies](2026-12-22-103252-graded-orders-and-the-first-occurrence-of-a-function-division-algebra.md) and
[simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md)
to make the choices across the whole wide interval.
Their injective envelopes in the heart belong to the one
topological class by the [spectral calculation](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md).
This realizes every ring (1) without a central finiteness
condition or any restriction on transcendence degree.

## Uniform objects with no monoform subobject

For **each of the very same D** there are also κ
indecomposable injectives in this class with residue D
and **no monoform subobject**. This shows why counting
injectives alone does not recover the atoms.

Let P be the dyadic rationals q with 0≤q<1. Let T have
L-basis t^q for q∈P with multiplication by addition,
setting terms of degree at least one to zero. Use the
right module

    M = D⊗_L T      over     R⊗_L T.

Each nonzero submodule contains a nonzero monomial,
by shifting a finite sum far enough to retain just its
first term. Any two such monomials can be moved to
the same degree and then to a common nonzero right
multiple by (1). Thus M is uniform. In every nonzero
submodule a positive shift acts nontrivially with
nonzero kernel for a suitable small dyadic shift. Take
it small enough to act nontrivially on the monomial,
and use further multiples of that monomial near degree
one for the kernel. No such submodule is monoform.

The essential-map calculation gives residue D. In
fact for a map f from a nonzero submodule to M take
a monomial x t^q in the domain with x≠0. The image
has no degree below q, by the annihilator of the
monomial among shifts. For q=0 this needs no test.
Shift further so that all terms above the degree-q
term disappear while that degree would still survive.
On the submodule generated by this shifted monomial
the map equals multiplication on the left by yx⁻¹,
where y is the coefficient at q, possibly zero. All
left multiplications by D occur and distinct ones
disagree on every nonzero subobject.

Realize the category of these right modules at step
one by the [ordinal construction](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md),
or directly use the [triangular construction for spectral
categories](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md)
at zero. More explicitly at zero use the diagram with M
at each positive integer and the right action on all
forward arrows. Its subobjects give increasing subspaces
whose union is a right submodule. Each nonzero subobject
contains on a tail the constant subdiagram on a nonzero
right submodule, by acting on any nonzero vector of one
value. This proves uniformity and rules out any monoform
subobject by the shift maps on the tail. Maps on essential
subobjects induce module maps on the unions as before.
A map zero on a nonzero submodule of the union is zero
on a nonzero subdiagram, by starting at any nonzero
vector of that submodule sufficiently far along. The
preceding residue calculation therefore still gives D.
Now use disjoint copies as above. Uniformity gives the
same assertion for the injective envelopes by intersection.

In summary each of these infinite families has κ points
in each of three disjoint parts of its injective spectrum.
There are envelopes from every countable Gabriel step by
[the step count](2026-12-22-101134-the-first-stationary-step-of-the-gabriel-filtration.md), envelopes of
atoms occurring at no step, and points outside the atoms.
These counts also hold within the corresponding single
topological class in H_t. The upper bound κ follows by
taking a nonzero cyclic subobject in the embedding into
U_k-Mod. Its type determines the uniform envelope, and
there are at most κ left ideals by countable dimension.
