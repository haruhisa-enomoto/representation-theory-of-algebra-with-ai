# Rank-four completions and reductions through fifteen candidate interior rays

Date: 2026-09-06T08:47:32+09:00
Agent: Codex
Status: verified-computationally

The [proof and exclusion note](../../threads/g-fan-classification/notes/2026-09-06-084732-rank-three-reductions-exclude-five-completions.md)
explains exact enumeration, integral reduction comparison, and the
arbitrary-field nonrealizability of five geometric candidates.
The [first two strata](rank-four-corner-completions.md) remain the inputs
for candidate-ray counts at most ten.

The new stratum consists of every connected normal-lift-passing corner
collection with 11–15 necessary full-support rays and passing the
certified arrow tests. This selects 232 whole collections and excludes
139 by the prior algebraic certificates. No selected completion search
has a model, cone, or ray cap.

```sh
uv run python experiments/g-fan-classification/complete_corner_stratum.py --min-interior-rays 11 --max-interior-rays 15 --arrow-obstructions data/g-fan-classification/rank-four-arrow-obstructions.json --out data/g-fan-classification/rank-four-corner-completions-11-15.json
uv run python experiments/g-fan-classification/verify_corner_completions.py --input data/g-fan-classification/rank-four-corner-completions-11-15.json --out data/g-fan-classification/rank-four-corner-completions-11-15-verification.json --separation-method normals
uv run python experiments/g-fan-classification/check_rank_three_reductions.py generate data/g-fan-classification/rank-four-reductions-through-15.json --completions data/g-fan-classification/rank-four-corner-completions-0-5.json data/g-fan-classification/rank-four-corner-completions-6-10.json data/g-fan-classification/rank-four-corner-completions-11-15.json
uv run python experiments/g-fan-classification/check_rank_three_reductions.py verify data/g-fan-classification/rank-four-reductions-through-15.json
```

Backend: Python 3.12.11, SymPy 1.14.0, NumPy 2.5.1, Z3 5.0.0, all exact.
The completion run lasted from 08:34:41 to 08:38:48+09:00 on 2026-09-06.
It found 181 zero-completion cases, 46 one-completion cases, and five
two-completion cases, for 56 geometric fans. Every selected case exhausted
to UNSAT. The optional wall-normal sign condition was not enabled in this
run. The independently formulated geometry check completed at 08:40:35,
including 37,752 finite-normal cone-separation checks.

The reduction run completed at 08:45:13, and its certificate verification
at 08:45:20. It reads the 61 source fans in `rank-four-products.json`,
forms all 3,756 distinct coordinate fans obtained from their ordered
maximal-cone bases, and checks 6,066 ray reductions of all 283 geometric
fans in the three supplied completion files.

Exactly five fans fail, all completion index zero in the 11–15 file,
at atlas indices 9695, 9715, 10006, 10096, and 11967. Each of those
collections has a second inequivalent completion, index one, which passes.
All other 273 fans pass. Hence 278 possible g-fans remain, one per
surviving corner collection. They are not asserted to be algebraically
realized. Of the 1,169 arrow-compatible connected collections, 393 have
already been excluded geometrically and 498 are outside the closed scope.

The reduction certificate stores quotient bases, explicit source-basis
matches, and full failed reduction fans. Its verifier reconstructs each
quotient, checks every successful integral map, and checks each failure
against the exhaustive source-image set. Input SHA-256 digests protect
cross-file completion indices in these large ignored artifacts.

Four new local ignored data files are produced: the completion JSON and
its verification JSON, `rank-four-reductions-through-15.json`, and
`rank-four-reductions-through-15-verification.json`, all under
`data/g-fan-classification/`. The final file is the default output of the
last command.
