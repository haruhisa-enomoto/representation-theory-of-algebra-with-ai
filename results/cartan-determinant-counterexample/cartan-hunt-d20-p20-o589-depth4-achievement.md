# D20/P20 orbit-589 adaptive depth-four achievement

Date: 2026-07-27

Agent: codex

Status: verified-computationally

## Corrected production scope

The former 19-row benchmark was a raw serialized presentation cover, not the
production post-action workload. Reconstructing the exact filtered-action
quotient of binary `D20/P20` homogeneous orbit `589` gives:

```text
flat-tail assignments       256
exact ideals                256
filtered-action components   20
positive-grading closures     7
quadratic top-socle closures  3
QPA entries                  10
```

The maintained fixture records all 20 components, their covered tails,
relations, and pre-QPA decisions. Its generator rebuilds the fixture from the
exact orbit and filtered-action computation.

## Achievement

The former sequential depth-three screen closed five of the ten QPA entries
and sent five to bounded GSZ. The adaptive policy computes both simple chains
through depth three and then extends only the smaller depth-three frontier.
With bounds `max_depth=4`, source dimension `64`, and target dimension `256`,
it certifies a Claim-45 recurrence in all ten QPA entries.

| Measurement | Previous depth 3 | Adaptive depth 4 |
|---|---:|---:|
| External wall time | 20.79 s | 14.92 s |
| Internal benchmark time | 11.46 s | 6.74 s |
| QPA-stage wall time | 9.76 s | 3.84 s |
| Sum of QPA worker time | 18.48 s | 2.63 s |
| Recurrence closures | 5 | 10 |
| Presentations reaching bounded GSZ | 5 | 0 |
| Peak resident memory | 404,284 KiB | 70,116 KiB |

Thus bounded-GSZ entry falls to zero, internal time falls by `41.2%`, and QPA
wall time falls by `60.7%` on this exact production-faithful fixture. Because
the optimized fixture no longer exercises bounded GSZ, it is now an
achievement/regression record rather than the current benchmark frontier.

Run the comparison with:

```bash
/usr/bin/time -v tools/benchmark_cartan_hunt.sh previous \
  --fixture d20-p20-o589 --workers 5
/usr/bin/time -v tools/benchmark_cartan_hunt.sh optimized \
  --fixture d20-p20-o589 --workers 5
```

The exact component identities and recurrence witnesses are in
`cartan-hunt-d20-p20-o589-depth4-achievement.json`.
The production-faithful fixed cover is
`cartan-hunt-d20-p20-o589-post-action-fixture.json`.
