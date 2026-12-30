# Eight parity-cover seed corners

Date: 2026-10-10T04:42:53+09:00
Agent: /root
Status: verified-computationally over Q, q=2

The calculation checks eight 94-dimensional corners of two parity covers of
the 100-dimensional tensor seed. Every distinguished ff-simple has a
positive self-extension in degree one or two. These pairs therefore do not
supply the selforthogonal seed required by the existing construction. This
does not exclude other modules or other constructions over these algebras.

The [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-044253-parity-corners-and-exceptional-quotient-modules.md)
defines the covers and the retained vertices. The cases are exactly the two
parity choices 10 and 11 and all four choices of the retained ef/fe labels.
Every corner has five vertices and Cartan matrix

```text
8 8 4 4 2
8 8 4 4 2
4 4 4 2 2
4 4 2 4 2
2 2 2 2 2
```

| Parity | ef,fe labels | Arrows | First positive self-Ext degree | Dimension |
|---|---|---:|---:|---:|
| 10 | 0,0 | 15 | 2 | 1 |
| 10 | 0,1 | 16 | 1 | 1 |
| 10 | 1,0 | 15 | 2 | 1 |
| 10 | 1,1 | 16 | 1 | 1 |
| 11 | 0,0 | 15 | 2 | 2 |
| 11 | 0,1 | 14 | 2 | 2 |
| 11 | 1,0 | 14 | 2 | 2 |
| 11 | 1,1 | 15 | 2 | 2 |

Regenerate from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_parity_cover_seed_corners.py \
  --output data/auslander-reiten-counterexample/parity-cover-seed-corners.json
```

Backend: Python QPA, distribution `qpa-rust` 0.1.0, Python 3.12.11. Arithmetic
is exact over Q. Modules are right modules; paths multiply in traversal
order. QPA computes products, spans, quotient presentations and minimal
resolutions. Python enumerates cover paths and the eight corners. No GAP was
used. The recorded complete generation took 44.14 seconds.

The input is `data/auslander-reiten-counterexample/tensor-first-core.json`,
from [tensor-first-core](tensor-first-core.md), SHA-256
`2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`.
The output contains the eight presentations, their arrow images in the
covers, Cartan matrices and minimal projective tops through the first
positive self-extension. The native quotient dimension equals the
dimension of each corner, and the projective multiplicities give the
displayed simple self-Ext dimensions.

Local output: `data/auslander-reiten-counterexample/parity-cover-seed-corners.json`
(423343 bytes), SHA-256
`041ecc7f60e633ca8ecc270b92d0a6ce7a06a91614e21e9d6420178718841194`.
The output is ignored by Git; the program and this manifest are tracked.
