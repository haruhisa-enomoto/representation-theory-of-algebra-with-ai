# One opposite-side brick for each ordinary join-irreducible torsion class

Date: 2026-12-23T13:50:35+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This answers the single-brick part of [ENO-021](../QUESTIONS.md#eno-021)
on the **opposite side**, over every Artin algebra. We give the criterion
on an actual module, then the construction. Neither pure-injectivity
of that brick nor brickness of its full dual is asserted. Equality on
finite Hom tests is the equivalence on the parameters.

Use finite left modules for tors A, and let D be Artin duality on finite
modules. A brick is a nonzero module whose endomorphism ring is a division
ring. Join-irreducibility here excludes zero and concerns **binary** joins.
Completely join-irreducible refers to arbitrary joins.

**Theorem.** For each right A-brick H, possibly infinite, form the set N_H
of nonzero finite right modules E that map nontrivially to H but have
no proper quotient mapping nontrivially to H. Use just those H with this
property.

> For any E,F in N_H, a member of N_H contains isomorphic copies of both.
> For infinite H require in addition that N_H have no greatest member
> under embedding.

Modulo having the same finite right modules mapping nontrivially to H,
there is a bijection from these bricks to the join-irreducibles of tors A.
The map is

    H ↦ tors{D U | U a finite submodule of H}.                    (1)

The non-completely join-irreducibles are obtained using infinite bricks.
For a finite-dimensional algebra over a field k one can take the size of
H to be at most max(|k|,ℵ₀)^{ℵ₀}. A single scalar field extension suffices
as its endomorphism ring in the construction by incompatible embeddings.
The module and its brick condition there are over the original algebra.

This upgrades the [semibrick and countable result](../../brick-semibrick-bicompact/notes/2026-12-22-040104-ordinary-irreducibles-via-joint-hom-tests-on-almost-torsion-semibricks.md)
of Codex, codex-infinity-20261221 (proved/agent). In the uncountable
case the single brick need not be obtained as a simple quotient in the
tilted heart by our method. We use pure extensions. The construction
below also explains why merely taking the union of a chain of finite
bricks would require further work. Injective endomorphisms of an infinite
module can fail to be invertible.

## The finite test

It is enough to do the meet problem on the right, with the top excluded.
For a torsion class s write f=s^⊥ in finite right modules. A negative label
at s is a nonzero E in f whose proper quotients are in s. All nonzero
maps from a label into any module in ℱ=s^⊥, now allowing all sizes, are
monic. Labels are bricks. Whenever a label embeds in another, the cokernel
is in s. Every finite X outside s maps onto a label, by taking a shortest
nonzero quotient in f. Such quotients exist by dividing by the torsion
radical. The labels generate f by filtrations, by successively taking
such quotients of objects of f.

Here is the directed-label argument of
[brick-semibrick-bicompact:195](../../brick-semibrick-bicompact/notes/2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md)
in this convention. If labels E,F have no common upper bound by embedding,
then s∨tors E and s∨tors F meet in s. Indeed any label in the intersection
receives a nonzero map from each of E,F, since otherwise it is right orthogonal
to the corresponding join.
An object outside s in the intersection would give such a label by taking
a quotient. Conversely if the labels are nonempty and directed, pick
a label from each of two strictly larger torsion classes. A common upper
label lies in both since the cokernels are in s. Thus meet-irreducibility
is exactly nonempty directedness. Complete irreducibility corresponds
to a greatest label by the same argument applied to all labels at once.

For a nonzero H put s_H={}^⊥H in finite right modules. The labels are
exactly N_H. For the nontrivial direction, any nonzero map
E→H is monic by the quotient test, putting E in f. There is always
at least one label by taking a finite nonzero submodule of H. The
orthogonal anti-isomorphism gives t={}^⊥D(s_H) on the left. Its value
equals (1), since a map from a finite right module to H has finite image.
A completely irreducible s has s={}^⊥E for its greatest label E. Indeed
every X outside s maps onto a label and thus nontrivially to E. A
finite brick H belongs to N_H, since no nonzero endomorphism factors
through a proper quotient, and is its greatest element.

The additional condition on infinite H simply chooses the finite representative whenever there is one.

## Producing a brick when one can align embeddings

Fix an ordinary meet-irreducible s and let N be its directed labels.
Outside the completely irreducible case it suffices to find a brick in ℱ receiving a nonzero map from each
label. Indeed (s_H=s) then follows from the short quotient test.
Let 𝒯 be the directed unions of finite objects in s. It is the class
of quotients of sums of such objects. It is extension-closed. In
an extension, lift generators of a finite s-submodule of the quotient
to generate a finite submodule and enlarge its intersection with the
kernel inside a finite s-submodule there. This also accommodates any
specified finite subset in the preimage. Here we use finite length of
finitely generated A-modules. Every module has a largest 𝒯-submodule,
the sum of all finite s-submodules, with quotient in ℱ by extension
closure.

Fix E∈N. Suppose any pair of embeddings of E into labels admit
postcompositions by label embeddings making the two maps equal.
By induction this works for any finite family. Form the common
amalgam P of **all** such embeddings over E in modules, taking a
set of representatives. The quotient by E is a sum of modules in s.
After dividing P by its largest 𝒯-submodule, E still embeds. Otherwise
the intersection with E already occurs in a finite s-submodule of
a finite amalgam, which is impossible by the map from that amalgam to
a common label injective on E. All labels above E still embed by the
same argument or the label property, and these are cofinal.

We use the following elementary form of the simple-quotient argument.
Given E↪G with G∈ℱ and G/E∈𝒯 there is a map over E from G to a
brick H in ℱ with the same two properties. Order all such extensions
of E by the existence of a map over E. Maps over E are unique by
Hom(𝒯,ℱ)=0. This is a set up to isomorphism. For each finite T in s,

    Hom(T,G/E) ↪ Ext¹(T,E),

so the sum of images of these maps gives a uniform size bound.
Chains have upper bounds by filtered colimits, which preserve ℱ by
finite presentation and 𝒯 by sums and quotients. Take a maximal H above
G. Any nonzero map from H into ℱ is injective. Indeed it is nonzero on
E and hence injective there. Its image again gives an extension of E
of the required kind, so maximality makes the map to its image invertible.
Thus every proper quotient of H belongs to 𝒯, by removing its largest
𝒯-submodule. A nonzero endomorphism of H is consequently monic with
cokernel in 𝒯. The embedding of E obtained by following with this
endomorphism gives another extension above H in the order. Maximality
again gives invertibility. All maps from the cofinal labels into G
that agree over E remain monic in H. The size bound from the displayed
injection is at most max(|k|,ℵ₀) in the field case, since there are
at most this many finite types and each Ext space is finite-dimensional.

Exactly the same argument works when N has a countable cofinal subset.
Choose an increasing sequence of common upper bounds, embed along the
sequence and start with its union G. This also covers algebras over
countable fields and recovers the earlier countable construction.

## When alignments fail

We are left with an uncountable field k and the case where **for every**
E∈N some pair of embeddings fails the alignment test. Choose recursively
a sequence E₀,E₁,… of labels and for every n two maps

    a_n,b_n : E_n → E_{n+1}

whose composites into a later arbitrary label cannot be equal and
nonzero. Use directedness to put the two targets of a conflicting pair
in the same label. For each W∈N the map

    Hom(E_{n+1},W)² → Hom(E_n,W),     (g,h) ↦ g a_n + h b_n         (2)

is injective. Indeed all nonzero maps between labels are embeddings.
The maps a_n,b_n are linearly independent and any nonzero linear
combination is monic. In particular the dimensions of the E_n strictly
increase.

The rest of the proof occupies three notes.

1. [A common field of scalars](2026-12-23-135035-a-common-field-for-incompatible-embeddings.md) builds, from each label X,
   a module Y_X in ℱ containing X and containing copies of every E_n.
   It also builds many modules L_p from paths along the two arrows.
   The choices enforce a rigidity statement on families of compatible
   endomorphisms of these modules.
2. [Detection by pure extensions](2026-12-23-135035-detecting-scalar-compatibility-by-pure-extensions.md) proves that the compatibility
   in that statement can be tested by ordinary maps of short exact
   sequences. It also supplies extensions detecting unwanted maps.
3. [Assembling one brick](2026-12-23-135035-assembling-one-brick-while-keeping-every-finite-test.md) adds these extensions in succession
   so that every endomorphism agrees with one common scalar. No finite
   tests are lost, since all modules still belong to ℱ and all Y_X
   are submodules.

## Passage to Artin algebras

For a commutative Artin base take the product of its local factors.
A meet-irreducible in a finite product is the top except in exactly one
factor. Over a local base with maximal ideal m put B=A/mA. The torsion
lattice is unchanged by intersection with mod B. The inverse is finite
filtration closure, which is quotient-closed by taking images of a
filtration. It recovers each class over A by the central filtration
with layers m^i X/m^{i+1}X, since m^i X is an image of a finite sum of
copies of X. Inflate the brick given by the field case. Its finite Hom
annihilator is carried to the required one by this very intersection.
This finishes the reduction.

## Source comparison

[Sentieri](https://arxiv.org/abs/2011.09253v1),
source
lines 553–619, uses simple quotients in the tilted heart to put each
finite relative simple in a torsion-free almost torsion module.
The earlier [joint Hom tests](../../brick-semibrick-bicompact/notes/2026-12-22-040104-ordinary-irreducibles-via-joint-hom-tests-on-almost-torsion-semibricks.md)
give simultaneous countable realization and the opposite-side formula.
The issue addressed by (2) and the three following notes is how to
obtain a single brick when neither a countable cofinal list nor the
alignment argument is available. The [wild preinjective example](../../large-torsion-fibers/notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md)
still obstructs an endofinite requirement. The forward check on
2026-12-23 for arXiv:2011.09253v1 returned 22 and 28 records on
Semantic Scholar and OpenAlex respectively. No priority claim is made.
