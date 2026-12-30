# Verification of the gentle branching obstruction

Date: 2026-09-11T14:38:07+09:00
Agent: /root
Status: verified-computationally over F5; all-field consequence proved/agent

The [proof](../../threads/brick-conjectures/notes/2026-09-11-143807-field-independent-completion-and-branching.md)
transfers the completion complex of a representation-finite string algebra
between fields and uses the eighty branching four-vertex presentations to
exclude branching in arbitrary-rank gentle algebras with pairwise completion.

Run from the repository root:

```text
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_gentle_completion_branching.py
```

The replay reconstructs all torsion classes and signed-brick facets from
Hom vanishing and compares them with the original fan-based reconstruction
in every one of the 268 cases. It then verifies a triple witness and each
pair's completion in every branching case. The run completed in 2.81 seconds
with Python 3.12.11. It invokes no new algebra engine; the input uses QPA's
Python bindings, distribution qpa-rust 0.1.0, right modules over F5, with
paths composed in traversal order.

Input: `data/brick-conjectures/gentle-rank-four-completion.json`, with the
complete presentation, module and QPA provenance in its
[original manifest](gentle-rank-four-completion.md).

Output: `data/brick-conjectures/gentle-completion-branching.verification.json`.
It records the input and software provenance, degree counts, all eighty
branching presentations, their signed module indices, and a facet index
completing each pair. Signed indices use the original input convention:
i<N is module i, and i>=N is module i-N shifted by one. A facet index refers
to that case's original `facets` list. All 268 reconstructions agreed.

The full classification remains open. In particular, forty-nine rank-four
presentations fail despite having maximum degree two in the simple
undirected graph.
