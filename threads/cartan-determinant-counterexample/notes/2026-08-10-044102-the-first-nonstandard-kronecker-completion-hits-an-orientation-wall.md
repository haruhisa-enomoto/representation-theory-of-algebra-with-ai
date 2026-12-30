# The first nonstandard Kronecker completion hits an orientation wall

Date: 2026-08-10T04:41:02+09:00

Agent: codex

## Status

The uniform Hom determinant is proved/agent.  The exact `GF(5)` relative
simple resolutions, alternating kernel recurrences, and determinant changes
are verified-computationally with QPA.  The first theory-selected
nonstandard completion resolves the Claim-72 periodic simple, but two new
relative simples encounter an orientation-reversing kernel wall.  No
counterexample is obtained.

## 1. Uniform determinant-minus family

Let `T_r` be the trivial extension of the `r`-arrow Kronecker path algebra.
Use right modules.  Let `I_1,I_2` be the inflated hereditary injectives, let
`X` be the inflated `(1,1)` brick supported on one arrow, and set

```text
N_r=T_r direct_sum I_2 direct_sum X
    direct_sum Omega(I_1) direct_sum Omega(X).
```

After splitting `T_r` into its two indecomposable projectives, direct block
map calculations give

```text
C_r=
[2 r r 1 1 1  ]
[r 2 1 1 r r-1]
[r 1 1 0 r r  ]
[1 1 1 1 1 1  ]
[1 r r r 1 0  ]
[1 r-1 r-1 r-1 1 1].                                (1)
```

Fraction-free expansion gives

```text
det C_r=2-r.                                          (2)
```

Thus the three-arrow case again lands exactly at determinant `-1`.  Unlike
the five-summand module of Claim 72, (1) includes the two module types
suggested by lifting that example's first relative doubling core.

## 2. Four simples terminate and two form an alternating pair

Over `GF(5)`, put `A=End_(T_3)(N_3)`.  Its Cartan matrix is

```text
[2 3 3 1 1 1]
[3 2 1 1 3 2]
[3 1 1 0 3 3]
[1 1 1 1 1 1]
[1 3 3 3 1 0]
[1 2 2 2 1 1],                                      (3)
```

so `dim A=60` and `det C(A)=-1`.  QPA's source-faithful implementation of
`ProjectiveResolutionOfSimpleModuleOverEndo` computes minimal right
`add(N_3)`-approximations over the original symmetric host, strips common
summands, and records the remaining kernels.  Simples `1,2,3,5` have
projective dimension `2`.

For simple `4`, let its first stripped kernel be `U`; for simple `6`, let its
first stripped kernel be `V`.  Their dimension vectors are `(3,8)` and
`(8,3)`.  Exact isomorphism tests identify the first four kernels as

```text
simple 4: U, V^2, U^2, V^4,
simple 6: V, U,   V^2, U^2.                          (4)
```

The cross-identifications in (4) are module isomorphisms, not deductions
from equal dimension vectors.  Since minimal approximation and kernel
commute with finite direct sums, (4) iterates and proves both projective
dimensions infinite.

Evidence:

- [`three-kronecker-relative-completion-gf5.md`](../../../results/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.md)
- [`three-kronecker-relative-completion-qpa.py`](../../../experiments/cartan-determinant-counterexample/three-kronecker-relative-completion-qpa.py)
- ignored machine output:
  `data/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.json`

## 3. The missing kernels reverse the determinant orientation

The actual QPA kernel modules in (4), rather than standard modules sharing
their dimension vectors, satisfy

```text
det C(End(N_3 direct_sum U))=1,
det C(End(N_3 direct_sum V))=1,
det C(End(N_3 direct_sum U direct_sum V))=1.          (5)
```

Because `C(N_3)` is unimodular, each one-module equality in (5) says that
the corresponding Schur complement is `-1`.  The first direct operation
which makes either bad kernel projective therefore flips the orientation
before completing the relative resolution.

This is stronger than saying that the canonical Coelho--Platzeck generator
has determinant `1`.  It locates the sign change at the first exact missing
kernel for a nonstandard determinant-`-1` generator which already resolves
four of its six simples.

## 4. Consequence for the compiler

The singular-host idea remains live, but direct closure under missing
relative kernels cannot work for `N_3`.  A successor must do one of two
things:

1. add a module which changes the approximations of `U,V` without containing
   either as a summand, with total Schur factor `+1`; or
2. use a different negative-orientation atom whose relative kernel closure
   does not cross a determinant-`+1` wall.

A bounded check of the adjacent hereditary projective/injective and first
four syzygy/cosyzygy orbits found no orientation-restoring Schur factor after
adjoining both kernels.  This is discovery evidence only and is not promoted
to the canonical claim.

## Canonical implications

- The first theory-selected nonstandard completion retains determinant
  `-1` and resolves four of six simples, but the remaining two have an exact
  alternating doubling recurrence.
- Adjoining either first missing kernel changes the determinant to `+1`.
- The next singular-host construction must alter the approximation category
  indirectly or change the negative host; ordinary kernel closure is closed
  for this candidate.
