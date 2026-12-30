# Faithful Green deletion probe

- Date: 2026-07-13
- Field/conventions: right modules over `GF(2)`; full trace and joint-kernel closures
- Script: `experiments/faithful-coefficient/faithful_green_deletion_probe.py`
- Data: `data/faithful-coefficient/faithful_green_deletion_probe.json`
- Command: `bash tools/uv-run python experiments/faithful-coefficient/faithful_green_deletion_probe.py`

For each side, the script forms the faithful-core principal block, inverts it exactly over the rationals, and checks the Schur-complement deletion margins against the canonical closure oracle for every outsider.

| case | n | m | f1 Q/S | Green point-signature multiset |
|---|---:|---:|---:|---|
| A3_zigzag | 6 | 3 | 3/3 | DIFFER |
| D4_hereditary | 12 | 4 | 7/7 | DIFFER |
| lollipop_r3 | 7 | 4 | 2/2 | DIFFER |
| bowtie | 11 | 7 | 1/1 | MATCH |
| Auslander_kx3 | 21 | 7 | 2/2 | MATCH |

All `64` outsider-side deletion predictions match the direct closure calculation.  The natural point signature `(Green diagonal, wall defect, number of nonpositive deletion margins, minimum margin, addability)` already differs on A3, D4, and the lollipop.  Bowtie and Auslander `k[x]/x^3` happen to match; they do not repair the earlier failures.

This is a fixed hostile test and theorem check, not a census or proof of FL1.
