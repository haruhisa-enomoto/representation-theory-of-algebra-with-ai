# Four-vertex sl2 family: exact finite check

Date: 2026-10-08
Agent: /root
Status: verified-computationally over Q for highest weights 0, 1 and 2

The [construction and all-degree proof](../../threads/enomoto-questions/notes/2026-10-08-230244-four-vertex-sl2-ext-family.md)
give the presentation and characteristic-zero infinite family. This check
corroborates only its first three members, not ENO-004 or a cancellation.

Backend: source-faithful Python QPA binding, qpa-rust 0.1.0, exact rational
coefficients. `tools/research_preflight.py --profile qpa` passed in this
session. QPA constructs right modules with row matrices and traversal-order
path multiplication, the opposite of the note's column-action convention.
The checked module constructor verifies all defining relations.

Reproduce from the repository root:

```text
uv run python experiments/enomoto-questions/eno004_sl2_four_vertices.py \
  --output data/enomoto-questions/eno004-sl2-four-vertices.json
```

The program checks algebra dimension 56. For n=0,1,2 and d=n+1, the
successive syzygy dimension vectors are

```text
(d,d,d,d), (0,3d,9d,19d), (0,0,3d,11d), (0,0,0,d).
```

Each module has projective dimension three. For all nine ordered pairs,
the dimensions of Hom, Ext^1, Ext^2, Ext^3 are `(1,0,0,1)` on the
diagonal and `(0,0,0,0)` off the diagonal. Higher Ext vanishes by the
certified finite projective dimensions. Hom and Ext, including the
dimension-shifting syzygies, are computed by QPA operations.

The JSON at `data/enomoto-questions/eno004-sl2-four-vertices.json` is local
and untracked. The assertions and complete expected profiles above make
the finite result reproducible without possessing that output. No random
inputs, search truncations, independent audit, or owner check are involved.
