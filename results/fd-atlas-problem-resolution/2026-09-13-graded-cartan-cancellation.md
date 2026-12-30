# Verification of graded Cartan cancellation

Date: 2026-09-13T18:15:10+09:00
Agent: /root
Status: verified-computationally for the single algebra over Q below

Command from the repository root:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_graded_cartan_cancellation.py --output data/fd-atlas-problem-resolution/graded-cartan-cancellation.json
```

Local untracked output:
`data/fd-atlas-problem-resolution/graded-cartan-cancellation.json`.
The output records the quiver, five monomial zero relations, normal-path
basis, graded Cartan matrix and inverse, simple projective dimensions,
coefficient and side conventions, run timestamp and software versions.

The algebra has two four-arrow branches from s to t, with distinct
interior vertices. Relations on the first branch kill all quadratic
paths; on the second they kill the first cubic path and the last
quadratic path. See the [proof note](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-181510-graded-cartan-cancellation.md)
for the full presentation and direct resolutions.

Engine: qpa-rust 0.1.0 through its Python binding; coefficient field Q;
right modules; traversal-order path multiplication. The session's qpa
preflight passed. SymPy performs exact integer-polynomial matrix
inversion after QPA constructs the algebra's normal basis. Its version
and the Python version are recorded at runtime in the output.

Expected invariants: dimension 18; simple projective dimensions
(4,3,2,1,1,2,1,0) in order (s,a,b,c,d,e,f,t); graded Cartan inverse
degree three; inverse entry (s,t) zero; matrix product with its inverse
equal to the identity. All resolutions terminate within bound four.

The computation checks one algebra over Q. The note proves field
independence and the tensor-power formulas separately. Neither the
computation nor the theorem resolves FDA23-043.
