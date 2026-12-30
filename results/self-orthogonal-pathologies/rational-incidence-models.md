# Interval homology for twelve rational incidence models

The [113-point example](../../threads/self-orthogonal-pathologies/notes/2026-12-05-112540-a-113-point-incidence-algebra-with-1982-intervals.md), the [114-point example](../../threads/self-orthogonal-pathologies/notes/2026-12-05-102649-a-114-point-incidence-example-of-global-dimension-four.md) and the [2,087-interval variant](../../threads/self-orthogonal-pathologies/notes/2026-12-05-105358-a-114-point-incidence-algebra-of-dimension-2087.md) contain the rational local systems and the proof of mutual self-orthogonality. The finite replay constructs twelve complete orders and evaluates the reduced homology of every strict interval over the two-element field. For each order it also computes a selected interval over ℚ and checks that its reduced second homology is nonzero. The universal coefficient theorem gives the characteristic-zero upper bound from the first calculation. Simple-module extensions are shifted reduced interval cohomology. Each of these orders thus has global dimension exactly four over ℚ and ℂ.

```bash
uv run experiments/self-orthogonal-pathologies/rational_incidence_interval_homology.py
```

| Points | Intervals including singletons | Acyclic strict intervals | Largest extension degree 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|---:|
| 127 | 2,487 | 447 | 565 | 858 | 447 | 43 |
| 122 | 2,405 | 410 | 546 | 838 | 446 | 43 |
| 120 | 2,347 | 428 | 536 | 801 | 420 | 42 |
| 120 | 2,100 | 362 | 494 | 707 | 366 | 51 |
| 115 | 2,038 | 340 | 477 | 690 | 365 | 51 |
| 113 | 1,982 | 353 | 467 | 656 | 342 | 51 |
| 121 | 2,221 | 358 | 522 | 781 | 399 | 40 |
| 116 | 2,149 | 329 | 504 | 762 | 398 | 40 |
| 114 | 2,093 | 338 | 495 | 729 | 377 | 40 |
| 121 | 2,215 | 392 | 513 | 759 | 388 | 42 |
| 116 | 2,143 | 363 | 495 | 740 | 387 | 42 |
| 114 | 2,087 | 370 | 486 | 708 | 367 | 42 |

The rational witness in the first three models has reduced Betti numbers 2 and 7 in degrees one and two. For the next three its only reduced homology is in degree two, of dimension four. The two horizontal cycles both have translation −1 and time coordinate zero, and the marked cycle has translation one half and time coordinate −1. The corresponding witness in the last six has Betti numbers 2 and 5.
