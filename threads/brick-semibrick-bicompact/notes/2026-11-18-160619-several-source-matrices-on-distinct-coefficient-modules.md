# Several source matrices on distinct coefficient modules

Date: 2026-11-18T16:06:19+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field. Adjoin independent loop-free
projective sources s to a brick-finite base B, in the convention
Hom(P_b,P_s)=0 for old b. Let N_s be the coefficient B-module for which
the relative target on an old two-term presilting W is
Hom_B(H⁰W,N_s)*. The corresponding modules in the covariant quiver
convention are the duals of the source radicals. Let D₁,…,Dᵣ be the
distinct indecomposable isomorphism types in all the N_s, counting
each type just once across all sources.

Suppose that for every indecomposable τ-rigid B-module X

    Σⱼ dim Hom_B(X,Dⱼ) ≤ 1.                                      (1)

Then stable brick Brauer–Thrall II holds for A. This permits arbitrary
incidence cycles among the N_s and Dⱼ and arbitrary multiplicities
in the N_s. There is no requirement on the ordinary endomorphism
ring of X in (1).

## The matrix problem in one sign partition

Suppose every integral class of A is covered. New sources with
positive coordinates split off. The negative new vertices contribute
independent maps from their multiplicity spaces T_s to
Hom_B(H⁰W,N_s)* over an open old differential. Translations from
the new vertices into the old negative term remove the boundaries
independently for each source. The remaining group is the product
of the GL(T_s) with the old chain automorphism group. These assertions
and projection of open orbits are the
[one-source differential calculation](2026-11-18-155354-stable-brick-brauer-thrall-for-one-point-extensions-of-hereditary-algebras.md#the-differential-at-the-new-source)
applied to all sources, between which there are no nonzero maps.

Fix a compatible list of old indecomposable presiltings Fᵢ.
A shifted projective has zero evaluation. For the other entries
write Xᵢ=H⁰Fᵢ. Condition (1) makes each live value a line
Lᵢ=Hom_B(Xᵢ,Dⱼ)* for exactly one j. A repeated occurrence of Dⱼ
in one N_s is impossible under integral coverage. Some old
indecomposable projective has nonzero Hom into Dⱼ. At one copy
of this projective and one copy of the new source the effective
group acts only by scalars on the target, which would have dimension
at least two. This pair of projective terms would have no open orbit.

Choose the isomorphisms between summands of the N_s and their
representative Dⱼ once. With multiplicity mᵢ of Fᵢ, there is one
arbitrary block T_s→Lᵢ⊗k^{mᵢ} exactly when Dⱼ occurs in N_s.
Every old morphism between distinct j-groups acts by zero on every
source target. Within one group an old morphism acts by the same
map on Lᵢ for every source containing Dⱼ. Order the indices of
this group by nonzero actions on these lines. Transitivity follows
by composition. A comparison in both directions between distinct
indices would give a radical endomorphism of an indecomposable
acting nontrivially on a line, which is impossible by nilpotence.
After choosing bases of the lines, each permitted scalar block lifts
individually through its old Hom space. Invertible blocks on each
multiplicity diagonal lift by using the identity of Fᵢ. The total
matrix of lifts is invertible by the Krull–Schmidt criterion.

Thus the effective old transformations are exactly the independent
incidence matrix groups on these j-groups. The new sources form
an antichain with their independent bases. Put a cross comparison
from each source to every label of each coefficient group it meets,
using the reverse old comparison order for the injective side.
This is a bipartite poset since each cross neighborhood is a union
of entire old groups. Multiplication along an internal comparison
uses the same line map at each incident source, precisely as in
the chosen bases. The relative matrices, actions and direct sums
are therefore the prinjective matrix problem of this poset. Labels
with zero evaluation split off individually.

At every choice of old multiplicities and source dimensions, an
open old orbit comes from the given compatible list. Integral
coverage supplies an open orbit in the full relative matrix space.
The difference of effective group dimension and matrix dimension,
the prinjective quadratic form, is positive at each nonzero tuple
because the simultaneous scalar stabilizes it. The
[finite-type criterion for bipartite posets](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md#finite-type-of-the-remaining-matrix-problem)
gives finitely many indecomposable matrices. Choosing old direct
sums and block representatives lifts their decompositions to
differentials. All other representatives differ by lifted base
changes and the translations already divided out. There are
finitely many compatible lists over B and finitely many sign
partitions. Integral coverage therefore gives brick-finiteness.
In the other case the missing integral vector gives a common-vector
stable family at one integral weight.

## When coverage forces the hypothesis

Assume every indecomposable τ-rigid B-module has scalar endomorphism
ring. It suffices that any two distinct Dⱼ,Dₗ to which one such
module has nonzero maps occur together in at least one N_s. Indeed
the one-copy test on X and s gives dim Hom_B(X,N_s)≤1 under integral
coverage. This rules out both a two-dimensional map space to a
single coefficient and simultaneous nonzero maps to the indicated
pair. It proves (1) in the only case that still needs a proof.
In particular, it suffices that every pair of coefficient types
occurs together in some N_s. A single N_s containing all types
is one example. For a base with simply connected components these
pair conditions give stable BT II in both representation types.
A representation-infinite component already supplies a stable
family, and in finite type the base is representation-directed,
as in the [simply connected base proof](2026-11-18-160232-source-extensions-of-simply-connected-algebras-and-cycles-in-the-cover.md#a-single-source-over-a-simply-connected-base).

If all the N_s are semisimple, (1) only counts the simple
constituents, with multiplicity, of top X among the simple
coefficient types. It holds in particular when every indecomposable
τ-rigid B-module has simple top. Consequently adjoining arbitrarily
many sources with semisimple radicals to any finite-dimensional
Nakayama algebra satisfies stable brick Brauer–Thrall II. A Nakayama
algebra has finite representation type and all indecomposables are
uniserial, including over a cyclic ordinary quiver. Opposite algebras
give the same assertion for adjoining sinks.
