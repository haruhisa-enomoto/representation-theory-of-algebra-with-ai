# Brick-projective quotient Grassmannians are semibricks

Date: 2026-08-11T12:06:20+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A` be a finite-dimensional algebra over an algebraically closed field
`k`, and let `P` be a finitely generated projective brick. Suppose `P` has an
infinite family `{N_lambda}` of pairwise distinct submodules with one common
dimension vector. Then

```text
{P/N_lambda}
```

is an infinite semibrick.

In particular, such a family exists if some semisimple subquotient of `P`
contains two copies of one simple module. It is enough that one radical layer
of `P` contain a simple with multiplicity at least two.

There is a dual statement for an injective brick and equal-dimensional
quotients, producing an infinite semibrick of submodules.

## Proof

Write `M_lambda=P/N_lambda` and let `pi_lambda:P->M_lambda` be the quotient
map. Since `P` is projective, applying `Hom_A(P,-)` to `pi_lambda` gives a
surjection

```text
End_A(P) ->> Hom_A(P,M_lambda).
```

The source is `k`, while `pi_lambda` is a nonzero member of the target.
Therefore

```text
Hom_A(P,M_lambda)=k pi_lambda.
```

For a homomorphism `f:M_lambda->M_mu`, the composite `f pi_lambda` is thus
`a pi_mu` for a unique `a in k`. If `a!=0`, this composite kills `N_lambda`
exactly when `N_lambda subset N_mu`. Since the two submodules have the same
dimension vector, that inclusion forces equality. It follows that

```text
Hom_A(M_lambda,M_mu)=0  for lambda!=mu.
```

When `lambda=mu`, epimorphy of `pi_lambda` shows that every endomorphism of
`M_lambda` is `a id`; hence `M_lambda` is a brick.

Now suppose `N subset L subset P` and the semisimple module `L/N` contains
`S^2` as a direct summand. Fix the complementary summand and take inverse
images in `L` of a projective line of equal-dimensional submodules of `S^2`.
Over algebraically closed `k`, `End_A(S)=k`, so this gives the required
infinite family `{N_lambda}`.

The dual assertion follows either by the same lifting argument or by applying
the result to `A^op` and vector-space duality.

## Relation to the two-point source theorem

For a basic two-point algebra with source vertex `1`, the projective
`P=e_1A` is a brick. If it is non-uniserial, one of its radical layers is
`S_2^m` with `m>=2`, as proved in the preceding source-projective note.
Thus the two-point theorem in the original form of claim 63 is an immediate
corollary of the general criterion.

## Canonical implications

- In any minimal Enomoto counterexample, no projective brick can have a
  radical layer in which one simple occurs with multiplicity at least two.
  Dually, the analogous restriction holds for injective bricks.
- A positive-dimensional quiver Grassmannian of equal-dimensional submodules
  of a projective brick is already an explicit parameter space for an
  infinite semibrick of quotients.
- The non-uniserial two-point source-projective construction and the
  `Omega_3/Omega_4` families are special cases of one projective lifting
  argument.
