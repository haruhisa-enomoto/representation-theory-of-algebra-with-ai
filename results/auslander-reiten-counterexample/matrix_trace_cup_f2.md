# Computation of the two parity ranks for the 2 by 2 by 3 matrix tensor

Date: 2026-12-16T18:52:07+09:00
Agent: OpenAI Codex
Status: verified-computationally for these 16 letters over 𝔽₂. No independent audit or owner check.

## Question and scope

For the trace of A B C, with sizes 2×2, 2×3, 3×2, compare the binary subset incidence matrices for ordinary cup and for the Lin–Miller Eismeier insertion formula. This tests the smallest prime in [the general proof](../../threads/auslander-reiten-counterexample/notes/2026-12-16-184816-the-trace-of-three-matrices-gives-a-nonzero-higher-cup-differential-at-every-prime.md). It uses no geometric realization or Floer computation.

## Encoding

Number the entries from 0 to 15 in row-major order, first A, then B, then C. An integer mask has bit i for each entry i of a subset. The twelve triples are the three entries at positions (i,j), (j,l), (l,i). For every nonempty family of triples, take its union if the family is connected by intersections and the union has 2j+1 members for j triples. This is the incidence-tree criterion. Keep the unions occurring an odd number of times, since the coefficient field is 𝔽₂. The exact support counts in increasing odd degrees from 3 through 15 are 12, 24, 64, 144, 180, 48, 4.

For fixed input parity the matrix connects a subset S to a superset T when T minus S is on that list, restricted to the specified cutoff. Each parity has 32,768 subsets, encoded by deleting the least significant bit since its value is forced. These are binary incidence matrices. Only set enumeration and binary matrix ranks are used.

## Reproduction

The backend is M4RI (pkg-config version 20200125) via g++ 11.4.0, C++20, on Linux x86_64. Python 3.12.11 uses only the standard library. No seeds or randomized steps are involved.

From the repository root run

```bash
uv run python experiments/auslander-reiten-counterexample/matrix_trace_cup_f2.py --write
uv run python experiments/auslander-reiten-counterexample/matrix_trace_cup_f2.py --quick
```

The first command compiles [the C++ program](../../experiments/auslander-reiten-counterexample/matrix_trace_cup_f2.cpp) in a temporary directory, computes all six ranks and writes `data/auslander-reiten-counterexample/matrix_trace_cup_f2.json` locally. Without flags [the verifier](../../experiments/auslander-reiten-counterexample/matrix_trace_cup_f2.py) recomputes and checks the existing file. The quick check skips M4RI, checking the supports, witness and agreement with the recorded rank table. The JSON SHA-256 for these commands was `56e4c0fc78384cf2ec849e97ac5d018b0e5c6b977a1c6879d2dfe23919452eb0`.

## Checks and result

The C++ program grows a connected component and checks its size. Python independently detects cycles by merging the three affected components per triple. All supports agree. There is a five-term cycle and a test functional on nine sets in the certificate. The verifier checks that every output using one triple from the cycle occurs with even multiplicity, and every input reaching the functional by one triple does also. Using two triples sharing one entry, it finds exactly three incidences from the cycle to the test. These counts directly certify nonvanishing of the fifth differential.

| Maximum degree | Even input rank | Odd input rank | Sum of homology dimensions |
| --- | ---: | ---: | ---: |
| 3 | 13,679 | 13,679 | 10,820 |
| 5 | 13,683 | 13,683 | 10,804 |
| 15 | 13,683 | 13,683 | 10,804 |

The last column is 65,536 minus twice the sum of the two ranks. Indeed multiplication by an odd sum squares to zero here. The full extended complex has total dimension in homology smaller by 16 than the ordinary complex. Equality between the last two rows alone would not determine all individual page ranks.
