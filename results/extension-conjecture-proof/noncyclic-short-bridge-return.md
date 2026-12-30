# Noncyclic short bridges satisfying the radical-action criterion

Date: 2026-09-05T11:35:11+09:00
Agent: codex
Status: verified-computationally

For each `ell=1,2`, take the quiver
`x:p->p`, `a:p->q`, `b:q->p`, `c:p->r`, `d:r->q` and relations

```text
x^2-ab, x^3a, bx^3, bxa, bx^2a, x^ell c, cd, db.
```

The exact checks over `Q`, `GF(2)`, and `GF(5)` verify the following:

- Algebra dimension `15+2ell` and corner dimension rows
  `(5,3,ell), (3,2,ell), (0,1,1)`.
- Loop nilpotency index five.
- Bridges `U=R_3 a direct-sum R_ell c` and `V=bR_3`, where
  `R_i=k[x]/(x^i)`. Thus `U` is not cyclic over `R_5`, and both bridges
  are annihilated by the cube of the loop.
- `U rad(Gamma) subset x^2U` and `rad(Gamma)V subset Vx^2`.
- Projective top vectors in degrees zero through four
  `(1,0,0), (1,1,1), (1,1,1), (1,2,0), (2,3,1)`.
- Marked self-Ext dimensions `1,1,1,1,2` in those degrees.

The [proof note](../../threads/extension-conjecture-proof/notes/2026-09-05-113511-short-bridges-with-second-layer-radical-actions.md)
identifies bases for both bridges and the complementary radical. The
verifier checks their products using QPA algebra operations. These are
examples in the theorem's noncyclic scope, including a length-one extra
component; they are not counterexamples to the Extension Conjecture.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_noncyclic_short_bridge_return.py --output data/extension-conjecture-proof/noncyclic-short-bridge-return.json
```

- Engine: QPA Rust port through Python bindings; qpa-rust 0.1.0.
- Exact fields: `Q`, `GF(2)`, and `GF(5)`.
- Modules: right modules; paths multiply in traversal order.
- Scope: two fixed presentations in three fields, with the listed bridge
  and algebra checks and minimal-resolution prefix through degree four.
- Machine-readable output: `data/extension-conjecture-proof/noncyclic-short-bridge-return.json`.

All displayed invariants are asserted by the verifier. The proof of the
general finite-return theorem is separate from these six finite checks.
