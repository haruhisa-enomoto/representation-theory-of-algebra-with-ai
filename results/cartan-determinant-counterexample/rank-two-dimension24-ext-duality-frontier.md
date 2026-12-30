# Rank-two dimension-24 frontier after all-degree Ext transpose

Date: 2026-07-25T10:33:18+09:00
Agent: codex
Status: proved/agent (Ext-transpose necessity);
verified-computationally (all 107 joint terminal-degree systems)

## Question and scope

Claim 140 leaves 51 source-indexed radical-layer profiles for a split-basic
two-simple algebra over an arbitrary field with

```text
dim_k A=24,   det C(A)=-1,   gldim(A)<=5.
```

This computation tests every joint choice of the four terminal projective
dimensions that survived the individual left and right filtration screens.
It is an exact numerical necessity test. It neither enumerates presentations
nor asserts that a surviving numerical profile is realizable.

## Conventions and encoding

The four systems are ordered

```text
left S0, left S1, right S0, right S1.
```

For each recorded terminal degree, the verifier reconstructs the maintained
all-stage finite-projective-dimension filtration system. It then imposes the
split-basic all-degree identity

```text
beta_n^L(i,j) = beta_n^R(j,i),
```

zero-padding each Betti row beyond its recorded terminal degree. A second
version also retains the all-degree overlap-capacity constraints used in the
Claim-140 frontier. The profile normalization is the Claim-140 normalization
up to opposition and simultaneous exchange of the two vertices.

## Implementation

- Program:
  [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension24-ext-duality/verify.py)
- Shared implementation:
  [`finite_pd.py`](../../lib/cartan_search/finite_pd.py)
- Machine-readable output:
  `rank-two-dimension24-ext-duality-frontier.json`
- Software: Python 3.12.11, GLPK 5.0, and CBC 2.10.7
- Nondeterminism: none

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension24-ext-duality/verify.py --output \
data/cartan-determinant-counterexample/\
rank-two-dimension24-ext-duality-frontier.json
```

GLPK parses and checks a complete integral witness whenever it reports
feasibility. CBC independently audits every status. The focused shared-library
test suite includes a feasible GLPK witness whose long variable name is wrapped
onto two output lines.

## Result

There are 107 joint terminal-degree combinations across the 51 profiles.

| System | Infeasible | Feasible |
|---|---:|---:|
| Base filtration plus Ext transpose | 96 | 11 |
| With all-degree overlap capacities | 96 | 11 |

GLPK and CBC agree in all 214 solver comparisons. The same 11
profile/terminal-degree boxes survive both systems:

| Profile | `(pd_L S0, pd_L S1, pd_R S0, pd_R S1)` |
|---|---|
| `D24-S04-(2,2)-P1` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P13` | `(4,5,4,5)` |
| `D24-S04-(2,2)-P14` | `(4,5,4,5)` |
| `D24-S04-(2,2)-P22` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P30` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P109` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P112` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P117` | `(5,4,5,4)` |
| `D24-S04-(2,2)-P142` | `(5,4,5,4)` |
| `D24-S05-(2,3)-P93` | `(4,5,4,5)` |
| `D24-S05-(2,3)-P117` | `(4,5,4,5)` |

Thus the other 40 profiles, and 96 of the 107 joint terminal-degree choices,
cannot occur when `gldim(A)<=5`.

## Binary intersection

Claims 149, 154, 158, 162, and 167 already close P109, P142, P14, P112, and
P13 over `GF(2)`. Their intersection with the 11 numerical survivors leaves
exactly six binary profile boxes:

```text
D24-S04-(2,2)-P1
D24-S04-(2,2)-P22
D24-S04-(2,2)-P30
D24-S04-(2,2)-P117
D24-S05-(2,3)-P93
D24-S05-(2,3)-P117
```

These six are unresolved boxes, not examples of algebras of finite global
dimension.

## Canonical implications

- Replace the 51-profile arbitrary-field dimension-24 frontier by the 11
  Ext-compatible profile/terminal-degree boxes above.
- Replace the former upper bound of 42 binary boxes by the exact six-profile
  binary frontier above.
