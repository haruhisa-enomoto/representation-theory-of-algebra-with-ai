# Deng–Du renewed pass: unresolved twisted imaginary-root case

Constructing agent: `/root/paper_candidates`, 2026-09-28. No independent
audit, canonical edit, computation, or new source acquisition. The target
remains unresolved in this strand.

## Eligibility and inherited boundary

The exact pre-existing record is ninth-campaign
`papers/local-formal-conjectures.json`, entry 158. The source is
Bangming Deng and Jie Du, *Frobenius morphisms and representations of
algebras*, arXiv:math/0307256v1, local
`references/items/arxiv/math-0307256v1/source/arxiv-source.tex:2690–2694`.
This is the formal final conjecture, preprint 10.4 and published 10.5.
No matching exclusion or closure was found in the settled registry or
the HI claim catalog. The earlier same-strand investigation is not a
separate current allocation.

The standing conventions at source 667–673 are k=overline(F_q), q a
prime power, and finite-dimensional left modules. Lines 976–1000 define
admissibility: no arrow joins two vertices in one automorphism orbit.
The conjecture additionally requires Q acyclic. For every positive root
α, it asks for an indecomposable M of dimension α with
p_F(M)=p_σ(α), where F is coefficientwise q-Frobenius followed by σ.

The previous complete handoff is
`../../2026-09-27-twenty-first-campaign/papers/deng-du-focused-handoff.md`.
Its original constant-on-support construction is not rechecked here.
It also records the precise scope of the already fetched Deng–Obul–Pang
2017 support paper: aggregate σ-absolute indecomposable counts do not
fix the original dimension vector and minimal period required here.
Real roots and σ=id are already known and are not new closure targets.
Root owns renewed forward-citation/status screening.

## An elementary additional reduction

Put t=p_σ(α), ρ=σ^t and q'=q^t. Work on the support of α, which is
ρ-stable. If ρ fixes every vertex in that support, the conjecture holds.
Indeed its only possible nontrivial action there permutes parallel
arrows. For each ordered pair of vertices, the arrow vector space with
the semilinear action ρ∘Frob_q' descends to a vector space over F_q' of
the same dimension. The descended tensor/path algebra is therefore a
split path algebra over F_q', with the same arrow multiplicities.
Ordinary finite-field Kac existence gives an absolutely indecomposable
representation of dimension α over F_q'. After scalar extension this
is an indecomposable representation fixed by F^t. Its F-period divides
t, while its dimension-vector period divides every F-period, so it is
exactly t.

This is a standard descent reduction, not a full new proof of the target.
It isolates the remaining issue to automorphisms genuinely permuting
equal-dimensional support vertices. Merely permuting arrows cannot
supply a counterexample.

## New stability approach and its precise boundary

A distinct possibility is to find an invariant stability weight for a
σ-invariant Schur root such that semistability equals stability. The
resulting nonempty quiver moduli would be smooth projective and
geometrically unirational. Suitable finite-field rational-point
theorems, together with vanishing of the finite-field Brauer group,
could then provide a descended indecomposable.

This is a proposed route only: no supporting theorem chain or complete
general argument was certified in this pass. More decisively, invariant
weights cannot avoid all walls in general. If a proper subdimension
vector has, on every vertex orbit, an orbit-sum proportional to that
of α, its wall contains the entire invariant weight space. Free vertex
actions already permit this phenomenon. A rational point of the
projective semistable moduli might therefore be represented only by a
polystable decomposable object. Smooth-projective rational-point
arguments do not establish a point in the stable open locus.

The earlier Lang gap remains: Lang can rationalize an already invariant
indecomposable orbit, but cannot produce that orbit. Ordinary Kac
positivity does not automatically give the needed fixed-cover-dimension
twisted count. A focused supporting search located ordinary Kac and
species-count results, not such a positivity theorem. No finite-field
counterexample or complete new construction emerged.
