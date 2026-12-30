# Rank-three dimension-28 global-dimension-three exclusion

Date: 2026-07-25T04:07:47+09:00
Agent: codex, with the dimension-28 computation and audit by
`d27_terminal_audit`
Status: proved/agent (pair/profile reductions, Ext duality, and the quadratic
relation obstruction); verified-computationally (exact dimension-28 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly three simple modules,

```text
dim A<=28, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly closes the loopless strongly connected
dimension-28 frontier. Claim 94 handles reducible quivers, and Claim 139
handles all smaller dimensions. This is a bounded global-dimension exclusion,
not an infinite-global-dimension statement.

## Exact reduction

The deterministic exact census and relays give

```text
Cartan weak compositions                         13,884,156
labeled determinant-minus-one Cartans                53,118
labeled strongly connected Cartan/arrow pairs    41,228,478
two-sided nonnegative second-syzygy pairs         14,326,542
pairs satisfying radical-cube capacity            13,515,078
pair orbits                                        1,126,440
pair-relay survivors                                     339
fixed-pair radical-profile occurrences               385,371
profile orbits surviving the base screen              23,689
terminal-relay profiles                                  417
Ext-transpose-compatible profiles                         39
compatible full Betti assemblies                          137
distinct fixed side/simple Betti systems                  352
final survivors                                              0
```

The pair orbit distribution is `6:367, 12:1,126,073`. The profile census has
382,365 total orbits and labeled checksum 4,581,366. The terminal audit
exhausts all 265,970 integer second-Betti vectors on the 834 profile sides
and finds 3,593 feasible simple-side candidates before imposing cross-side
Ext compatibility.

## Final obstruction

With Cartan rows indexing terminal simples and columns indexing
`P_j=Ae_j`, minimality gives

```text
B_n^left[i,j] = dim Ext_A^n(S_i,S_j).
```

Duality with the opposite algebra therefore requires
`B_n^right=(B_n^left)^T`. Imposing this identity in degrees two and three
leaves the 39 profiles and 137 assemblies above.

Let `R` be the arrow matrix and let `L_2` be the target-by-source
degree-two radical layer. At vertex `i`, the kernel of the natural map from
length-two self paths to `(J^2/J^3)_{i,i}` has dimension

```text
q_i = sum_m R[i,m] R[m,i] - L_2[i,i].
```

Because an ordinary quiver has no linear relations, these independent
quadratic initial relations force `B_2[i,i] >= q_i`. Every one of the 352
fixed Betti systems instead has `B_2[i,i] < q_i`. Thus no compatible
dimension-28 profile can have global dimension at most three.

As a redundant solver check, the maintained finite-projective-dimension
system is infeasible for all 352 fixed systems under both GLPK 5.0 and CBC
2.10.7, with no status disagreement.

## Durable artifacts and checks

- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension28-gldim3/pair_relay.py)
  and `pair-relay.json`
- [`terminal_audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension28-gldim3/terminal_audit.py)
  and `terminal-audit.json`
- [`filtration_closure.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension28-gldim3/filtration_closure.py)
  and `filtration-closure.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension28-gldim3/verify.py)

The cross-artifact verifier passes. Eighteen targeted maintained-library
tests pass, as do Ruff and bytecode compilation. The complete census used
CPython 3.12.11 and the maintained `lib.cartan_search` API and took
1,009.856 seconds. The reproduced terminal audit and closure took 1.107 and
7.329 seconds.

Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension28-gldim3/verify.py \
  --pilot data/cartan-determinant-counterexample/\
rank-three-dimension28-gldim3-pair-relay.json \
  --audit data/cartan-determinant-counterexample/\
rank-three-dimension28-gldim3-terminal-audit.json \
  --closure data/cartan-determinant-counterexample/\
rank-three-dimension28-gldim3-filtration-closure.json
```
