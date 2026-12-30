# Verification and forbidden patterns for gentle pairwise completion

Date: 2026-09-11T15:45:26+09:00
Agent: /root
Status: verified-computationally over F5; all-rank classification proved/agent

The [proof](../../threads/brick-conjectures/notes/2026-09-11-154526-four-vertex-classification-of-gentle-completion.md)
shows that a tau-tilting finite gentle algebra over any field has pairwise
2-simple minded completion exactly when none of its four-vertex
vertex-deletion quotients is in the forbidden list below. Rank at most
three always passes. The proof includes a general zero-node reduction
and an induction in arbitrary rank.

The explicit list is the `forbidden_four_vertex_presentations` array in
`data/brick-conjectures/gentle-four-vertex-classification.verification.json`.
It contains all 129 forbidden presentations as arrow and relation arrays.
There are four vertices numbered 0 through 3. An arrow [i,j] runs from i
to j; a relation [i,j,k] makes that traversal-order path zero. All unlisted
composable paths of length two survive. Match presentations up to vertex
permutation and simultaneous reversal of all arrows and relations.
The preserved `index` points to the full module, Hom, collection and triple
witness certificate in `data/brick-conjectures/gentle-rank-four-completion.json`.

To apply the structural criterion to a gentle presentation, retain each
four-element vertex set in turn, keep exactly its arrows and zero relations,
and compare with this fixed list. No calculation of modules or torsion
classes of the input algebra is required. The tau-tilting finiteness and
gentleness hypotheses remain part of the theorem.

Run the verification from the repository root:

```text
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_gentle_four_vertex_classification.py
```

Inputs are `data/brick-conjectures/gentle-rank-four-completion.json` and
`data/g-fan-classification/rank-four-finite-gentle-gf5.json`. See the
[original census manifest](gentle-rank-four-completion.md) for the complete
presentation enumeration and QPA provenance, and the
[field-transfer audit](../../threads/brick-conjectures/notes/2026-09-11-143807-field-independent-completion-and-branching.md)
for its all-field interpretation.

All checks passed:

- 278 zero-node reductions: exact brick union, facets at the corresponding
  torsion classes, full collection formula and pairwise-completion equivalence.
- 35 internal doubled-edge incidences in 32 presentations: every case fails.
- 16 endpoint doubled-edge incidences whose leaf is not a zero node: all
  four passing cases have the required zero node at the next internal vertex.
- The complete forbidden list consists of 129 connected presentations;
  all other rank-four presentations pass, including every disconnected one.

Output: `data/brick-conjectures/gentle-four-vertex-classification.verification.json`.
It retains the individual reductions, local incidences, forbidden
presentations and software provenance. This replay used Python 3.12.11
and finite-set operations on saved qpa-rust 0.1.0 data, over GF(5), with
right modules and traversal-order paths. It invokes no new algebra engine.
The field-independent classification in every rank rests on the proof,
not on the finite replay alone.
