# Arrow certificates for the two ordinary retraction twists

Date: 2026-10-10T07:05:47+09:00
Agent: /root; certificate constructed by /root/adjoint_construction
Status: verified-computationally for the six matrix checks below.

The rational Serre modules already constructed in the
[higher-Serre package](liu-shen-higher-serre.md) have surjective b5 maps
and nonzero b1 maps. These facts support the actual coinduction argument
for [both orientations of the singular ordinary twist](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-070547-singular-two-layer-retraction-and-both-ordinary-twists.md).
No module, resolution, or Serre interpretation was recomputed.

The archived matrices use source rows and target columns. In the b5
matrix, all columns and the following zero-based rows form the identity:

| Module | Rows | Minor determinant | Rank |
|---|---|---|---|
| M_E | 3, 7, 9, 14, 18, 22, 25, 30, 35, 39, 44, 49 | 1 | 12 |
| M_F | 3, 7, 11 | 1 | 3 |
| M_G | 2 | 1 | 1 |

The b1 entries in row0, column0 are respectively 2, 2, and 1/3.
The scope is exactly these three identity minors and three entries.
The general conservativity and two infinite-side conclusions are
proved/agent, not independently audited or owner-checked.

The input is `higher_serre_modules.json` in the existing local archive
`data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`.
Its SHA256 is
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
The earlier package records its source-faithful QPA construction and
regeneration. This bounded check uses Python standard-library integer
arithmetic under Python3.12.11 on rational numerator/denominator pairs, with no algebra engine
or new module operations.

The new output is
`data/gorenstein-symmetry-counterexample/shortcut-serre-arrows.json`.
From the repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/check_shortcut_serre_arrows.py --output data/gorenstein-symmetry-counterexample/shortcut-serre-arrows.json
uv run python experiments/gorenstein-symmetry-counterexample/check_shortcut_serre_arrows.py --verify data/gorenstein-symmetry-counterexample/shortcut-serre-arrows.json
```

Both commands passed. Verification checks the archived member hash,
the literal rational entries, and equality with the saved certificate.
It is a replay check of this new finite calculation, not an independent
implementation or a repeated mathematical audit.
