# Completion under wide embeddings and the finite gentle rank-four boundary

Date: 2026-09-11T10:29:53+09:00
Agent: /root
Status: proved/agent for the transport theorem; verified-computationally over F5 for the finite census

## Allocation and exact remaining question

Following the two-path resolution, the owner requested another free goal.
The new goal permits arbitrary pivots inside the eligible brick pool and
retains all source, parallel-pool, dedicated-brick and preprojective-specific
exclusions. No token budget was imposed. Claim 29 is already resolved and
cannot count again.

Union allocation 50 selects the separate gentle-algebra question of
Hanson–Igusa, *Pairwise Compatibility for 2-Simple Minded Collections*,
J. Pure Appl. Algebra 225 (2021), no. 6, 106598,
[arXiv:1904.03166v5](https://arxiv.org/abs/1904.03166v5).
The exact local source is
`references/items/arxiv/1904.03166v5/source/Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`.
Lines 1522–1528 ask which tau-tilting finite gentle algebras have pairwise
2-simple minded compatibility when loops and oriented two-cycles are allowed.
The source uses arbitrary fields and finite-dimensional right modules.

A complete answer must give and prove a structural necessary-and-sufficient
condition on the bound quiver throughout this family. A finite rank cutoff,
the source's existing general mutation algorithm, or an equivalent-strength
reformulation does not meet that criterion. The theorem at 1169–1170
already handles quivers without loops or two-cycles. The examples at
1236–1250 show why simply reusing its vertex-degree condition is wrong.

The local source catalog, settled-conjecture registry and relevant thread
claims were checked. The g-fan thread has an exhaustive finite gentle
rank-four presentation catalog, but had not computed this completion
property; its classification is used as an input, not counted again.
The exact-source version and forward-citation audit from the immediately
preceding two-path allocation remain applicable to this same paper.
Focused public searches for the gentle classification with loops/two-cycles
found no matching solution. The checked Kaipel follow-ups retain the old
restricted criterion. Coverage does not certify publication priority.

## Completion is invariant under a wide embedding

**Theorem.** Let A and B be finite-dimensional tau-tilting finite algebras
and let F:mod B→mod A be exact and fully faithful, with extension-closed
essential image. For any semibrick pair X in mod B, write F(X) for its
images with the same shifts. Then X is completable over B if and only
if F(X) is completable over A. Pairwise completability is likewise
preserved and reflected. In particular, if A has the pairwise completion
property, then B has it.

**Proof.** The image of F is wide: fullness and exactness preserve kernels
and cokernels of all morphisms between image objects, and extension
closure is assumed. The functor preserves and reflects Hom spaces,
bricks, semibricks, and first Yoneda extensions. For Ext1 surjectivity,
every extension of two image objects has its middle term in the image;
fullness lifts its maps. Injectivity follows from fullness on equivalences
of extensions. Thus semibrick pairs are also preserved and reflected.

For every brick S in mod B, F identifies Filt_B(S) with Filt_A(FS).
Every approximation used in semibrick-pair mutation therefore corresponds
under F. For an approximation with a module as source this uses full
faithfulness on Hom; for a source T[-1] it uses the natural isomorphism
of first extension groups just established. Minimality is preserved
and reflected, as are the monomorphism/epimorphism tests. The objects
produced by mutation are kernels, cokernels or middle terms of the
corresponding short exact sequences, so they stay in the image and
correspond as well.

Consequently the entire finite sequences of permitted left mutations
of X and F(X) correspond, including the condition that a resulting
pair is an unshifted or shifted semibrick. Hanson–Igusa's mutation
criterion, at source lines 440–474, says exactly that the existence
of such a sequence is equivalent to completability. This proves the
equivalence. Apply it also to the two-object subsets to obtain pairwise
preservation. If all pairs of X complete over B, they complete over A;
the property for A and the equivalence then give completion over B. ∎

The argument does not assume that Db(F) is fully faithful or that it
preserves higher Ext groups. Only Hom, Ext1 and exact operations enter
the mutation criterion. Both ambient tau-tilting-finiteness hypotheses
are retained.

**Corollary.** The pairwise completion property descends to every
vertex-deletion quotient A/AeA of a tau-tilting finite algebra A.
The quotient-module inclusion is exact and fully faithful. An extension
of modules killed by e is again killed by e, since taking the e-component
is exact. Hence its image is extension closed. The quotient is tau-tilting
finite: its bricks form a subset of the finite set of bricks of A, and
the brick criterion for tau-tilting finiteness applies. The theorem proves
the assertion. More generally a failed pair in any wide image is an
obstruction in the ambient algebra.

This does not assert descent under arbitrary quotient algebras, whose
module images need not be extension closed.

## Complete rank-four computation over F5

The [prior finite-gentle catalog](../../g-fan-classification/notes/2026-09-06-094643-finite-gentle-rank-four-classification.md)
contains every four-vertex representation-finite gentle presentation,
up to vertex permutation and opposite: 268 orbits. Loops and two-cycles
are included. Its independently justified signed-string automaton gives
completeness, and its verified QPA certificates contain all indecomposable
modules, Hom(M,tau N) dimensions and the complete support-tau-tilting fans.
The current work reuses those certificates over F5 and computes all new
Hom(M,N) dimensions with QPA. It does not rerun the old AR enumeration.

For a support-tau-tilting pair (T,P), recover Fac(T) by the conditions
Hom(M,tau T)=0 and Hom(P,M)=0. Adjacent fan cones give covering torsion
classes. Label a cover U<T by its unique brick in T intersect U-perp.
The lower-cover labels at a torsion class form the positive semibrick;
the upper-cover labels form the shifted semibrick of its corresponding
2-simple minded collection. These are the source's standard brick-label
and torsion/collection correspondences. All modules in the saved catalog
are string modules, absolutely indecomposable. Over the perfect field F5,
a brick among them has endomorphism dimension one.

The verifier checks uniqueness of every label, four objects in every
collection, and coverage of all signed bricks. It then searches for
cliques in the graph of pairs which occur together in some collection.
A clique not contained in any collection is exactly a pairwise-completable
noncompletable semibrick pair. Positive cases exhaust that clique search;
there is no coverage cap.

| Scope | Pairwise completion | Failure | Total |
|---|---:|---:|---:|
| All presentation orbits | 139 | 129 | 268 |
| Connected presentation orbits | 51 | 129 | 180 |
| Disconnected presentation orbits | 88 | 0 | 88 |
| With a loop or two-cycle | 114 | 107 | 221 |
| Without either | 25 | 22 | 47 |

Every failed case has a three-object witness. The 47 cases in the last
row agree exactly with the source's degree criterion. All components of
rank at most three pass, as expected from the known low-rank theorem.
One failed case was separately reconstructed and compared with its saved
certificate. The [manifest](../../../results/brick-conjectures/gentle-rank-four-completion.md)
records commands, provenance, input dependencies and the output encoding.
These census assertions retain their computed F5 scope; this note does
not transfer them to every field.

Combined with the embedding theorem, each of the 129 failed presentations
is an obstruction for any tau-tilting finite F5-algebra whose module
category contains its module category as a wide image. In particular,
it is forbidden as a vertex-deletion quotient. This gives an obstruction
in all ambient ranks, while the finite list itself has rank four.

## What remains

The full classification is unresolved. The finite data show that the
relations matter as well as the quiver. For example, cases 9 and 10
have the same quiver: a loop at 0, a two-cycle 0↔1, and a tail 1→2→3.
Both kill the loop square and both two-cycle paths. Case 9 fails;
adding the zero relation 1→2→3 yields case 10, which passes. Neither
the number nor position of loops and two-cycles alone gives the answer.

The next structural test is whether further minimal obstructions appear
in larger rank even when every four-vertex deletion quotient passes.
The embedding theorem proves necessity of excluding the known list;
sufficiency is not proved. No general classification or second brick
Brauer–Thrall statement is asserted.

## Canonical implications

Record the wide-embedding theorem and the finite census at their separate
evidence levels. Allocation 50 remains open, and the new free-pivot goal
remains active. Totals are 50 allocations and 35 resolutions, with
16 positive and 19 negative answers. The preceding goal was completed
by Claim 29; this checkpoint does not count another resolution.
