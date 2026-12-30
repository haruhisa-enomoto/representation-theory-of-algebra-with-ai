# Wide restriction on subquotients of a tilted heart

Date: 2026-12-22T03:17:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [correspondence between wide intervals and Serre
subcategories](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md) for an essentially small
abelian length category 𝒜. Fix a torsion pair (t,f) and a
wide interval J=[a,b] through t. Set W=b∩a^⊥ and denote by
h and h′ the HRS hearts in degrees −1,0 for the given pair
and its restriction to W. Let S⊆h be the Serre subcategory
of objects with both ordinary cohomologies in W.

## The exact inclusion

The natural functor

    j : h′ → S ⊆ h

is fully faithful and exact, with image closed under **all
subobjects and quotients**. Every object of S is an extension
of two objects in the image. These conclusions persist after
quotienting h by any Serre subcategory, quotienting h′ by its
inverse image, and also after Ind-completion. In the last
assertion the target for the extension statement is the
Ind-completion of the corresponding S or its image.

Indeed the derived functor induced by exact inclusion carries
h′ to h by the restriction of the torsion pair. It is exact
on hearts. It reflects zero objects by ordinary cohomology,
so is faithful. The comparison on objects concentrated in
degrees 0 or −1 uses the following two facts.

* Every subobject of T∈t∩W in h is some T₁∈t∩W, by the
  ordinary cohomology sequence and the Serre property. The
  map T₁→T lifts to h′ since W is full and the lifted map is
  monic by reflection of exactness.
* Every quotient of F[1] for F∈f∩W lifts in the same way.
  It has the form F₁[1] for F₁∈f∩W. Thus its kernel lifts too.

For B∈t∩W, C∈f∩W the comparison on Hom(B,C[1]) is bijective
by extension closure of W. The comparison on first extensions
of B by C[1] in the two hearts is **injective**, since it is

    Ext²_W(B,C) → Ext²_𝒜(B,C).

For the latter assertion break a two-extension at the kernel
K of its last epimorphism E→B. If the class vanishes in 𝒜,
the extension of K by C comes from an extension of E by C
by the Yoneda exact sequence. This lift already exists in W
by extension closure and the first-extension comparison.

Now let U⊆jX in h. Write jX as the canonical extension of T
by F[1]. Set A=U∩F[1] and B=im(U→T). These subobjects lift
by the two bullets, and F[1]/A=C[1] for some C∈f∩W. In
jX/A pull back over B. The result is a split extension of
B by C[1], with splitting given by U/A. The lifted extension
splits in h′ by the injectivity just proved, and the particular
splitting lifts by the Hom comparison. Taking inverse images
gives U. This proves the subobject assertion and hence also
the quotient assertion. Applying it to the graph of any map
jX→jY proves fullness.

In particular the same argument lifts all subobjects in the
Serre quotient. Indeed each is the image of a subobject before
quotienting, by the description of a morphism by a fraction
with source shrunk and target reduced modulo a subobject
in the Serre kernel
(equivalently, take the preimage of the image in a quotient
of the target). The induced exact faithful functor is again
full by graphs.

An Ind-extension remains fully faithful and exact. Every
subobject of a finitely presented object is the directed union
of its finitely presented subobjects by local coherence and
generation. This proves subobject closure there. For an
arbitrary filtered colimit in the image pull the subobject
back to the presenting objects and take the filtered colimit.
Quotient closure follows. Finally every object of S has the
canonical sequence with terms F[1] and T in the image. The
sequence is functorial, so it passes to Ind S. The following argument covers the
Ind case after a quotient as well. Let C be the full exact subcategory
closed under subquotients just obtained. In a small abelian
category where every object is an extension of two objects
of C, take any object X of its Ind-completion. The sum U of
the images of all maps into X from C belongs to Ind C by
closure under subquotients and sums. For any map Y→X from
a finitely presented object, choose a subobject in C with
quotient in C. Then Y→X/U factors through this quotient.
Thus X/U belongs to Ind C as well. This proves the extension
assertion in all cases.

## A finite algebra for the finite-length part

Assume now 𝒜=mod A for a finite-dimensional E-finite algebra
over any field. Every length Serre subcategory S of h is
equivalent to the finite modules of a finite-dimensional
algebra. In particular this holds for the entire finite-length
part ℒ of h. It also has both adjoints to its inclusion in h.

To see this, use the wide interval J of S. By the
[length criterion](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#which-intervals-give-length-categories)
the pair in W is functorially finite, so h′ is equivalent to
mod Γ for a finite-dimensional algebra Γ by two-term silting.
Its simples are simple in S by the comparison. Every object
of S therefore has Loewy length at most twice that of Γ,
by the two-term filtration. Here Loewy length is the minimum
number of semisimple layers. There are finitely many simples
and their first extension spaces are finite-dimensional by
the description in the bounded derived category of mod A.

Here is a direct proof of the finite algebra assertion under
these bounds. For each simple P₀, objects with simple top P₀
have bounded length. Indeed for successive radical layers
U,V of any finite length object, the connecting map

    Hom(V,D) → Ext¹(U,D)

for the corresponding two-layer quotient is injective for
each simple D, since every map to D kills the radical.
Consequently each layer's length bounds the next one's by
a uniform linear estimate. Take an object P of maximum length
with the given simple top. A nonsplit extension of P by a
simple would still have the same top, since every map to a
simple must vanish on the new kernel. Hence P is projective
by induction on length in the second variable. These finitely
many projectives generate by lifting maps onto tops. Their
sum has finite-dimensional endomorphism algebra by Hom
finiteness of h, giving the assertion by Morita theory.

Let E be an injective cogenerator in S. For X∈h, the image
of evaluation X→E^d on a basis of Hom(X,E) is the largest
quotient of X in S. Its kernel X° has zero Hom to S. Indeed
a nonzero map from the kernel to S would give a strictly
larger quotient in S by dividing X by the kernel of that
map and using extension closure. This gives the left adjoint.
The right adjoint is dual. In particular if X∈t then X°∈t,
since it is a subobject of X in h, and the ordinary cokernel
of X°→X belongs to W∩t by the cohomology sequence.
