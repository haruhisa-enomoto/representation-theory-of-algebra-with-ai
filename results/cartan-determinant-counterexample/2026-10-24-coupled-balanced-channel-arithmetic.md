# Exact Cartan arithmetic for the shared-root quotient

Date: 2026-10-24T20:18:04+09:00
Agent: /root
Status: `verified-computationally` for one explicit integer matrix and its
stated border identities. Module maps, Hom spaces and basicness are separate
`proved/agent` constructions, without independent audit or owner check.

The [actual graph quotient and Hom border](../../threads/cartan-determinant-counterexample/notes/2026-10-24-201639-identifying-the-two-root-images-preserves-the-negative-cartan-unit.md)
give a source-row 17-by-17 Hom matrix over Q. The new diagonal entry is 25,
the incoming column sums to 646 and the outgoing row to 296. Its total
entry sum is 10064 and its exact determinant is -1.

The program embeds the entire H16 input and the three new border inputs.
It checks rank(H16)=15, its specified left and right nullvectors, the P0
cofactor equal to one, both new pairings equal to one, the two border sums,
the full entry sum and the determinant. This is integer arithmetic only;
no algebra or module operations are implemented.

Reproduce from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/coupled_balanced_channel_arithmetic.py
```

Program: [coupled_balanced_channel_arithmetic.py](../../experiments/cartan-determinant-counterexample/coupled_balanced_channel_arithmetic.py).
Local untracked output: `data/cartan-determinant-counterexample/2026-10-24-coupled-balanced-channel-arithmetic.json`. It contains the complete ordered
matrix, exact invariants and runtime metadata. The program is self-contained;
no earlier local data file is needed.

Run date: 2026-10-24T20:10:46+09:00. Backend: SymPy exact integer matrices, SymPy 1.14.0,
Python 3.12.11. The inputs are deterministic; no search or seed
is involved. One complete run passed all stated checks.

The [separate full-approximation proof](../../threads/cartan-determinant-counterexample/notes/2026-10-24-201639-the-shared-root-quotient-returns-two-coefficient-rows.md)
shows infinite global dimension through a two-copy coefficient-row return.
The scalar calculation does not certify that mathematical proof.
