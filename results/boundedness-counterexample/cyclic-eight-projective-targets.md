# Projective targets for the eight cyclic modules

Date: 2026-10-07T17:53:36+09:00
Agent: /root
Status: verified-computationally for the three pairs below.

The source-faithful Python QPA engine computed Hom, Ext¹ and Ext²
from V_0 to all three indecomposable right projectives of the
53-dimensional algebra in the [input construction](../../threads/boundedness-counterexample/notes/2026-10-07-165201-perfect-conversion-and-cyclic-eight-input.md).
The field is GF(17), q=2; vectors act on the right as rows and paths
multiply in traversal order. The checked module constructor verifies
the algebra relations.

| Target vertex | Target dimension vector | Hom | Ext¹ | Ext² |
|---|---|---:|---:|---:|
| 0 | (1,7,36) | 0 | 0 | 1688 |
| 1 | (0,1,7) | 0 | 0 | 344 |
| 2 | (0,0,1) | 0 | 0 | 56 |

Ext² is computed as Ext¹ of the first syzygy. The already verified
length-two resolutions bound the higher degrees. The new computation
has only three source-target pairs; the
[proof note](../../threads/boundedness-counterexample/notes/2026-10-07-175336-serre-input-and-projective-attachments.md)
transfers them to all V_i by a displayed algebra automorphism, and to
extensions of GF(17) by base change.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/cyclic-eight-quadratic-encoding.py \
  --projective-targets \
  --output data/boundedness-counterexample/cyclic-eight-projective-targets.json
```

Engine: qpa-rust 0.1.0 through its Python binding; Python 3.12.11.
The preflight passed. The computation finished at
2026-10-07T17:12:06+09:00 in about 45 seconds. It is deterministic,
with no random sampling. The stored records were checked against the
three rows above; the program now asserts these exact invariants.

The local JSON at the displayed data path preserves the original
three-record output and its field, engine, date and timing metadata.
It was promoted from scratch without rerunning the module computation.
The tracked program contains the full presentation and module matrices.
This is an input calculation, not a Boundedness counterexample.
