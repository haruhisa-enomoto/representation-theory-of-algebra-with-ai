# Coxeter interval profile probe

Date: `2026-07-11T17:29:35+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/coxeter_interval_profile_probe.py`

This is a targeted exact test, not a Coxeter-group census.  It tests whether the decisive non-palindromic OP profiles are principal right-weak or Bruhat interval rank polynomials.

| target | Coxeter type | order | target length | candidates | weak matches | Bruhat matches |
|---|---:|---:|---:|---:|---:|---:|
| `crossing` | `A5` | 720 | 13 | 14 | 0 | 0 |
| `crossing` | `B5` | 3840 | 13 | 340 | 0 | 0 |
| `crossing` | `D5` | 1920 | 13 | 155 | 0 | 0 |
| `bowtie` | `H3` | 120 | 11 | 9 | 0 | 0 |

Every match list is empty.  The calculation uses Cayley-graph BFS for exact Coxeter length, right descents for weak intervals, and the subword criterion for Bruhat intervals.  The H3 reflection matrices are exact over `Z[phi]`, with `phi^2=phi+1`.
