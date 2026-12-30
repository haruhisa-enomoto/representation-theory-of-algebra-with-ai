# One D4 tilting chamber and one A3 control

Date: 2026-10-02T18:22:07+09:00
Agent: Codex (Astra, high)
Status: verified-computationally in the stated finite scope

Run from the repository root:

```bash
uv run python experiments/magnitude-module-categories/tilting_magnitude_probe.py
```

Backend: Python 3.12.11; qpa-rust 0.1.0; SymPy 1.14.0. The required QPA preflight
passed in this session. Right modules, row actions, GF(5), exact arithmetic.
Hom bases and Ext dimensions come from the source-faithful QPA binding;
the only matrix inversion is the definition of magnitude.

Inputs: D4 vertices 0,1,2,3, arrows 0->1, 0->2, 0->3; A3 vertices 1,2,3,
arrows 1->2, 2->3; no additional relations. QPA AR knitting exhausts 12 and
6 indecomposables respectively. Dimension vectors are distinct and each
endomorphism space has dimension one. The script checks all 495 four-element
subsets for pairwise Ext vanishing in D4, producing exactly 20 tilting modules.
The A3 input is only the chosen tilting module with vectors
(1,1,1), (0,0,1), (1,0,0).

Output: hereditary D4 magnitude 5; tilted distribution 17 at 5, 3 at 4.
The selected D4 witness has component magnitudes 2 and 1, cross correction
-1 and final magnitude 4. Both that witness and the A3 control omit exactly
one old indecomposable; A3 retains magnitude 3. Assertions check these
values. All matrices, tilting subsets and values are saved.

Local ignored certificate:
`data/magnitude-module-categories/tilting_magnitude_probe.json`.
SHA-256: `c9b225b9ade67d27082a9188ab82a4fd5fb122ab8b6949cccbd31b9458a0f1a1`.

Scope: this verifies one finite-field chamber and one control. It does not
enumerate all derived hearts, prove the conjectural inequality, or perform
a characteristic-zero computation. The heart interpretation uses standard
hereditary tilting theory, detailed in the linked note.

Resolved backend limitations: knitting over the rational field failed with
`InvalidInputError: the entered algebra is not an algebra over a finite field`;
the run uses supported GF(5). Generic `A.hom(x,y).dimension` failed on an empty
nullspace with `InvalidInputError: QPA's generic Hom construction cannot take
this empty matrix nullspace`; the documented `x.hom_basis_to(y)` API handles
zero Hom and is also used by the repository's existing lattice adapter.
No backend changes or handwritten substitute module operations were made.

[Question, derivation and resumable handoff](../../threads/magnitude-module-categories/notes/2026-10-02-182207-hereditary-magnitude-as-a-derived-upper-bound.md).

The follow-up [field-scope justification](../../threads/magnitude-module-categories/notes/2026-10-02-183230-derived-magnitude-formula-check-and-decision.md)
deduces that these same matrices and chamber counts hold over the algebraic
closure of GF(5), using flat Hom/Ext base change, End dimension one and
Gabriel's root count. This does not extend the executed field or prove
characteristic independence.
