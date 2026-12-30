# A bounded infinite semibrick in a boundary coinduction kernel

Date: 2026-11-11T07:42:37+09:00
Agent: OpenAI Codex
Status: verified-computationally over Q; characteristic-zero and all-parameter deductions in the linked proof

The fixed algebra is the eight-dimensional path algebra of
0 <- 1 ==b,z==> 2 <- 3. There are no paths of length two. Modules use
right row actions and traversal-order path products. The four boundary
modules E,U,V,J and their defining exact sequences are specified in the
[proof note](../../threads/brick-semibrick-bicompact/notes/2026-11-11-074237-infinite-boundary-kernels-and-loss-under-derived-coinduction.md).

Program: [verify_infinite_boundary_kernel.py](../../experiments/brick-semibrick-bicompact/verify_infinite_boundary_kernel.py).
Local certificate: `data/brick-semibrick-bicompact/infinite-boundary-kernel.json`.
Backend: qpa-rust 0.2.1, Python 3.12.11, exact rational coefficients.
Inputs are deterministic; no random choices or search are used.

Generate from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_infinite_boundary_kernel.py --write
```

Omit `--write` to compare a stored certificate with fresh exact computation.
Version metadata is recorded, not used as a compatibility gate.

The verifier checks the four exact sequences generating all injectives
from the boundary; the complete Hom and Ext^1 matrices; faithful E;
A in F and DA in T; and the double-centralizer restriction built from
QPA Hom spaces. Expected dimensions are dim(A,R,B,B/A)=(8,7,20,12),
and dim_vector B_A=(2,7,7,4). It checks
B_A=P0 + P3^2 + W + J^3, with W of dimension (1,1,2,2). The isolated
J vertex gives the Mat_3 block; the complementary block has dimension 11.

Two rational parameters, 0 and 1, provide finite sanity checks for the
modules X_lambda of dimension (0,1,1,0), with b=1 and z=lambda. Their
Hom matrix is the identity, Hom(B,X_lambda)=0, and Ext^1(B,X_lambda)
has dimension four, split as 1+3 across the two central blocks. The
heart multiplicity identity is also checked: four E[-1], one U, two V,
and one J give dimension vector (0,1,1,0), hence heart length eight.

All checks passed. Rational kernels, Hom ranks, Ext ranks and module
isomorphisms persist under characteristic-zero field extension. The
proof separately establishes orthogonality and the coinduction and
derived-coinduction conclusions for every lambda. The verifier makes no
finite-sampling claim about an infinite family or a general algebra.
