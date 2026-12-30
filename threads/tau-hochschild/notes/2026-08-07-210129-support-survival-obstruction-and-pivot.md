Date: 2026-08-07T21:01:29+09:00
Agent: codex
Type: obstruction and campaign handoff

# Support-survival obstruction and umbrella pivot

## Result

The two reductions recorded as claims 7 and 8 survive a direct audit. Thus
the exact unresolved `tauHC_all` core remains

```text
A=kQ/I split basic, Q strongly connected, gldim(A)=infinity
  => some x,y have e_y A e_x!=0 and
     Ext_A^n(S_x,S_y)!=0 for infinitely many n.             (1)
```

The advertised next route, however, does not survive scrutiny. A monomial
support witness cannot in general be retained under lower Gröbner terms.
The characteristic-free algebra in
[`cartan-determinant-proof:11`](../../cartan-determinant-proof/CLAIMS.md)
has an associated monomial algebra with an explicit infinite Anick two-cycle,
while lower relation terms make the deformed algebra have global dimension
three. This does not refute (1), because the deformation is no longer of
infinite global dimension. It does refute the proposed general mechanism:
the order resolution can contain an infinite monomial witness whose whole
tail disappears by unit cancellation on minimalization. A proof would need
a new invariant using the surviving infinite minimal tail, not merely the
monomial leading terms.

## Direct minimal-resolution reformulation

Fix a vertex `x` and write a minimal resolution

```text
... -> P_n^x -> ... -> P_0^x -> S_x -> 0.
```

Put

```text
R_x={y | e_y A e_x!=0},        D_x=Q_0\R_x.
```

The desired witness for this `x` is exactly an indecomposable projective
`Ae_y`, with `y in R_x`, occurring in infinitely many `P_n^x`. Equivalently,

```text
Hom_A(P_n^x,Ae_x)!=0
```

in infinitely many degrees. If no such witness exists and `pd(S_x)` is
infinite, finiteness of `Q_0` gives an `N` such that every summand of every
`P_n^x`, `n>=N`, is labelled by `D_x`.

Let `e=sum_(y in D_x)e_y`. Applying `e(-)` to the tail is exact and gives a
minimal projective `eAe`-resolution: for a sum of primitive idempotents in a
basic algebra,

```text
rad(eAe)=e rad(A)e,
```

so minimality is preserved. The resolution remains infinite. Consequently

```text
failure for x => gldim(eAe)=infinity.                     (2)
```

This apparent induction does not close (1). The corner `D_x` need not be
convex or homological. In general the minimal resolutions of its simple
`eAe`-modules are not obtained by applying `e` to their `A`-resolutions, and

```text
Ext^n_(eAe)(S_y,S_z) -> Ext^n_A(S_y,S_z)
```

need not be an isomorphism. A co+ witness supplied inductively inside `eAe`
therefore need not lift to `A`. The special SCC argument in claim 7 avoids
this problem precisely because SCC convexity makes the discarded projective
summands vanish; `D_x` has no corresponding convexity. Assuming the needed
lifting, or projectivity of `Ae` over `eAe`, adds a homological-idempotent
hypothesis not present in (1).

Thus the direct induction reduces the problem to a new idempotent-lifting
theorem of essentially the same strength. Pigeonhole recurrence, strong
connectivity of `Q`, and the ordinary minimality equations do not supply it.

## Campaign decision

The two credible routes specific to the current `tauHC_all` setup now stop at
precise universal obstructions:

1. associated-monomial support can be destroyed by unit cancellation; and
2. the surviving minimal tail descends to a proper corner, but its witness
   does not lift without a new homological-idempotent theorem.

The umbrella proof campaign therefore pivots from `tauHC_all` back to the
finite-dimensional separable-quotient Keller singular-Hochschild conjecture.
That target retains a proved primitive-twisting mechanism and has three
explicit compatibility obligations; the first is the concrete arity-one
identity in the split radical-square-zero model. This has better current
proof leverage than positing a new universal support-survival invariant.

## Canonical implications

- Claims 7 and 8 remain `proved/agent`; no correction to their statements is
  required.
- The phrase “retain the monomial support witness under lower-term
  cancellations” is removed as the active proof strategy.
- `tauHC_all` remains open and becomes inactive under the umbrella campaign.
- The umbrella campaign reactivates `KSHC_all`; no prior conditional Keller
  argument is upgraded by this pivot.
