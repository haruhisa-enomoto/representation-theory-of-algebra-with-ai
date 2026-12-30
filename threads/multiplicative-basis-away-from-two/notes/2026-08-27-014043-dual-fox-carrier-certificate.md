# Dual Fox carriers are sparse balanced occurrence systems

Date: 2026-08-27T01:40:43+09:00
Agent: codex
Status: proved/agent as abstract linear algebra; normalization application conditional

## Application guard

The theorem below is valid for any fixed maps `D,Z` with a Fox-occurrence
decomposition.  The moving-presentation-ideal audit shows that Claim 10 did
not construct such maps as the complete legal normalization action.  Thus
this note supplies a certificate theorem once a correct gauge complex is
available; it does not currently certify an obstruction for `A`.

## Result

Use the notation of Claim 10.  At one correction layer put

```text
P=Rel₊(P),              Z₀=Rel₀(P),
D:G→P*,                 Z:G→Z₀*.
```

The zero-preserving obstruction space is

```text
Q=P*/D(ker Z).                                             (1.1)
```

There is a canonical identification

```text
Q* = {c∈P : D*c∈im Z*}.                                   (1.2)
```

Equivalently, `Q≠0` exactly when there are vectors

```text
0≠c∈P,             d∈Z₀
```

such that

```text
D*c=Z*d.                                                  (1.3)
```

After choosing primitive relation coordinates and expanding every matrix
entry into its individual Fox occurrences, a support-minimal pair `(c,d)`
in `(1.3)` has a connected occurrence graph.  At every active legal-change
vertex, at least two individual occurrences meet and their weighted
contributions sum to zero.  Thus every obstruction has an exact sparse
**balanced carrier certificate**.

Parallel occurrences between the same relation row and the same change
variable are retained separately.  They are precisely where equal gains can
add to an integer such as `2`; aggregating the matrix first would hide this
characteristic-dependent information.

## 1. Dualizing the relative cokernel

All spaces are finite-dimensional.  A vector `c∈P=(P*)*` defines a linear
functional on the quotient `(1.1)` exactly when it annihilates `D(ker Z)`.
This condition is

```text
D*c ∈ (ker Z)⊥ ⊂G*.                                      (1.4)
```

The elementary dual exact sequence for `Z:G→Z₀*` gives

```text
(ker Z)⊥=im Z*.                                          (1.5)
```

Combining `(1.4)` and `(1.5)` proves `(1.2)` and `(1.3)`.  Notice that
`c≠0` is enough: it is a nonzero functional on `P*`, and because it
annihilates the denominator it induces a nonzero functional on `Q`.

This description is exact even when `D` is not onto.  In particular, it does
not use the auxiliary injection `(5.3)` of Claim 10.

## 2. The occurrence graph

Choose bases of `P` and `Z₀` represented by primitive positive and zero
relations, and choose the legal-change coordinates of `G`.  Formula `(4.2)`
of Claim 10 writes each matrix coefficient as a sum of individual nonzero
Fox gains.  Build a bipartite multigraph `H(c,d)` as follows.

- A row vertex is retained for each nonzero coordinate of `c` or `d`; mark
  it positive or zero accordingly.
- A change vertex is retained whenever an individual occurrence from a
  retained row uses that change coordinate.
- For each individual Fox occurrence draw one edge from its row to its
  change vertex and label it by its nonzero gain.  Parallel edges are not
  combined.

Give a positive-row edge the row coefficient from `c`, and a zero-row edge
the negative of the row coefficient from `d`.  Equation `(1.3)`, in the
coordinate dual to a change vertex `g`, is exactly

```text
Σ_(e incident with g) row_weight(e)·gain(e)=0.             (2.1)
```

Thus the carrier is not an analogy for the correction matrix: `(2.1)` is
literally its transpose equation, with every Fox summand visible.

## 3. Minimal carriers are connected and have no change leaves

Among all solutions of `(1.3)` with `c≠0`, choose one with inclusion-minimal
row support.  If `H(c,d)` were disconnected, equation `(2.1)` would split by
connected component.  A component containing a positive row would itself
give a solution with nonzero positive part and strictly smaller row support.
This contradicts minimality.  Components containing only zero rows may be
deleted.  Hence `H(c,d)` is connected.

Every retained row has nonzero row weight and every occurrence gain is
nonzero.  If a change vertex had only one incident occurrence, its equation
`(2.1)` would be one nonzero term and could not vanish.  Therefore

```text
deg_H(g)≥2                                                   (3.1)
```

for every change vertex.

If equality holds in `(3.1)`, the coefficient at one occurrence determines
the coefficient at the other by a nonzero gain ratio.  Along a chain of
degree-two change vertices all row weights consequently propagate from one
initial value.  Branching begins only at a change used at least three times.
A pair of parallel occurrences is a length-two closed carrier and must not
be simplified to one edge: if their transported gains agree, their
contribution is the repeated-occurrence coefficient `2`.

## 4. Exact certificate format

For a fixed finite correction layer, a certificate that `Q≠0` consists of:

```text
- sparse coordinate vectors c and d with c≠0;
- the list of individual Fox occurrences and their gains; and
- the balance equation (2.1) at every used legal change.
```

Direct substitution verifies the certificate.  Over an integral occurrence
model the vectors and gains may be cleared to integers and checked by exact
arithmetic.  No classification statement is needed for verification.

Conversely, proving `Q=0` amounts to proving that no such balanced carrier
exists.  Claims 8 and 11 suggest the geometric exhaustion still required:
realize every closed distinct-port carrier as a protected alternating
occurrence, and show that every remaining connected carrier contracts to an
order-two fold.  This note proves the linear-algebraic extraction, not that
geometric realization.

## Canonical implications

- The relative correction obstruction has the exact dual certificate
  `(1.3)`.
- Support-minimal obstructions are connected balanced Fox-occurrence
  systems, and every used change occurs at least twice.
- Repeated occurrences remain visible as parallel edges; this is the correct
  interface for isolating the coefficient two.
