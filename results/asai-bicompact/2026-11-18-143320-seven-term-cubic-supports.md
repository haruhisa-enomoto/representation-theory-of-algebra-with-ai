# Seven cubic terms with three repeated arrows on every cut

Date: 2026-11-18T14:33:20+09:00
Agent: OpenAI Codex
Status: verified-computationally for the finite support and certificate statements below.

The input consists of seven distinct triples of arrow labels. Every cut has multiplicities (3,2,2) or (2,2,2,1). Each triple is one path term. The enumeration forgets ordinary vertex incidences, so covers every composable instance of each admitted pattern. Renamings of the arrow labels on each axis, permutations of the seven term positions and permutations of the three axes give the equivalence on supports. The arithmetic justification for permuting axes in the geometric results is the [cyclic cut theorem](../../threads/asai-bicompact/notes/2026-11-18-143029-cyclic-cuts-of-a-cubic-tensor-and-seven-terms-with-two-repeated-arrows.md).

There are 105 partitions of seven positions of each allowed multiplicity type. Fix either standard first partition and an unordered pair of the 210 possible remaining partitions. This gives 44,310 anchored triples of partitions, of which 38,270 describe seven distinct terms. For each choice of the first axis the program enumerates all position permutations putting it into the relevant standard form and sorts the remaining two partitions. These are exactly the representatives of an orbit among the anchored triples. The disjoint orbit sizes exhaust the direct count of admissible anchored triples. There are 352 orbits, with 45, 118, 130 and 59 having sorted sizes (3,3,3), (3,3,4), (3,4,4) and (4,4,4), respectively.

| Certificate used | Orbits |
|---|---:|
| Enough slices supported on a single row or a single column | 290 |
| Two unmarked cuts covering all terms, with at least one lifted cut Dynkin | 54 |
| One triple private on all three axes | 2 |
| Integral coefficient normalization and an explicit eigenbasis grading in characteristic zero | 2 |
| Integral coefficient normalization | 4 |

In the grading records each triple has total degree zero. On one of the two unmarked cuts there is at most one arrow or the two chosen arrows have different degrees. The degrees come from the exact rational nullspace of the incidence matrix. For a normalization certificate the specified seven columns have nonzero integer determinant. For each eigenbasis certificate the three integer matrices annihilate the all-one tensor under the infinitesimal action and have characteristic polynomial t(t²+4). The [seven-term proof and remaining four tensors](../../threads/asai-bicompact/notes/2026-11-18-143420-seven-cubic-terms-in-positive-characteristic-and-four-normalized-tensors.md) give the field hypotheses under which these certificates imply Asai.

The [enumeration program](../../experiments/asai-bicompact/2026-11-18-143320-seven-term-cubic-supports.py) uses Python 3.12.11 and SymPy 1.14.0 with exact integer and rational arithmetic. It has no random inputs. From the repository root run

    uv run python experiments/asai-bicompact/2026-11-18-143320-seven-term-cubic-supports.py

The 352 representatives, their anchored orbit sizes and their individual certificates are in data/asai-bicompact/2026-11-18-143320-seven-term-cubic-supports.json, SHA-256 8b8cc9c96d97e59fad4f78e62bca9a88ffd851d89d159e5e2f2de70ddde5c1cb. Direct substitution in the output checked the covering, degree-distinction and common-row or common-column conditions. The coefficient and eigenbasis checks are exact identities. This computation classifies the finite support patterns. The all-dimension and field consequences use the mathematical proof.
