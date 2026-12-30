# Weak-OP q=1 bilinear identity probe

Date: 2026-07-11 17:56 JST

Script: `experiments/op-invariance/weakop_bilinear_q1_probe.py`; command in JSON.

Conventions: right modules over GF(2); direct-sum trace closure; restriction = overlap-supported dimension vectors.

## Glued-algebra checks (linear overlap, dead turn c1.b1=0)

| L | ext | #L_Q glued | sum f1 f2 ok | = N1 N2 / P |
|---|---|---|---|---|
| 2 | (1, 1) | 600 | True | True |
| 2 | (2, 1) | 3600 | True | True |
| 2 | (1, 2) | 3600 | True | True |
| 2 | (2, 2) | 21600 | True | True |
| 3 | (1, 1) | 4320 | True | True |

## Orthogonality sweeps (per overlap sense pattern)

| overlap | P | all 9 dir x inv bilinear | ext-sense wash | dir-dir corr | inv-inv corr |
|---|---|---|---|---|---|
| L | 6 | True | True | 32 | 192 |
| RL | 24 | True | True | 120 | 1272 |
| LR | 24 | True | True | 384 | 1944 |
| LL | 24 | True | True | 640 | 2448 |

Interpretation: the q=1 bilinear identity holds for every
opposite-sense pairing and fails as a correlation statement for
same-sense pairings; fiber vectors depend on the extension only
through (divergence sense, length). See note
`threads/op-invariance/notes/2026-07-11-1815-weakop-bilinear-structure.md`.
