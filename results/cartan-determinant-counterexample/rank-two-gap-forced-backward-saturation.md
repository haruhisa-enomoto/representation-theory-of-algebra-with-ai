# Computation: gap-forced backward saturation on D29/G6

Date: 2026-07-29T07:59:23+09:00

Agent: codex

Status: verified-computationally

## Scope

The input is the exact 110-profile D29/G6 Route-1 residual after the terminal
projective-socle screen. The originating profile campaign is over `GF(2)`;
the saturation-gap and backward-packing theorem applied here is
characteristic-free.

## Program and command

- Program:
  [`verify_backward_saturation_gap.py`](../../experiments/cartan-determinant-counterexample/verify_backward_saturation_gap.py)
- Maintained APIs:
  `rank_two_backward_saturation_certificate` and Route-1 schema
  `cartan-campaign-route1-v11`
- Python: 3.12.11
- QPA: not used
- Nondeterminism: none

Exact command from the repository root:

```bash
uv run python experiments/cartan-determinant-counterexample/verify_backward_saturation_gap.py
```

Input:

```text
data/cartan-determinant-counterexample/
  terminal-socle-d29-g6-20260729/production-replay.json
```

Output:

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

## Result

```text
input profiles       110
newly closed           9
remaining            101
```

The nine exact closures are:

```text
D29-S039-(3,2)-P43
D29-S039-(3,2)-P227
D29-S039-(3,2)-P278
D29-S039-(3,2)-P593
D29-S043-(4,2)-P45
D29-S043-(4,2)-P212
D29-S043-(4,2)-P414
D29-S043-(4,2)-P539
D29-S043-(4,2)-P686
```

Each machine row contains the full profile and exact strengthened
backward-saturation certificate. The expected ordered closure list is
asserted by the verifier.

## Tests

The focused library, Route-1, validator, and resume suites were run with:

```bash
PYTHONPATH=. uv run pytest -q \
  tests/test_cartan_rank_two_commutators.py \
  tests/test_cartan_campaign.py \
  tests/test_cartan_campaign_resume.py
```

All 191 tests passed.
