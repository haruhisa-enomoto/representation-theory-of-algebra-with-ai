# Socle-bypass brick verification

Date: 2026-10-25T12:38:52+09:00
Agent: OpenAI coding assistant (/root)
Status: verified-computationally at the finite scope below.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-25-123852-automorphism-invariance-and-socle-bypasses.md)
defines a sixteen-dimensional algebra and a family B_lambda of faithful
bricks of dimension vector (3,3). Its matrix argument proves that distinct
parameters give Hom-orthogonal bricks over every field. This computation
checks only lambda=0,1,2 over Q. It also checks the single module V of
dimension vector (2,3) over the eight-dimensional algebra in Section 4
of the note.

Run from the repository root:

```text
uv run python experiments/brick-semibrick-bicompact/verify_socle_bypass_bricks.py
```

The [verifier](../../experiments/brick-semibrick-bicompact/verify_socle_bypass_bricks.py)
uses qpa-rust 0.2.1 with exact rational coefficients, right modules, row
matrices, and traversal-order paths. Its deterministic input is the quiver
with loops x at 1 and y at 2, arrows a:1->2 and b:2->1, and relations
x^2,y^2,bx,yb,bab,xay. All module matrices are in the program and proof note.

Expected and observed results are algebra dimension 16, zero annihilators
for all three modules, the 3-by-3 identity as their Hom-dimension matrix,
and self-Ext^1 dimension one for each. For the second algebra it checks
dimension eight, End(V) of dimension one, zero annihilator, and self-Ext^1
dimension one. The program asserts each result. The assertion about the
derivation map is proved in the note, not checked by this program.

The local output is
`data/brick-semibrick-bicompact/socle-bypass-bricks.json`. It records the
runtime engine version, inputs, Hom matrix and self-Ext dimensions. It is
untracked by repository policy. The proof note, rather than extrapolation
from these three points, establishes the infinite semibrick when k is
infinite. The algebra fails U and is not a conjecture counterexample.
