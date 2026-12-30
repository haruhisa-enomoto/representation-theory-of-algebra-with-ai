# Polarized factor-order leaf-routing diagnostic

Date: 2026-08-31T14:45:42+09:00

## Command

```text
uv run python tools/research_preflight.py --profile qpa
uv run python -m py_compile \
  experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py
uv run python \
  experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --polarity-probe \
  --output data/magnitude-module-categories/factor-order-polarity-leaf-routing.json \
  > .research-scratch/magnitude-module-categories/polarity-routing-full-durable.out
```

The preflight imported the source-faithful QPA Python binding and passed its
smoke computation.  The run used the QPA Python package 0.1.0, `GF(2)`, right
modules, left-to-right path composition, and uncapped knitting.

## Scope

The verifier exhausted the established 748 terminal states: connected
positive-definite five- and six-point incidence algebras, the realizable
relation corpus, the three-vertex `s5` layer, and the configured orientations
of Dynkin `D_4`--`D_8` and `E_6`--`E_8`.

For one Claim 79 escape forest, it partitioned the canonical-leaf paths into
the `u` paths containing a monic one-mesh anchor and the `u` paths containing
an epic one-mesh anchor.  In each polarity it matched one copy of every
finite arrow orbit and every three-mesh.  For each three-mesh `X`, it then
added one further copy of `X` and tested both polarities.

## Result

```text
terminal states                                      748
polarity base-matching failures                        0
three-mesh tests                                    4,323
failures in both polarities                            0
failures in exactly one polarity                      11
```

Both polarity classes have cardinality exactly `u` in every state.  Each
class separately matches the `f+t` base demands.  Every one of the 4,323
three-meshes supports its additional copy in at least one polarity, so the
successful side matches `f+t+1` demands into `u` paths.  The successful side
cannot be fixed universally: eleven meshes in nine incidence-algebra states
fail on exactly one side, with failures occurring in both directions.

The machine-readable output records the matching profiles and all eleven
one-sided failures.  This is exact finite evidence for polarized leaf
routing in the stated corpus, not a universal proof.

## Tight-closure refinement

The closure probe was then run on all 29 five-point incidence states and on
the six six-point incidence states containing the remaining one-sided
failures.  After deleting redundant demands, the eleven forced-mesh failures
give nine distinct minimal tight closures.  Seven are non-singleton, contain
at most three demands, and have positive incidence cycle rank (one or three).
The other two are singleton trees consisting of the reserve mesh and one
polarized path.  Thus the verified corpus has no nontrivial rooted-tree tight
closure.

```text
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --incidence-quick --polarity-probe --polarity-closure-probe \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence5-minimal.out

uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --algebra-filter incidence_6_42,incidence_6_55,incidence_6_60,incidence_6_74,incidence_6_75,incidence_6_87 \
  --polarity-probe --polarity-closure-probe \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence6-minimal.out
```
