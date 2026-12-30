# Computation: even line-parent cyclic-defect impact

Date: 2026-07-29T23:01:49+09:00

Agent: codex

Status: verified-computationally

## Question and exact scope

This replay measures the characteristic-free even line-parent cyclic-defect
theorem on the exact post-odd-line D29/G6 Profile/Route-1 residual:

```text
field label                  GF(2)
rank                         2
Cartan determinant           -1
algebra dimension            29
global-dimension bound       6
profile cover                every one/two-arrow profile
input residual               exact 96 profiles
```

The calculation evaluates only radical-layer dimensions and the cyclic
necklace formula. It does not use QPA, a presentation, or a solver.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_even_line_cyclic_defect.py
```

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_even_line_cyclic_defect.py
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

The verifier checks that this is the exact 101-profile residual and removes
the five established odd-line closures before applying the new theorem.
The input is regenerated and validated by the computation recorded in
[`rank-two-gap-forced-backward-saturation.md`](rank-two-gap-forced-backward-saturation.md).

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  even-line-cyclic-defect-d29-g6.json
```

The successful run used Python `3.12.11`. It is deterministic and has no
random seed.

## Exact result

The 96-profile input contains 24 equality events for the former `r+1` total
bound, occurring on 19 profiles. Four of those equality events have zero
cyclic budget and close exactly:

```text
D29-S039-(3,2)-P447
D29-S039-(3,2)-P612
D29-S043-(4,2)-P748
D29-S043-(4,2)-P801
```

Thus

```text
input residual        96
new closures           4
remaining             92
```

The associated proof is
[`2026-07-29-230149-even-line-cyclic-defect.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-230149-even-line-cyclic-defect.md).
This result changes the exact Route-1 residual but does not by itself advance
the certified no-counterexample frontier.
