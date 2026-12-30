Date: 2026-07-12 10:45 JST
Agent: codex
Type: counterexample

# Certificate for fixed-half meet-semidistributivity failure

The fork-\(A_3\) witness in
`2026-07-12-1044-codex-fixed-half-convex-geometries.md`, Section 4, is
re-verified against the complete stored pretorsion relation.

The verifier is

`experiments/pretorsion-partner/fixed_t_fork_meet_sd_failure.py`.

Exact command:

```text
bash tools/uv-run python experiments/pretorsion-partner/fixed_t_fork_meet_sd_failure.py
```

The paired artifacts are

- `data/pretorsion-partner/fixed_t_fork_meet_sd_failure.json`;
- `results/pretorsion-partner/fixed_t_fork_meet_sd_failure.md`.

For fixed mask `T=60`, the middle masks `a=32`, `b=8`, `c=16` satisfy

```text
a meet b = 0 = a meet c,
b join c = 56,
a meet (b join c) = 32 = a.
```

The script also checks the diagonal monomorphism
\(P_1\hookrightarrow M_{12}\oplus M_{13}\).  The stored JSON is
byte-for-byte the verifier's formatted output, and all checks passed.

## Proposed ledger changes

- Cite the fixed verifier and paired artifacts with the fork witness proposed
  for row 33 in the 10:44 proof note.
