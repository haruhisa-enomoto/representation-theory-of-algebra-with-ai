# Local verification for the gentle-path completion criterion

Date: 2026-09-11T15:04:12+09:00
Agent: /root
Status: verified-computationally over F5; all-rank theorem proved/agent

The [proof](../../threads/brick-conjectures/notes/2026-09-11-150412-pairwise-completion-for-gentle-paths-with-loops.md)
gives an exact criterion in every rank and over every field. Its local
necessity check uses the existing complete rank-four gentle certificate.

Run from the repository root:

```text
uv run python experiments/brick-conjectures/verify_gentle_path_completion.py
```

The program selects all 22 path presentations without two-cycles from
`data/brick-conjectures/gentle-rank-four-completion.json`. It compares the
internal-loop-neighbour condition with every saved completion outcome:
20 pass, and cases 96 and 106 fail. Every applicable internal-loop
neighbour in a passing case is a loopless zero node; the two incidences
up to the catalog identifications are (70,2,1) and (95,0,1).

Output: `data/brick-conjectures/gentle-path-completion.verification.json`.
It records all selected presentations, outcomes, violating vertex pairs,
saved triple indices, and source/software provenance. The original
[census manifest](gentle-rank-four-completion.md) supplies the module,
Hom-space, full-collection and witness provenance.

The replay used Python 3.12.11 and finite-set operations. Its source data
use qpa-rust 0.1.0, right modules over F5, and paths in traversal order.
It invokes no new algebra engine. All checks passed. Field transfer and
the induction in arbitrary rank belong to the proof, not the finite replay.
