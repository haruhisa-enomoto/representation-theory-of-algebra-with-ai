# Computation: all-degree transverse line collapse impact

Date: 2026-08-01T10:02:03+09:00

Agent: claude

Status: verified-computationally

## Question and exact scope

This replay measures the characteristic-free all-degree transverse line
collapse (Claim 61) on the exact post-cyclic-defect, post-tensor-ceiling
D29/G6 Profile/Route-1 residual:

```text
field label                  GF(2)
rank                         2
Cartan determinant           -1
algebra dimension            29
global-dimension bound       6
profile cover                every one/two-arrow profile
input residual               exact 89 profiles
```

The calculation evaluates only radical-layer dimensions. It does not use
QPA, a presentation, or a solver.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_all_degree_transverse_line_collapse.py
```

Run from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_all_degree_transverse_line_collapse.py
```

The verifier independently applies, for every line layer
`layers[n-1]=(r,1)` up to orientation with `n>=3`,

```text
h_(n+1)(0)+h_(n+1)(1)<=r
```

and compares its closures with the maintained
`rank_two_all_degree_line_child_certificate` in both the new
(collapse-on) and legacy (collapse-off) forms. The supporting GF(2)
falsification sweep of the tensor theorem itself is

```text
experiments/cartan-determinant-counterexample/
  transverse_line_collapse_gf2_search.py
```

with its exact case counts recorded in the proof note.

## Inputs and local output

Input:

```text
data/cartan-determinant-counterexample/
  backward-saturation-gap-d29-g6-20260729/audit-110-to-101.json
```

The verifier checks that this is the exact 101-profile residual and
removes the twelve established closures (five odd-line and four even-line
cyclic-defect, three tensor-ceiling) before applying the new theorem,
asserting the exact 89-profile input.

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  all-degree-transverse-line-collapse-d29-g6.json
```

The successful run used Python `3.12.11`. It is deterministic and has no
random seed.

## Exact result

The 89-profile input contains 168 line-transition events at degrees
`n>=3`. Exactly 47 of them meet the former `r+1` total bound with
equality; every one of those closes under the new `r` bound, and no other
event closes. By line degree the closure events split as

```text
line degree 4      12
line degree 5      27
line degree 6       6
line degree 7       2
```

The 47 closure events land on exactly 32 profiles:

```text
D29-S019-(4,2)-P83
D29-S039-(3,2)-P242   D29-S039-(3,2)-P245   D29-S039-(3,2)-P277
D29-S043-(4,2)-P233   D29-S043-(4,2)-P277   D29-S043-(4,2)-P301
D29-S043-(4,2)-P304   D29-S043-(4,2)-P412   D29-S043-(4,2)-P426
D29-S043-(4,2)-P439   D29-S043-(4,2)-P558   D29-S043-(4,2)-P591
D29-S043-(4,2)-P608   D29-S043-(4,2)-P618   D29-S043-(4,2)-P684
D29-S043-(4,2)-P698   D29-S043-(4,2)-P706   D29-S043-(4,2)-P715
D29-S047-(5,2)-P211   D29-S047-(5,2)-P279   D29-S047-(5,2)-P292
D29-S047-(5,2)-P301   D29-S047-(5,2)-P416   D29-S047-(5,2)-P426
D29-S047-(5,2)-P482   D29-S047-(5,2)-P490   D29-S047-(5,2)-P499
D29-S047-(5,2)-P570
D29-S051-(6,2)-P285   D29-S051-(6,2)-P294   D29-S051-(6,2)-P347
```

Thus

```text
input residual        89
new closures          32
remaining             57
```

The associated proof is
[`2026-08-01-093450-all-degree-transverse-line-collapse.md`](../../threads/cartan-determinant-counterexample/notes/2026-08-01-093450-all-degree-transverse-line-collapse.md).
This result changes the exact Route-1 residual but does not by itself
advance the certified no-counterexample frontier.
