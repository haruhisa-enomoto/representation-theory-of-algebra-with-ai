# Thread: computational Ringel--Zhang semi-Gorenstein template

Status: dormant (owner status audit 2026-12-30; QPA template, last work 2026-07-21)
Active mode: none
Last updated: 2026-07-21T21:35:45+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Check and reproduce the Ringel--Zhang example of a semi-Gorenstein-projective
module which is not Gorenstein-projective using the QPA Python binding. Keep
the resulting construction as a known reusable template for other conjecture
threads.

## Conventions

Ringel--Zhang work with finitely generated left modules. QPA's matrix-module
API uses right modules, so the maintained implementation represents a left
`Lambda(q)`-module as a right `Lambda(q)^op`-module. Every defining quadratic
relation is reversed explicitly.

The notation `M*` means the algebra dual `Hom_Lambda(M,Lambda)`, implemented
by QPA's `star()` operation. It does not mean the vector-space dual.

## Current theory map

For a field `k`, a nonzero `q` of infinite multiplicative order, and the
six-dimensional local algebra

```text
Lambda(q)=k<x,y,z>/
  (x^2,y^2,z^2,yz,xy+q*yx,zx-xz,zy-xz),
```

Ringel--Zhang's three-dimensional modules satisfy

```text
Omega M(alpha) = M(q*alpha)                         (alpha != 1),
M(q)* = (x-y)Lambda,
M(q) and M(q)* are semi-Gorenstein-projective,
M(q) is not torsionless, hence not Gorenstein-projective.
```

The source gives the all-degree argument. The durable QPA run over `Q` with
`q=2` independently reconstructs the algebra and modules, verifies the
parameter shift and both Ext-vanishing prefixes through degree `12`, and
certifies the one-dimensional kernel of `M(2)->M(2)**`. The next syzygy was
also checked, and the thirteen tested syzygies on each side are pairwise
non-isomorphic.

The maintained entry point is `lib/ringel_zhang_qpa.py`. It accepts any
nonzero rational `q` and rational `alpha`; consumer threads should import this
constructor rather than copy the presentation or manually translate module
sides.

Finite QPA prefixes do not prove semi-Gorenstein-projectivity in every degree.
Any unrestricted use must cite the source theorem or reproduce its exact
parameter-shift proof.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md). The literature theorem and the exact finite QPA
scope are deliberately separate claims.

## Current opportunities

- Use the maintained template as a regression fixture when a conjecture
  reduction involves semi-Gorenstein-projective modules, torsionlessness,
  algebra duality, or nonperiodic syzygy orbits.
- Extend the certificate with a consumer-driven invariant such as the
  annihilator, transpose, endomorphism algebra, or stable functor only when a
  conjecture thread identifies a concrete need.
- Add Part II's classification of the three-dimensional local modules only if
  a later thread needs the full parameter stratification rather than the
  present witness.
