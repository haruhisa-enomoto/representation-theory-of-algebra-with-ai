Date: 2026-07-11 23:09 JST
Agent: codex
Type: computation

# Targeted legal singleton-rejection hunt

## Mandate and test

The campaign sought a legal singleton-rejection pair

\[
   \operatorname{rad}P\simeq I/\operatorname{soc}I
\]

whose two rooted closure filters have different cardinality (or, more
strongly, different rank polynomial).  By the inverse-rejection recurrence,
such a rooted defect would force a weak-OP defect in the rejection algebra or
in its one-point inverse insertion.  The search therefore compared

\[
 \Phi_Q(B,P)=\sum_{\substack{\mathcal T\in L_Q(B)\\P\in\mathcal T}}
 q^{|\mathcal T|},\qquad
 \Phi_S(B,I)=\sum_{\substack{\mathcal F\in L_S(B)\\I\in\mathcal F}}
 q^{|\mathcal F|}.
\]

The paired, rerunnable record is:

- script: `experiments/op-invariance/legal_rejection_targeted_hunt.py`;
- certificate: `data/op-invariance/legal_rejection_targeted_hunt.json`;
- summary: `results/op-invariance/legal_rejection_targeted_hunt.md`;
- command: `bash tools/uv-run python experiments/op-invariance/legal_rejection_targeted_hunt.py`.

QPA conventions are right modules over `GF(2)`, paths left-to-right, quotient
closure from spans of all Hom images, and submodule closure from joint kernels.
Every marked QPA root was first certified legal by an explicit QPA isomorphism
test.  The JSON retains every presentation and every coefficient array.

## Zero-heart pairs are not a first-defect mechanism

If the common heart is zero, then `rad P=0=I/soc I`: `P` is simple projective
and `I` is simple injective.  A surjection onto `P` splits and an embedding of
`I` splits.  Consequently `P` is a free toggle in the quotient-closed lattice
and `I` is a free toggle in the submodule-closed lattice.  Thus

\[
 \Phi_Q(B,P)=\frac{q}{1+q}R_Q(B),\qquad
 \Phi_S(B,I)=\frac{q}{1+q}R_S(B).
\]

In particular a zero-heart pair cannot be the first rooted defect over an
OP-positive base.  This justifies restricting the computational hunt to
nonzero-heart mechanisms.

## Exact durable scope

The certificate contains **137 legal pairs**, split as follows.

1. **Exposed-path Dynkin monomial quotients: 119 pairs.**  There are 12 cases
   of type `D5`, 28 of `D6`, 24 of `E6`, and 55 of `E7`.  For each pair of
   arms the generator takes one representative modulo global reversal, all
   orientations of the third arm, and all canonical optional monomial ideals
   compatible with the surviving projective-injective path; it then kills
   that path and verifies legality.  These are quotients of hereditary Dynkin
   algebras, hence representation-finite over every field.  The computation
   itself is over `GF(2)`.  The rejection algebras have 10--41
   indecomposables and rooted totals 72--51,840.

2. **Four selected chiral/binomial mesh algebras: 8 pairs.**
   `Aus(k(1->2<-3))` has 18 indecomposables and two roots of total 1,764; its
   one-sided extra cut has 17 indecomposables and totals 840, 1,344, 1,344;
   the unequal flagged commutative diamond has 36 indecomposables and total
   97,920; and `Aus(kA4/(ab))` has 23 indecomposables and totals 20,160 and
   13,440.  These cases exercise binomial mesh relations and genuine
   multi-source/direct-sum generation rather than string-only closure.

3. **All four projective-injective socle rejections of `Aus(kA4)`: 4 pairs.**
   Each rejection algebra has 55 indecomposables.  The two outer roots have
   core size 3 and rooted total 26,358,600; the two inner roots have core size
   8 and rooted total 8,448,000.  These are the largest exact filters in the
   package and are non-string controls.

4. **All six edge rejections of a chiral Brauer spider: 6 pairs.**  The planar
   tree has arms of lengths 1, 2, 3; its opposite reverses the central cyclic
   order.  Each rejection has 41 indecomposables.  The six totals, by edge,
   are 191,521 (`a`), 91,694 (`b1`), 231,176 (`b2`), 79,871 (`d1`), 119,834
   (`d2`), and 258,357 (`d3`).  Each cyclic order has 36 string modules and
   378,000 closed string states.  The computation uses the multiplicity-one
   string-and-hook model.  For a nondeleted projective flag `x_f`, the Horn
   rule `x_f => H_f` makes it selectable exactly when its hook is present;
   hence one augmented profile computes
   \(\sum_C q^{|C|}(1+q)^{\#\{f:H_f\in C\}}\) exactly.

These scopes are structurally distinct: monomial Dynkin quotients with a
guaranteed representation-finite ambient class, asymmetric binomial meshes,
large Auslander closure systems, and a chiral selfinjective-origin string
family.  They were selected for mechanisms, not as a random presentation
census.

## Outcome and limits

All **137/137** rooted totals agree, and all **137/137 full coefficient
profiles agree**.  There is therefore no counterexample in the exact durable
scope.

An auxiliary reanalysis of the pre-reset gentle census is not counted in the
137-pair certificate: among 349 legacy presentations, a dimension-vector
prefilter retained 127 candidates, and exact QPA testing found 45 nonzero-heart
legal pairs (through 44 indecomposables), again with no rooted total or profile
mismatch.  It is reported only as auxiliary evidence because the old census
inputs are not part of this curated paired run.

This is negative evidence, not a proof of OP or weak OP for all
representation-finite algebras.  It does, however, close several tempting
first-counterexample mechanisms: zero hearts formally, all selected exposed
Dynkin paths exhaustively within the stated construction, and the chosen
chiral mesh/Auslander/Brauer stress tests computationally.

## Proposed ledger changes

- If the owner records this campaign progress, add the zero-heart free-toggle
  formula as `proved/agent` and record the exact 137-pair no-mismatch scope as
  `verified-computationally`.
- Do not change the status of OP or weak OP for the full representation-finite
  class.
