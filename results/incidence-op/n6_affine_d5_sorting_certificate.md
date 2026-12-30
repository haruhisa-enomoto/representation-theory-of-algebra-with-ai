# Corrected affine-D5 sorting certificate for the six-point incidence case

Date: 2026-07-12T11:52:10+09:00

Exact command:

```bash
bash tools/uv-run python experiments/incidence-op/n6_affine_d5_sorting_certificate.py
```

The corrected affine-`D5` word is

```text
15254313254132541403201542301423103421
```

It is reduced, has the same exact Weyl matrix as the earlier word, and
its 38 inversion roots are exactly the 38 QPA dimension vectors. Matching
each position to the unique module with that dimension vector gives an
exact equality of mask families:

```text
transported Armstrong lex-leftmost supports
  = complements of all FAC-Horn-closed subcategories,
|both families| = 172800.
```

This is equality of all states, not only equality of rank profiles. The
common QPA-coordinate family digest is `323ac2730397bda9f6364fbe3f792880422d2075a623f764dc771775423cd77b`.

## Exact audit

| item | result |
|---|---:|
| QPA indecomposables | 38 |
| exact FAC Horn rules | 279 |
| collective 2/3-source FAC rules | 77 |
| Q-deletion masks | 172800 |
| corrected sorted supports | 172800 |
| family symmetric difference | 0 |
| nonzero Hom edges violating position order | 0 / 490 |

The FAC rules were regenerated from all QPA Hom images. A premise means
that the complete traces of those source modules jointly span the target,
so quotients of direct sums are included. Premise sizes are
`{1: 202, 2: 66, 3: 11}`; the canonical Horn digest is
`fd7d2df340bfbf1433ad6c82fb88ccd5dc3db80960b31c75f2a12fab0708aefe`, exactly the independent earlier dump digest.

The Python closure reverse-search enumerates the full Horn closure system.
The independent optimized Rust profile enumerator also agrees.

## Why the earlier obstruction disappears

The earlier and corrected words represent the same Weyl element and have
the same inversion-root set, but their root orders differ. Armstrong's
sorting antimatroid depends on the chosen reduced expression. Under the
earlier expression only 6122 of
172,800 transported supports lie in the Q-deletion family; the corrected
reflection order gives all 172,800. Thus the old minimal witness remains a
valid refutation for that expression, but not for the Weyl element as a
whole.

There is also a sharp structural diagnostic: for all
490 ordered pairs of distinct indecomposables
with nonzero Hom, the source occurs earlier than the target in the corrected
position order. There are zero violations (versus
121 for the earlier word). This Hom-forward property
was not used to infer the statewise equality; it was checked independently
from the QPA Hom-image output.

This is a fixed-case `GF(2)` computational theorem. It does not by itself
prove the incidence-algebra class theorem.
