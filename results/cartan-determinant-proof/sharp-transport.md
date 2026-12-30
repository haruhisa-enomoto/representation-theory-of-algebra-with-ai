# Sharp transport for the fourteen-object GF(2) category

Date: 2026-10-24T03:53:43+09:00
Agent: /root/graded_realization (construction); /root (canonical verification)
Status: verified-computationally for the exact scope below; interpretation
proved/agent, without independent mathematical audit or owner check.

## Question and exact scope

For Claim 73's loop-free fourteen-object category over GF(2), does the
projective-corner functor preserve indecomposability and Hom spaces after
categorical radical grading? It does not: K1# is P2# direct_sum S0#,
three other sharp objects split, and 54 of 196 ordered Hom dimensions change.
The unique graded morphism S0->P0 maps to zero, although the target Hom space
has dimension three. Both stable-Hom spaces in this last witness are zero
because the target is projective; no stable-Hom failure is claimed.

The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-035343-sharp-modules-split-and-corner-restriction-loses-faithfulness.md) gives the algebra,
module labels, opposite conventions, full decomposition results, and the
degree explanation of the zero map. The base is
GF(2)<x,y>/(x^2,y^3,yx-xy^2); A is its 48-dimensional ADR algebra, with
simple projective dimensions 1,2,3,4. The endomorphism algebra of the fourteen
modules has dimension 242, and the graded projective corner has dimension 48.
This is a fixed-family calculation, not a module census. No target syzygies,
AR sequences, global stable-Hom table, or additional field scope is computed.

## Program and regeneration

The tracked programs are
[verify_sharp_transport.py](../../experiments/cartan-determinant-proof/verify_sharp_transport.py)
and its adjacent [GAP companion](../../experiments/cartan-determinant-proof/sharp_transport.g).
They reconstruct the algebra and all fourteen modules. No experiment is
imported as a library, and no earlier scratch output is required.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python tools/research_preflight.py --profile qpa-gap
timeout 185s uv run python experiments/cartan-determinant-proof/verify_sharp_transport.py \
  --output-dir .research-scratch/cartan-determinant-proof/2026-10-24-stable-construction/canonical-sharp \
  --certificate data/cartan-determinant-proof/sharp-transport/certificate-GF2.json \
  --timeout 180 --memory-mib 1536
```

The driver's default output directory is scratch. The separate certificate
option above promotes only the compact evidence file. The exact original
module construction and source Hom table are included in the certificate.
The image-module selectors are deterministic QPA radical-basis indices;
the program also checks their dimension vectors and residue dimensions.

## Operations and checks

QPA constructs the Hom blocks, small endomorphism radicals, matrix modules,
Hom spaces, decompositions, and isomorphisms. GAP performs the matrix-space
products and quotient-space projections. The 48 basis matrices define a
surjection from the free associative algebra to B^op; restriction is fully
faithful, so QPA Hom and decomposition over that free algebra compute the
corresponding B-module operations. The program never computes projective
covers or syzygies over the free algebra.

The completed run checks all 48^2 products on all fourteen sharp modules and
the unit, identifies the regular module with the four sharp projectives,
checks all 56 Hom dimensions from those projectives, and checks the four
pairwise distinct one-dimensional sharp simples. It constructs the zero
comparison map by quotient multiplication, then checks its coordinates in
the three-dimensional QPA Hom space. The source endomorphism dimension,
radical dimension 228, and all radical-power dimensions are checked against
the previous certified construction.

Operation sources: qpa-rust module/Hom APIs in
`docs/user/python-modules.md`; QPA `lib/modulehom.gi` at
`EndOfBasicModuleAsQuiverAlgebra`; GAP `lib/vspchom.gi` at
`NaturalHomomorphismBySubspaceOntoFullRowSpace` and its image/preimage methods.
The original GAP/QPA and its Rust port implement source-related algorithms;
this is computational verification, not an independent mathematical audit.

## Local output and manifest

Only this data file was produced by the canonical run:

`data/cartan-determinant-proof/sharp-transport/certificate-GF2.json`

Size: 22264 bytes. SHA-256:
`8b5519993cf198375ced070bb1b1224181b2e33312f18b7bbea7b9c0c25c05f3`.

It contains the exact source labels and dimension vectors, source and target
Hom tables, endomorphism radical dimensions, indecomposable summand matches,
the zero comparison matrix and its degree, sanity-check outcomes, versions,
resource measurements, and hashes of regenerable matrix artifacts. The
larger basis and action files remain in the stated scratch output directory.
Runtime fields change on regeneration, so the certificate hash identifies
this particular run rather than a promised invariant hash.

The canonical run completed in 45.70 seconds, with
peak child RSS 273904 KiB, under the 180-second and
1536-MiB guards. Versions: qpa-rust 0.2.1,
GAP 4.11.1, QPA 1.36. Both preflight profiles passed.
The earlier constructing-agent run took 45.86 seconds and agreed on the
recorded mathematical results; the canonical run validates the promoted
program paths and certificate destination.
