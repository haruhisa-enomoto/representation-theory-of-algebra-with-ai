# Small atoms, essential socles and chain conditions on tilted hearts

Date: 2026-12-22T11:04:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over a field k.
For a torsion pair (t,f) in mod A write h=h_t=f[1]∗t
for the HRS heart in degrees −1,0, and H=Ind h.
Use the [uniform dimension formula and atoms](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md).
The socle is the sum of simple subobjects when it exists.

## Small objects

Let 𝒞 be h or **any Serre subquotient** of h. Its simple
types form a finite list. For X∈𝒞 exactly one of the
following occurs.

* The socle is finite and essential. The uniform dimension
  g(X) is its length.
* For every m>0 there is a nonzero U∈𝒞 with U^m⊆X.
  Here U can depend on m.

In the second case g(X)=∞. The test for this case is
the existence of a non-finitely presented simple S
of Ind(𝒞ᵒᵖ) receiving a nonzero map from Xᵒ. The dual
assertions also hold. In particular every uniform object
of 𝒞 contains a simple. Its atom spectrum is **finite
discrete**, with one atom per simple object.

An object of 𝒞 is noetherian iff artinian iff of finite
length. The finite-length subcategory is equivalent
to the finite modules over a finite-dimensional algebra.
The small Krull–Gabriel filtration by Serre subcategories
stops after removing that subcategory. Here the filtration
successively removes finite-length objects and takes
unions at limits. Thus the only possible defined
Krull–Gabriel dimension of a nonzero 𝒞 is zero.

These assertions refer to the **small** categories.
Their Ind-completions can have atoms at all countable
[Gabriel steps](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md).

## Proof for the heart

Use k-duality followed by a shift to identify the opposite
with a small HRS heart for the opposite algebra. E-finiteness
passes to the opposite. A nonzero map from a finitely
presented object to a non-finitely presented simple of
the corresponding large heart gives **infinite** dimension
over the endomorphism division ring by
[the annihilator theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).
The uniform dimension formula therefore gives the second
case, with m copies of one object. Otherwise it gives
the first numerical formula. Indeed the other contributions
are the Hom spaces from small simples to X, with finite
dimensions and finitely many types by Hom finiteness and
[the simple list](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
Their images sum to a finite semisimple object with
the indicated multiplicities. Its length equals g(X),
so it is essential. Conversely if the socle is essential
any sum of nonzero subobjects gives a direct sum of the
same number of nonzero subobjects of that socle. This
also works for X=0 with the empty list.

A noetherian object of h has a largest finite-length
subobject. If the remaining quotient were nonzero, it
would have no simple subobject, contradicting finite
uniform dimension for noetherian objects. Duality proves
the artinian assertion. Every monoform object contains a
simple by uniformity, and that simple represents the same
atom. Simple types give distinct atoms. Each is open by
the atom support of the corresponding simple, i.e. the
set of atoms represented among its subquotients.

## Serre subquotients

For a small quotient h/S we may choose the upper endpoint
b in the [interval and change-of-heart theorem](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md)
and write h/S=h_b/W, with W in degree zero. The subcategory
W is a finite module category by E-finiteness. The quotient
is Hom-finite and the small quotient functor has both
adjoints by [the two sections](2026-12-22-094116-a-module-category-generated-by-one-simple-after-removing-the-finite-types.md).
A simple in the large quotient lifts to a simple with
endomorphisms and finite presentation preserved and
reflected by [simple lifting](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
To test Hom **to** this simple take the small left adjoint
on the source. Its extension to Ind is still a left
adjoint, so the same infinite-dimension alternative holds.
For the opposite take the dual quotient. Thus the first
proof applies unchanged.

Moreover, if qX in h_b/W has finite length then X has
finite length in h_b. Indeed for any descending chain
of subobjects of X the images stabilize in qX, so on
the tail the successive quotients belong to W in degree
zero. Each strict step then lowers the dimension of
ordinary H⁰ by the cohomology sequence. Thus X is artinian,
hence finite length by the case already proved. It follows
that the finite-length part of h_b/W is the quotient by W
of the finite-length part of h_b. This is a finite algebra
category by [the finite-length theorem](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md)
and the idempotent description of Serre quotients of finite
module categories.

Passing to a Serre subcategory preserves the subobject
and quotient lattices of its objects. Its Ind category,
also for the opposite, embeds with all subquotients, so
the Hom test still works. The finite-length part is the
corresponding Serre subcategory of the finite module
category, again a finite module category by annihilating
the other idempotents. Serre subcategories of a small
quotient cover all the required subquotients by fractions.
A further simple in the quotient by the finite-length
part would lift to a small simple by the same lifting
theorem applied to the ambient quotient. More explicitly
extend the finite-length part of the Serre subcategory to
the finite-length part of its ambient quotient. The
resulting quotient of the subcategory embeds with all
subquotients by Serre fractions. In the ambient category
no simple survives or is created. This proves the
Krull–Gabriel assertion.

## The largest small representative

Now take **any Serre subcategory 𝒞 of h**, including h.
For each simple S of 𝒞 there is a monoform brick V_S in 𝒞
whose nonzero subobjects are exactly, up to isomorphism,
the monoform objects of that atom. If D=End S then

    End(V_S)=D,       Hom(U,U′)={a∈D | aU⊆U′}                  (1)

for all nonzero subobjects U,U′ of V_S. They all contain
S and are bricks. In particular if D=k, the Hom between
two is zero unless they are ordered by inclusion in the
indicated direction, when it is k. Antichains give
semibricks in that heart.

To construct V_S, let m_S(X) denote the supremum of the
number of factors S in finite filtrations. This is additive,
including ∞, by [the multiplicity calculation](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md).
The objects of 𝒞 with finite m_S form a Serre subcategory
𝒞₀ containing S. Every monoform representative belongs
to 𝒞₀, since its essential S cannot occur as a subquotient
after dividing out S. Indeed such a subquotient would
give a subobject S of a proper quotient, forbidden by
monoformness. Thus m_S is one there.

The envelope E of S in Ind 𝒞₀ belongs to 𝒞₀ itself.
Here this finiteness is needed **only on 𝒞₀**, and S
can have unbounded multiplicity in h. For X∈𝒞₀ one has

    dimₖ Hom(X,E)=(dimₖ D)m_S(X)

by the same injective and filtration argument as in the
multiplicity calculation. Indeed the image of any nonzero
map meets S, and pulling back and taking a finitely
presented part gives S as a small subquotient by coherence.

By the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
the objects of 𝒞₀ have both ordinary cohomologies in
a wide subcategory W₀, which has a finite projective
generator P as a category by E-finiteness. The induced
pair restricts to W₀. Write T↪P↠F for its decomposition.
The ordinary cohomologies of E belong to Ind W₀ by
filtered colimits. The inclusion of Ind W₀ in all modules
is fully faithful, and Hom_A(P,−) on this image detects
finite-dimensional objects by the finite algebra model.

In the derived category Hom_A(P,H⁻¹E) equals Hom(P[1],E),
and all maps to H⁻¹E factor through F. Thus this space
is finite by the bound on Hom(F[1],E) in the heart.
Next the cokernel of the map
Hom(P,E)→Hom_A(P,H⁰E) embeds into Ext²_A(P,H⁻¹E), now
finite-dimensional. But Hom(P,E) injects into Hom(T,E),
since

    Hom(F,E) = Ext¹_H(F[1],E) = 0.

The last equality uses extension closure of Ind 𝒞₀ in
H and injectivity in that subcategory. Hence H⁰E is
finite too. This proves E∈h, and then E∈𝒞₀ by the
Serre correspondence or finite presentation.

Take V_S to be the intersection of the kernels of the
radical of End E. It belongs to 𝒞₀ by finite-dimensionality
of End E. The [largest monoform object argument](2026-12-22-104039-monoform-objects-at-a-tilted-heart-and-right-fractions-of-countable-algebras.md)
identifies its endomorphisms with D by restriction to S.
For a small monoform object with essential S its embedding
in E lands in V_S. For example a radical map is zero on
S and a nonzero image of the monoform object would meet
S again. Conversely V_S is monoform already in Ind 𝒞₀.
Every map between its subobjects is the restriction of
an endomorphism by extension to E, and restriction to a
nonzero subobject determines that endomorphism on V_S.
This gives (1). The stabilizer algebra of U in D is
finite-dimensional without zero divisors, hence division.

The result on V_S holds for **all Serre subquotients**
as well. For 𝒞 a Serre subcategory of h_b/W take the
preimage of 𝒞₀ in h_b and the small simple lifting S.
Its multiplicity is finite on this preimage, since
occurrences in a filtration retain their images in the
quotient. Apply the preceding envelope proof there.
The resulting small injective has zero Hom from W by
essentiality of its surviving simple. It therefore
gives the injective envelope of S in Ind 𝒞₀ by the
section description of injectives in a localization.
Its image is small, so the same radical construction
and conclusions apply. This finishes the proof.
