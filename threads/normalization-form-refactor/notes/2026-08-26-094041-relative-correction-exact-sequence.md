# Relative correction exact sequence

Date: 2026-08-26T09:40:41+09:00
Agent: codex
Status: proved/agent

## Purpose

Contour normalization has two logically different requirements:

1. remove the discrepancies between nonzero path representatives; and
2. preserve the already chosen zero products.

The first is an unrestricted gauge problem.  Once it is solvable, the second
does not require repeating that problem with constraints.  A short exact
linear-algebra argument moves the whole relative obstruction into the
zero-path space.  Since singular zero pairs are disjoint, this is the right
place for the folded local analysis.

## 1. The three spaces

Let `k` be a field and let

```text
G = space of filtered representative gauges,
C = space of nonzero-contour defects,
W = space of zero-path defects.
```

At one fixed correction layer, let

```text
D:G→C,
Z:G→W                                               (1.1)
```

be the two linearized change maps.  Assume that `D` is surjective.  Thus every
contour defect can be removed if zero paths are temporarily ignored.

Write

```text
K=ker D,
q:W→W/Z(K).
```

For `c∈C`, choose any `g∈G` with `Dg=c` and define

```text
θ(c)=q(Zg).                                          (1.2)
```

### Lemma 1

The map `θ:C→W/Z(K)` is well-defined and linear.

#### Proof

If `Dg=Dg'=c`, then `g−g'∈K`, so `Zg−Zg'∈Z(K)` and the two quotient classes
agree.  A linear section of the surjection `D` exists over a field; composing
it with `qZ` shows linearity.  Equivalently, linearity follows directly by
choosing sums and scalar multiples of lifts. ∎

## 2. Exact relative obstruction

### Proposition 2

There is a canonical isomorphism

```text
C / D(ker Z)  ≅  im θ ⊆ W/Z(ker D).                 (2.1)
```

In particular, every contour defect can be killed by a zero-preserving gauge
if and only if `θ=0`, equivalently

```text
Z(ker D)=Z(G).                                       (2.2)
```

#### Proof

It is enough to identify the kernel of `θ`.  If `c=Dg` with `Zg=0`, then
`θ(c)=0`, so `D(ker Z)⊆ker θ`.

Conversely, let `c=Dg` and suppose `θ(c)=0`.  Then `Zg∈Z(K)`, so there is
`h∈K` with `Zh=Zg`.  The gauge `g−h` lies in `ker Z` and

```text
D(g−h)=Dg=c.
```

Thus `ker θ=D(ker Z)`.  The first isomorphism theorem gives (2.1).

Since `D` is surjective, every element of `Z(G)` is `Zg` for a lift of some
`c`; hence `im θ=q(Z(G))`.  This image vanishes exactly when (2.2) holds. ∎

## 3. Dual formulation

For finite-dimensional spaces, a relative obstruction is equivalently a
functional `λ∈W*` such that

```text
λ Z(ker D)=0
```

but `λZ(G)≠0`.  Pulling `λZ` back to `G*`, the first condition says that
`λZ` lies in the row space of `D`.  Thus a support-minimal relative
obstruction is a minimal linear dependency tying contour rows to zero-pair
rows.  This is precisely the object encoded by the port-incidence graph.

The dual form is useful for certified enumeration: a certificate consists of
the support, its nonzero coefficients, the exact row equations, and the fact
that deleting any support element destroys the dependency.

## 4. Filtered nonlinear use

At each radical layer, higher substitution terms lie in later layers.  Apply
Proposition 2 to the associated graded.  If its relative quotient is zero, a
zero-preserving gauge kills the current contour defects and creates only later
errors.  Recursive use of Claim 2 clears those errors.

If the relative quotient is one-dimensional with diagonal coefficient `2`,
the fold block remains.  Its additional seam coordinate is exactly the
corresponding coordinate of `W`; the local matrix in Claim 2 records the
unlinearized zero-preserving condition.

Thus the new structural computation is confined to

```text
W/Z(ker D),                                           (4.1)
```

not the full multiplication table and not an unconstrained list of contour
shapes.

## Canonical implications

- Unrestricted contour exactness may be proved once and used as a black-box
  linear map surjectivity inside the campaign.
- Every failure of zero-preserving normalization is detected in the quotient
  `W/Z(ker D)`.
- Support-minimal relative obstructions are exactly minimal ties between
  contour rows and disjoint zero-pair rows.

