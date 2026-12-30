# Finite checks of the separating-node completion formula

Date: 2026-09-11T14:54:11+09:00
Agent: /root
Status: verified-computationally over F5

The [analytic proof](../../threads/brick-conjectures/notes/2026-09-11-145411-pairwise-completion-at-separating-nodes.md)
establishes the gluing theorem over every field and in arbitrary rank.
This replay checks its torsion and collection formulas on every applicable
separating-node cut in the existing 268-case gentle rank-four catalog.

Run from the repository root:

```text
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_completion_gluing.py
```

All 36 cuts passed: the original torsion classes are precisely matching
pairs of side torsion classes, and their signed-brick facets agree with
the asserted gluing formula. All 3,178 applicable simple-projective facets
also pass the deletion assertion and its support condition.

Inputs:

- `data/brick-conjectures/gentle-rank-four-completion.json`
- `data/g-fan-classification/rank-four-finite-gentle-gf5.json`

These retain their original QPA provenance, described in the
[completion manifest](gentle-rank-four-completion.md). The replay uses
Python 3.12.11 and finite-set operations on saved Hom data; it invokes
no new algebra engine. The source computations use qpa-rust 0.1.0 via
its Python bindings, right modules over F5, with paths in traversal order.

Output: `data/brick-conjectures/completion-gluing.verification.json`.
It records source and software provenance, the deletion-check count, and
every verified cut by source case, shared vertex, side vertex sets and
number of collections. The general theorem rests on the proof, not on
an extrapolation from this finite scope.
