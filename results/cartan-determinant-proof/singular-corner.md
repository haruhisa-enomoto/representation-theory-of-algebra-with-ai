# A closed singular syzygy system and a missing source image

Date: 2026-10-24
Agent: /root/graded_realization (construction); /root (canonical verification)
Status: verified-computationally over GF(2); the monomial interpretation is
proved/agent, without independent mathematical audit or owner check.

## Exact scope and result

For Claim 73's fixed fourteen-object category, the 48-dimensional graded
projective corner B has modules U,V of dimensions five and two satisfying

```text
Omega U = U direct_sum V,
Omega V = U,
Omega S3 = S2 direct_sum U.
```

All three identities are certified by QPA projective covers, kernel exactness,
and actual isomorphisms. They imply infinite projective dimension and
Fibonacci growth of the syzygies; this is not a bounded nontermination test.
The same program verifies Omega S0=P1. It computes no module census or AR
quiver.

The two relevant graded arrow lifts give source maps f:P2->P3 and g:P3->P2
with g injective, f g=0, g f nonzero, and

```text
ker f isomorphic to P3,
coker g isomorphic to image f = H,
dimvec H=(2,2,1,0),  End_A(H)=GF(2).
```

Thus H is an absent five-dimensional brick of projective dimension one.
The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md)
gives the complete bound-quiver presentation, monomial proof, path bases,
opposite conventions, and original map matrices. This record establishes
the singularity and repair candidate only; adjoining H is a separate result.

## Regeneration

The tracked programs are
[verify_singular_corner.py](../../experiments/cartan-determinant-proof/verify_singular_corner.py)
and [singular_corner_lifts.g](../../experiments/cartan-determinant-proof/singular_corner_lifts.g).
The Python program invokes the existing sharp-transport verifier through
its CLI, never as an imported experiment. It then uses the supported
`StructureConstantsAlgebra.as_quiver_algebra` conversion on the 48-dimensional
corner opposite, not on the larger endomorphism algebra.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python tools/research_preflight.py --profile qpa-gap
timeout 185s uv run python experiments/cartan-determinant-proof/verify_singular_corner.py \
  --output-dir .research-scratch/cartan-determinant-proof/2026-10-24-corner-resolutions/canonical-singular \
  --certificate data/cartan-determinant-proof/singular-corner/certificate-GF2.json \
  --timeout 180 --memory-mib 1536
```

The canonical run regenerated the predecessor inputs. The optional
`--source-dir` flag deliberately reuses existing sharp-transport inputs
and records that distinction in its certificate. The default output
directory is scratch; the separate certificate argument promotes only the
compact output. Logs, the presentation, matrix inputs, and regenerated
predecessor outputs remain under the stated scratch directory.

## Engine boundary and checks

The finite bound-quiver algebra is B^op. QPA right modules over it encode
the desired left B-modules. The program constructs the path ideals U,V,W,
checks W isomorphic to U, obtains minimal projective covers, checks their
kernel sequences and tops, and records isomorphisms to the specified
syzygies. No projective cover is computed over a free algebra.

The source maps are obtained from supported GAP quotient-space lifts of
the graded presentation generators. QPA verifies their injectivity,
composites, kernels, cokernels and image isomorphisms over the original
48-dimensional ADR algebra A.

Operation sources: qpa-rust `docs/python/qpa-operation-index.md` at
`AlgebraAsQuiverAlgebra`, `crates/qpa-gbnp/src/algebra_conversion.rs`,
QPA `lib/algebra.gi` at the same operation, and GAP `lib/vspchom.gi` for
quotient spaces. The port and GAP/QPA are source-related implementations;
this computation is not an independent mathematical audit.

## Local output

The sole data output is

`data/cartan-determinant-proof/singular-corner/certificate-GF2.json`.

It contains the presentation, cover and isomorphism matrices, original
source-map lifts, verified identities, scope, engine versions, and resource
measurements. Size: 26,806 bytes. SHA-256:

`e5591bfd963e1168e9817febcd98ecaf2fb61209074b8fad2653f1b662c6721f`.

The complete canonical reconstruction took 94.71 seconds, with peak child
RSS 287,592 KiB, under the 180-second/1536-MiB guards. Versions:
qpa-rust 0.2.1, GAP 4.11.1, QPA 1.36. Both preflight profiles passed.
Runtime fields can change on regeneration; the hash identifies this run.
