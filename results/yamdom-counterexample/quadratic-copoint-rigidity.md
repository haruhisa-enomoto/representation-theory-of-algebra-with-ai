# Verification of rigid modules over the quadratic dual of S

Date: 2026-09-25T19:27:12+09:00
Agent: /root
Status: verified-computationally

The sixteen modules and the mathematical consequences are specified in
[the construction note](../../threads/yamdom-counterexample/notes/2026-09-25-192712-quadratic-copoint-rigidity-and-twist-obstruction.md).
The input presentation comes from Goetz--Kirkman--Moore--Vashaw,
arXiv:2410.08959v1, lines 732--743 of `geometryPaper.tex`.

Run from the repository root:

```sh
uv run python experiments/yamdom-counterexample/verify_quadratic_copoint_rigidity.py > data/yamdom-counterexample/quadratic-copoint-rigidity.json
```

Backend: source-faithful QPA Python binding, package `qpa-rust` 0.1.0.
Exact fields: GF(5), with i=2, and GF(17), with i=4. Right modules;
path products in traversal order; row-vector action convention. All
generators have degree one, and the quotient module generators have
degree zero. Inputs are deterministic and use no randomness.

For each field the verifier checks:

- A complete Groebner basis, dimension sixteen, and Hilbert function
  [1,4,6,4,1].
- A symmetric trace matrix of rank sixteen, as well as self-injectivity.
- The eight explicitly listed quotients A/fA, their dimension eight,
  indecomposability, nonprojectivity, and endomorphism dimension five.
- A cycle of four distinct linear annihilator forms. All adjacent
  products are zero and all four principal images have dimension eight,
  proving exactness of the entire periodic complex.
- A fourth-syzygy isomorphism and ordinary self-Ext dimensions
  [0,0,2,2,0,0,2,2].
- Internal self-Ext profiles {}, {}, {-2:1,0:1}, {-4:1,-2:1} in
  cohomological degrees one through four.

All sixteen cases passed. The output schema is
`yamagata-quadratic-copoint-rigidity-v1`, with `verified: true`.
The data file is local and untracked; the command and explicit inputs in
the verifier regenerate it. The calculation does not certify all fields,
all modules over these algebras, or finite-field Koszulity.
