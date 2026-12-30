# Cartan support boundary: finite QPA verification

Date: 2026-09-06T17:12:25+09:00
Agent: codex
Status: verified-computationally at the exact scope below.

One bound-quiver presentation was checked over Q and F_2 using right
modules and left-to-right path multiplication. The vertices are a,b,c;
the arrows are x:a->c, y:c->a, z:b->c, w:c->b. Relations are xw=0,
yxyx=wzwz, and every length-five path equals zero. Both runs are exact
and deterministic; there is no random seed or search bound.

From repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/tau-hochschild/verify_cartan_support_boundary.py --output data/tau-hochschild/cartan-support-boundary.json
```

Backend: source-faithful QPA Rust port via its Python bindings,
qpa-rust 0.1.0; Python 3.12.11. Preflight passed before this session's
QPA work. The successful data run began at 2026-09-06T17:11:01+09:00.

Expected invariants in both fields:

- Algebra dimension: 24.
- Cartan rows: `[3,0,2]`, `[3,3,3]`, `[3,2,5]`.
- Dimension vectors of Omega^n(S_a), n=0,1,2,3:
  `[1,0,0]`, `[2,0,2]`, `[1,2,3]`, `[2,1,0]`.
- Top dimension vectors in the same degrees:
  `[1,0,0]`, `[0,0,1]`, `[0,1,0]`, `[2,1,0]`.
- Omega^3(S_a) has zero action for all four arrows and radical series
  `[[2,1,0]]`; it is exactly `2 S_a direct-sum S_b`.
- The stable cohomology support set is `{(a,b)}` and the stable homology
  support set is `{(b,a)}` under the two Cartan elimination tests.

The local JSON at `data/tau-hochschild/cartan-support-boundary.json`
contains the exact presentation, all length-five relations, field and
software information, the Cartan matrix, and arrow matrices, shapes, and
radical series for each of the four computed syzygies. The tracked verifier
regenerates it; the data file itself is ignored by Git.

This computation stops at degree three. The
[proof](../../threads/tau-hochschild/notes/2026-09-06-171225-cartan-support-pruning-and-syzygy-return.md)
establishes the same syzygy identity over every field by explicit path bases,
and deduces `dim Ext_A^(3m)(S_a,S_a)>=2^m` and
`dim HH_tau^(3m)(A)>=2^m` for every m>=1. The all-field and infinite-degree
conclusions have status proved/agent, not verified-computationally.
