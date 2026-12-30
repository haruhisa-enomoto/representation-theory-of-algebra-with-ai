# Sharp fourth-degree returns with shortened cyclic bridges

Date: 2026-09-05T11:15:06+09:00
Agent: codex
Status: verified-computationally

For `N=4,5,6`, set `L=N-2` and take the quiver
`x:p->p`, `a:p->q`, `b:q->p` with relations

```text
x^2-ab, x^L a, b x^L, b x^(L-2)a, b x^(L-1)a.
```

The exact checks over `Q` and `GF(5)` give the following results in both
fields:

| N | Algebra dimension | Corner dimension rows | Projective tops in degrees 0,1,2,3,4 |
|---|---|---|---|
| 4 | 9 | `(4,2), (2,1)` | `(1,0), (1,1), (1,0), (0,1), (1,0)` |
| 5 | 13 | `(5,3), (3,2)` | `(1,0), (1,1), (1,0), (0,1), (1,1)` |
| 6 | 17 | `(6,4), (4,3)` | `(1,0), (1,1), (1,0), (0,1), (1,1)` |

The loop has nilpotency index exactly `N`; both bridges have length
exactly `L`. In all six cases the marked self-Ext dimensions are
`1,1,1,0,1` in degrees zero through four. These are sharpness examples
for the finite-return bound, not counterexamples to the Extension
Conjecture.

The [proof note](../../threads/extension-conjecture-proof/notes/2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md)
constructs the family by Morita pairings and gives an exact resolution
prefix for every `N>=4`. It separately proves the third-or-fourth-return
bound for arbitrary cyclic bridges in the stated characteristic-zero
scope. The finite checks do not establish that universal theorem.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_cyclic_bridge_fourth_return.py --output data/extension-conjecture-proof/cyclic-bridge-fourth-return.json
```

- Engine: QPA Rust port through Python bindings; qpa-rust 0.1.0.
- Fields: exact rationals and `GF(5)`.
- Modules: right modules; paths multiply in traversal order.
- Scope: three fixed presentations, two fields, resolution degrees zero
  through four, and the algebra and bridge checks above.
- Machine-readable output: `data/extension-conjecture-proof/cyclic-bridge-fourth-return.json`.
- The verifier asserts every displayed invariant. This is a deterministic
  fixed-family check; no broad search or QPA engine changes were used.
