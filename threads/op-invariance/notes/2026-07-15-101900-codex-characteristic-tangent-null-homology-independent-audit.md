Date: 2026-07-15T10:19:00+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, hammock-flow, exact-euler-characteristics

# Independent audit: tangent null-homology criteria and hereditary-A4 obstruction

## Verdict

The exact graph-current theorems and the stated hereditary-`A4` obstruction in
`2026-07-15-101625-codex-characteristic-tangent-null-homology-refuted-by-a4.md`
survive independent audit.

For the incidence map with convention

```text
partial(u->v)=e_u-e_v,
```

the image over `Z` is exactly the zero-chains whose augmentation vanishes on
every weak component.  A spanning-forest leaf elimination proves sufficiency
integrally; orientation affects only the sign of the selected edge
coefficient.  Requiring nonnegative coefficients adds exactly the inequalities

```text
b(U)<=0 for every successor-closed U.
```

Necessity is the boundary sum over `U`.  For sufficiency, the standard
supersource/supersink network has a finite cut precisely when its ambient
source-side set is successor-closed, and that cut has capacity
`total_supply-b(U)`.  Integral max-flow therefore gives the asserted integral
current.  This checks both signs in the parent proof.

The fixed `A4_line` certificate is also internally consistent.  The displayed
four singleton-hammock defects give

```text
T+ = e_1+e_6+e_8,
T- = e_1+e_9,
T+-T- = e_6+e_8-e_9.
```

The ambient graph is connected and this leakage has augmentation `+1`, so it
is not even a signed integral boundary.  All four owner-witness sets are
singletons, while the characteristic support matrix is `K_(2,2)`; hence this
is a genuine failure of the complete-unweighted tangent-current mechanism and
not a Hall or rank-purity failure.

For the aggregate of the four failing `A4_line` pairs, direct boundary
calculation confirms

```text
-2(1->0)-2(0->6)+2(8->9)+2(9->7)
```

has boundary `2(e_6+e_8-e_1-e_7)`.  The successor-closed set
`{4,5,6}` has boundary sum `+2`, so no nonnegative directed current can have
that boundary.  This independently separates signed null-homology from the
directed transport gate.

## Independent regeneration

I reran

```bash
uv run python experiments/op-invariance/characteristic_tangent_null_homology_probe.py
```

The nine fixed-control counts reproduced, including `472` cross pairs and
four failures for `A4_line`, `538` and zero failures for `A4_mixed`, the
augmentation-one first witness, its `K_(2,2)` support, the aggregate signed
current, and the positive closed-cut obstruction.  Every permanent script
check returned true.

## Scope

The refutation concerns only the complete unweighted sum of all singleton
hammock tangents.  Weighted presentations, larger presentation complexes, or
other currents remain legitimate tool-bearing reformulations if they supply
new incidence or cut control.  Characteristic Hall, cross-rank purity, weak
OP, and graded OP remain open.

## Proposed ledger changes

- Admit the two integral graph-current criteria at `proved/agent`, independently
  reproved by codex on 2026-07-15.
- Mark universal complete-unweighted tangent null-homology as `refuted` by the
  exact hereditary-`A4` certificate, while explicitly preserving its Hall
  success.
- Record the aggregate successor-closed cut as the exact obstruction to the
  stronger nonnegative-current form; retain weighted or higher-presentation
  current constructions as active only when they address augmentation, cuts,
  and unit-owner compatibility.
