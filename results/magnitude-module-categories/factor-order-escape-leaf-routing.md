# Factor-order escape and leaf-routing diagnostic

Date: 2026-08-31T13:31:57+09:00

## Command

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --two-color-probe \
  --output data/magnitude-module-categories/factor-order-escape-leaf-routing.json \
  > .research-scratch/magnitude-module-categories/factor-order-escape-leaf-routing-two-colour.out
```

The preflight imported the source-faithful QPA Python binding and passed its
smoke computation.  The run used the QPA Python package 0.1.0, `GF(2)`, right
modules, left-to-right path composition, and uncapped knitting.

## Scope

The verifier exhausted 748 terminal states from the same four corpus
families used by the tau-orbit branch-balance diagnostics: positive-definite
connected five- and six-point incidence algebras, the realizable relation
corpus, the three-vertex `s5` layer, and all configured orientations of
Dynkin `D_4`--`D_8` and `E_6`--`E_8`.

For every state it computed the full fixed-charge factor orders and actual
nonlocal three-mesh escapes, selected distinct escape strips, contracted the
result to a directed path forest, and formed the demand graph on paths
containing one-middle canonical anchors.

## Result

```text
terminal states                               748
full-orbit two-copy matching failures           0
leaf-path two-copy matching failures             0
strict two-copy reserve failures                 0
```

The leaf-path count equals twice the one-mesh count in every state.  When a
state has at least one three-mesh, the verifier tries each three-mesh in turn
as the distinguished reserve demand; every choice admits the two additional
matched copies.

The two-colour probe constructs both complementary proper-edge-colour
forests.  Each forest separately has zero leaf or reserve failure in all 748
states.  However, the ordered pair of path labels does not separate the
occurrences of every finite orbit: there are 60 failing orbits in 22 states,
with maximum repeated-pair multiplicity three.  Exhausting every component
flip shows that none of those 22 states admits a separating proper
two-colouring; fourteen have no nonlocal cover and hence no colour choice at
all.  Thus pairwise separation is not the mechanism behind the successful
Hall matchings.

The machine-readable output records the complete leaf-matching and reserve
profiles, both complementary-forest profiles, and the separation failures.
This is finite evidence for the strict leaf-routing statement, not a
universal proof.
