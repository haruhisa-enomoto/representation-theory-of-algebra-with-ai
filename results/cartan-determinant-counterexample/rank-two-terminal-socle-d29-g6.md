# Computation: terminal projective-socle capacity on the D29/G6 residual

Date: 2026-07-29T06:12:04+09:00

Agent: codex

Status: verified-computationally

## Question and scope

This computation asks how much the characteristic-free terminal
projective-socle inequality removes from the exact current Route-1 residual at
algebra dimension 29 and global-dimension bound six.

The input consists of all 119 canonical numerical profiles that survived the
previous complete `D29/G6` Route-1 cover with
`min(arrow_counts)<=2`. The originating profile campaign is over `GF(2)`;
the new inequality itself is field-independent.

## Conventions and encoding

Radical-layer matrices use rows indexed by the terminal simple and columns
indexed by the source projective. Source-indexed layer pairs describe right
projectives; transposing the Cartan, arrow, and radical-layer matrices gives
the opposite side.

For a terminal segment

```text
0 -> P_l^m -> P_l^a + P_t^x -> ...
```

the added integral constraint is

```text
v_j beta_(n-1,t) <= sigma_hat_j beta_(n,l),
```

where `P_l` and `P_t` are the shorter and longer projectives,
`v_j=[J^(L-1)P_t:S_j]`, and `sigma_hat_j` is the profile-only upper bound on
`[soc P_l:S_j]`. It is applied only in terminal degree `n>=2` and when the
relevant outgoing-arrow count is positive.

## Implementation

- Program:
  [`verify_terminal_socle_capacity.py`](../../experiments/cartan-determinant-counterexample/verify_terminal_socle_capacity.py)
- Maintained implementation:
  [`terminal_socle.py`](../../lib/cartan_rank_two/terminal_socle.py) and
  [`route1.py`](../../lib/cartan_campaign/route1.py)
- Backend: exact Route-1 integer systems; GLPK with exact Z3 QF_LIA audits
- Versions: Python 3.12.11, `swiglpk` 5.0.13, `z3-solver` 5.0.0.0,
  Route-1 schema `cartan-campaign-route1-v10`
- Exact command from the repository root:

```bash
uv run python experiments/cartan-determinant-counterexample/verify_terminal_socle_capacity.py
```

- Nondeterminism: none

QPA is not used in this profile-level calculation.

## Output

- Baseline:
  `data/cartan-determinant-counterexample/terminal-socle-d29-g6-20260729/baseline-119.json`
- Discovery audit:
  `data/cartan-determinant-counterexample/terminal-socle-d29-g6-20260729/audit-119-to-110.json`
- Maintained-code replay:
  `data/cartan-determinant-counterexample/terminal-socle-d29-g6-20260729/production-replay.json`

The decisive invariants in the replay are:

```text
input profiles       119
newly closed           9
remaining            110
exact audit calls     337
```

The nine closed profiles are:

```text
D29-S019-(4,2)-P106
D29-S019-(4,2)-P175
D29-S019-(4,2)-P200
D29-S019-(4,2)-P209
D29-S022-(5,2)-P66
D29-S043-(4,2)-P421
D29-S043-(4,2)-P689
D29-S043-(4,2)-P792
D29-S047-(5,2)-P563
```

All nine closure artifacts pass the maintained Route-1 validator. Among their
individual terminal-degree systems, 54 infeasible rows carry exact Z3 audits.

## Result

The exact residual falls from 119 to 110 profiles. This is a strict useful
reduction, but it does not close the `D29/G6` residual and it does not enlarge
the established counterexample-free dimension frontier by itself.

The same screen was checked separately against the currently expensive
dimension-32 profile `D32-S026-(3,3)-P2605` and the 41 dimension-32 profiles
already sent through presentations; it closes none of them. The autonomous
dimension-32 hunt therefore remained uninterrupted.

## Canonical implications

The finite count belongs in the current Route-1 frontier description. The
underlying unrestricted theorem belongs to Claim 43.
