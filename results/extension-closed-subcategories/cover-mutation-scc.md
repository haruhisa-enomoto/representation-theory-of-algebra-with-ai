# Verification of completed-graph cover mutation

Date: 2026-10-09T22:53:48+09:00
Agent: Codex /root
Status: verified-computationally for the preserved inputs below.

The [general proof](../../threads/extension-closed-subcategories/notes/2026-10-09-225348-completed-implication-graphs-give-cover-mutation.md)
identifies sink strongly connected components of the completed implication
graph with all upper-cover differences. This report checks the implementation
against previously enumerated closed supports; it does not supply the proof
over algebraically closed fields.

| Input | Field | Closed supports | Covers | Lower supports where completion changes raw sinks |
| --- | --- | ---: | ---: | ---: |
| k[x]/(x⁴) | F₅ | 3 | 2 | 0 |
| 1→2←3 | F₅ | 35 | 76 | 0 |
| two-cycle, all length-three paths zero | F₅ | 29 | 60 | 0 |
| inward D₄ | F₂ | 361 | 1167 | 0 |
| standard D₂ | F₂ | 146 | 384 | 3 |
| nonstandard D₂ | F₂ | 146 | 384 | 3 |
| standard D₂ | F₄ | 146 | 384 | 0 |
| nonstandard D₂ | F₄ | 146 | 384 | 0 |

All resulting cover lists agree exactly with minimal proper supersets in
the preserved closed-support lists. The F₂/F₄ difference in raw sinks is
only a recorded field effect; no field-extension investigation or inference
to an algebraic closure is made. The completed rule works in all cases.

## Method and inputs

The program uses actual middle-term supports to form binary implications,
including self-extension rules. It constructs the raw graph, completes it,
and checks each final sink against every implication. It then compares the
result with covers computed by inclusion in the independent preserved list
of all closed supports. The source module tables are reused, not re-audited.
An abstract three-vertex Horn fixture separately exercises the merger of
components caused by a two-premise rule.

Module encodings and original backend provenance are documented in
[the original four-graph report](../enomoto-questions/eno011-extension-check.md),
[the D₂ module report](ar-extension-realization.md), and
[the D₂ cover report](cover-orthogonality-from-tables.md).
The new run uses Python 3.12.11 integer/set postprocessing only, with no
QPA operation, randomness, or cutoff. The output retains source-file hashes,
all initial and final sink sets, each inserted edge's rule and component,
and final adjacency masks.

## Reproduction and local artifact

Run from repository root:

```text
uv run python experiments/extension-closed-subcategories/cover_mutation_scc.py
```

Inputs:

- `data/enomoto-questions/eno011-extension-check.json`;
- `data/extension-closed-subcategories/d2-extension-tables.json`;
- `data/extension-closed-subcategories/cover-orthogonality-from-tables.json`.

Output: `data/extension-closed-subcategories/cover-mutation-scc.json`.
It is local and untracked. The tracked program, the counts above, and the
input regeneration instructions in the linked source reports preserve the
reproducible record when that output is unavailable. Date fields may vary.
