# Rank-two dimension-20 arbitrary-field closure by Ext transpose

Date: 2026-07-25T09:55:15+09:00
Agent: codex, with exact computation by `d20_p20_resume` and independent
audit by `betti_duality_audit`
Status: proved/agent (Ext-duality implication and Claim-129 reduction);
verified-computationally (all eight exact joint filtration systems)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules, `dim_k A=20`, and `det C(A)=-1`. Then

```text
gldim(A) > 5.
```

This closes the complete arbitrary-field dimension-20 box at the active
bound. It does not assert that every such algebra has infinite global
dimension.

## All-degree left/right coupling

Let `S_i` be the left simples and `D S_i` the corresponding right simples.
Write `beta_n^L(i,j)` for the multiplicity of the left projective `P_j` in
degree `n` of the minimal resolution of `S_i`, and define `beta_n^R` on the
right. Split basicness and minimality give

```text
beta_n^L(i,j) = dim Ext_A^n(S_i,S_j).
```

The ordinary duality between finite-dimensional left and right modules gives

```text
Ext_A^n(S_i,S_j)
  = Ext_(A^op)^n(D S_j,D S_i)
```

at the level of dimensions. Therefore

```text
beta_n^L(i,j) = beta_n^R(j,i)
```

for every degree `n`. If one simple has a shorter resolution, its later
Betti entries are zero. This transpose condition had previously been imposed
only in degree two; imposing it in every degree is decisive here.

## Exact dimension-20 calculation

Claim 129 puts any hypothetical algebra with `gldim(A)<=5`, up to vertex
exchange and opposition, in one of six radical-layer profiles:

```text
direct (2,2): P1, P4, P6, P22, P49
direct (3,2): P20.
```

The canonical Claim-129 data record every terminal degree still feasible for
each left and right simple. P4 and P6 each have two joint choices; each other
profile has one. Rebuilding the maintained all-stage filtration systems and
adding every Ext-transpose equality gives:

| Profile | Joint terminal-degree choices | Infeasible |
|---|---:|---:|
| P1 | 1 | 1 |
| P4 | 2 | 2 |
| P6 | 2 | 2 |
| P22 | 1 | 1 |
| P49 | 1 | 1 |
| P20 | 1 | 1 |
| **Total** | **8** | **8** |

GLPK 5.0 and CBC 2.10.7 agree on all eight exact integer systems. Since the
systems are necessary for the corresponding simple resolutions, no
Claim-129 profile can occur with global dimension at most five.

## Explicit P20 certificate

P20 also has a short solver-free certificate. Seven maintained inequalities
for the left resolution of `S_0`, taken with multipliers

```text
-2, 9/5, 6/5, 2/5, 2/5, 1/5, -1/5,
```

combine to

```text
beta_5^L(0,0) - 14/5
  - (2/5)x_2,2,1 - (1/5)x_3,5,1 >= 0.
```

The auxiliary variables are nonnegative, so the integral Betti number
`beta_5^L(0,0)` is at least three. On the right, the deepest terminal
injection into the unique maximal-Loewy projective gives

```text
-beta_5^R(0,0) >= 0,
```

and hence `beta_5^R(0,0)=0`. Degree-five Ext transpose is a contradiction.
The machine-readable artifact records the seven named rows and their exact
rational multipliers.

## Durable computation

The reusable coupling is
[`couple_ext_transpose_filtration_systems`](../../lib/cartan_search/finite_pd.py).
Its targeted unit tests include zero-padding for unequal terminal degrees.
The dimension-20 verifier is
[`verify.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-ext-duality/verify.py),
and its output is
`rank-two-dimension20-ext-duality-closure.json`.

Run from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension20-ext-duality/verify.py --output \
data/cartan-determinant-counterexample/\
rank-two-dimension20-ext-duality-closure.json
```

The run used Python 3.12.11, GLPK 5.0, and CBC 2.10.7. The verifier checks
the exact six labels, profile indices, arrow pairs, source layers, all eight
terminal-degree combinations, both solver statuses, and the P20 rational
certificate. The targeted library tests, verifier, Ruff, and Python
compilation pass.

## Canonical consequence

The arbitrary-field dimension-20 `gldim<=5` frontier is empty. The stronger
infinite-global-dimension results already established for P1, P4/P6, and P49
remain valid; the new complete statement retains only the bounded conclusion
because P22 and P20 are not uniformly known to have infinite global
dimension.
