# Rank-three dimension-29 global-dimension-three exclusion

Date: 2026-07-25T05:05:45+09:00
Agent: codex, with the dimension-29 computation and audit by
`d27_terminal_audit`
Status: proved/agent (pair/profile reductions, Ext duality, and the quadratic
relation obstruction); verified-computationally (exact dimension-29 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field with
exactly three simple modules,

```text
dim A<=29, det C(A)=-1
```

satisfies `gldim(A)>3`.

The computation directly closes the loopless strongly connected
dimension-29 frontier. Claim 94 handles reducible quivers, and Claim 145
handles all smaller dimensions. This is a bounded global-dimension
exclusion, not an infinite-global-dimension statement.

## Exact reduction

The deterministic exact census and relays give:

```text
Cartan weak compositions                         18,156,204
labeled determinant-minus-one Cartans                84,738
labeled strongly connected Cartan/arrow pairs    83,373,774
two-sided nonnegative second-syzygy pairs         29,375,310
pairs satisfying radical-cube capacity            27,824,226
pair orbits                                        2,321,165
pair-relay survivors                                     808
fixed-pair radical-profile occurrences             1,378,792
profile orbits                                      1,200,932
profile orbits surviving the base screen               41,403
terminal-relay profiles                                  321
Ext-transpose-compatible profiles                         12
compatible full Betti assemblies                           14
distinct fixed side/simple Betti systems                   76
final survivors                                              0
```

The pair-orbit size distribution is `6:4,959, 12:2,316,206`, and the
profile-orbit labeled checksum is 14,260,518. The terminal audit exhausts
646,809 integer second-Betti vectors on 642 profile sides and finds 3,348
feasible simple-side candidates before imposing cross-side Ext
compatibility.

## Final obstruction

With Cartan rows indexing terminal simples and columns indexing
`P_j=Ae_j`, minimality gives:

```text
B_n^left[i,j] = dim Ext_A^n(S_i,S_j).
```

Duality with the opposite algebra therefore requires
`B_n^right=(B_n^left)^T`. Imposing this identity in degrees two and three
leaves the 12 profiles and 14 assemblies above.

Let `R` be the arrow matrix and let `L_2` be the target-by-source
degree-two radical layer. At vertex `i`, the kernel of the natural map from
length-two self paths to `(J^2/J^3)_{i,i}` has dimension

```text
q_i = sum_m R[i,m] R[m,i] - L_2[i,i].
```

Because an ordinary quiver has no linear relations, these independent
quadratic initial relations force `B_2[i,i] >= q_i`. Every one of the 76
fixed Betti systems instead has `B_2[i,i] < q_i`. Thus no compatible
dimension-29 profile can have global dimension at most three.

As a redundant solver check, the maintained finite-projective-dimension
system is infeasible for all 76 fixed systems under both GLPK 5.0 and CBC
2.10.7, with no status disagreement.

## Durable artifacts and checks

- [`pair_relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension29-gldim3/pair_relay.py)
  and `pair-relay.json`
- [`terminal_audit.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension29-gldim3/terminal_audit.py)
  and `terminal-audit.json`
- [`filtration_closure.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension29-gldim3/filtration_closure.py)
  and `filtration-closure.json`
- [`verify.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension29-gldim3/verify.py)

The cross-artifact verifier passes. Eighteen targeted maintained-library
tests pass, as do Ruff and bytecode compilation. The complete census used
CPython 3.12.11, the maintained `lib.cartan_search` API, GLPK 5.0, and CBC
2.10.7. The main census took 2,837.105 seconds; the terminal audit and
fixed-system closure took 1.924 and 1.111 seconds.

Run the verifier from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-three-dimension29-gldim3/verify.py \
  --pilot data/cartan-determinant-counterexample/\
rank-three-dimension29-gldim3-pair-relay.json \
  --audit data/cartan-determinant-counterexample/\
rank-three-dimension29-gldim3-terminal-audit.json \
  --closure data/cartan-determinant-counterexample/\
rank-three-dimension29-gldim3-filtration-closure.json
```
