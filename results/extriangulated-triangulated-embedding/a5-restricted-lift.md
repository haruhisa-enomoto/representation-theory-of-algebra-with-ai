# A type-A₅ exact-lifting obstruction

Date: 2026-09-16T03:26:57+09:00
Agent: Codex
Status: verified-computationally

## Scope and result

One specified short exact sequence 0→L→E→M→0 over
Λ=Π(A₅), over F₂, has no endomorphism whose stable components
modulo Λ-projectives are (id_L,id_E,id_M+ρ). The module M and
its nonzero stable nilpotent ρ are those used in the
Chen–Liu–Lu–Zhang orbit twist. All three modules are annihilated by
e₅. This is not an enumeration of all sequences or all structures.

The [mathematical note](../../threads/extriangulated-triangulated-embedding/notes/2026-09-16-032657-preprojective-a5-restrictions-excluded.md)
gives every input matrix, proves the endpoint reduction, and proves
why this particular obstruction rules out the exceptional restricted
pretriangulations. The unrestricted embedding question is not resolved.

## Manifest

- Program: [verify_a5_restricted_lift.py](../../experiments/extriangulated-triangulated-embedding/verify_a5_restricted_lift.py).
- Input certificate: `data/extriangulated-triangulated-embedding/a5-restricted-lift-witness.json`.
- Output: `data/extriangulated-triangulated-embedding/a5-restricted-lift-verification.json`.
- Input SHA256: `26d56079b20e63abd4b72c2c3e41b26871c7e70f8270aba3ec5636719ea3ea16`.
- Engine: source-faithful QPA Rust port through Python, `qpa-rust` 0.1.0.
- Runtime: Python 3.12.11; run date 2026-09-16 JST.
- Field: exact F₂. Right modules, row matrices, traversal-order paths.
- Algebra: doubled A₅ quiver, a_i:i→i+1, b_i:i+1→i;
  a₁b₁=b₄a₄=0 and b_(i−1)a_(i−1)+a_i b_i=0 for i=2,3,4.
- Inputs are deterministic, fixed in the program's `WITNESS` record;
  there is no random seed or search in the verifier.

From the repository root, first verify QPA availability:

```text
uv run python tools/research_preflight.py --profile qpa
```

For existing local data, verify the certificate:

```text
uv run python experiments/extriangulated-triangulated-embedding/verify_a5_restricted_lift.py data/extriangulated-triangulated-embedding/a5-restricted-lift-witness.json --output data/extriangulated-triangulated-embedding/a5-restricted-lift-verification.json
```

On a fresh clone, use the same command with `--create-certificate`
to generate the missing input from the fixed record and then verify it.
That option refuses to overwrite an existing certificate. Output dates
change on regeneration; the input and the mathematical invariants do not.
Both data files are local and ignored by Git.

## Expected invariants and checks

Λ has dimension 35. The checker verifies all module relations and map
equations, injectivity of i, surjectivity of p, pi=0, and exactness
by dimension vectors. It checks the zero fifth components, ρ²=0,
and that ρ survives modulo Λ-projectives.

The computed dimensions are

    dim HomΛ(M,E)=4,
    dim stable EndΛ(E)=6,
    dim stable EndΛ(M)=2.

The map w↦(wp,pw) in these stable spaces has rank three. Its
four basis images have binary encodings 65,3,19,82, while (0,ρ)
has encoding 64. The functional encoded by 67 separates the target
from the image. The verifier computes a separating functional, rather
than assuming those particular quotient coordinates in its input.

E decomposes with dimension vectors (1,2,2,1,0), (1,1,1,0,0),
(1,1,0,0,0). These dimensions, and that of L, exclude both twist-orbit
modules as summands. The first syzygy of M has dimensions
(0,1,2,2,2), consistent with the source.

A targeted second formulation tests membership in ordinary endomorphism
matrix spaces after adjoining the separately computed projective-factoring
subspaces. It also finds no lift. The output retains the ordinary Hom
basis and both projective-factoring bases for inspection. This checks
the quotient-coordinate calculation; it is not an independent backend
or an independent implementation of module operations.

The discovery search used AR knitting of Π(A₄) in scratch. Its
census and search coverage are not premises of this result: verification
loads only the explicit sequence and performs no AR enumeration.
