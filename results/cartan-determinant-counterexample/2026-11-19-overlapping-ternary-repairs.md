# Two ordinary graph algebras over GF(2)

Date: 2026-11-19 (Asia/Tokyo)
Agent: /root
Status: verified-computationally for the two presentations over GF(2) below.

The first overlapping-triple construction gives a 152-dimensional algebra with Cartan determinant −1. Adding the middle triple in each of its two channels gives a 200-dimensional algebra with determinant +1 and global dimension exactly 10. The change of coefficient bimodule, the ordinary block algebra and an all-degree Tor proof for the first presentation are in the [construction note](../../threads/cartan-determinant-counterexample/notes/2026-11-19-141008-overlapping-ternary-operations-on-an-indecomposable-coefficient.md).

| Quantity | Before repair | After repair |
|---|---:|---:|
| Number of simples | 16 | 20 |
| Algebra dimension | 152 | 200 |
| Cartan determinant | −1 | +1 |

For the negative algebra the multiplicity of the projective at old vertex 5 in the minimal right resolution of the simple at 0, from degree zero through ten, was 0,0,0,0,2,0,0,0,0,0,4. This finite computation checks the first two nonzero degrees of the symbolic formula.

For the repaired algebra the right simple projective dimensions, in the generator order of the program, were

    r,p,u,v,0,1,2,3,4,5,z         9,7,7,6,3,4,7,4,3,5,1
    fL,fW,fT,fZ,fZZ              10,10,6,8,10
    fU1,fW1,fU2,fW2               3,10,3,10

Here fZZ denotes the socle vector Z′. The verifier checks that the reported final projective term is nonzero and the following term is zero for each simple. It uses traversal-order paths and QPA right simples; the QPA Cartan convention with projectives indexing rows gives the same determinant as the left convention.

## Reproduction

Run from the repository root with the declared Python environment. The run used Python 3.12.11 and qpa-rust 0.2.1 via its Python binding. The computation is deterministic. The program encodes the coefficient table and the explicit Hochschild lift, constructs the old/new action relations and the two vertex-pairing relations, and passes those presentations to QPA for quotient dimensions, Cartan matrices and resolutions.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_overlapping_ternary_repairs.py --output data/cartan-determinant-counterexample/2026-11-19-overlapping-ternary-repairs.json
```

The [verification program](../../experiments/cartan-determinant-counterexample/verify_overlapping_ternary_repairs.py) writes both full Cartan matrices, the vertex order, the simple dimensions or Betti data, and version information to `data/cartan-determinant-counterexample/2026-11-19-overlapping-ternary-repairs.json`.
