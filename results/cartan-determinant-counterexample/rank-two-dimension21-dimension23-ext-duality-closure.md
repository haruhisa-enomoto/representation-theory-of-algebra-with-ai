# Rank-two dimensions 21 and 23 arbitrary-field closures by Ext transpose

Date: 2026-07-25T10:10:03+09:00
Agent: codex, with exact computation by `ext_coupling_d21_d23`
Status: proved/agent (all-degree Ext transpose and prior frontier
reductions); verified-computationally (all eight exact joint filtration
systems)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules and `det C(A)=-1`. If

```text
dim_k A in {21,23},
```

then `gldim(A)>5`.

These are bounded exclusions. They do not assert infinite global dimension
for every algebra in either dimension.

## Exact joint systems

Claim 131 reduces the dimension-21 `gldim<=5` box to direct `(2,2)` profiles
P2, P4, and P9. Claim 141 reduces dimension 23 to profiles
`D23-S02-(5,1)-P13` and `D23-S08-(3,2)` P4, P6, P24, and P25.

For every profile, the verifier reconstructs the left and right filtration
systems at every terminal degree recorded as individually feasible. It first
rechecks all 32 source systems with both solvers. It then imposes the
all-degree split-basic identity

```text
beta_n^L(i,j) = beta_n^R(j,i).
```

The result is:

| Dimension | Profiles | Joint choices | Infeasible |
|---:|---:|---:|---:|
| 21 | 3 | 3 | 3 |
| 23 | 5 | 5 | 5 |
| **Total** | **8** | **8** | **8** |

GLPK 5.0 and CBC 2.10.7 agree throughout. Four terminal degrees are five in
every joint system except dimension-23 P6, where the left simple at vertex
zero has projective dimension four while the other three have degree five.
That system explicitly uses the required zero-padding of the shorter Betti
row and is also infeasible.

Since the individual filtration systems are necessary, and the transpose
equalities hold for every actual split-basic algebra, no profile in either
prior frontier can have global dimension at most five.

## Durable computation

The machine-readable record is
`rank-two-dimension21-dimension23-ext-duality-closure.json`.
The thin cross-artifact verifier is
[`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension21-dimension23-ext-duality/verify.py).
It checks the canonical schemas, exact labels and source layers, Cartan
dimensions and determinants, reconstructed profiles, every recorded
terminal-degree choice, source-system feasibility, and both coupled solver
statuses.

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-dimension23-ext-duality/verify.py --output \
data/cartan-determinant-counterexample/\
rank-two-dimension21-dimension23-ext-duality-closure.json
```

The computation used Python 3.12.11, GLPK 5.0, CBC 2.10.7, and the maintained
rank-generic Ext-transpose coupling in `lib/cartan_search/finite_pd.py`. The
verifier, Ruff, and Python compilation pass.

## Canonical consequence

Together with the earlier dimension-18 impossibility and the existing
bounded closures, the arbitrary-field rank-two `gldim<=5` boxes are now
closed in every dimension from 17 through 23. The stronger binary and
infinite-global-dimension subresults in dimensions 21 and 23 remain valid.
