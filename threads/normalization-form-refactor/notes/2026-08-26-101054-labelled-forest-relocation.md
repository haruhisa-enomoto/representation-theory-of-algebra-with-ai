# Labelled forest gauges relocate every collision to the zero boundary

Date: 2026-08-26T10:10:54+09:00
Agent: codex
Status: proved/agent

## Purpose

In a minimal-socle lifting step, correction labels have two meanings.

- A **collision label** is the difference between two products with the same
  nonzero output; it must be killed.
- A **boundary label** is the value of a quotient-zero product; it may remain
  and become the new socle basis element.

The finite-type bimodule theorem makes the separated support a forest.  This
note proves the exact linear and filtered statement needed downstream: all
collision labels can be removed simultaneously, and every unavoidable value
is pushed to the permitted zero boundary.

## 1. One forest layer

Let `k` be a field and let `T=(V,E)` be a finite forest.  Partition its edges

```text
E=E_col ⊔ E_zero.
```

The collision edges join two gauge vertices.  A zero edge is allowed to have
one gauge vertex and one formal boundary endpoint `∂`; no gauge variable is
attached to `∂`.  Give every oriented collision edge a gain `g_e∈k×` and
every zero edge a nonzero coefficient `u_e∈k×` at its gauge endpoint.

A state consists of labels

```text
c_e∈k  (e∈E_col),             z_e∈k  (e∈E_zero).
```

A gauge `x∈k^V` changes them by

```text
c_e ↦ c_e+x_{h(e)}−g_e x_{t(e)},
z_e ↦ z_e+u_e x_{v(e)}.                               (1.1)
```

The boundary labels are not prescribed during collision clearing.

### Proposition 1 — Forest relocation

For every state there is a gauge after which

```text
c_e=0                  for every e∈E_col.             (1.2)
```

Only the zero-edge labels may remain.  On every connected component of the
collision subforest, the solution space is one-dimensional; prescribing one
root gauge value determines all other gauge values uniquely.

#### Proof

The collision subgraph is a subgraph of a forest and is therefore a forest.
Choose one root in each component.  Starting at the root and moving outwards,
suppose the gauge at the parent vertex is known.  For an edge directed from
parent to child, the equation

```text
c_e+x_child−g_e x_parent=0
```

determines `x_child` uniquely.  If the displayed orientation is reversed,
the coefficient of the unknown child is `−g_e`, again a unit, and the same
conclusion holds.  Induction over the tree solves every collision equation.
There is no return edge and hence no compatibility condition.  Formula (1.1)
then merely records whatever values have been transported to the zero edges.
The freely chosen root values give exactly one parameter per component. ∎

The proposition does not require the full support including boundary leaves
to be connected.  A component with no zero edge still has all its collision
labels killed; its free root parameter may be set to zero.

## 2. Filtered nonlinear relocation

Let the correction problem have finitely many radical degrees

```text
0,1,…,N.
```

At degree `n`, assume that the leading collision and boundary changes have the
form (1.1) on a finite forest `T_n`.  A degree-`n` gauge is allowed to alter
higher-degree labels arbitrarily, but it fixes every degree `<n` label.

### Proposition 2 — Filtered forest relocation

Every state is gauge-equivalent to one whose collision labels vanish in every
degree.  The only possible surviving labels occur on zero-boundary edges.

#### Proof

Proceed by increasing degree.  Proposition 1 kills all collision labels in
the current degree.  By hypothesis this does not disturb lower degrees.
Ignore the newly created higher-degree terms until their degrees are reached.
After the finite last degree, every collision label is zero. ∎

This is the labelled version of Claim 2.  It is useful because it identifies
the meaning of the remaining coordinates rather than merely showing
surjectivity of an unlabelled correction map.

## 3. Relation with the action cocycle

For a multiplicative quotient action basis, changing an extension choice
`g_f` by `r_f` changes a relation

```text
Σ_i λ_i[a_i|f_i]
```

by

```text
Σ_i λ_i a_i r_{f_i}.                                  (3.1)
```

The terms belonging to a common nonzero output have coefficient sum zero.
After projection to a one-dimensional radical layer, a primitive two-column
collision therefore has exactly the gain-incidence form

```text
x_h−g_e x_t.
```

A zero column has only one input variable and gives a boundary row.  Thus the
separated-realization lemma from Claim 9 has a very small target: prove that
all support-minimal rows reduce to these two-column or one-column forms in the
finite-type correction bimodule.  Proposition 2 then supplies global
coherence automatically.

A repeated input does not give an ordinary forest edge: both occurrences use
the same gauge variable, so the Fox derivative is a self-row with its
occurrence multiplicity.  It is intentionally outside Propositions 1--2 and
is the locus of the corner-power/fold theorem.

## Canonical implications

- The ordinary normalization target is collision-to-zero-boundary
  relocation, not vanishing of the full socle extension.
- Once separated support is a forest, all global coherence and all
  cross-degree feedback are elementary.
- The only structurally different rows are repeated-input power rows.
