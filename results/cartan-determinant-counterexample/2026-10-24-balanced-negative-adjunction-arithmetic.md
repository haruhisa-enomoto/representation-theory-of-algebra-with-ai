# Exact Cartan arithmetic for two negative-unit adjunctions

Date: 2026-10-24T19:42:55+09:00
Agent: /root
Status: `verified-computationally` for the three displayed integer matrices
and the stated nullvector/cofactor checks only. The module constructions,
Hom formulas, basicness and infinite-global-dimension proofs are separate
`proved/agent` results, without independent audit or owner check.

The input is the fixed source-row Hom matrix H16 and the actual Hom borders
of the inflated extension E and noninflated quotient W*. Their symbolic
sources are the [extension proof](../../threads/cartan-determinant-counterexample/notes/2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md)
and [combined Hom proof](../../threads/cartan-determinant-counterexample/notes/2026-10-24-194142-the-two-negative-unit-adjunctions-together-have-determinant-minus-two.md).
All modules are right modules over the balanced algebra over Q; globally
transposing the matrices does not change the determinants.

| Adjoined modules | Simples | Algebra dimension | Cartan determinant |
|---|---:|---:|---:|
| E | 17 | 9733 | -1 |
| W* | 17 | 10207 | -1 |
| E and W* | 18 | 10886 | -2 |

The program embeds all 256 entries of H16 and every new border. It checks
rank(H16)=15, its primitive left and right kernels, its P0 diagonal
cofactor equal to one, both new orientation pairs (1,1), all three matrix
entry sums and determinants. The cross-Hom dimensions are 34 and 9;
the new diagonal entries are 11 and 30. No algebra or module operation
is implemented by this arithmetic program.

Reproduce from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/balanced_negative_adjunction_arithmetic.py
```

Program: [balanced_negative_adjunction_arithmetic.py](../../experiments/cartan-determinant-counterexample/balanced_negative_adjunction_arithmetic.py).
Local untracked output: `data/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.json`. It contains every matrix,
its ordered module list, entry sum, determinant, pairing checks and
runtime metadata. The checked-in program is self-contained and regenerates
the output without a previous data file.

Run date: 2026-10-24T19:39:03+09:00. Backend: SymPy exact integer matrices, SymPy
1.14.0, Python 3.12.11. Inputs are deterministic;
no seed or search is involved. One complete run passed all stated checks.
This is exact scalar arithmetic, not an independent audit of the supplied
Hom spaces or a computational global-dimension certificate.

Both individual negative-unit algebras have separate symbolic infinite
resolution proofs: the [chain return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-194142-the-negative-unit-extension-has-a-two-copy-chain-return.md)
and the [detected-channel return](../../threads/cartan-determinant-counterexample/notes/2026-10-24-194142-a-detected-first-action-channel-forces-a-coefficient-row-return.md).
The combined determinant -2 itself excludes finite global dimension.
