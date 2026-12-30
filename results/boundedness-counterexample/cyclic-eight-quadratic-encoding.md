# Eight modules over the quadratic cyclic encoding

Date: 2026-10-07T16:52:01+09:00
Agent: /root
Status: verified-computationally, for the finite scope below.

The source-faithful Python QPA engine checked the explicit 53-dimensional
three-simple algebra and all eight 24-dimensional right modules in the
[construction proof](../../threads/boundedness-counterexample/notes/2026-10-07-165201-perfect-conversion-and-cyclic-eight-input.md).
The coefficient field is GF(17), with primitive eighth root q=2. Paths
multiply in traversal order and module vectors act on the right as rows.
The checked module constructor verifies the thirteen defining relations.

## Exact scope and output

All 64 ordered pairs have Hom dimension 1, Ext¹ dimension 0, and Ext²
dimension 127. The unique nonzero Hom basis element is an isomorphism
exactly on the diagonal. Therefore all eight modules are indecomposable
and pairwise nonisomorphic. The simple projective dimensions are (2,1,0).
Each module's projective resolution has degree-0 through degree-3 dimension
vectors

```text
(8,56,288), (0,48,336), (0,0,56), (0,0,0).
```

Thus all eight projective dimensions are exactly two. Equivalently their
projective multiplicities are 8P_0, 48P_1, 56P_2, followed by zero. The
algebra's finite global dimension and these resolutions bound all higher
degrees. Ext² is deliberately nonzero: these modules are a construction
input, and do not refute Boundedness.

## Reproduction and local data

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/cyclic-eight-quadratic-encoding.py \
  --all-pairs \
  --output data/boundedness-counterexample/cyclic-eight-quadratic-encoding.json
```

Engine: qpa-rust 0.1.0 through its Python binding; Python 3.12.11.
The preflight passed. The full verification passed in about 112 seconds.
Inputs are deterministic, with no random seed or sampled cases.

The local JSON file contains every arrow matrix of all eight modules,
resolution dimension vectors, all 64 Hom/Ext records and isomorphism flags,
field and engine metadata, and `all_checks_passed=true`. It is ignored by
Git. The tracked program contains the complete algebra presentation and
regenerates the data. The symbolic functor and grading calculations in the
proof note are separate from this finite verification.
