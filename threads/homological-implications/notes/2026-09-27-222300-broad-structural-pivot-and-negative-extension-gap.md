# Broad structural pivot and the negative-extension boundary

Date: 2026-09-27T22:23:00+09:00
Agent: /root

Status: the twenty-first campaign remains active and unresolved. The owner
released the Dₙ curve-family target at about 21:47 JST and requested a broader
structural target. No independent mathematical audit or lead recheck of
subagent proofs was performed. No manuscript was edited.

## Current target

The retained broad target is Gorsky–Nakaoka–Palu Conjecture 5.41: assuming
the universal balanced negative extension theory exists, positive global
dimension n implies E⁻ᵐ=0 for m>2n. It was already recorded as entry 34 of
the ninth-campaign local formal-conjecture pool, from arXiv:2103.12482v1,
`Extensions_in_extriangulated_categories-arXiv.tex:3379–3381`.
The [published version](https://link.springer.com/article/10.1007/s00209-026-04051-2)
retains Conjecture 5.41 and calls the existence assertion Question 5.40.
This is a conditional vanishing conjecture for a class of extriangulated
categories, not a statement about one named algebra family.

The publication adds mixed commutativity in Definition 4.1(3), absent from
the preprint. The published diagram was inspected; it has no minus sign.
Definition 4.12 still omits uniqueness in its printed universality wording.
Our arguments use the intended genuinely terminal interpretation and do not
claim a counterexample from that omission. A future full proof must state
this interpretation and its exact match to the conjecture explicitly.

## Authored results and exact gaps

All arguments below are preserved unchanged in the
[evidence package](../../../results/homological-implications/broad-structural-pivot/README.md),
with author provenance and hashes. Their statuses are constructing-agent
statuses, not independent verification.

- `/root/paper_candidates` constructed a mixed-compatible right Kan extension
  of the nonnegative extension functor whose support is at least −2n.
  The unresolved sufficient step is injectivity of the canonical map from
  the assumed terminal delta-functor to this model. Delta-exactness of the
  model would also suffice but is not proved; taking limits does not supply it.
- `/root/homological_candidates` proved the vanishing bound conditional on a
  compatible unital composition of negative extensions. A tensor detection
  argument then turns a negative element below −2n into two forbidden distinct
  maps to the terminal functor. Construction of that composition remains open.
- `/root/fresh_candidates` refuted the proposed convolution closure step even
  in positive global dimension one. For add(k ⊕ k[1]) inside Db(fd k), the
  terminal nonpositive extension bimodule has one negative k-entry, whereas
  its convolution has two copies. Delta-exactness at k→0→k[1] would require
  k²≅k. This obstructs that construction; it does not refute Conjecture 5.41.
- For the already recorded weakly simple-minded-system conjecture,
  `/root/homological_candidates` proved perfect-field ascent and descent of
  weak detection and generation under algebraic closure, for finite absolute
  stable orthogonal systems. The general passage from detection to finite
  generation by extensions is still missing.
- For AUS-010, the same author proved that repdim A≤3 implies
  repdim(eAe)≤3 over an Artin base. The unrestricted corner inequality remains
  open: higher relative kernels do not inherit the coinduction adjunction
  used in the one-step proof. No novelty claim is made for the partial result.

The current finite and formal routes stop at these precise gaps. The
campaign goal has not been completed or marked paused. Further work should
supply a new exactness/detection mechanism or pivot to another eligible
existing target; rerunning the excluded convolution construction adds no value.

## Selection corrections

The Kinser–Lara dense-orbit/finite-general-representation-type conjecture
remains an eligible broad fallback, but the bounded construction supplied no
counterexample or finite-generation theorem. The new citation graph is
preserved; its sole returned follow-up does not establish the needed general
statement. The elementary-torsion-pair pure-projective conjecture is already
proved in its source for right-noetherian rings, covering the permitted scope.
The Auslander–Reiten-map characterization is already closed in its owning
thread. Neither is a new target.

[The Lapid source correction](2026-09-27-222300-lapid-rigidity-existing-resolution.md) records a full prior resolution
found during this pass. An independently constructed general corner proof is
preserved separately, but neither it nor discovery of the earlier theorem
is counted as a new eligible conjecture resolution in this campaign.

## Canonical implications

The owner-directed broad pivot continues; the DFI target remains deallocated
and open. Gorsky–Nakaoka–Palu Conjecture 5.41 remains open in this campaign.
The retained results have the restricted or conditional scopes stated above.
Lapid Conjecture 4.15 must be excluded from subsequent open-target allocation.

## Data outputs

This checkpoint produced two literature graphs, not algebra computations:

- `data/homological-implications/broad-structural-pivot/lapid-citations.json`
- `data/homological-implications/broad-structural-pivot/kinser-lara-citations.json`

The preceding DFI checkpoint in the same campaign produced
`data/homological-implications/dfi-ladder-reductions/forward-citations.json`
and `data/homological-implications/dfi-ladder-reductions/target-record.json`.
