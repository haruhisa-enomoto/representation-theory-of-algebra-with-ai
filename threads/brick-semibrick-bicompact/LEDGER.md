# Brick-finiteness and finite semibricks

Status: paused (resolution campaign paused by owner 2026-12-29); E-finite paper published as [`hexagon:2611.01059v1`](https://hexagonmath.org/2611.01059v1)
Last updated: 2026-12-29T20:17:43+09:00 by OpenAI Codex
Claim catalog: [Results by subject](CLAIMS.md)
Research routes: [Remaining obstructions](ACTIVE.md)
Peer coordination: Shared sessions

**Open.** If every semibrick of finite-dimensional A-modules is finite,
must A have only finitely many bricks up to isomorphism? This holds in
[rank at most two over any field](CLAIMS.md#1-rank-two-and-purely-transcendental-extension). The general problem remains
open even in rank three over ℂ.

## Scope and owner direction

The December 29 direction
pauses the campaign. Its target is the full implication over a field
of choice. The owner excludes a succession of bounded-rank or bounded-Loewy-length
cases. The [network mandate](NETWORK-CAMPAIGN-2026-11-10.md) and
December 21–22 direction
also cover the structure of bricks, wide subcategories, torsion classes
and infinite modules. The [brick overview](../brick-conjectures/STATUS.md)
tracks related conjectures and sources.

Owner direction (2026-11-22, on applications to the preprint): “Instead, I want to shift about possible other applications or further equivalence to other conditions for
  E-finiteness. So could you pivot and explore freely?”

Interpretation (agent): applications and characterizations of E-finiteness
are in scope independently of the open implication.

## Conventions

A is a finite-dimensional algebra over a field k. Rank n counts its simple
module types. A brick has division endomorphism ring. Distinct members of
a semibrick have zero Hom in both directions. Modules are finite-dimensional
unless specified. An infinite semibrick in the question has infinitely many
members. A generic brick has infinite k-dimension and finite dimension over
its endomorphism ring.

A is E-finite when its two-term silting fan covers every integral weight.
Brick-finiteness is equivalent to τ-tilting finiteness. The results below
are proved/agent unless the [catalog](CLAIMS.md) specifies another status.
The catalog links the proofs and records which arguments received audits.

## Current theory map

### Equivalent formulations

For each A over any field, each of the following characterizes
[E-finiteness](CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).

- Every semibrick is finite.
- The ordinary simples form the unique n-element semibrick.
- Every wide subcategory is functorially finite, equivalently every
  wide inclusion induces an injection on K₀.
- Hom(X,Y)≠0 whenever the composition classes satisfy [X]=[Y]≠0.
- There is no generic brick.

Thus Enomoto's implication is equivalent to Démonet's. A counterexample
would have infinitely many bricks but no infinite semibrick. Over an
infinite field each composition class would contain only finitely many
bricks. Over a finite field [ordinary length does not distinguish the
two cases](CLAIMS.md#21-ordinary-length-in-the-second-tau-brauer-thrall-conjecture-over-finite-fields). The [stable-family test](CLAIMS.md#22-stable-families-at-fixed-endolength) uses endolength over
every field.

### Where finiteness is missing

| Test | What E-finiteness gives | What would imply brick-finiteness |
| --- | --- | --- |
| [Chambers](CLAIMS.md#6-finite-coverage-of-every-rational-plane) | Each rational plane has a finite cover. | A uniform bound on the degree-one Hom dimensions in both directions between integral neighbors along a lattice basis. |
| [Stable slopes](CLAIMS.md#41-accumulation-of-stable-slopes) | For fixed positive rational length, each rational numerator gives finitely many slopes. | A uniform bound on their number as the numerator varies. |
| [Directed unions](CLAIMS.md#106-a-generic-brick-or-independent-embeddings-at-a-maximal-class) | In a hypothetical counterexample the maximal unions at a maximal non-functorially finite class fall on the independent-embedding side. | Proving that some such class has a generic brick would contradict E-finiteness. |

The [tensor nilpotence index](CLAIMS.md#42-the-minimum-tensor-nilpotence-index) gives the slope count. Over ℂ the
[elliptic construction](CLAIMS.md#89-elliptic-realization-and-the-tensor-minimum-at-multiplicity-one) realizes every slope for a given weight
on one curve and attains the minimum without amplifying the class.
The bound can still depend on the weight. The catalog separates
[known cases](CLAIMS.md#positive-cases-and-reductions-of-the-algebra)
from [restrictions on counterexamples](CLAIMS.md#homological-restrictions-on-a-counterexample).

### Structure forced by a counterexample

Over an algebraically closed field, [Claim 71](CLAIMS.md#71-the-equal-class-test-in-a-lower-torsion-interval) reduces the problem
to a minimum-rank pair (B,K) with infinitely many bricks in K.
Here K={}^⊥N for a finite module N. The equal-class Hom test holds
with source in K. **Global E-finiteness of B is unknown.**

Take a non-functorially finite torsion class t inside K, put f=t^⊥,
and choose a strict separator θ, positive on nonzero t and negative
on nonzero f. A positive label is a nonzero object of t with every
proper submodule in f. The negative definition is dual. Their absolute
weights tend to zero as their dimensions grow.

- The [simple target](CLAIMS.md#150-a-simple-epimorphic-target-from-operators-on-long-labels) is an injective ring epimorphism B→F
  to an infinite-dimensional simple locally finite algebra. It induces
  an isomorphism on projective K₀. Its finite stages act on both tails
  of labels. The [interval limit R](CLAIMS.md#147-the-interval-limit-and-the-dichotomy-for-its-simples) has a separate dichotomy.
- [Finite-stage estimates](CLAIMS.md#164-quantitative-transfer-near-the-separator) exclude approximation of the ray
  by integral g with ‖g−sθ‖=O(1/s) along s→∞. General simultaneous
  approximation gives a weaker rate in higher rank.
- [First extensions](CLAIMS.md#176-killing-first-extensions-from-every-module-at-late-stages) from all modules over sufficiently late stages
  can be killed by one proper embedding of a fixed negative label into
  another. When a label loses its action, [the maps between its
  quotients](CLAIMS.md#179-tensor-rank-and-maps-between-quotients-at-an-elementary-loss) explain why a family over an auxiliary algebra
  need not give an infinite semibrick over B.
- After duality and a [change of model](CLAIMS.md#188-a-minimum-model-maximal-at-its-only-negative-row), one can assume there is
  a single negative vertex. A [single subspace at a positive vertex](CLAIMS.md#189-a-single-varying-subspace-controls-compatibility)
  then controls compatibility of nearby presentations. The open orbit for
  each weight leaves the comparison of different weights unresolved.

### Other consequences and applications

| Subject | Entry points |
| --- | --- |
| Bricks of infinite dimension | [Maximal directed unions](CLAIMS.md#105-every-brick-infinite-algebra-has-an-infinite-brick-which-is-a-union-of-finite-bricks), [large semibricks](CLAIMS.md#103-maximum-semibricks-in-every-infinite-dimension-over-arbitrary-fields), [the curve and Prüfer criteria](CLAIMS.md#104-a-curve-of-semibricks-and-a-prüfer-criterion-over-arbitrary-fields) |
| Torsion lattices | [Maximal intervals](CLAIMS.md#109-interpolation-by-a-functorially-finite-torsion-class), [canonical semibricks](CLAIMS.md#113-canonical-joins-and-meets-by-semibricks-with-infinite-members), [continuous finite quotients](CLAIMS.md#119-automatic-continuity-of-all-finite-quotients-of-the-torsion-lattice) |
| Wide subcategories | [Rank-two tests](CLAIMS.md#121-e-infinitude-inside-two-simple-categories), [shellability and spheres](CLAIMS.md#140-cl-shellability-and-the-spheres-indexed-by-sincere-semibricks), [brick polytopes](CLAIMS.md#143-indecomposable-polytopes-of-bricks-and-a-characterization-of-e-finiteness) |
| Large hearts | [Simple shifts](CLAIMS.md#101-simple-objects-in-large-tilted-hearts-characterize-e-finiteness), [least definable categories](CLAIMS.md#129-a-least-definable-category-for-both-lists-of-finite-modules), [Gabriel filtration](CLAIMS.md#135-the-gabriel-filtration-of-every-large-tilted-heart) |
| Geometry and asymptotics | [Real E-pairing](CLAIMS.md#84-the-real-e-pairing), [density and E-tameness](CLAIMS.md#85-density-of-the-silting-fan-implies-e-tameness), [moving extension tests](CLAIMS.md#98-subquadratic-moving-first-extensions-for-all-pairs-over-all-fields), [unit groups](CLAIMS.md#90-restriction-from-the-general-linear-groups-of-a-semibrick) |

Related work lives in [representation theory at infinity](../representation-at-infinity/LEDGER.md),
[large torsion fibers](../large-torsion-fibers/LEDGER.md),
[Asai and bicompact pairs](../asai-bicompact/LEDGER.md) and
[the counterexample thread](../demonet-counterexample/LEDGER.md).

## Current opportunities

The [paused route map](ACTIVE.md) records gaps concerning
uniformity in the weight, simultaneous control of the stages of F,
and compatibility between different subspace configurations.
The alternative through [generic bricks at maximal classes](CLAIMS.md#107-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve)
requires ruling out the independent embeddings in Claim 106.
