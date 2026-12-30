# Realizing module categories with countably many equations at one infinite label

Date: 2026-12-22T08:03:01+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use A, I=[u,s], W=s∩u^⊥ and the
[least definable category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md) over
any k. Write L for the finite extension field of
[the infinite semibrick](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md).
Recall that a coherent test concerns solutions of a finite
system of equations modulo a second such system.

## Simultaneous realization

Take **any countable list** of coherent tests vanishing on
𝓜_I. Let R be any nonzero locally finite-dimensional algebra
over L of at most countable k-dimension. There exists a k-linear
fully faithful exact functor

    Ψ : Mod R → Mod A

preserving colimits, with the following properties.

* Every object in the image kills the whole prescribed list.
  It is Hom- and Ext¹-orthogonal to W in both directions.
* It belongs to B_s(t) at **every** t∈I, with shift closed
  under all subobjects and quotients in each corresponding
  large tilted heart. The equivalences along I act identically
  on it. Every exact sequence in the image induced from Mod R
  is pure as a sequence of ordinary A-modules.
* The center acts through the specified L-action. A nonzero
  module V is sent to one of dimension max(ℵ₀,dimₖ V).

In particular for **countable k** one can put the whole image
in 𝓜_I. Every nonzero Ψ(V) then generates exactly 𝓜_I as
definable category. Thus a single minimal definable category
contains whole module categories as above, including realizations
of all possible endomorphism division rings for the infinite
almost torsion types of this label.

## Proof

The four Hom and Ext¹ tests with each W-simple vanish on 𝓜_I
by [invisibility of extensions](2026-12-22-061811-finite-tilted-simples-and-invisibility-of-first-extensions.md) and inclusion
in 𝒵_h at a maximal profile. Add these finitely many tests
to the list. By the ordinary long exact sequences they suffice
for all of W.

Use the [module category construction](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md)
at the lower endpoint t=u. We detail the extra choice, since
vanishing of a test somewhere on 𝓜_I does not say it vanishes
on the specific infinite brick used as input there.

Take the same minimal endomorphism brick K with End K=L,
algebras R_i and L-bases r_{i,l} of R_i including 1, and
finite L-stable B_i⊆X_i⊆K satisfying all the requirements
there. In particular all maps X_i→K are L-linear. Embed
X_i in a negative label N of s, by the finite submodule
theorem. By the vanishing version of the least category
theorem, take a monomorphism N→N′ of such labels killing
the values on N of the first i tests on our list.
We allow any sufficiently large N′ after this step.

Map N′ into K by as many maps as the number of basis vectors
of R_i, with images a direct sum. This is possible by the
two-sided tests since K belongs to the common core. The
resulting maps a_{i,l}:X_i→K have a monic row and are
L-linear on X_i. Choose B_{i+1} containing the whole images
of N′, together with the other prescribed parts of K.
On each arrow B_i→B_{i+1} the first i tests therefore induce
zero maps.

In the original formula

    Ψ(V) = colim (B_i⊗_L V, Σ_l a_{i,l}⊗r_{i,l})

the first i tests still induce zero on the i-th arrow.
Indeed use an L-basis of V. The matrix entries are sums
of the preceding arrows postcomposed with multiplications
by elements of L in B_{i+1}. Additivity and commutation
with sums of the tests give the assertion. Hence all
the selected tests vanish in the colimit. The full
faithfulness, the subobject and quotient statements at u,
the center, dimensions and purity follow from the cited
construction with its hypotheses unchanged.

Finally, in [transport to the upper endpoint](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md)
the change of module for M is a universal extension with
cokernel C∈Ind W satisfying

    Hom_A(Y,C) ≅ Ext¹_A(Y,M)          (Y∈W).

The right side vanishes. Every member of Ind W is a union
of its W-submodules, so C=0. The equivalences to the other
points are identical on the image as well, preserving the
heart subobjects and quotients there. Over countable k
there are only countably many tests up to isomorphism by
their finite presentations, giving the last assertions.

## Number of simples with the prescribed tests

One can realize |k|^{ℵ₀} pairwise nonisomorphic simultaneous
simples with **each** of the allowed endomorphism rings and
with the indicated tests zero. Given such a division ring D
use as R the increasing union of

    M_2(L)^{⊗_L i} ⊗_L Dᵒᵖ,

adding an identity matrix factor before the last factor.
For each sequence of lines in L² take the direct limit of
the natural simple left modules (L²)^{⊗ i}⊗_L Dᵒᵖ, inserting
a nonzero vector of the next line. Each nonzero vector
generates at all later stages, so the limit is simple.

An intertwiner nonzero on the initial copy of Dᵒᵖ has its
image on 1 in some finite target stage j. Restricting to
each later common stage, the map from the simple module of
that source stage goes into the corresponding target stage,
by generation from 1. It is right multiplication on the last
factor by a nonzero element of Dᵒᵖ. Compatibility therefore
requires the lines to agree beyond j. For a self-map the
multipliers are constant, giving endomorphism ring D. Choose
one sequence per eventual equality class. There are
|k|^{ℵ₀} classes, for example by repeating each coordinate
of a sequence infinitely often in fixed disjoint positions.
Apply Ψ to all these simples at once.
