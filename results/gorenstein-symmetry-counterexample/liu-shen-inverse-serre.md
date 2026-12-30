# Rational inverse-Serre discriminator for the Liu–Shen phantom

Date: 2026-10-09T23:37:40+09:00
Agent: /root
Status: verified-computationally for the exact finite scope below.

Use the ordinary25-dimensional algebra and three modules E,F,G of
Yeqin Liu and Yu Shen, [arXiv:2609.27191v1](https://arxiv.org/abs/2609.27191v1),
local `source/draft5.tex`, lines167–298. The replay program includes the
seven relations and all arrow matrices. The field is Q. All module operations
use qpa-rust0.1.0 through Python `qpa`; paper-left column matrices are
transposed to QPA right row representations over the opposite algebra.
The QPA Python preflight passed. No independent proof audit was performed.

Let S be the derived Serre functor. QPA computes Ext^i(I_j,Y) for the
three indecomposable injectives, each Y=E,F,G, and i=0,1,2. The degree0
and degree1 groups all vanish. Thus S^(-1)Y=N_Y[-2], with the following
actual module dimension vectors:

| Y | N_Y |
|---|---|
| E | (2,5,12) |
| F | (4,12,33) |
| G | (21,66,187) |

The program constructs N_Y as the cokernel after applying opposite
Nakayama to the final injective-resolution differential. This matches the
cohomology vectors. For all nine ordered pairs X,Y, Hom(X,N_Y) and
Ext¹(X,N_Y) vanish. The Ext² dimensions, rows and columns E,F,G, are

```text
100   288  1647
 23    67   384
  4    13    76
```

Ext² is obtained by the Euler identity using the finite projective
resolutions checked by QPA: multiplicities (3,10,12), (1,3,3), (1,2,1)
at P1,P2,P3 for E,F,G. Their next projective terms are zero. The simple
projective dimensions are2,1,0. Thus no unchecked higher Ext term enters
the identity. The finite scope is these three cohomology calculations
and nine Ext triples; it is not a bounded orbit search.

The categorical consequences are separate constructing-agent arguments in
[the phantom note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md).
They prove that the inverse and second Serre returns are conservative and
exclude the744-dimensional transfer as a GSC counterexample, without
asserting that either of its regular injective dimensions is finite.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_liu_shen_inverse_serre.py
```

The completed scratch run is preserved; the promoted replay adds explicit
input-resolution assertions and a durable output path. Those additional
input checks passed with `--input-only`; the full Ext calculation was not
repeated merely for the move. Original full-run time: 141.427s.

Output: `data/gorenstein-symmetry-counterexample/liu_shen_inverse_serre.json`.
SHA-256: `cd4cddbf6b77d6722b58f77710c0a2668e69657cfd89b511f6cf887727ca0ff6`.
