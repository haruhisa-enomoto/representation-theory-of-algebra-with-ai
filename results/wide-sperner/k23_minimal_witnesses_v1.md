# K_{2,3} insertion-lock minimal witnesses (certified)

- Date: 2026-07-13  Agent: claude  Thread: wide-sperner
- Script: `experiments/wide-sperner/k23_minimal_witnesses.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/k23_minimal_witnesses.py`
- Data: `data/wide-sperner/k23_minimal_witnesses_v1.json`
- Wide posets solely from the owner's FD-applet.

## Conventions

Thin window = rank-two interval with exactly two middles; a
non-degenerate K_{2,3} lock = six thin windows on five same-rank
elements in K_{2,3} incidence with six pairwise distinct lower
endpoints and (equivalent, by the dichotomy lemma) six pairwise
distinct upper endpoints.  This is precisely the first unresolved
six-path insertion lock of notes 2026-07-12-0028/-0048.

## Verdict

- L* = M_3 x M_3 (25 elements): lattice=True, graded, 2-thick, Whitney [1, 6, 11, 6, 1], thin windows=36, non-degenerate K23 locks=6, strongly Sperner=True.
- wide(k(A_2 u A_2)) from the applet: 25 wides, isomorphic to L*: True, locks=6.
- wide(kA_5 linear) (CONNECTED hereditary, |NC(A_5)|=132 check: True): locks=36.

ALL PASS: **True**

Consequence: the six-path insertion lock occurs in wide(A) for
representation-finite hereditary algebras, connected included;
the '(prove) impossible in representation-finite scope' branch of
the 2026-07-12-0102 handoff is closed negatively.
