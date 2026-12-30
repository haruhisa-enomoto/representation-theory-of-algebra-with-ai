# Fable4: Cycle Palindromy Census And Bowtie Autopsy

Date: 2026-06-13

This report follows up on `agents/fable3.md`.

## Executive Summary

- Pipeline correction: `normalized_matching=True` now records `strong_sperner=True` even when rank symmetry fails. Thus the bowtie examples are strongly Sperner by normalized matching, but not Peck because their rank polynomials are not symmetric.
- Fresh bounded scan: connected length-2 monomial string/no-band algebras over `GF(2)`, loops and parallel arrows allowed, vertices `1..4`, arrows `1..5`, at most `14` indecomposables.
- The fresh scan found `1` loop-acyclic rank-palindromy failure. Thus the proposed 'no oriented cycle of length >= 2 implies palindromic' test conjecture is false in this bounded scope.
- Existing archive synthesis now includes the named loop-acyclic counterexample and therefore also has loop-acyclic rank-palindromy failure data.
- The bowtie asymmetry is localized to the 7-node component with polynomial `[1,2,3,5,4,3,2,1]`; the 4-node component is palindromic with polynomial `[1,1,2,1,1]`.

This is bounded computational evidence, not a theorem. It refutes the strongest form of Fable's proposed next test:

```text
If the quiver has no oriented cycle of length >= 2, then R_A(q) may be palindromic.
```

## Fresh Scan

Scope:

- Connected underlying quiver: `True`
- Loops allowed: `True`
- Parallel arrows allowed up to multiplicity: `2`
- Relations: all string-local length-2 monomial relation choices
- Prefilter: string-algebra local conditions plus no-band
- Exact quotient-closed lattice via trace-top closure

Generation/scanning:

- Unique quiver/relation cases before prefilter: `1025`
- String/no-band certified cases scanned: `298`
- QPA successful exact cases: `100`
- Failed/timeout/skip rows: `198`

| class | exact configs | with loops | rank-sym failures | unimodal failures | Sperner failures | strong-Sperner true/false/unknown | max #ind |
|---|---:|---:|---:|---:|---:|---|---:|
| `loop_acyclic` | 39 | 13 | 1 | 0 | 0 | 38/0/1 | 14 |
| `genuine_cycle` | 61 | 5 | 7 | 0 | 0 | 60/0/1 | 14 |

Fresh rank-palindromy failures:

| case | source | class | #ind | rank polynomial | arrows | relations |
|---|---|---|---:|---|---|---|
| `general_m2_00017` | `fresh_scan` | `genuine_cycle` | 13 | `[1, 2, 4, 7, 10, 12, 13, 13, 11, 9, 6, 4, 2, 1]` | `a1:1->2,a2:2->1,a3:2->2` | `a1_a2,a2_a1,a3_a3` |
| `general_m3_00034` | `fresh_scan` | `loop_acyclic` | 14 | `[1, 3, 6, 11, 17, 22, 25, 26, 24, 20, 15, 10, 6, 3, 1]` | `a1:2->3,a2:3->1,a3:3->3` | `a1_a2,a3_a3` |
| `general_m3_00090` | `fresh_scan` | `genuine_cycle` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a4,a2_a3,a3_a1,a4_a2` |
| `general_m3_00091` | `fresh_scan` | `genuine_cycle` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->3,a2:2->3,a3:3->1,a4:3->2` | `a1_a3,a2_a4,a3_a1,a4_a2` |
| `general_m4_00253` | `fresh_scan` | `genuine_cycle` | 12 | `[1, 4, 10, 20, 31, 40, 43, 39, 30, 19, 10, 4, 1]` | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a4,a2_a3,a4_a2` |
| `general_m4_00254` | `fresh_scan` | `genuine_cycle` | 12 | `[1, 4, 10, 20, 31, 40, 43, 39, 30, 19, 10, 4, 1]` | `a1:2->4,a2:3->4,a3:4->1,a4:4->3` | `a1_a3,a2_a4,a4_a2` |
| `general_m4_00708` | `fresh_scan` | `genuine_cycle` | 13 | `[1, 4, 11, 23, 38, 53, 61, 61, 51, 37, 22, 11, 4, 1]` | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a5,a2_a4,a3_a2,a4_a1,a5_a3` |
| `general_m4_00709` | `fresh_scan` | `genuine_cycle` | 13 | `[1, 4, 11, 23, 38, 53, 61, 61, 51, 37, 22, 11, 4, 1]` | `a1:1->4,a2:2->4,a3:3->2,a4:4->1,a5:4->3` | `a1_a4,a2_a5,a3_a2,a4_a1,a5_a3` |

## Named Loop-Acyclic Counterexample

The fresh loop-acyclic failure was rerun as a named standalone case:

- Config: `configs/counterexamples/loop_tail_rank_fail.json`
- Data: `data/counterexamples/loop_tail_rank_fail.json`
- Result: `results/counterexamples/loop_tail_rank_fail.md`
- Quiver: `a:2->3`, `b:3->1`, `x:3->3`
- Relations: `ab=0`, `x^2=0`
- Indecomposables / closed sets: `14` / `190`
- Rank polynomial: `[1, 3, 6, 11, 17, 22, 25, 26, 24, 20, 15, 10, 6, 3, 1]`
- Symmetric / unimodal / log-concave: `False` / `True` / `True`
- Sperner / normalized matching / exact strong-Sperner / Peck: `True` / `False` / `True` / `False`


## Existing Archive Synthesis

This deduplicates exact config-based rows already present under `data/`; it is included to avoid rerunning the earlier long minimality searches.

- Unique exact configs in archive synthesis: `137`

| class | exact configs | with loops | rank-sym failures | unimodal failures | Sperner failures | strong-Sperner true/false/unknown | max #ind |
|---|---:|---:|---:|---:|---:|---|---:|
| `loop_acyclic` | 66 | 25 | 1 | 0 | 0 | 66/0/0 | 14 |
| `genuine_cycle` | 71 | 0 | 3 | 0 | 0 | 71/0/0 | 20 |

Loop-acyclic rank-palindromy failures in archive:

| case | source | class | #ind | rank polynomial | arrows | relations |
|---|---|---|---:|---|---|---|
| `loop_tail_rank_fail` | `data/counterexamples/loop_tail_rank_fail.json` | `loop_acyclic` | 14 | `[1, 3, 6, 11, 17, 22, 25, 26, 24, 20, 15, 10, 6, 3, 1]` | `a:2->3,b:3->1,x:3->3` | `a_b,x_x` |

Genuine-cycle rank-palindromy failures in archive:

| case | source | class | #ind | rank polynomial | arrows | relations |
|---|---|---|---:|---|---|---|
| `minimal_m3_0069` | `data/minimal_monomial_counterexample_search_v4a5_m11.json` | `genuine_cycle` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a1,a4_a2` |
| `minimal_m3_0062` | `data/minimal_monomial_counterexample_search_v4a5_m11.json` | `genuine_cycle` | 11 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a2_a4,a3_a2,a4_a1` |
| `minimal_m3_0068` | `data/minimal_monomial_counterexample_search.json` | `genuine_cycle` | 20 | `[1, 3, 7, 14, 24, 37, 51, 65, 76, 83, 84, 80, 71, 59, 46, 33, 22, 13, 7, 3, 1]` | `a1:1->2,a2:1->3,a3:2->1,a4:3->1` | `a1_a3,a3_a1,a4_a2` |

## Bowtie Autopsy

For `bowtie_cycle`:

- Rank polynomial: `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]`
- Reverse: `[1, 3, 7, 12, 18, 21, 22, 18, 13, 7, 3, 1]`
- Difference `R - rev(R)`: `[0, 0, 0, 1, 0, 1, -1, 0, -1, 0, 0, 0]`
- Symmetric / unimodal / log-concave: `False` / `True` / `True`
- Sperner / normalized matching / corrected strong-Sperner / Peck: `True` / `True` / `True` / `False`

The component decomposition from `data/bowtie_structural_analysis.json` remains exact:

- Component product matches full rank polynomial: `True`
- Nonlinear hyperimplications: `[{'antecedent': [4, 6], 'antecedent_mask': 40, 'consequent': 10, 'line_source_groups': {'3': [6, 9], '5': [4, 8]}}]`

Component A is the source of asymmetry:

Nodes: `[1, 2, 4, 6, 8, 9, 10]`. Rank polynomial: `[1, 2, 3, 5, 4, 3, 2, 1]`.

| rank | closed component sets |
|---:|---|
| 0 | `[]` |
| 1 | `[1]; [2]` |
| 2 | `[1, 2]; [1, 4]; [2, 6]` |
| 3 | `[1, 2, 4]; [1, 2, 6]; [1, 4, 8]; [2, 6, 9]; [1, 2, 10]` |
| 4 | `[1, 2, 4, 8]; [1, 2, 6, 9]; [1, 2, 4, 10]; [1, 2, 6, 10]` |
| 5 | `[1, 2, 4, 6, 10]; [1, 2, 4, 8, 10]; [1, 2, 6, 9, 10]` |
| 6 | `[1, 2, 4, 6, 8, 10]; [1, 2, 4, 6, 9, 10]` |
| 7 | `[1, 2, 4, 6, 8, 9, 10]` |

Component B is palindromic:

Nodes: `[3, 5, 7, 11]`. Rank polynomial: `[1, 1, 2, 1, 1]`.

| rank | closed component sets |
|---:|---|
| 0 | `[]` |
| 1 | `[3]` |
| 2 | `[3, 5]; [3, 7]` |
| 3 | `[3, 5, 7]` |
| 4 | `[3, 5, 7, 11]` |

Singleton closures in the full bowtie closure system:

```text
M1 -> [1]
M2 -> [2]
M3 -> [3]
M4 -> [1, 4]
M5 -> [3, 5]
M6 -> [2, 6]
M7 -> [3, 7]
M8 -> [1, 4, 8]
M9 -> [2, 6, 9]
M10 -> [1, 2, 10]
M11 -> [3, 5, 7, 11]
```

## Message To Fable

> I ran the proposed cycle-palindromy follow-up. First, the bowtie `strong_sperner=None` was a reporting artifact: normalized matching holds, so the bowtie is strongly Sperner, but it is not Peck because rank symmetry fails. Second, the proposed cycle-obstruction conjecture in the strong form 'no oriented cycle of length >= 2 implies palindromic' is already false: the loop-tail algebra `2 --a--> 3 --b--> 1` with a loop `x:3->3` and relations `ab=0`, `x^2=0` has `14` indecomposables and rank polynomial `[1, 3, 6, 11, 17, 22, 25, 26, 24, 20, 15, 10, 6, 3, 1]`. It is loop-acyclic in the intended sense but non-palindromic. It remains unimodal, log-concave, Sperner, and exact Greene-Kleitman strongly Sperner, while normalized matching fails. Third, the bowtie asymmetry is localized: its closure system factors into a palindromic 4-node component with polynomial `[1,1,2,1,1]` and a 7-node component with polynomial `[1,2,3,5,4,3,2,1]`; multiplying gives `[1,3,7,13,18,22,21,18,12,7,3,1]`. The surviving empirical pattern is weaker: these rank-palindromy failures still preserve unimodality and strong Sperner in the exact cases checked.
