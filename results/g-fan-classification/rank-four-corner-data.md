# Compatible rank-three restrictions of generator data

Date: 2026-09-06T07:01:27+09:00
Agent: Codex
Status: verified-computationally

This exhausts the rank-four off-diagonal `l/r` tuples whose restrictions
to every three-element vertex subset occur in the rank-three classification.
It is a necessary-data census. The mathematical restriction argument and
the reason to discard corner-dependent `h` indicators are in the
[note](../../threads/g-fan-classification/notes/2026-09-06-070438-finite-rank-four-candidate-bounds.md).

```sh
uv run python experiments/g-fan-classification/rank_four_corner_data.py --out data/g-fan-classification/rank-four-corner-data.json
```

Backend: deterministic Python 3.12.11, finite tuple joins and exact group
actions. Input: `data/g-fan-classification/rank-three-data.json`.
Output: `data/g-fan-classification/rank-four-corner-data.json` (local, ignored).
Ordered pairs use row-major order, omitting the diagonal. Opposite
transposes the matrix and swaps left/right generator numbers.

The rank-three projection has 379 labelled `l/r` patterns. Of all
`4¹² = 16,777,216` raw rank-four tuples, exactly 27,256 have the required
four restrictions. The join checks 012 and 013 on 01, adds 023 agreeing
on 02 and 03, and tests 123 on the remaining pairs; it therefore enumerates
exactly the required set without scanning every raw tuple.

There are 722 orbits under `S₄ × {±1}`. Their size histogram is
`1:2, 3:2, 4:3, 6:8, 8:6, 12:43, 16:2, 24:204, 48:452`.
Every orbit is checked to remain in the enumerated set; their sizes sum
to 27,256. All canonical representatives and orbit sizes are saved.

These are not fan classes: several fans can have the same numerical
data, and some compatible tuples may have no rank-four realization.
