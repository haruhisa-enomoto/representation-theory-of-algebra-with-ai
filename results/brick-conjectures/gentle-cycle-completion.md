# Verification of independent-node gluing and the gentle-cycle criterion

Date: 2026-09-11T15:26:31+09:00
Agent: /root
Status: verified-computationally over F5; general theorems proved/agent

The [proof](../../threads/brick-conjectures/notes/2026-09-11-152631-completion-at-independent-nodes-and-gentle-cycles.md)
extends node gluing to independent sets of shared vertices and classifies
pairwise completion for all tau-tilting finite gentle algebras without
oriented two-cycles. The following replay checks its finite inputs and
structural formulas against the complete saved rank-four catalog.

Run from the repository root:

```text
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_gentle_cycle_completion.py
```

Inputs are `data/brick-conjectures/gentle-rank-four-completion.json` and
`data/g-fan-classification/rank-four-finite-gentle-gf5.json`.
The [original census manifest](gentle-rank-four-completion.md) records
the module, Hom, facet and witness provenance. The replay uses Python
3.12.11 and finite-set operations; the original engine was qpa-rust 0.1.0,
with right modules over GF(5) and paths composed in traversal order.
It makes no new algebra-engine call.

All checks passed:

- Eight two-node cuts: exact matching torsion classes and facet formula.
- 13,917 boundary-face cases: Cartesian product of membership domains
  and recovery of each marginal by intersection of singleton domains.
- 3,178 sink-facet deletions: the completion after deletion occurs at
  the exact torsion-class intersection with the vertex-deletion subcategory.
- All 127 presentations without two-cycles: the criterion agrees with
  the saved completion outcome, with 75 passes and 52 failures. These
  include all 17 cycle presentations without two-cycles.

Output: `data/brick-conjectures/gentle-cycle-completion.verification.json`.
It records the cuts, counts, all 127 criterion cases, conventions and
software provenance. The all-field, arbitrary-rank conclusions depend on
the proof, including the previously established field-transfer theorem;
the replay alone retains its exact finite scope.
