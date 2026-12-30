# Enomoto for self-injective radical-cube-zero algebras

Date: 2026-08-11T12:24:06+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be algebraically closed and let `A` be a finite-dimensional
self-injective `k`-algebra with `(rad A)^3=0`. If `A` is brick-infinite,
then `mod A` contains an infinite semibrick.

Thus Enomoto's infinite-semibrick conjecture holds for every self-injective
radical-cube-zero algebra. Weak symmetry is not required.

## The radical-square quotient contains every nonprojective brick

Put `J=rad A` and `B=A/J^2`. We first prove that `J^2 M=0` for every
indecomposable nonprojective `A`-module `M`.

Let `pi:P->M` be a projective cover and suppose that `J^2M` is nonzero.
Since `J^2M=pi(J^2P)`, some indecomposable summand `P_i` of `P` satisfies
`pi(J^2P_i)!=0`. Self-injectivity makes `P_i` an indecomposable injective.
Its socle is therefore simple and essential. Since `J^3=0`, the nonzero
semisimple submodule `J^2P_i` is contained in `soc P_i`, and hence

```text
J^2P_i = soc P_i.
```

The restriction `pi|P_i` is nonzero on this socle. Its kernel has zero
intersection with the essential socle of `P_i`, so the restriction is
injective. An injective submodule splits off, and hence `P_i` is a
projective direct summand of the indecomposable module `M`. This forces
`M` itself to be projective, a contradiction. Therefore `J^2M=0`.

Every brick is indecomposable. There are only finitely many isomorphism
classes of indecomposable projective modules, so brick-infinitude of `A`
gives infinitely many nonprojective bricks. By the preceding paragraph all
of them are naturally `B`-modules. The inflation functor

```text
mod B -> mod A
```

is fully faithful, so their endomorphism rings are unchanged. Consequently
`B` is brick-infinite.

## Reduction to the radical-square-zero theorem

The quotient `B=A/J^2` has radical square zero. Claim 64 therefore gives
an infinite semibrick in `mod B`. Inflation preserves every Hom space, so
the same family is an infinite semibrick in `mod A`.

No representation-type classification and no stable-category transfer are
used. The latter would not suffice, since stable equivalences do not in
general preserve ordinary Hom-orthogonality.

## Canonical implications

- No self-injective radical-cube-zero algebra over an algebraically closed
  field can be a counterexample to Enomoto's conjecture.
- A self-injective counterexample must have Loewy length at least four.
- The weakly symmetric radical-cube-zero classification is unnecessary for
  this conclusion: the module-level quotient reduction is formal once
  Claim 64 is known.
