Date: 2026-07-15T15:45:26+09:00
Agent: codex
Type: counterexample
Strand: full-colon-conservation
Related strands: common-core-pascal-current, annihilator-flags, signed-incidence

# Fixed-sandwich product compatibility does not repair Hall

## Outcome

For each exact common core `K`, let the left vertices be the distinct shadows

```text
L_A=U J_A             (A in the exact Q fiber),
```

and let the right vertices be

```text
R_B=J_B V             (B in the exact S fiber).
```

Two natural bipartite relations were compared:

1. **realized incidence:** some raw coordinate `R in j^-1(K)` has
   `cR=A,dR=B`;
2. **product compatibility:** `L_A R_B=W_K`, where `W_K=UJ_KV`.

Realized incidence is always contained in product compatibility, but the
latter does not supply a universal matching, rectangular decomposition, or
regular double count.  On the loop core `1991` the two relations are exactly
equal, so the previously known raw-cell Hall obstruction survives unchanged
at the algebraic shadow level.  Maximal D4 has the same equality and failure;
mixed D5 gains 136 compatibility edges but still has matching number only
`30<42`.

This is the first conceptual obstruction to using the fixed-sandwich theorem
as a positive matching argument: the exact product equation can retain all
of the asymmetric congestion of raw incidence.  A surviving conservation
mechanism must use more than the binary predicate `L_A R_B=W_K`, for example
signed multiplicities or nonmatching packet data.

## 1. Universal inclusion of the two relations

Suppose a raw coordinate `R` realizes the pair `(L_A,R_B)`.  The shadow
theorem gives

```text
L_A=UJ_R,             R_B=J_RV,             UJ_RV=W_K.
```

Every coordinate ideal is idempotent, so

```text
L_A R_B=(UJ_R)(J_RV)=UJ_R^2V=UJ_RV=W_K.                (1.1)
```

Thus every realized edge is a product-compatible edge.  This enlargement is
genuinely algebraic and need not be equality, but (1.1) alone gives no Hall
bound.

## 2. Fixed exact tests

The permanent verifier computes the stable Hom algebra over `GF(2)` as exact
matrix subspaces modulo maps through injectives.  It checks idempotence of
`U,V,J_K`, forms every distinct `UJ_A` and `J_BV`, multiplies them blockwise,
and compares the result with `W_K`.  The four requested cores are maximal
crossing `7961`, maximal loop `1991`, maximal hereditary D4 `3855`, and the
mixed-sign hereditary D5 core `519186`.

The Hall results are:

| case/core | shadows | realized edges/matching | product edges/matching | relations equal? |
|---|---:|---:|---:|---|
| crossing / `7961` | `20/20` | `192/20` | `256/20` | no |
| loop / `1991` | `8/8` | `36/5` | `36/5` | yes |
| D4 / `3855` | `16/16` | `144/10` | `144/10` | yes |
| mixed D5 / `519186` | `42/42` | `560/30` | `696/30` | no |

Consequently, stated separately:

- realized-pair incidence satisfies Hall only on the crossing control and
  fails it on loop, D4, and mixed D5;
- exact-product compatibility also satisfies Hall only on crossing and fails
  it on loop, D4, and mixed D5.

The first exact Hall witnesses are:

```text
loop:
  Q shadows {1984,1986} -> S neighbor {1991};

D4:
  Q shadows {3840,3842,3844} -> S neighbors {3599,3855};

D5:
  Q shadows {491520,491536,492544}
    -> S neighbors {486418,519186}.
```

These witnesses apply to both relations in loop and D4.  In D5 the displayed
witness also survives the 136 extra product-compatible edges.

## 3. Components and regularity

Every one of the eight tested graphs has one connected component.  None is
complete bipartite, so compatibility does not decompose into disjoint
rectangles.  No product graph is regular with one common degree on both
shores.  For example, the loop product graph has left-degree distribution

```text
1:4, 8:4
```

and right-degree distribution

```text
4:7, 8:1.
```

Mixed D5 remains strongly irregular after the enlargement: its product left
degrees are `2:6,8:12,16:6,20:12,42:6`, whereas its right degrees are
`6:18,18:8,24:10,30:4,42:2`.

The connected components happen to have equal shore sizes because the four
selected exact cores already have equal Q/S counts.  Reading that balance as
a component proof would therefore be circular.

Crossing is different in one limited sense: the verifier supplies explicit
perfect matchings for both relations.  Those matchings are noncircular finite
certificates for this fixed core.  They do not arise from a uniform
representation-theoretic rule, and the three mandatory failures above prove
that such matchings cannot be the universal fixed-sandwich mechanism.

## 4. Scope and adversarial audit

- The calculation is confined to the four named exact cores over `GF(2)`; it
  is a discriminator, not a census or a field-independent theorem.
- The ideal products are full stable-morphism subspaces, not support products
  or Cartan-dimension proxies.
- Distinct-shadow counts are checked against the exact Q/S state counts,
  catching the possible reversal of the oracle's multiplication convention.
- Equation (1.1) proves realized incidence is contained in compatibility;
  the reverse inclusion is asserted only where the exact calculation finds
  it.
- A matching on crossing is not extrapolated.  Conversely, the explicit Hall
  witnesses refute the proposed universal matching mechanism even though the
  shore cardinalities in these controls are equal.
- No failure of binary compatibility rules out a signed or nonlocal
  fixed-sandwich conservation law.

## 5. Permanent evidence

Artifacts:

```text
experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
data/op-invariance/fixed_sandwich_shadow_compatibility.json
results/op-invariance/fixed_sandwich_shadow_compatibility.md
```

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/fixed_sandwich_shadow_compatibility.py
```

The final recorded run completed at `2026-07-15T15:45:20+09:00`; Python
byte-compilation also passed.

## Proposed ledger changes

- Under the fixed-sandwich opportunity, add `verified-computationally` on the
  four stated GF(2) cores: realized incidence is contained in product
  compatibility, but both relations fail Hall on loop, D4, and mixed D5.
- Add the loop conceptual obstruction: product compatibility equals raw-cell
  incidence and retains the exact Hall witness
  `{1984,1986}->{1991}`; hence `L_A R_B=W_K` is not a universal matching law.
- Keep only signed, weighted, or nonmatching full-shadow mechanisms live;
  ordinary component balance is circular and binary compatibility is
  insufficient.
