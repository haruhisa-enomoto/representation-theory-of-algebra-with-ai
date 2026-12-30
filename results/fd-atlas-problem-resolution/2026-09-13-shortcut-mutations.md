# A triangular seed for derived global-dimension spread

Date: 2026-09-13T15:56:04+09:00
Agent: /root
Evidence: verified-computationally over GF(5), within the scopes below

This is a bounded construction diagnostic for FDA23-045, screened during
the standalone Atlas resolution campaign. It does not resolve that question
or replace FDA23-066 as the campaign's primary target.

## Input and conventions

The seed has vertices 1,2,3 and arrows a:1→2, b:2→3, c0,c1:1→3,
with the single zero relation ab=0. Paths are multiplied in traversal
order. The algebra has dimension 7 and global dimension 2.

Engine: qpa-rust 0.1.0 through the Python binding; field GF(5); right
modules. The session's `qpa` preflight passed. Each accepted mutation uses
the established kernel criterion, complete endomorphism presentation,
and opposite-ring convention from the
[September 9 record](../../threads/fd-atlas-problem-resolution/notes/2026-09-09-213500-two-term-mutations-and-the-global-dimension-boundary.md).
These checks establish derived equivalences at the computed field scope.
No characteristic-zero transfer is asserted.

## Completed scope and operational stops

All left and dual two-term mutations through depth two completed, giving
11 path-labelled nodes including the seed. Global dimensions are 2 and 3;
the largest algebra dimension is 28. No isomorphism deduplication is claimed.

A selected alternating word also completed the following steps. L and R
are the left and dual moves; the vertex indices are zero-based and refer
to the engine's current presentation at each step.

| Mutation word | Algebra dimension | Global dimension |
|---|---:|---:|
| empty | 7 | 2 |
| L2 | 12 | 2 |
| L2 L0 | 28 | 3 |
| L2 L0 L2 | 52 | 3 |
| L2 L0 L2 L0 | 84 | 3 |

The next two requested steps were not completed. The initial size-growing
beam, a module-only traversal, and the longer word were explicitly stopped
during expensive mutations. All three processes terminated with exit code
143; none remains running. Their prefixes are incomplete evidence, not
exhausted searches or obstructions to the pending moves. The module-only
run showed that excluding complex tilts did not remove the expensive step.

Growing algebra dimension has again failed to exhibit growing global
dimension in the completed steps. Neither the displayed dimension pattern
nor the observed global dimension three is extrapolated to further steps.
The result supports changing the construction strategy, rather than merely
extending this branch on the basis of algebra size.

## Reproduction and data manifest

Program: [probe_two_term_mutations.py](../../experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py).
The new `shortcut` seed family leaves the original cyclic seeds available.
The `word` mode computes only the named moves, avoiding unrelated expensive
branches. `--modules-only` excludes nonmodule two-term complexes.

All commands start with
`uv run python experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py --seed-family shortcut`.
The remaining arguments and saved outputs are:

| Arguments | Data file | Recorded scope |
|---|---|---|
| `--mode tree --seeds 2 --depth 2` | `depth-two.jsonl` | Complete: 11 nodes |
| `--mode beam --seeds 2 --depth 12 --width 3 --record-limit 100` | `beam-prefix.jsonl` | Incomplete: 13 accepted-move records |
| `--modules-only --mode tree --seeds 2 --depth 3` | `module-tree-prefix.jsonl` | Incomplete: 4 visited-node records |
| `--mode word --seeds 2 --word L2 L0 L2 L0 L2 L0` | `word-prefix.jsonl` | Incomplete request: seed and first 4 steps |

All four files, plus `summary.json` containing exact commands, conventions,
counts and terminal statuses, are under
`data/fd-atlas-problem-resolution/shortcut-mutations/`.
To reproduce only the completed alternating word, use
`--mode word --seeds 2 --word L2 L0 L2 L0`.

The new word mode agreed with the already computed overlapping paths.
The seed has the expected elementary presentation and global dimension,
and the completed depth-two traversal was not repeated for identical bytes.
The supporting mutation and homotopy-endomorphism library was unchanged.

FDA23-045 and FDA23-066 remain unresolved. The Atlas resolved count stays
eleven, and the full-resolution goal remains active.
