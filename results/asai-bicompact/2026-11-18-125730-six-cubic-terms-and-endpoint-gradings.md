# Endpoint gradings on six cubic path terms

Date: 2026-11-18T12:57:30+09:00
Agent: OpenAI Codex
Status: verified-computationally for the finite support enumeration below.

The three middle labels each occur twice, at consecutive positions in the word 001122. At either end of the six paths the two positions in each such pair have distinct labels and at least three labels occur in total. Before symmetry reduction there are 83 possible partitions at each end and 6,889 ordered pairs. Renaming the three middle arrows, exchanging their two occurrences independently, and renaming the endpoint arrows reduces this to 195 orbits. The algebraic consequences of this finite calculation are proved in the [six-term endpoint note](../../threads/asai-bicompact/notes/2026-11-18-125730-six-terms-in-the-source-or-sink-reduction-interval.md).

| Disposition | Orbits |
|---|---:|
| Explicit distinguishing endpoint grading | 175 |
| Two slices in one two-by-two block | 6 |
| Cancel a common entry | 8 |
| Three occupied cells | 1 |
| Four diagonal entries | 2 |
| Two individual entries and a stack, including its transpose | 2 |
| One scalar entry and a two-by-two block | 1 |

The [enumerator](../../experiments/asai-bicompact/2026-11-18-125730-six-cubic-terms-and-endpoint-gradings.py) uses only Python 3.12.11 standard-library integer arithmetic. There are no random inputs. From the repository root run

    uv run python experiments/asai-bicompact/2026-11-18-125730-six-cubic-terms-and-endpoint-gradings.py

The complete local output is data/asai-bicompact/2026-11-18-125730-six-cubic-terms-and-endpoint-gradings.json, SHA-256 d9596cf8bf9b848c4e8670591dda43c72ba7a6b32756269f852ccea1469c1f72. It contains the canonical pair and disposition on every orbit and the integer degrees for each of the 175 grading cases. A separate exact rational row-rank check confirmed the lack of a suitable marking on all 20 remaining types. Expanding the recorded orbits gave 6,889 distinct pairs without any overlaps, and direct substitution checked every positive grading certificate. The calculation concerns support words and integer homogeneity equations, independently of the ground field and of the nonzero path coefficients.
