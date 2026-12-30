# Quasi-functors to a singularity category are represented by bimodules

Date: 2026-12-24T06:23:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A and B be finite-dimensional over a field k. Write 𝒟_A
for the natural dg category of bounded derived finite **left**
modules and 𝒮_A for its dg quotient by perfects. Write D_sg(A)
for the ordinary H⁰ of the latter. Use similar notation over B and
over R=B⊗ₖ Aᵒᵖ, so left R-modules are B-A-bimodules.

In D_sg(R) write K_r(B,A) for the full subcategory of objects
perfect upon restriction to right A-modules, and K(B,A) for
those in K_r also perfect on the left over B. Both conditions
mean being zero after restriction to the corresponding singularity
category. In particular they make sense on objects of D_sg(R).

**Theorem.** Suppose A/rad A is separable over k. The operation
of tensoring on the left by a bimodule complex gives equivalences

    K_r(B,A)  ≃  rep(𝒟_A,𝒮_B),
    K(B,A)    ≃  rep(𝒮_A,𝒮_B).                                         (1)

Here rep is the category of dg quasi-functors with **derived**
maps between their diagrams. No separability is imposed on B.
Each quasi-functor on the second line can be given by

    X ↦ (U⊗_A X)[m]

with U a finite B-A-bimodule projective separately on each side
and m≥0. On the first line only projectivity on the right is
needed. This describes the full category of quasi-functors,
without choosing lifts of arbitrary triangulated functors.

For conventions on rep and its use for arrows in the localization
at quasi-equivalences see [Keller, On differential graded categories](https://arxiv.org/abs/math/0601185v5),
arxiv-source.tex lines 1268–1295, including Toën's theorem.
We use the refined quotient property there, lines 1493–1514,
attributed to Drinfeld. Restriction along the dg quotient gives
an equivalence onto the **full** subcategory of rep killing the
specified objects. All input categories are over a field. In
particular one can compare these quasi-functors and their maps
on the dg category of ordinary bounded complexes before killing
the bounded acyclics, provided their values there are quasi-
representable and they kill those acyclics.

## 1. Maps on tails of projective resolutions

For a finite-dimensional algebra B use the model 𝒞_B with objects
the bounded-above complexes of finite projective left B-modules
having bounded cohomology. Use the ordinary Hom complex of all
homogeneous maps modulo the subcomplex of those whose components
are zero in all sufficiently negative source degrees. Composition
and differential preserve this ideal. Call these classes germs.

Here is a verification that 𝒞_B models 𝒮_B. Before taking germs
the dg category models 𝒟_B. Compare both with the dg quotient
of bounded-above complexes of finite modules of bounded cohomology
by acyclics of this kind. The dg functor from projectives and
the one from the bounded dg derived category are quasi-equivalences.
On H⁰ and all shifts this follows respectively by projective
resolution and good truncation, using the Verdier description
of the [dg quotient](2026-12-24-053604-reading-a-dg-module-on-the-bounded-derived-category.md#1-two-facts-about-dg-modules).
Bounded-above projective complexes have null-homotopic maps
into acyclic complexes by lifting downwards.

Now the projection to germs kills bounded projective complexes,
so induces a dg functor out of the dg quotient by them.
For Y in this model use the projections Y→Y_{≤−n} to brutal
truncations, with perfect kernels. For every fixed degree the
colimit of the ordinary Hom complexes from X into these truncations
is exactly the Hom complex of germs. Indeed one may set terms
beyond the upper cutoff zero, and equality means agreement below
some cutoff. On cohomology this computes precisely maps in the
Verdier quotient. In a roof X←Z→Y the map from Z composed into
a far truncation extends over X since the perfect cone of Z→X
and its shifts have no maps to sufficiently far truncations.
The same vanishing shows that a map becoming zero after such
precomposition vanishes on passing to a further truncation.
Apply this also to shifts. The comparison is a quasi-equivalence.

We give two more consequences. A closed degree-zero germ is a
chain map on sufficiently far common brutal truncations. If two
such germs are homotopic, the maps on the last cokernels are
equal modulo projectives far enough down. The only homotopy term
which need not pass to the truncations factors through the next
projective. Conversely a map of the last cokernels lifts to
a map of resolutions, unique up to homotopy, and factorization
through a projective gives a zero germ in H⁰. This last assertion
uses truncation below the cohomology of both complexes, as we
will always do when using those cokernels. In particular
an isomorphism gives inverse stable maps on the cokernels after
a common cutoff. The cokernels there are the corresponding
syzygies up to projectives.

Also D_sg(B) is idempotent complete. Realize an idempotent on
a sufficiently far cokernel as a stable idempotent by using its
idempotence homotopy. Remove any projective summands. The maps
factoring through projectives are in the radical of the remaining
finite endomorphism algebra, by Krull–Schmidt on its indecomposable
summands. Idempotents lift modulo this nilpotent ideal, for instance
by iterating y↦3y²−2y³. The splitting at the cokernel gives the
required splitting in D_sg(B) by the same lifting of maps. This
applies to any finite-dimensional algebra, in particular to R.
Thus K_r and K are idempotent complete as kernels of exact functors.

## 2. The tensor construction

Represent an object of K_r by P in 𝒞_R. On the dg category of
bounded left A-complexes take the diagram

    Γ(P)(X) = h_{P⊗_A X} = 𝒞_B(−,P⊗_A X).                             (2)

The terms of P⊗_A X are finite projective over B since each P^j
is projective over R. Its cohomology is bounded by right perfection
of P. The diagram kills acyclics since P is bounded above projective
on the right, and thus represents a quasi-functor on 𝒟_A. A germ
between P and P' tensors to a map of diagrams, since X is bounded.
Use the ordinary dg tensor rule throughout. This gives the first
functor in (1). Shifts and block cones, using common brutal
truncations to represent a morphism, show it is exact. Γ(P)
kills A, hence all perfects, precisely for P∈K. This gives the
second functor. The construction so far uses no separability.

Take m≥0 sufficiently large that P is exact below −m and the
cokernel U at −m is projective on the right. Such a cutoff exists
since restriction gives a bounded-above right projective complex
homotopy equivalent to a bounded one. A contracting homotopy
on the tail splits the indicated cokernel off the next term.
The same argument works on the left for P∈K. The truncation
P_{≤−m} represents the same object in D_sg(R) and resolves U[m].
Its augmentation after tensoring with bounded X is a natural
quasi-isomorphism to (U⊗_A X)[m], since it is a homotopy
equivalence on forgetting B. The comparison can be made in
the common dg quotient of bounded-above complexes used in
Section 1, now also killing perfects. These are dg natural
chain maps there and objectwise invertible in H⁰. Consequently
they identify the quasi-functors by Yoneda and restriction.
This proves the stated formula on Γ's image.

For later use, on K the operation respects composition. For two
such shifted projective representatives use the preceding
formula on ordinary bounded complexes. The shifted ordinary
tensor functors are exact, preserve bounded acyclics and perfects,
and compose by tensor product and addition of shifts. Restricting
along the dg quotients identifies their composites by the refined
quotient property. The corresponding ordinary tensor of the
bimodules is projective on each side. It computes derived tensor
and preserves perfect bimodule errors in either variable by
the separate projectivities. The diagonal A represents the
identity.

## 3. Full faithfulness for a split basic source

Use A=K₀⊕J with K₀=⊕ k e_i, J=rad A and S_i the left simples.
There is a decomposition of the **graded** bimodule

    P ≅ ⊕ (P⊗_A S_i)⊗ₖ e_i A.                                          (3)

Indeed each P⊗_A S_i is termwise B-projective, so lift its
components into P e_i and extend right A-linearly. The resulting
map is an isomorphism modulo J and both sides are projective
over R. Lift the inverse using projectivity and the nilpotent
ideal B⊗Jᵒᵖ. The extra differential in (3) has radical entries.
Write Y_i=P⊗_A S_i, which belongs to 𝒞_B by right perfection.

Passing to graded maps into (3) in the germ category gives

    h_P ≅ ⊕ h_{Y_i}⊗ₖ e_i A

as graded right 𝒞_B-modules with A-action. On the left P is
viewed as a complex over B with a strict right A-action.
The differentials on the right are those of the representables
perturbed by the same radical entries, acting by composition.
This calculation is valid on the quotient of maps by eventual
vanishing since the sums and all multiplicity spaces are finite.

Apply [the calculation of maps between diagrams](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md#1-formulation)
with 𝒞=𝒞_B. Its construction for this perturbed sum produces
a quasi-functor from 𝒟_A whose diagram on bounded complexes is
h_P⊗_A X. This is naturally isomorphic to (2). Indeed on
the underlying graded objects both are obtained by replacing
the e_i A in (3) with e_i X. Taking maps into a finite sum of
shifts commutes with taking germs. The differential is the
sum of those of h_{Y_i}, X and the radical perturbation with
its entries acting on X. Equivalently the map on pure tensors
sends g⊗x to (−1)^{|g||x|}(1⊗j_x)g with j_x:A→X taking 1 to x.
Thus the description of derived maps there applies to Γ(P).

For P and P' it computes maps by H⁰ of the complex of all
A-linear maps h_P→h_{P'} of right 𝒞_B-modules. By dg Yoneda this
is the complex of B-linear germs P→P' commuting with the right
A-action. This complex is precisely 𝒞_R(P,P'). In fact the
equations for a finite basis of A hold simultaneously beyond
one cutoff, so a representative can be made genuinely A-linear
by setting the remaining components to zero. The comparison on
maps is Γ itself. By Section 3 of the diagram calculation the
map of the perturbed sums restricts on the original bounded
complexes to its tensor with X, exactly the germ tensored with X
under the above isomorphism. Restriction is fully faithful by
the quotient property. This proves full faithfulness, including
all shifts.

## 4. From a quasi-functor to one complex of projective bimodules

Conversely choose any quasi-functor from 𝒟_A to 𝒞_B. In the
diagram calculation, [choose representables on the simples](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md#4-choosing-the-vertex-models).
This gives a sum ⊕ h_{Y_i}⊗e_i A with a radical perturbation δ.
For each corner basis element a∈e_i J e_j its coefficient is
a map of degree one h_{Y_j}→h_{Y_i}, hence a degree-one germ
Y_j→Y_i. Choose representatives. Form the graded R-module

    ⊕ Y_i⊗ₖ e_i A

with the differential consisting of the original d_{Y_i} and
the chosen representatives multiplied on the left by a on
e_j A. Its square is zero in all sufficiently negative degrees
because the finitely many coefficient equations hold as germs.
Keep only a common brutal truncation far enough down, setting
the outgoing differential at the last term to zero. This gives
a genuine bounded-above complex P of finite projective R-modules.

Reduction modulo J is the sum of the truncated Y_i with their
vertex labels. These have bounded cohomology. The finitely many
layers of the filtration by PJ^s likewise have bounded cohomology,
being sums of those complexes with finite multiplicities.
Consequently P has bounded cohomology. It is perfect on the
right. Indeed P⊗_A (A/J) has bounded cohomology and P consists
of right projectives. Splitting off the contractible disks over
A leaves a minimal complex, whose terms modulo J now vanish
outside a bounded range. Equivalently take a far cokernel with
Tor₁ against A/J zero and use its projective cover.

We have obtained P in 𝒞_R representing an object of K_r.
In 𝒞_B common truncation does not change the Y_i or any
coefficient germ, via the graded identification on tails.
Thus h_P with the A-action has exactly the prescribed perturbed
sum description, even before passage to homotopy. This proves
essential surjectivity for the first line of (1). Its full
subcategory of quasi-functors killing A gives the second line.

## 5. Descent

Ordinary Morita equivalence on the source preserves (1). For a
full idempotent e the equivalence X↦eX on left modules corresponds
to P↦Pe on kernels, by Pe⊗_{eAe} eX≅P⊗_A X. It takes projective
bimodules to projective bimodules, preserves right perfection,
and preserves and reflects left perfection by the summand
descriptions on either side. The comparison on diagrams follows
on ordinary complexes. Thus the split basic proof gives (1)
whenever A/rad A is split.

Now take a finite separable extension L/k splitting A/rad A.
Such extensions exist by the structure theorem for separable
algebras. One first splits the centers and then takes finite
separable splitting fields of the central simple factors. The
radical extends since the old radical remains nilpotent and
the new quotient is semisimple. We give the details of the
descent of **the functor Γ**, as existence of an abstract
equivalence after scalar extension would not by itself suffice.

Use the category of bounded complexes on the source before
localization and 𝒞_B on the target. Inside the corresponding
categories over L take the objects obtained by scalar extension.
The Hom complexes there are the old ones tensored with L,
including in the germ categories because L/k is finite and
tensoring commutes with products and with passage to germs.
We may keep the old object labels. Every object of each enlarged
category is a retract of one of these extended objects. Indeed
the multiplication L⊗ₖL→L splits as an L-bimodule map.
This gives the section of extension of restriction followed by
the action map on complexes, compatible with all differentials.
Restriction takes projectives to projectives. For bounded
acyclics the retract can also be taken from an extended acyclic.

Here are the resulting facts about diagrams.

1. Restricting diagrams to the extended objects of both
   categories gives an equivalence of derived categories. The
   extension functor on free attachment resolutions has unit an
   isomorphism in the derived category by full faithfulness on
   generators, and restriction detects quasi-isomorphisms by
   the retract property. This is the argument of Section 2
   [in the diagram calculation](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md#2-evaluation-on-the-regular-module).
2. A quasi-functor over k extended on the old objects by tensoring
   with L therefore determines a quasi-functor over L. Its
   values on old objects give representables up to quasi-isomorphism
   on extending the target, since extended representables extend
   to representables. Values on retracts still do so by idempotent
   completeness of D_sg(B_L). The vanishing condition on acyclics
   extends too.
3. Between extended diagrams the derived Hom spaces are the
   old spaces tensored with L. Use a free attachment resolution
   on the old objects, which stays such a resolution after
   tensoring. Hom complexes commute with this finite scalar
   extension, by the product description of maps on the graded
   generators. Now use item 1. The comparison is compatible with
   maps of diagrams.

On kernels scalar extension commutes with Hom by the same
germ calculation for R. Formula (2) commutes with extension
on the old objects, term by term. Thus the comparison of Hom
spaces for Γ becomes the split comparison after tensoring with L.
This proves full faithfulness by faithful flatness.

For a quasi-functor F over k, represent its extension by some
P'∈K_r(B_L,A_L). Restrict P' to R. This gives P∈K_r(B,A) since
restriction preserves projectives and right perfection. For old
bounded X and old target Y,

    𝒞_{B_L}(L⊗Y, P'⊗_{A_L}(L⊗X)) ≅ 𝒞_B(Y, P⊗_A X)

over k by the ordinary extension-restriction adjunction on germs.
This is natural in both variables. Therefore Γ(P)≅F^{⊕[L:k]}
in the derived category of diagrams. This comparison is made
on bounded complexes, so descends by the refined quotient property.
Full faithfulness and idempotent completeness of K_r now put F
in the image. This finishes (1).

## 6. A boundary case

One cannot omit separability in this general statement. In
characteristic p take A=B=L=k(t) with t^p∈k and [L:k]=p.
Both singularity categories of the field are zero. The diagonal
bimodule L belongs to K(L,L), but is nonzero there. Indeed
L⊗ₖL≅L[z]/(z^p), with z acting by zero on the diagonal, and
the alternating maps z and z^{p−1} give it an infinite minimal
resolution.

For A=B with separable residue algebra the endomorphisms of
the identity in (1), including shifts, thus give the singular
bimodule Ext algebra of the diagonal. This concerns the
tensor action on quasi-functors. We make no comparison here
at the level of braces or with a particular chain model in the
[singular Hochschild problem](../../keller-singular-hochschild-proof/LEDGER.md).
