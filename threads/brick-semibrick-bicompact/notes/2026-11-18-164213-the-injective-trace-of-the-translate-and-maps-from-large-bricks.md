# The injective trace of the translate and maps from large bricks

Date: 2026-11-18T16:42:13+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed field
of any characteristic, and use finite left modules. Write D for k-duality
and L=soc(_A A) for the left socle of the regular module, a two-sided
ideal. For a module Y let Tr(DA,Y) be the sum of the images of maps
DA→Y. Let C be a nonprojective brick, let p:P→C be its projective cover
and write τC for its Auslander–Reiten translate.

If C has an open orbit in its reduced representation variety, every
f:C→τC satisfies

    fp factors through an injective,
    im f ⊆ Tr(DA,τC),                 LC ⊆ ker f.                   (1)

In particular Hom(C,τC) identifies with the ordinary Hom over A/L
from C/LC to the elements of τC annihilated by L. If just one f acts
nontrivially on LC, or has image outside the injective trace, A has
infinitely many bricks of exactly [C]. Any integral weight stabilizing
C also stabilizes infinitely many of them.

## Projective covers and the self-extension pairing

The [open-orbit comparison](2026-10-25-185714-open-orbit-extension-kernels-and-fixed-module-bounds.md)
says that for a map g:X→C, the kernel of pullback
Ext¹(C,X)→Ext¹(X,X) is contained in the kernel of pushout to Ext¹(C,C)
when C has open orbit. Apply it to p. Projectivity makes the whole
pullback zero, so p₍*₎:Ext¹(C,P)→Ext¹(C,C) vanishes. Naturality of
Auslander–Reiten duality identifies its dual with precomposition by p
from Hom(C,τC) to Hom(P,τC), in each case modulo maps through
injectives. Thus fp factors through an injective for every f. Since
p is onto, im f lies in Tr(DA,τC). Every map from an indecomposable
injective to τC kills its simple socle. Otherwise it is monic on an
essential submodule and hence split monic, whereas τC has no injective
summand. As L times any injective lies in its socle, L kills the whole
trace and hence Lf(C)=f(LC)=0. This proves (1) and the Hom identification.

Conversely, either violation specified above makes fp nonzero modulo
injectives. Some z in Ext¹(C,P) then has nonzero pushout in Ext¹(C,C)
and zero pullback to P. The open-orbit comparison constructs an actual
one-parameter family through C with this nonzero first-order class.
Brickness and stability at any fixed weight of C are open. An
irreducible open neighborhood with only finitely many such brick
orbits would lie in a single one, since the orbits have equal dimension
and none occurs in the closure of another. The tangent class would
then vanish. This gives the asserted family even in positive
characteristic. Infinitely many ordinary bricks at that vector also
give an infinite semibrick of the same vector.
[Auslander–Reiten duality in finite module categories](https://arxiv.org/abs/1312.6560v2),
[Mousavand–Paquette on same-vector semibricks](https://arxiv.org/abs/2407.20877v2).

The quotient by the trace can be computed without determining
morphisms from C. For a minimal presentation P₁→P₀→C write K for
the kernel in P₁, and write ν=DA⊗_A−. Then

    νK → τC → D Ext¹_A(C,A) → 0                                    (2)

is exact and the first map has image Tr(DA,τC). Indeed τC is the
kernel of νP₁→νP₀. Under the equivalence of projectives and injectives
a map DA→νP₁ stopping in that kernel corresponds exactly to a map
A→P₁ stopping in K. A finite free surjection onto K and right
exactness of ν identify their total image with im(νK→νP₁). Finally
νM=D Hom_A(M,A) for finite M. Dualizing the quotient of τC by the
image gives the maps P₁→A that kill K, modulo those induced from P₀.
This is Ext¹_A(C,A), proving (2).

## The torsion-free quotient

If (t,f) is any torsion pair containing DA in t, then Tr(DA,τC) is
in t. Its finite sum description makes it a quotient of a finite
sum of copies of DA. Hence for an open-orbit brick C every map
C→τC projects to zero in the torsion-free quotient of τC, with no
relative simplicity assumption. At any non-functorially finite
torsion pair of a least brick-infinite all-wide algebra one has DA∈t
and A∈f. Thus a single map surviving this projection would already
give a fixed-vector family at [C]. All-wide approximation makes each
brick stable at some integral weight, so the construction would give
a stable family there. The [hyperplane test](2026-11-18-163943-hyperplanes-of-embeddings-and-extensions-and-the-socle-of-the-auslander-reiten-translate.md)
still applies without the hypothesis DA∈t.
[Source and sink support at these torsion pairs](2026-11-18-124908-source-and-sink-support-at-nonfinite-torsion-pairs.md),
[simultaneous stability under all-wide approximation](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).

Suppose every proper quotient of the basic algebra A is brick-finite.
Every sufficiently large brick C is faithful, and the action of every
fixed nonzero a in A on C has rank at least εₐ dim C, for some εₐ>0.
Choose 0≠a in L. Then every f:C→τC from a sufficiently large open-orbit
brick has dim ker f≥εₐ dim C. A sequence of bricks admitting such
maps with sublinear kernel therefore supplies infinitely many ordinary
vectors with an infinite brick family at each. The dimensions of the
bricks in the sequence are understood to tend to infinity. If each
is stable, its weight works for its own vector. Applying the same
result over the opposite algebra gives the proportional cokernel
bound for maps τ⁻¹C→C. [Bounds for proper brick-finite quotients](../../brick-conjectures/notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)

## The two radicals at each regular socle label

Fix S=Sᵢ with eᵢL≠0 and a sufficiently large open-orbit brick C as
in the preceding paragraph. Write H=Hom(S,C), V=Ext¹(C,S), and let
R:H×V→Ext¹(C,C) be pushout. There is εᵢ>0 independent of C such that
the radicals of R in H and in V both have dimension at least εᵢ dim C.
Equivalently, the common kernel of the restrictions H→Hom(S,τC)
induced by all f:C→τC, and the codimension of the sum of their images
in Hom(S,τC), are both at least εᵢ dim C.

For the first bound, choose 0≠a in eᵢL. Its image on C belongs to the
S-isotypic socle. The maps S→C with image in aC give a subspace of H
of dimension rank a since A is basic. Every f kills it by (1).
For the second bound, let U be the full S-isotypic socle of C and
Q=C/U. In the open-orbit comparison both C and the simple S have
open orbit. Hence, for each u:S→C, pullback and pushout on Ext¹(C,S)
have the same kernel. Their intersection over u is therefore exactly

    Ann_V R = ker[Ext¹(C,S) → Ext¹(U,S)].

The [isotypic socle calculation](2026-10-26-001204-auslander-reiten-framings-and-linear-defect-growth.md)
gives a linear lower bound for this kernel since Q is annihilated by
eᵢL and A/eᵢL is brick-finite. Alternatively the quotient Grassmannian
identity there gives dim End(Q)−1=(dim H)(dim Ann_V R). Here U⊆rad C
because Hom(C,S)=0, whence dim Q≥dim top C≥dim C/dim A. The
[quadratic Hom bound over the proper quotient](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md)
and dim H≤dim C give the same linear lower bound. Auslander–Reiten
duality identifies D Ext¹(C,S) with actual Hom(S,τC) because no
nonzero map from a simple to τC factors through an injective. Under
this identification the radical in V is the annihilator of the span
of the restrictions, giving the stated codimension.

These bounds explain why a monomorphism into the translate cannot be
obtained just from growth of its ordinary socle in a least counterexample.
Existence of some map acting nontrivially on the regular socle, or
of another finite witness, remains open under brick-infinitude alone.
