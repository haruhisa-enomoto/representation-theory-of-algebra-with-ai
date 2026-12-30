# Strongly connected reduction for the tau-Hochschild questions

Date: 2026-09-06T16:45:08+09:00
Agent: codex
Status: proved/agent for the reduction and positive class; the selected
universal tau-Happel question remains open.

## Scope and statements

Let A=kQ/I be a finite-dimensional split basic algebra over a field k,
with I admissible, and let C range over the strongly connected components
of Q. Put e_C=sum_{v in C} e_v and A_C=e_C A e_C. Modules are finite-dimensional;
Tor below has a right simple as its first argument and a left simple as
its second. Write S_x^r and S_y^l for these simples at vertices x,y.

The following assertions hold.

1. For x,y in C, Tor_n^A(S_x^r,S_y^l) is isomorphic to
   Tor_n^{A_C}(S_x^r,S_y^l) in every degree.
2. A has finite global dimension if and only if every A_C does.
   If there are s components and d_C=gldim A_C is finite for each, then
   gldim A <= sum_C d_C+s-1 (for nonzero A).
3. If each A_C has positive answers to the tau-Happel and tau-Han questions,
   then A has positive answers to both. The same assertion holds separately
   for either question. A counterexample therefore has a strongly connected
   corner that is itself a counterexample.
4. Both questions have positive answers for A if, within each C, every
   Peirce component e_y A_C e_x is nonzero. In particular this holds whenever
   every strongly connected component has at most two vertices.

Here a positive answer means that infinite global dimension forces
nonvanishing in arbitrarily high degrees of the indicated tau-Hochschild
(co)homology. The selected campaign scope is k=C, but the proof works over
any split field. These are proper-class results, not a universal resolution.

## Proof of the convex-corner Tor statement

Let E=sum_v k e_v and J=rad A. Tensor the normalized E-relative bar
resolution with the two simples. Its degree-n term at (x,y) is the
(x,y) component of J tensor_E ... tensor_E J, with n factors. The
differential multiplies adjacent radical factors; the two outside action
terms vanish on the simples.

Each summand is indexed by a sequence of vertices, with every successive
radical Peirce component nonzero. Each nonzero factor is represented by a
linear combination of positive-length paths in Q. Thus a summand with both
endpoints in C can use no vertex outside C: leaving C and returning would
make that vertex strongly connected to C. Consequently the entire component
of this bar complex lies inside C and is precisely the corresponding bar
complex for A_C. Also rad A_C=e_C J e_C. The complexes, not merely their
dimensions, agree. Taking homology gives assertion 1.

This argument relies on strong connectedness (hence convexity). It does not
assert Tor preservation under arbitrary idempotent corners.

## Global dimension and triangular gluing

Finite global dimension of A implies that of A_C by assertion 1 and the
simple-module Tor criterion. Conversely order the components topologically
and remove a sink component. In this ordering A has triangular form

    [ R  M ]
    [ 0  S ],

where S is the sink corner and R comprises the remaining components.
Assume gldim R=r and gldim S=s are finite. A right A-module is a triple
(X,Y,f:X tensor_R M -> Y). The module (0,Y) has A-projective dimension
at most s because projectives of the sink corner are projective over A.
For a projective right R-module P there is an exact sequence

    0 -> (0,P tensor_R M) -> (P,P tensor_R M,id) -> (P,0) -> 0.

The middle term is A-projective, so pd_A(P,0)<=s+1. Applying the exact
functor X -> (X,0) to an R-projective resolution gives
pd_A(X,0)<=r+s+1. Finally the exact sequence

    0 -> (0,Y) -> (X,Y,f) -> (X,0) -> 0

gives gldim A<=r+s+1. Induction gives assertion 2 and its numerical bound.

## Transport of the tau-Hochschild witnesses

Cibils--Lanzilotta--Marcos--Solotar identify infinite tau-Hochschild
cohomology with the existence of vertices y,x satisfying

    e_y A e_x != 0,
    Tor_*^A(S_y^r,S_x^l) is nonzero in arbitrarily high degrees.

For homology the second condition instead uses
Tor_*^A(S_x^r,S_y^l). These are the infinite co+ and + global-dimension
conditions, respectively. We use only their eventual-vanishing equivalence,
not a sharp threshold in degree.

An infinite-global-dimension A has an infinite-global-dimension corner A_C
by assertion 2. A witness for either condition in that corner remains a
witness in A: the Peirce component is the same, and assertion 1 identifies
the Tor groups. This proves assertion 3, including the counterexample
reduction by contraposition.

If every Peirce component inside C is nonzero, any infinite Tor pair in
A_C is a witness for both conditions. Such an infinite pair exists by
infinite global dimension and finiteness of the vertex set. This proves
assertion 4. A singleton component is local. A strongly connected component
with two vertices has an arrow in each direction (loops do not connect the
two vertices); admissibility ensures these arrows survive in A. All four
Peirce components are therefore nonzero. This covers arbitrary loops and
relations and an arbitrary number of components.

## Source and allocation audit

The source is Claude Cibils, Marcelo Lanzilotta, Eduardo N. Marcos, and
Andrea Solotar, Happel's question, Han's conjecture and tau-Hochschild
(co)homology, arXiv:2509.05135v2. Local source:
references/items/arxiv/2509.05135v2/source/CLMS_tau_Happel_Han_052026.tex.
Definitions occur at lines 299--325 and 952--965; the Tor/Peirce criteria
at lines 993--1023; the all-Peirce-nonzero observation at lines 1159--1170;
and the explicit open converse at lines 1211--1237. The new argument here
is the convex-component transport and triangular gluing, applied to the
source's criterion. This is not a novelty claim.

The selected target is the tau-Happel question, recorded as tauHC in
Claim 48. It is an explicit paper question, not a formally numbered
Conjecture; the union mandate authorizes questions. Its complex-field
scope is unrestricted in algebra class. The homology consequence is an
additional result of the same proof.

The local catalog was checked before discovery. On 2026-09-06T16:45:08+09:00, the public
arXiv history still ended at v2 (17 June 2026). The command
uv run python tools/reference_citations.py 2509.05135 --json was incomplete:
Semantic Scholar returned HTTP 429; OpenAlex did not exactly match the
catalog's tau spelling against the TeX title. Focused public searches
identified no eligible matching universal resolution. Excluded-author
sources were not used. The separate owner-parked explicit calculation on
the Kong--Liu--Shen algebra was not resumed.

## Remaining obstruction and checkpoint

The universal target remains open. A counterexample must have a strongly
connected corner with at least three vertices and at least one zero Peirce
component. The source also excludes corners whose Yoneda algebra has an
infinite-dimensional finitely generated graded subalgebra; in particular,
its Koszul positive class cannot supply a counterexample.

The failed extension of this route is specific: strong connectedness supplies
paths in the quiver, but admissible relations can annihilate every path for
a selected endpoint pair. Nor does an infinite Tor pair for a monomial
initial algebra certify nonvanishing after deformation. The present argument
has no control tying a surviving infinite Tor pair to a nonzero Peirce
component once this occurs. That is the unproved step, not an omitted finite
calculation. An unstructured search among the already positive local,
two-vertex, radical-square-zero, or Koszul classes would not advance it.

The authoring-agent audit checked the normalized bar component, corner
radicals, module side, sink-triangular projective construction, Tor endpoint
orders, and the distinction between a fixed-algebra implication and universal
reduction. No algebra computation or data output was produced. The strict claim-catalog
audit still fails on legacy metadata and size guards in older entries; its
diagnostics were compared with HEAD and are identical, with none introduced
by Claim 70. Whitespace checks pass.

## Canonical implications

Record the reduction and positive class as a claim and update the union
checkpoint. The twelfth target has not been resolved and the resolved
campaign count remains eleven. The earlier short JHP example record remains
paper-conjecture-resolutions Claim 39; no new thread or manuscript is created.
