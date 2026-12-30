# Pair-signature separation is stronger than leaf routing

Date: 2026-08-31T14:08:35+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note closes a tempting strengthening of Claim 80.  Give an occurrence
the ordered pair of canonical-leaf paths containing it in the two
complementary escape forests.  One might hope to replace finite-orbit hook
stitching by choosing the edge colours so that this pair distinguishes all
occurrences in every finite arrow-translation orbit.

That assertion is false in the exact terminal corpus.  The obstruction is
`verified-computationally` in the scope below.  It does not refute strict leaf
routing: both complementary forests still pass every leaf matching and
strict-reserve test.

## 1. The proposed separation

Fix a proper two-edge-colouring of Claim 80's escape incidence graph.  Write
`P_0(a),P_1(a)` for the path components containing an arrow occurrence `a`
in the two selected forests.  The proposed strengthening was that

```text
a -> (P_0(a),P_1(a))
```

is injective on each finite arrow-translation orbit.  Each connected
component of the escape incidence graph has exactly two alternating edge
colourings, interchanged by a colour flip.  The verifier therefore tests all
component flips whenever a repeated pair occurs.

## 2. Exact obstruction

Across the 748 terminal states, the deterministic alternating colouring has
60 finite-orbit failures.  The repeated pair has multiplicity two or three.
These failures occur in 22 states.  Every one of those states has at most
seven escape-incidence components, so exhaustive testing of all component
flips is exact; none admits a proper edge-colouring separating every finite
orbit.

Fourteen of the 22 states have no nonlocal three-mesh cover at all.  Their
two forests are identical, and there is no edge colour to change.  A smallest
displayed pattern has three finite demands with neighborhoods

```text
F_0 : {a,b,c,d},
F_1 : {b,c,d,e},
F_2 : {a,c,d,f}.
```

Individual occurrences fold onto the same path pair, but the union still
has six resources, exactly the two units required for the three demands.
This shows concretely why occurrence separation is stronger than the Hall
capacity actually needed.

At the same time, for both complementary forests in every one of the 748
states, the verifier finds

```text
leaf two-copy matching failures                 0,
strict two-copy reserve failures                0.
```

## 3. Consequence for the campaign

Do not seek a recolouring or a refinement by the defect excess `g` whose
purpose is to make path pairs injective along finite orbits.  The fourteen
no-switch failures already have identical forests, and `g` is constant on
their ordinary fixed-charge strips.  The next proof step must permit repeated
visits and prove the collective inequality

```text
|N(T)| >= 2|T| + 2 * indicator(T contains a three-mesh).
```

The appropriate object is therefore a minimal deficient demand--leaf
closure or an alternating augmenting system, not a pointwise orbit
embedding.

Evidence and regeneration:

- [`verify_factor_order_escape_leaf_routing.py`](../../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py)
- [`factor-order-escape-leaf-routing.md`](../../../results/magnitude-module-categories/factor-order-escape-leaf-routing.md)
- local machine-readable output
  `data/magnitude-module-categories/factor-order-escape-leaf-routing.json`

The exact run uses the source-faithful `qpa` Python binding 0.1.0, `GF(2)`,
right modules, left-to-right path composition, and uncapped knitting.

## Canonical implications

- Pairwise separation by the two complementary forest labels is not a valid
  intermediate theorem for Claim 80's Hall target in the verified corpus.
- Retain the two forests as capacity networks: their strict leaf matchings
  survive every observed fold.
- Formulate the next step at the level of a deficient set or alternating
  closure, where several occurrences may legitimately share a path.
