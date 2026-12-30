# Rank-two dimension-25 global-dimension-five frontier

Date: 2026-07-25T10:55:40+09:00
Agent: codex, with discovery and audit by `d25_g5_ext_pilot`
Status: proved/agent (field-independent numerical necessities);
verified-computationally (all 1,299 profile orbits and 120 coupled systems)

## Question and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules,

```text
dim_k A=25,   det C(A)=-1,   gldim(A)<=5.
```

The computation asks which source-indexed radical-layer profiles survive the
maintained numerical necessities. It does not enumerate presentations, and a
surviving profile is not asserted realizable.

Claim 102 already gives `gldim(A)>4` in this dimension. Thus an algebra in the
box would have global dimension exactly five. Finite left and right global
dimensions agree, so the maximum terminal degree on each module side must be
five.

## Conventions and input

The input is the exact dimension-25 census
`rank-two-dimension25-gldim4-terminal-tail.json`.
Its 1,345 profiles over normalized states deduplicate to 1,299 full profile
orbits under opposition and simultaneous vertex exchange. The verifier checks
that the 31 state keys are unique and sorted before assigning stable labels.

A source-layer pair `(u_d,v_d)` records the dimensions of the two
parity-allowed degree-`d` Peirce corners, indexed by source vertex. Right-side
layers are obtained by opposition, and the corresponding layer matrices are
the transposes of the left-side matrices.

For both `A` and `A^op`, the verifier applies:

1. the all-degree and odd-degree relation-overlap capacities;
2. the three-factor window-overlap bound;
3. the all-stage finite-projective-dimension filtration systems for both
   simples and terminal degrees `1,...,5`; and
4. the all-degree Ext identity
   `beta_n^L(i,j)=beta_n^R(j,i)`, with zero-padding past a terminal degree.

All constraints are integral dimension inequalities, so this numerical screen
is independent of the coefficient field.

## Exact partition

| Stage | Excluded | Remaining |
|---|---:|---:|
| Full profile-orbit input | 0 | 1,299 |
| All-degree relation capacity | 455 | 844 |
| Odd-only relation capacity | 0 | 844 |
| Window overlap | 99 | 745 |
| Individual filtration systems | 695 | 50 |
| Ext-transpose coupling | 44 | 6 |

The 745 filtration entrants give 2,980 immediate preinfeasible systems and
11,920 integral systems sent to GLPK. The 50 coupling entrants have exactly
120 candidate terminal-degree tuples. All 120 were tested: 114 are infeasible
and six are feasible.

## Six numerical survivors

Every survivor has

```text
C=[[5,4],[9,7]].
```

| Profile | Arrows | Source-indexed radical layers | Unique `(L0,L1;R0,R1)` |
|---|---|---|---|
| `D25-S12-(2,2)-P2` | `(2,2)` | `(2,2);(2,2);(3,1);(2,2);(4,1);(0,2)` | `(5,4;5,4)` |
| `D25-S14-(3,1)-P5` | `(3,1)` | `(3,1);(1,2);(2,1);(1,2);(2,1);(1,2);(2,1);(1,0)` | `(4,5;4,5)` |
| `D25-S14-(3,1)-P18` | `(3,1)` | `(3,1);(1,3);(3,1);(1,2);(2,1);(1,1);(1,1);(1,0)` | `(4,5;4,5)` |
| `D25-S15-(3,2)-P79` | `(3,2)` | `(3,2);(2,4);(4,1);(1,2);(2,1);(1,0)` | `(4,5;4,5)` |
| `D25-S15-(3,2)-P96` | `(3,2)` | `(3,2);(2,5);(5,1);(1,1);(1,1);(1,0)` | `(4,5;4,5)` |
| `D25-S20-(5,1)-P67` | `(5,1)` | `(5,1);(3,3);(3,2);(1,2);(1,1);(0,1)` | `(5,4;5,4)` |

Here `(L0,L1;R0,R1)` lists the terminal projective dimensions for the two left
and two right simples. Each row has exactly one feasible tuple among all its
candidate tuples.

## Durable computation

- Program:
  [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension25-gldim5-frontier/verify.py)
- Machine-readable output:
  `rank-two-dimension25-gldim5-frontier.json`
- Shared code:
  [`finite_pd.py`](../../lib/cartan_search/finite_pd.py)
- Software: Python 3.12.11, GLPK 5.0, and CBC 2.10.7
- Nondeterminism: none

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension25-gldim5-frontier/verify.py --all-states \
--skip-generation-check --coupling-budget 100000 --cbc-checks 20 \
--exhaust-coupling --audit-all-coupled --output \
data/cartan-determinant-counterexample/\
rank-two-dimension25-gldim5-frontier.json
```

The canonical run took 45.16 seconds. GLPK solved all 12,040 nontrivial
systems and checked each feasible integral witness against every constraint.
CBC agreed on 20 individual-system spot checks and all 120 coupled systems.
The reusable Betti-upper-bound API and GLPK witness parser pass the focused
nine-test suite. No quotient algebra or module was constructed, so QPA is not
part of this numerical profile computation.

## Canonical implications

- The arbitrary-field dimension-25 `gldim<=5` search reduces to the six
  necessary numerical boxes above.
- Presentation-level realizability and bounded resolutions remain open for
  all six boxes.
