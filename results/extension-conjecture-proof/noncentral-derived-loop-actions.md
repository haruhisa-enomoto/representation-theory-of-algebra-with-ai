# Noncentral derived loop actions

The nine-dimensional algebra
`A=kQ/(x^2,xab,abx,aba,bxa,bab)`, with `x:p->p`, `a:p->f`, `b:f->p`,
has quotient `B=A/AfA=k[x]/(x^2)`. The two loop actions on
`Tor_2^A(B,B)` differ by a rank-one operator.

The [proof and correction note](../../threads/extension-conjecture-proof/notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)
gives an explicit resolution and establishes the assertion over every field.
This is a counterexample to a derived-balancing proof ingredient, not to the
Extension Conjecture.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_noncentral_derived_loop_actions.py --output data/extension-conjecture-proof/noncentral-derived-loop-actions.json
```

- Engine: QPA Rust port, qpa-rust 0.1.0, Python bindings.
- Exact computed fields: `Q`, `GF(2)`, `GF(5)`.
- Modules: right modules; products traverse paths left to right.
- Output: `data/extension-conjecture-proof/noncentral-derived-loop-actions.json`.
- Expected algebra dimension: 9.
- Projective dimension vectors in degrees 0--3 of the resolution of `B`:
  `(3,2)`, `(4,4)`, `(8,6)`, `(13,10)`.
- `Hom_A(P_1,B)=0`; `Ext_A^2(B,B)` has dimension 3.
- The difference between pullback by the source loop and pushforward by the
  target loop has rank 1 on this Ext space. The symmetric form on `B`
  identifies this with the dual of the Tor-action difference.

The small verifier checks the fixed presentation and expected invariants;
there is no search or coverage cap. The machine-readable output includes
the nonzero cocycle representative and the run date. No changes to the QPA
engine were needed.
