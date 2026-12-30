# Campaign: bounded-poset Coxeter converse

Status: dormant (handed off; parent `terminal-ideas-campaign` completed)

The owner clarified on 2026-08-05 that the full-resolution campaign is free
to pivot among conjectures. This file preserves the exact mandate of this
strand; the parent campaign [`terminal-ideas-campaign/CAMPAIGN.md`](../terminal-ideas-campaign/CAMPAIGN.md) is completed.

## Exact target

Let `K` be a field and let `P` be a finite bounded poset. Order the elements
of `P` by an arbitrary linear extension and let `A = KP` be its incidence
algebra. If `omega_A` is the Cartan matrix, put

```text
C_A = -transpose(omega_A) omega_A^(-1).
```

Prove or refute that `A` is Auslander regular if and only if `C_A` admits a
Bruhat factorization

```text
C_A = U_1 Pi U_2
```

with `U_1` the identity, `Pi` a permutation matrix, and `U_2` upper
triangular. Equivalently, the leftmost nonzero entries of the rows of `C_A`
occur in pairwise distinct columns.

The target is Question 5.3 of Klász--Marczinzik--Thomas,
arXiv:2501.09447v1, TeX lines 821--824. The forward implication is already
proved in Klász--Kleinau--Marczinzik, arXiv:2604.02146v1, TeX lines
1319--1369. The campaign therefore concentrates on the converse without
discarding the possibility that the converse is false.

## Scope and exclusions

- Literature discovery, proof development, exact finite computation, and
  certified counterexample search are authorized.
- The more general 1-Gorenstein question in arXiv:2501.09447v1, TeX lines
  775--819, may be used as a route, but resolving only that question under
  additional hypotheses is progress rather than completion of this campaign.
- The argument may use the terminal-term method of arXiv:2608.03856v1 and
  analogous ideas from other sources.
- Computations must follow `docs/COMPUTATIONS.md`; bounded evidence does not
  resolve the universal target.
- The campaign does not authorize editing a paper, announcing a result, or
  expanding to unrelated conjectures.

## Resolution standard

A proof must cover every field, every finite bounded poset, and every linear
extension, with side conventions and the Coxeter/Bruhat translation checked.
A refutation requires an explicit finite bounded poset and field, an exact
Coxeter calculation showing `U_1 = id`, and a checkable homological certificate
that its incidence algebra is not Auslander regular.

Intermediate theorems and finite censuses are recorded at their actual
evidence level and do not count as resolution.

## Return conditions

Return on exact resolution, a genuine owner dependency, a precise obstruction
that prevents further in-scope progress, or clearly diminishing expected
value after the credible routes have been tested.
