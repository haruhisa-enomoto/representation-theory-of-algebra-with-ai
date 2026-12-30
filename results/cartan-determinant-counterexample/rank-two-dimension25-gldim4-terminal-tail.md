# Rank-two dimension-25 global-dimension-four exclusion

Date: 2026-07-24T18:21:09+09:00
Agent: codex, with independent theory, census, convention, and implementation
audits by `rank2_g4_theory` and `rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=25,       det C(A)=-1.
```

Then

```text
gldim(A)>4.
```

This is a strict bounded-global-dimension exclusion. It does not prove
infinite global dimension and does not include nonsplit basic algebras.

## Terminal radical-tail obstruction

Claim 94 reduces a hypothetical example to global dimension exactly four.
Use Claim 95's strict opposite left/right Loewy orders. On either module
side, let `P_u` be the long projective and `P_v` the short one, and write

```text
a=C[u,u],       b=C[u,v],       r=dim Ext^1(S_v,S_u),
y=dim Ext^2(S_v,S_v).
```

The terminal part of the short simple's minimal resolution is

```text
Q_2=P_u^(b+r) direct-sum P_v^y,
Q_3=P_v^(a+1+y),
```

with an injection `Q_3 -> JQ_2`. For every `t>=0`, restriction gives

```text
J^t Q_3 -> J^(t+1) Q_2.
```

Thus, for each simple `S_j`,

```text
(a+1+y)[J^t P_v:S_j]
 <= (b+r)[J^(t+1)P_u:S_j] + y[J^(t+1)P_v:S_j].       (*)
```

At `t=1`, the long-simple coordinate is the quadratic-shift inequality
already used in Claims 95 and 101. At `t=2`, the long-simple coordinate is

```text
(a+1)(b-r) <= (b+r)(a-1-h_2(u)),                     (**)
```

where `h_2(u)=dim J^2P_u/J^3P_u`. The unknown `y` cancels because the
long-simple multiplicity in both `J^2P_v` and `J^3P_v` is `b-r`.
The same inequality is necessary for the opposite algebra.

This uses actual radical submodules and composition multiplicities. It is
field-independent and permits arbitrary filtered higher-degree relation
tails.

## Exact dimension-25 census

There are `18` labeled determinant-minus-one Cartan matrices in five
orbits. Six labeled Cartans in two orbits support Claim-14 arrow pairs:

```text
C1=[[5,2],[13,5]],       C2=[[5,4],[9,7]].
```

They give `104` labeled Cartan-arrow states and `31` normalized state
orbits. Exact necessary radical-layer enumeration gives:

```text
profiles over normalized states                  1,345
equal left/right projective Loewy lengths          391
same left- and right-long vertex                    430
quadratic-shift failure                             510
old-screen residual                                  14
```

The 14 residuals occur only in five states:

| Cartan | Arrows | Residual profiles | Failure of `(**)` |
|---|---:|---:|---|
| `C1` | `(3,1)` | 3 | both sides |
| `C2` | `(2,2)` | 5 | right |
| `C2` | `(2,2)` | 2 | both sides |
| `C2` | `(2,3)` | 2 | right |
| `C2` | `(5,1)` | 1 | both sides |
| `C2` | `(6,1)` | 1 | both sides |

Hence seven residuals fail `(**)` on both module sides and seven fail it on
the right side. None remains.

The complete labeled frontier has `5,048` profiles. Its old-screen partition
is

```text
1,504 + 1,656 + 1,838 + 50,
```

and the 50 labeled residuals all fail `(**)` on at least one side. The full
symmetry quotient has `1,299` profile orbits; the normalized storage has 46
harmless residual-stabilizer duplicates. The 14 normalized residuals are 14
distinct full profile orbits.

## Verification and implementation

The maintained computation records every profile and every terminal-tail
constraint. A separate standard-library census reproduced the Cartans,
arrow states, profiles, symmetry counts, and old-screen partition. A fresh
terminal-tail evaluator independently reproduced every constraint,
feasibility bound, and status, with zero discrepancies. Both audits checked
the repository and opposite-algebra conventions.

- Program:
  [`rank-two-dimension25-gldim4-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim4-terminal-tail.py)
- Machine-readable result:
  `rank-two-dimension25-gldim4-terminal-tail.json`
- Maintained screen:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python integer and finite combinatorial arithmetic,
  Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: mathematical output and ordering are deterministic; recorded
  timings vary by run
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim4-terminal-tail.py \
  --jobs 3 \
  --output data/cartan-determinant-counterexample/rank-two-dimension25-gldim4-terminal-tail.json
```

## Canonical implications

- Extend the split-basic rank-two determinant-minus-one `gldim>4` boundary
  through dimension `25` over every field.
- Any split-basic two-simple counterexample of global dimension at most four
  has dimension at least `26`.
- Retain all radical-tail restrictions `(*)` as a reusable screen for later
  rank-two dimensions.
