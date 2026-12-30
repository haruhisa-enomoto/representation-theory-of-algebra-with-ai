# Trim lattices and the finite torsion-observation results

Date: 2026-10-02T21:49:40+09:00
Agent: Codex (Astra, high).
Scope: requested prior-art comparison; no new research campaign or
manuscript change. Explicit translations and the small finite-lattice
checks below are constructing-agent work, not independent audit.

## Exact source and established overlap

The user's recollection identifies Asai--Iyama--Mousavand--Paquette,
arXiv:2506.13602. Version 1 was titled *Brick-splitting Torsion Pairs
and Trim Lattices*. The current v2, dated 27 August 2025, is
*Brick-splitting Torsion Pairs and Left Modularity*.

Primary current version:
https://arxiv.org/html/2506.13602v2

The repository already held this source and discussed it on September 5
and 6 in connection with filtration counts. The present comparison
concerns module evaluation and lattice quotients, a different overlap.

The load-bearing passages in v2 are:
- Theorem 1.1 / Proposition 3.4: a torsion class is left modular iff
  its torsion pair is brick-splitting. This does not require brick
  finiteness. Local TeX lines 280--287, 638--661.
- Theorem 1.7 / Propositions 5.1, 5.2 and Corollary 5.3: for a
  BRICK-FINITE algebra, brick-directedness, left modularity,
  extremality and trimness of tors A are equivalent. Its spine
  consists of brick-splitting torsion classes. Lines 367--375,
  1282--1325.
- Proposition 5.9: for brick-finite A and G the direct sum of ALL
  bricks, T |-> [t_T(G)] bijects tors A with the vertices of N(G),
  and maximal chains with increasing edge paths, preserving
  length. This proposition does NOT assume trimness or brick
  directedness. Lines 1381--1398.
- Theorem 5.11 / Theorem 1.12: brick-directedness is equivalent
  to an indivisible increasing path in N(G). Lines 1418--1424.

The local source is
references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex.

Brick-finite here is equivalent to tau-tilting finite and to tors A
being finite. It is weaker than representation-finite. Trimness is an
additional property of that finite lattice, not a synonym for either
finiteness hypothesis.

## The precise actual-submodule translation

The following is an elementary translation of the established setting,
not a newly claimed theorem of our project and not the literal wording
of Proposition 5.9.

For brick-finite A and G=sum of all bricks,

    tors A -> Sol(G),   T |-> t_T(G)

is an order isomorphism when Sol(G) consists of actual solid submodules
ordered by inclusion. Surjectivity follows from the usual formula
V=t_(T(V))(G) for solid V. If t_T(G) is contained in t_U(G), every
brick summand B lying in T has t_T(B)=B, hence t_U(B)=B and B lies
in U. Torsion classes are determined by their bricks, so T<=U.
The forward order implication is monotonicity of torsion radicals.

Exactly the same argument works for N=M direct-sum G with arbitrary
finite M. Thus the mere existence of a finite completion in the
brick-finite case is already immediate in this familiar framework.
Taking all bricks does not, by itself, give our specified bound that
added bricks have length at most length(M), and generally uses the
identity quotient rather than a smaller adaptive quotient. No novelty
claim for that bounded refinement is made here.

Sol(G) is NOT asserted to be the full submodule lattice, or a sublattice
for ambient submodule sum and intersection. Its lattice operations
come from the torsion-class order. Proposition 5.9 itself is a statement
about K0 classes of torsion parts and polytope vertices; the order
isomorphism for actual submodules above is the justified translation.
One should not replace this order by coordinatewise comparison of
dimension vectors without an additional argument.

## A concrete spine interpretation

For this G and any T, additivity gives

    t_T(G) = direct sum over all bricks B of t_T(B).

Therefore the following conditions are equivalent:

    T is brick-splitting;
    t_T(B) is 0 or B for every brick B;
    the inclusion t_T(G) -> G splits.

For the nontrivial last-to-second implication, a retraction of the
whole inclusion induces a retraction of each component
t_T(B)->B by composing the summand inclusions and projections.
A brick is indecomposable, so its split submodule is 0 or the whole
brick. The other directions are immediate.

Combining with Corollary 5.3, when tors A is trim its spine corresponds
EXACTLY to those solid submodules of G that are direct summands of G.
This supplies the direct conceptual relation to our actual-submodule
language. The direct-summand statement is for G; adding arbitrary
nonbrick M need not preserve it, because brick-splitting does not mean
that the torsion pair splits every module.

The paper's condition orders all bricks without Hom cycles and singles
out torsion pairs which put each brick entirely on one side. Our
finite completion instead allows intermediate torsion parts and Hom
cycles, while arranging a finite two-sided Hom-orthogonal test family.
These are different uses of Hom-orthogonality.

## The cited general fixed-module construction

Proposition 5.9 explicitly credits Aoki--Higashitani--Iyama--Kase--Mizuno,
*Fans and polytopes in tilting theory I: Foundations*,
arXiv:2203.15213v4, Section 5.3, and Fei, *Tropical F-polynomials and
general presentations*, arXiv:1911.10513v6, Section 9.2.

The stronger general fixed-module result in Aoki et al. was checked:
local source/arxiv-source.tex 3345--3365 defines equivalence by equality
of the actual torsion parts of X and defines a GRAPH contraction by
identifying vertices and removing loops. Theorem labelled
normal fan is coarsening, 3371--3389, assumes g-finiteness and identifies
the Newton fan and oriented 1-skeleton with the corresponding fan and
Hasse-quiver contractions.

This does not state that evaluation on every X is a lattice
homomorphism, nor that an arbitrary quotient congruence comes from X.
Those are stronger assertions. Our existing A3 example of seven
solid parts that do not form a lattice illustrates why graph
contraction must not be read as a lattice quotient theorem.

Fei's local source
references/items/arxiv/1911.10513v6/source/tropical-F-general-P-2-15-2023.tex
was checked at the cited Section 9.2, lines 1964--2017, and adjoining
edge-quiver definitions 1853--1871. The statements concern cluster-finite
exchange fans/edge quivers; they do not supply the arbitrary-algebra
finite-completion or all-finite-quotient realization assertion.

Thus the familiar finite all-bricks realization is established prior
art. The remaining candidate scope of Claim 26 is adaptive finite
completion of a prescribed M when the ambient brick set can be infinite,
with actual complete-congruence compatibility and the length bound.
The checked trim/fan statements do not immediately imply that scope.
This is an exact hypothesis comparison, not a publication novelty
certificate.

## Trimness does not characterize realization of a finite quotient

The existing counterexample gives a particularly sharp distinction,
without changing algebra or launching a new example search.

Its realizable nine-element quotient has six join-irreducibles and
six meet-irreducibles, but longest chain length five. It is not
extremal and hence not trim.

Its non-realizable eight-element quotient has five join-irreducibles,
five meet-irreducibles and the maximal chain

    0 < 2 < 18 < 50 < 58 < 63

of length five, using the prior certificate's masks. Each element
of this chain is left modular, as directly checked from the eight
element meet/join tables. Thus it is extremal and left modular:
it IS TRIM. No finite module realizes this particular quotient map,
even at the kernel level, by Claim 27.

So, for finite complete quotients of tors A:

    trimness is neither necessary nor sufficient
    for exact realization by torsion-part evaluation.

This does not contradict Theorem 1.7: that theorem concerns tors A
itself, with A brick-finite, not an arbitrary finite quotient of
an infinite torsion lattice. Our algebra has the Kronecker algebra
A/(x) as a factor, and is brick-infinite. It also has the nonzero
Hom cycle Cx -> B -> Cx between distinct bricks, directly visible
in the saved Hom matrix, so it is not brick-directed.

The claim is about the GIVEN quotient map, not about whether an
abstract trim lattice might have some other module realization.

## Verification and canonical consequence

Program:
experiments/ringel-brick-chain-filtrations/trim_quotient_comparison.py

It reads the prior certificate with pinned SHA-256, computes both
finite lattice tables, all cover counts and longest chain lengths,
and tests the left modular identity for every applicable triple.
No new module calculation is performed.

Output:
data/ringel-brick-chain-filtrations/trim_quotient_comparison.json
SHA-256 58cdc937dff7442879a731d93a08c76c6e8f95bcb3cb63333adf6aa197f8379a.

Update the prior-art boundary to credit the all-bricks realization
and the general graph-contraction framework. Retain Claim 26's
mathematical status without selling its finite-global special case
as new. Strengthen Claim 27 by recording that the obstructed quotient
is trim. This targeted relation check stops here.
