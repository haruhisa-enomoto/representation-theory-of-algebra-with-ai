# Semibrick-rowmotion extension-fiber probe

Date: 2026-07-11T19:49:00+09:00

Command: `bash tools/uv-run python experiments/op-invariance/semibrick_rowmotion_fiber_probe.py`

Conventions: right modules over GF(2); Fac uses all Hom-image spans
and Sub uses joint kernels.  The rotation is
`rho(T)=left-perp(Filt(Sub S_T))`, where `S_T` is the unique
semibrick with `T=Filt(Fac S_T)`.

| case | #ind | #semibricks | same-S mismatches | rho orbit lengths | orbitwise mismatches | good fixed powers |
|---|---:|---:|---:|---|---:|---|
| A2 | 3 | 5 | 0 | `[2, 3]` | 0/2 | `[0]` |
| A3_zigzag | 6 | 14 | 5 | `[2, 4, 8]` | 3/3 | `[]` |
| D4_hereditary | 12 | 50 | 35 | `[2, 3, 3, 6, 6, 6, 6, 6, 6, 6]` | 10/10 | `[]` |
| lollipop_r3 | 7 | 5 | 2 | `[2, 3]` | 2/2 | `[]` |
| crossing | 13 | 106 | 66 | `[2, 6, 10, 10, 10, 10, 10, 12, 36]` | 0/9 | `[]` |
| bowtie | 11 | 20 | 12 | `[2, 6, 6, 6]` | 0/4 | `[]` |

Hereditary A3 is decisive: all three rowmotion orbits have nonzero
graded Q-minus-S fiber defect, and no fixed rowmotion power pairs the
fibers termwise.  D4 and the lollipop fail as well.  Crossing and
bowtie happen to cancel orbitwise, but the mandatory hereditary
controls rule out a general rowmotion-orbit mechanism.

Scope: six fixed controls A2, hereditary A3/D4, lollipop, crossing, and bowtie; exact semibrick/torsion/fiber enumeration, not a census
