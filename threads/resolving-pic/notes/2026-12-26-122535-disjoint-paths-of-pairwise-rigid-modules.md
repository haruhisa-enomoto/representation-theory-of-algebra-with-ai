# Disjoint infinite paths of pairwise rigid modules

Date: 2026-12-26T12:25:35+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let E be a Hom-finite idempotent-complete exact k-category with
underlying dualizing k-variety and a finite projective generator.
Use the [resolving realization](2026-10-08-201702-dualizing-exact-equivalences.md).
Write P,T for its basic projective generator and injective cogenerator,
p,i for their numbers of indecomposable types, Ω for a minimal syzygy
and τ for the relative Auslander–Reiten translation. Omit projectives
when applying τ.

Suppose i>p and set d=i−p. There exist d vertex-disjoint infinite paths

    X₀ → X₁ → X₂ → ⋯

on indecomposable isomorphism classes in E. Their first vertices are
injectives. Each successor Y of X is a summand of τΩX and satisfies
Ext²_E(X,Y)≠0. The union of the vertex sets with all indecomposable
injectives is pairwise rigid, meaning Ext¹_E vanishes between any two
of them in either order, including a vertex paired with itself.
All the vertices beyond the first are noninjective.

## The family

Define T₀=T and let T_(n+1) be basic with the additive closure of
T⊕τΩTₙ. The lists of types are nested by additivity of the operations.
For a rigid M put

    R_M = {X in E | Ext¹_E(M,X)=0}.

By the [rigid perpendicular theorem](2026-12-26-110250-rigid-perpendicular-and-boundary-matchings.md)
this has injective cogenerator T⊕τΩM with its inherited exact structure,
and precisely p+|τΩM| projective types. Here |−| always counts distinct
indecomposable types. The objects of add M are among these projectives.
The injectives of R_M are rigid also in E because R_M is extension
closed. Starting at T proves rigidity of all Tₙ. In particular
|T_(n+1)|≥|Tₙ|+d.

Let U be the union of these finite lists. Every finite subset F of U
gives a rigid direct sum M. In the graph with arrows to all summands
of τΩ, its set N(F) of successors has size |τΩM|. The projective
count just used gives

    |N(F)| + p ≥ |F|.

## The paths

Add p formal targets available to every vertex. Hall's marriage theorem
now gives an injective choice of a successor or formal target for
each vertex of U. In detail, apply the finite theorem to each finite
initial list. The choices at any fixed vertex are finite, so a diagonal
subsequence stabilizes on every finite list and yields the desired
injection. No ordinary successor is injective in E by the translation
bijection. Follow this choice from the i initial injectives. Injectivity
of the choice prevents any repetitions or intersections, since the
starts have no predecessors. At most p paths end at a formal target.
Retain d of the infinite paths.

For an arrow X→Y the inclusion of Y as a summand of τΩX does not
factor through injectives. Hence by dimension shifting and
[relative AR duality](2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md#relative-ar-duality-and-a-heart-object),

    D Ext²_E(X,Y) ≅ D Ext¹_E(ΩX,Y) ≅ Hom̅_E(Y,τΩX) ≠ 0,

where the bar means modulo maps through injectives. This proves the
assertions.

## Both halves of a pair

Take a complete hereditary pair (C,V) over a finite-dimensional algebra.
The counts in V are the reversed counts in C. Both categories and their
opposites admit the indicated realizations. If i>p in C, apply the
theorem to C and to the opposite of V. Each family starts in the core.
The second family has its nonzero degree-two extensions directed back
toward the initial vertices when read in ordinary modules. If i<p,
apply it to the opposite of C and to V, starting at the ambient
projectives and injectives respectively. Exact Ext¹ and Ext² in both
classes agree with ambient Ext by projective resolutions in C and
injective coresolutions in V. No rigidity between the two different
families is assumed.

## Canonical implications

An unequal count in either direction over a field requires an infinite
pairwise rigid family in each half of the pair. Thus absence of such
a family in either half suffices for equality. Growth and the nonzero
Ext² conditions do not rule out these paths in general.
