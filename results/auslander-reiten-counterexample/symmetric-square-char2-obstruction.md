# A characteristic-two symmetric-square seed obstruction

Date: 2026-10-09T14:12:51+09:00
Agent: /root
Status: verified-computationally for the stated GF(64) specialization

The [program](../../experiments/auslander-reiten-counterexample/check_symmetric_square_char2_obstruction.py)
constructs C over GF(64) with q the Conway primitive element of order 63,
then the 55-dimensional invariant algebra (C⊗C)^S_2. It checks generation
by a ten-generator presentation and the minimal resolution of its ff-simple
through degree three. See the
[construction note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-141251-small-arc-seed-obstructions.md).

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_symmetric_square_char2_obstruction.py --output data/auslander-reiten-counterexample/symmetric-square-char2-obstruction.json
```

Backend: Python QPA, qpa-rust 0.1.0, Python 3.12.11. Modules are right
modules and paths use traversal order. Host binary-field arithmetic assembles
tensor-product orbit sums from QPA's seed products; all algebra products,
linear solves, quotients and resolutions use QPA. No GAP is used.

Expected output: dimension 55, three vertices ee,m,ff, and projective
multiplicity lists

    [3], [1,2], [1,1,1,2,2], [1,1,1,1,1,1,2,2,2,2,3,3].

Thus the self-Ext dimensions in degrees 0 through 3 are (1,0,0,2).
The ten supplied radical generators need not be a minimal arrow set.

The run completed in about 3.1 seconds on 2026-10-09. Its local output is
`data/auslander-reiten-counterexample/symmetric-square-char2-obstruction.json`,
SHA-256
`c3d615a1c03f9acedc657f138d7a6692a649e301df2f1222a55150ea0ceb5396`.
The JSON includes the field polynomial, parameter, presentation, Cartan
matrix and resolution prefix. Runtime and timestamps change on replay.

This finite-field obstruction does not establish an assertion over F_2(t)
or exclude other modules over the computed algebra.
