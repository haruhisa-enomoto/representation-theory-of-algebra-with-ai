# Explicit three-factor obstruction to binary input recognition

Date: 2026-10-10T07:59:03+09:00
Agent: Codex /root
Status: verified-computationally for the displayed matrices over Q and F₂.
The [symbolic proof](../../threads/extension-closed-subcategories/notes/2026-10-10-075903-binary-input-checks-miss-a-three-factor-obstruction.md)
establishes the counterexample over every field and explains its finite-type
scope over algebraically closed fields.

Two inputs R,S₂ have only split self-extensions and indecomposable nonsplit
mixed middles. Nevertheless there are exact sequences 0→S₂→W→R→0 and
0→R→S₁⊕X→W→0. Their middle S₁⊕X has an R,S₂,R filtration, whereas its
summand S₁ has odd vertex-1 dimension and is not filtered by the inputs.

Program: `experiments/extension-closed-subcategories/verify_binary_input_obstruction.py`.
Output: `data/extension-closed-subcategories/binary-input-obstruction.json`.
SHA-256: `8694528d37c662ce6c73df9dc88d0c2ae0889f1e55d540ff7cb982909cb6254d`.

Regenerate and verify from the repository root:

```text
uv run python experiments/extension-closed-subcategories/verify_binary_input_obstruction.py --generate
```

Omit `--generate` to verify the saved certificate without rewriting it.
The program contains the complete deterministic integer matrices, so the
certificate does not depend on the ignored discovery data. It checks both
maps in both sequences, their composites, kernel/cokernel isomorphisms,
the decomposition E≅S₁⊕X, indecomposability, input rigidity, Hom orthogonality
and the parity obstruction. The universal statement about all binary
extensions is proved in the note rather than inferred from these checks.

Backend: source-faithful QPA Rust port, Python package qpa-rust 0.1.0;
the session qpa preflight passed. Right modules, row matrices and
traversal-order paths are used. The algebra has a loop a at 1 and arrows
b:1→2,c:2→1, with relations a²=bc, cb=0; its dimension is 10.
The two exact fields checked are Q and F₂. There is no randomized input,
search bound, alternative module implementation, or independent proof audit.
