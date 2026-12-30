# Stagewise flat census now retains exact compressed charts

Date: 2026-07-30T10:24:59+09:00

Agent: codex, with diagnosis and implementation by an internal agent

Status: verified-computationally (the exact regression scopes below)

## Failure and correction

The stable binary rank-two hunt reached homogeneous orbit 3 of profile
`D36-S042-(2,4)-P9666`. At degree five, the former stagewise flat census
computed a 14-dimensional linear survivor family but converted it into
`2^14` explicit tails. Degree six then added 18 coordinates and attempted
to materialize the resulting logical `2^32` Cartesian product.

At `2026-07-30T09:42:30+09:00`, the kernel OOM killer terminated that
process at `47,795,536` KiB anonymous RSS. This happened before the
degree-seven nonlinear condition and was not an intrinsic size requirement
of the exact flat locus.

The maintained census now:

1. retains every linear two-block restriction as an ordered tail-space
   basis;
2. applies the fixed-chart linear kernel before expanding a general rank
   stage;
3. applies the exact active/inactive nonlinear rank core when its
   completion-safe optimization budget permits;
4. streams span and Cartesian-product fallbacks instead of first
   materializing their complete input cube; and
5. restores the historical raw-assignment order on the true terminal
   survivors.

An optimization-budget miss has no mathematical force and falls through to
the exact streaming path. There is no coverage cap or parked mathematical
outcome.

## Exact orbit-3 regression

The regression uses the literal P9666 orbit-3 homogeneous signature, all 49
same-parity tail coordinates, and the required dimension-36 radical layers.
It intentionally stops after certifying the first nonlinear core, before
expanding the genuine degree-seven survivors.

```text
degree 6 input linear dimension             32
degree 6 output linear dimension            26
degree 6 active/inactive dimensions       6/26
degree 7 input linear dimension             29
degree 7 active/inactive dimensions      16/13
degree 7 flat active states                256
exact degree 7 flat prefixes              2^21
```

The test forbids both explicit prefix extension and materialized ambient
span calls before this core. It completed in `3.39` pytest seconds
(`5.91` seconds including environment startup) with maximum RSS
`50,164` KiB.

This is not a complete orbit-3 closure. Degrees eight and nine and the
downstream presentation/action stages remain for the autonomous runner.
The result proves only that the previous `2^32` allocation is unnecessary
and that the exact compressed prefix agrees with the established orbit-3
chart.

## Compatibility and checks

The existing P2 staged-census fixture still agrees entry-for-entry,
including terminal-tail order. A forced chart-miss regression exercises the
streaming fallback and reproduces the same exact census.

Run the focused gate from the repository root:

```bash
uv run python -m pytest -q \
  tests/test_cartan_rank_two_filtered_tail_rank.py \
  tests/test_cartan_rank_two_filtered_tail_charts.py \
  tests/test_cartan_rank_two_filtered_presentations.py \
  tests/test_cartan_filtered_family.py
```

The complete focused gate passed `92` tests. Ruff checking and formatting
also passed.

## Canonical implications

- Document compressed linear and active/inactive chart retention as part of
  the exact stagewise census in `HUNT.md`.
- Restart the stable hunt from its existing P9666 checkpoint after deploying
  this implementation.
- Do not report orbit 3, P9666, or dimension 36 as closed from this
  regression.
