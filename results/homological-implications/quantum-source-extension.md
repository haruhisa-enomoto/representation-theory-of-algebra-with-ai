# Quantum source-extension verification

Date: 2026-09-11T11:50:44+09:00
Agent: /root

Command:

```text
uv run python experiments/homological-implications/quantum_source_extension.py
```

Result: passed. Rust QPA Python binding (`qpa-rust` 0.1.0), Q, right
modules, row action matrices, traversal-order paths. The algebra has dimension
12. Four minimal left add(A⊕DA) approximation cokernels match the stored
module matrices. The third projective approximation has kernel e_3A.
The fourth relative cokernel is N(3/2); the symbolic recurrence is
r↦2r+1/2. Regular Ext vanishes for X in degrees 1–12, while DA has
nonzero regular Ext in degrees two and three.

Input: `data/homological-implications/quantum-source-extension.json`.
Output: `data/homological-implications/quantum-source-extension-verification.json`.

The [proof](../../threads/homological-implications/notes/2026-09-11-115044-quantum-source-extension-and-infinite-relative-coresolutions.md) establishes all-degree regular
orthogonality and an infinite proper relative coresolution. The finite
computation does not establish those infinite assertions by itself.
