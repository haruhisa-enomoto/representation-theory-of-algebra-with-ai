# Computation: odd line-parent cyclic-defect impact

Date: 2026-07-29T20:33:21+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

This replay measures the characteristic-free odd line-parent cyclic-defect
theorem on the complete current D29/G6 Profile/Route-1 residual:

```text
field label                  GF(2)
rank                         2
Cartan determinant           -1
algebra dimension            29
global-dimension bound       6
profile cover                every one/two-arrow profile
input residual               exact 101 profiles
```

The computation evaluates only radical-layer dimensions and the cyclic
necklace formula. It does not use QPA, a presentation, or a solver.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_line_parent_cyclic_defect.py
```

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_line_parent_cyclic_defect.py
```

The verifier independently evaluates

```text
B_(m-1)
 =sum_(j<m)
    (2N^j-h_(2j)(0)-h_(2j)(1)-nu_j(N))
```

and compares its closures with the maintained
`rank_two_all_degree_line_child_certificate`.

## Inputs and local output

Input:

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

That input is regenerated and validated by the computation recorded in
[`rank-two-gap-forced-backward-saturation.md`](rank-two-gap-forced-backward-saturation.md).

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  line-parent-cyclic-defect-d29-g6.json
```

The run used Python `3.12.11`. It is deterministic and has no random seed.

## Exact result

The 101-profile input contains 37 equality events for the former
`r+1` total bound, occurring on 36 profiles:

```text
next degree 6       35 events
next degree 8        2 events
```

The cyclic-defect refinement closes exactly:

```text
D29-S039-(3,2)-P434
D29-S039-(3,2)-P461
D29-S039-(3,2)-P662
D29-S039-(3,2)-P672
D29-S043-(4,2)-P799
```

All five have cyclic budget zero and attain the old `r+1` bound. Thus

```text
input residual       101
new closures           5
remaining             96
```

The associated proof and profile interpretation are in
[`2026-07-29-203321-odd-line-cyclic-defect.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-203321-odd-line-cyclic-defect.md).
This result changes the exact Route-1 residual but does not by itself advance
the certified no-counterexample frontier.
