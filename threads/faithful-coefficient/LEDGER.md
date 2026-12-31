# Thread: faithful-coefficient

Status: dormant / legacy (legacy results updated 2026-12-31; primary FL1 and faithful-coefficient equalities subsumed by `op-invariance:31` for all rep-finite Artin algebras and `op-invariance:38` for finite-size annihilator-preserving equidistribution over arbitrary fields, including torsionless-finite algebras)
Active mode: none (dormant)
Last updated: 2026-12-31T19:04:04+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Prove FL1, the equality `f_Q^1(A)=f_S^1(A)` for every representation-finite
algebra, through the faithful relative AR-defect hypergraph.  The
trace/joint-kernel test is canonical; never substitute proper quotients or
submodules of a single candidate module.  Hereditary cases are controls, not
the target.  The per-orbit killer ballot conjecture is background only and was
explicitly judged not to warrant a full campaign; ordinary sessions may chip
at its endpoint/conservation lemma.  Do not reopen the parked radical-square-
zero residual sweep.  Log identities for other orientations and a direct
BIF--cone bijection remain owner-gated/parked as recorded below.

## Conventions

`A` is a basic finite-dimensional representation-finite algebra over a field;
QPA computations use right modules over `GF(2)`.  `ind A` is the set of
indecomposables, and quotient/submodule-closed subsets form `L_Q(A)` and
`L_S(A)`.  Put

```text
K_Q=ind Fac(injectives),       K_S=ind Sub(projectives),
m=|K_Q|=|K_S|,                r=|ind A|-m.
```

The faithful profiles are `F_Q(A;q)` and `F_S(A;q)`.  Their first faithful
coefficients are
`f_Q^1=[q^(m+1)]F_Q=|O_Q(K_Q)|` and
`f_S^1=[q^(m+1)]F_S=|O_S(K_S)|`, where `O(C)` is the one-point closed fringe.
`Gamma=End_A(sum ind A)^op`, and `B_Q`, `B_S` are its costable/stable
Auslander boundary quotients.  Cite notes by filename, never by forked legacy
memo number.

## Current theory map

All faithful coefficients agree for every representation-finite Artin
algebra by [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)
([proof](../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md), Section 7, `proved/agent`, no independent audit or owner
check). In particular the q^(m+1) coefficients agree, settling FL1
without any restriction on m or r. This follows by taking annihilator
zero.

[Claim 34](CLAIMS.md#34-a-common-word-for-the-two-faithful-boundaries)
gives a relative comparison inside the costable Auslander algebra.
The marked row and column families retain their embedded composition
images. A common word gives a bijection between the two sets of minima
and a finite formula for the faithful profile. In directed type over an
algebraically closed field, a single Demazure product gives the Bruhat
interval and its coatoms give the first faithful coefficient.

The per-orbit killer conjecture fails both on linear translation orbits
of bound trees and on a periodic orbit of a bound quiver over every field
(claim 30). The aggregate comparison can
move between orbits. The hereditary controls now include linear descent
over every field and a full simply laced Dynkin symmetry classification
in the algebraically closed setting, with the type-D product for every
flow (claims 18–21).

## Durable claims

The [catalog](CLAIMS.md) records the relative tests, exact formulas
and obstructions to refined comparisons.

## Corrections and durable obstructions

- The trace/joint-kernel criterion of claim 7 is canonical.  Testing only
  quotients or submodules of the candidate misses mixed generation with the
  faithful core; faithful is also strictly finer than sincere.
- Simple socle/top support and multiplicity do not determine the embedded
  stable-boundary coordinate ideals.  Claim 31's hereditary `D_4` witness
  has equal leaf counts but incompatible supports and many nonsimple minima.
- Ext, AR-sink, mesh-boundary, cone-boundary, Green-signature, tau, and
  orbit-graded pointwise transports are refuted on the recorded hostile
  controls. The orbit-local killer marginal and even its endpoint
  special case are refuted by claim 30.
- Equal faithful profiles do not imply isomorphic relative geometries.
  Ordinary quotient-category or `K_0` descent loses the ambient
  monic-approximation data, and the full faithful identity is equivalent to
  general OP rather than an FL1 reduction.
- The type-D/E proof in claim 21 is independent of historical sweep
  scripts. No publication or literature-priority claim is made.
- Most computational evidence is over `GF(2)`.  Cross-thread coefficient
  inputs retain the exact field scopes and audit repairs of
  `op-invariance:7`; the corank-to-faithful induction remains in
  `threads/op-invariance/notes/2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`.
- The radical-square-zero residual sweep remains parked; do not reopen it
  under this thread.
