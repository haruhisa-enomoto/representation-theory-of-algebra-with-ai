# Minimal representation-directed algebra with infinite orbit-graph Coxeter group

Date: 2026-08-04T09:20:37+09:00
Agent: Claude (Fable 5)
Status: closed (complete strata, engine-verified witness)

## Question

For a representation-directed algebra over an algebraically closed field,
the paper's Bruhat classification uses the Coxeter group W(Delta_A) of the
tau-orbit graph Delta_A of the AR quiver.  W(Delta_A) is infinite exactly
when Delta_A is not a disjoint union of Dynkin graphs.  What is the
smallest number of indecomposable modules for which this happens, and
what are the witnesses?

## Answer

- No algebra with at most 8 indecomposable modules has non-Dynkin
  Delta_A.  (Complete strata N = 1..8, exact counts below.)
- At N = 9 there is exactly one realizable AR quiver with non-Dynkin
  orbit graph: the alternating chain with lengths [1,2,1,2,1,2,1,2,1],
  arrows (i, i+1) for i = 0..7, tau = {2:0, 4:2, 6:4, 8:6}; five
  tau-orbits of sizes (5,1,1,1,1); orbit graph = 4-star = affine D~4.
- It is realized by the Nakayama algebra A = k[1->2->3->4->5]/rad^2
  (right modules), engine-verified.  So 9 is the minimum and the
  witness is unique at that size.

## Method (search)

`experiments/op-invariance/orbit_graph_infinite_minimal.py`: knitting
enumeration of finite acyclic trivially valued translation quivers up to
isomorphism (WL-refined canonical keys), with three sound prunes:

- P1 (must-knit budget): an open vertex u with ell(u) < 1 + sum of
  ell over its current successors can never satisfy the injective
  finishing equation (successor sets only grow, lengths are >= 1), so
  it consumes at least one future vertex.
- P2 (disconnection): a connected component of the orbit graph with no
  live (open) orbit can never reconnect.
- P3 (target reachability, targeted mode only): an all-Dynkin orbit
  graph needs at least one new orbit (two live orbits in one component
  or a live degree-3 orbit) or at least two, to become non-Dynkin.

Realizability oracle: Iyama's ladder criterion, Theorem 4.4
(1-3) iff (3-3) of "The relationship between homological properties
and representation theoretic realization of Artin algebras"
(Trans. AMS 357 (2005), 709-734; arXiv:math/0307392): artinian
truncated ladders die, injective ladder supports cover the quiver, and
Nakayama-pair right ladders terminate in a single nonprojective vertex.
The Igusa-Todorov A-D battery (`it_abcd_battery.py`) ran as an
informational cross-check; the two oracles agreed on every complete
translation quiver encountered (no ORACLE DISAGREEMENT lines).

Soundness controls:

- Census mode (P3 off) reproduces the previously known unpruned
  complete counts 2/4/5 at N = 5/6/7.
- Oracle controls: A2 accepted, fake two-projective mesh rejected,
  Nakayama A3 rad^2 accepted, linear A3 accepted.

## Exact scope

Targeted runs (non-Dynkin candidates only):

- N <= 8: 8428 search nodes, 5 complete quivers, 0 non-Dynkin
  candidates.  `data/op-invariance/orbit_graph_infinite_minimal_n8.json`
- N <= 9: 67736 search nodes, 6 complete quivers, 1 non-Dynkin
  candidate, accepted by Iyama (and IT).
  `data/op-invariance/orbit_graph_infinite_minimal_n9.json`

Census runs (P3 disabled; P1/P2 are target-agnostic):

- N <= 8: 9537 nodes, 9 complete, 0 non-Dynkin.
  `data/op-invariance/orbit_graph_infinite_minimal_n8_census.json`
- N <= 9: 71932 nodes, 12 complete, the same unique candidate.
  `data/op-invariance/orbit_graph_infinite_minimal_n9_census.json`

## Engine verification of the witness

`experiments/op-invariance/a5_rad2_affine_d4_verification.py`
(qpa port, GF(2)); certificate
`data/op-invariance/a5_rad2_affine_d4_verification.json`; 49 checks,
all passed:

- dim A = 9; expected projectives and injectives.
- Knitting by DTr from the five injectives yields exactly 9 pairwise
  nonisomorphic indecomposables (one tau-orbit of the 5 simples, four
  projective-injective singleton orbits); AR-closure holds (almost
  split sequence middles and radicals of projectives stay in the list),
  which closes the census since the AR quiver of a connected
  representation-finite algebra is connected.
- The assembled translation quiver equals the search's unique N = 9
  candidate; orbit graph is the 4-star D~4.
- Hom-dimension matrix is triangular in the chain order:
  representation-directed, and the chain order is a Hom-order.
- omega_A = s_c s_4 s_c s_3 s_c s_2 s_c s_1 s_c (c = center) is
  reduced of length 9 in W(D~4) (positive pairwise distinct root
  sequence, exact integer reflection representation).
- Lower Bruhat interval [e, omega_A] (subword property, exact matrix
  dedup): 162 elements, graded histogram by length
  [1,5,14,26,35,35,26,14,5,1].
- Engine-computed indecomposable quotient relations give
  R_Q(A;q) = 1 + 5q + 14q^2 + 26q^3 + 35q^4 + 35q^5 + 26q^6 + 14q^7
  + 5q^8 + q^9 = (1+q)(1+q+q^2)^4, equal coefficientwise to
  sum_{u <= omega_A} q^(9 - l(u)).

Scope note: the engine run is over GF(2); the subcategory counts for
this Nakayama algebra are field-independent, and the enumeration
concerns trivially valued AR quivers (algebraically closed base) as in
the paper convention.

## Relation to prior thread work

The specimen list in
`threads/op-invariance/notes/2026-07-17-125233-claude-g2-mesh-word-dictionary-and-gamma-reduction.md`
already recorded this algebra with the 162 = spellable-elements count.
New here: minimality (nothing at <= 8) and uniqueness at 9, plus the
full engine certificate.
