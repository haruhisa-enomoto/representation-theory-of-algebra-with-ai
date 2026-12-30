# Computation: signed exterior reversal on `K_5-e` and `K_6-e`

Date: 2026-07-29T13:11:21+09:00
Agent: codex
Status: verified-computationally; exact finite certificates

## Question and scope

For the canonical reduced-word automaton of the simply-laced graph obtained
from `K_n` by deleting the edge `{0,1}`, determine whether every
label-separated exterior representation satisfies

```text
tr B_w^(k) = tr B_(w^rev)^(k)
```

for every word and every positive exterior degree.  The closed exact scope is
`n=5,6`.

## Conventions and encoding

Automaton states are canonical small-inversion sets.  The transition
semigroup is enumerated exactly, and recurrent exterior subsets are precisely
the nonempty unions of cycles of its elements.  Exterior transition signs use
the increasing automaton-state order.  Direct blocks are paired by exact
signed Laurent transport; residual blocks are closed by symmetric kernel
chains over `Q(q)`.

## Implementation

- Program:
  `experiments/op-invariance/cyclic_one_edge_defect_signed_exterior.py`
- Backend: SageMath 9.5, exact arithmetic over `Q(q)`
- Python used by the repository: 3.12.11
- Exact commands from repository root:

  ```text
  sage -python experiments/op-invariance/cyclic_one_edge_defect_signed_exterior.py --rank 5
  sage -python experiments/op-invariance/cyclic_one_edge_defect_signed_exterior.py --rank 6
  ```

- Seeds: deterministic seeds derived from rank, degree, and block index; every
  accepted transport is rechecked in exact Laurent arithmetic.

## Output

- Machine-readable certificate:
  `data/op-invariance/cyclic_one_edge_defect_signed_exterior.json`
- Verifier:
  `experiments/op-invariance/cyclic_one_edge_defect_signed_exterior.py`

The exact closed profiles are:

| rank | automaton | semigroup | recurrent degrees | residual chains |
|---:|---:|---:|---|---|
| 5 | 103 | 33,212 | `96,228,114,18` | `96→24→0`; twice `18→3→0` and `150→45→0`; twice `18→3→0` and `36→6→0`; `18→3→0` |
| 6 | 168 | 96,525 | `160,412,208,28` | `160→59→0`; twice `28→8→0` and `260→112→0`; twice `28→8→0` and `56→16→0`; `28→8→0` |

In degrees two and three, respectively 7 and 16 pairs of 3-dimensional
blocks close directly.

## Result

Every recurrent block closes, so trace reversal holds for every word in every
positive exterior degree on `K_5-e` and `K_6-e`.  This proves the two finite
graph cases; it does not by itself prove the rank-uniform `K_n-e` family.

Exploratory closed profiles at ranks `4,5,6,7` show a stable degree bound four
and polynomial block dimensions.  At rank 7, the exact degree-three and
degree-four chains are

```text
40→15→0, 40→15→0, 80→30→0;       40→15→0,
```

while finite-field specialization gives top ranks `133` on the
245-dimensional degree-one block and `195` on the 410-dimensional
degree-two bulk block.  These rank-7 specializations are discovery evidence,
not an exact `Q(q)` certificate.

## Canonical implications

The exact cyclic-covering boundary now includes `K_5-e` and `K_6-e`.  The
rank-uniform next step is no longer an unstructured block search: it is the
proof of the stable one-edge-defect block formulas and their character
radicals.
