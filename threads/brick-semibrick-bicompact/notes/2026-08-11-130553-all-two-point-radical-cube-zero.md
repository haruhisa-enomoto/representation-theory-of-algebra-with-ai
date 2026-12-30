# Enomoto for all two-point radical-cube-zero algebras

Date: 2026-08-11T13:05:53+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be algebraically closed and let `A` be a basic connected two-point
`k`-algebra with `(rad A)^3=0`. If `A` is brick-infinite, then `mod A`
contains an infinite semibrick.

Thus Enomoto's conjecture holds for every two-point radical-cube-zero
algebra, with arbitrary admissible relations. This removes both the monomial
hypothesis of Claim 58 and the sparse-quiver hypotheses in the preceding
two-point reductions.

## Top and socle of a brick are disjoint

Let `M` be a nonsimple brick over any finite-dimensional algebra. Then

```text
Hom_A(top M, soc M)=0.                                    (1)
```

Indeed, a nonzero map `top M->soc M`, composed with the canonical quotient
from `M` and the socle inclusion into `M`, gives a nonzero endomorphism of
`M` whose image is contained in the proper submodule `soc M`. It is not
invertible, contradicting that `End_A(M)` is a division algebra.

For a two-point basic algebra, both the top and socle of a nonzero module are
nonzero. Equation (1) therefore forces a nonsimple brick to have one of the
two sign patterns

```text
top supported at 1, socle supported at 2,
top supported at 2, socle supported at 1.                 (2)
```

Neither top can involve both simples.

## A brick kills the reverse cross arrows

Suppose `M` has the first sign pattern in (2). Since the vertex-2 part of its
top is zero,

```text
e_2 M subset (rad A)M.
```

Let `gamma:2->1` be any cross arrow. In left-module conventions,
`gamma in e_1(rad A)e_2`, and hence

```text
gamma(e_2M) subset e_1(rad A)^2M subset e_1 soc M=0.       (3)
```

The middle inclusion uses `(rad A)^3=0`. Thus every arrow `2->1` acts as
zero on `M`; the brick factors through the quotient of `A` by all reverse
cross arrows. Dually, a brick with top supported at 2 factors through the
quotient killing all arrows `1->2`.

## Pigeonhole to one one-way quotient

If there are two parallel arrows in either cross direction, `A` has a
Kronecker quotient and the conclusion is immediate. We may therefore assume
there is at most one cross arrow in each direction.

Now suppose `A` is brick-infinite. There are only two simple bricks, so
infinitely many nonsimple bricks remain. By (2), infinitely many have the
same top vertex. By (3), all of those bricks are modules over one fixed
one-way quotient `B` of `A`. Inflation is fully faithful, so they remain
pairwise distinct bricks over `B`; hence `B` is brick-infinite.

The one-way theorem proved in
`2026-08-11-125612-one-way-two-point-radical-cube-zero.md` applies to `B`:
central diagonal reduction, the projective-brick Grassmannian mechanism, and
the sparse special-biserial residue together give an infinite semibrick in
`mod B`. Inflation gives the required infinite semibrick in `mod A`.

## Role of the QPA probe

The disposable GF(2) probe of the smallest coupled bidirectional presentation
found only four bricks through total length four. Enumeration became
resource-heavy at the next length and supplied no durable evidence. Its useful
role was diagnostic: the absence of the expected parameter family prompted
the top--socle sign argument above. The proof is entirely theoretical and has
no computational scope restriction.

The ignored probe is
`.research-scratch/brick-semibrick-bicompact/2026-08-11-bidirectional-core/search_core.py`.

## Canonical implications

- Enomoto's conjecture holds for every two-point radical-cube-zero algebra
  over an algebraically closed field.
- The former bidirectional multiple-loop residue does not need a relation
  classification: every brick individually discards one cross direction.
- A two-simple counterexample to Enomoto's conjecture must have Loewy length
  at least four.
