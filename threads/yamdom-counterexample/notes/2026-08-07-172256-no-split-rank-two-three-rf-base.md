Date: 2026-08-07T17:22:56+09:00
Agent: codex

# No split rank-two 3-representation-finite base

## Statement

Let `Lambda` be a connected split basic finite-dimensional algebra over a
field, with exactly two simple modules.  Then `Lambda` is not
`3`-representation-finite.

Consequently the Darpö--Iyama higher-preprojective construction cannot produce
the desired rank-two self-injective `4`-representation-finite algebra from a
split two-simple base.  Their Corollary `preproj` says that the
`4`-preprojective algebra of a `3`-representation-finite algebra of global
dimension three is self-injective and `4`-representation-finite
(arXiv:1702.01866v3, source lines 972--997); the obstruction is that the
required base does not exist.

## Coxeter reduction

Assume for contradiction that `Lambda` is `3`-representation-finite.  Write
its Cartan matrix, with columns the dimension vectors of the indecomposable
projectives, as

```text
C = [x y]
    [z w],                 Delta = det(C).
```

Finite global dimension makes the Cartan map an integral isomorphism, so
`Delta=+1` or `-1`.  The `3`-Coxeter action on `K_0` is

```text
Phi = -C^T C^(-1),
trace(Phi) = -2 + (y-z)^2/Delta,
det(Phi) = 1.
```

For each indecomposable injective `I_i`, higher Auslander--Reiten theory gives
a nonnegative integer `t_i` and a permutation `sigma` such that

```text
tau_3^(t_i)(I_i) = P_(sigma(i)).
```

Along the orbit, `Phi` acts on dimension vectors as `tau_3`; after the terminal
projective it sends the projective vector to the negative of the corresponding
injective vector.  Hence

```text
Phi^(t_i+1) dim(I_i) = -dim(I_(sigma(i))).
```

Iterating around the finite permutation proves that `Phi` has finite order.
This is also the finite-order implication proved for
`n`-representation-finite algebras by Diyanatnezhad--Nasr-Isfahani,
arXiv:2506.13136v1, source lines 1006--1068.

The finite-order elements of `SL_2(Z)` and the displayed trace leave only
three numerical possibilities:

- `Phi=-I`;
- `Delta=1`, `|y-z|=1`, and `Phi` has order three;
- `Phi=I`.

The case `Phi=I` would give `C^T=-C`, impossible because the diagonal Cartan
entries are positive.  If `Phi=-I` and some injective `I_i` were
nonprojective, then `Phi dim(I_i)=dim(tau_3 I_i)` would equate a strictly
negative vector with a module dimension vector.  Thus every injective would
be projective.  The algebra would be self-injective and of finite global
dimension, hence semisimple, contradicting connected split rank two.

It remains that

```text
Delta=1,       |y-z|=1,       Phi^2+Phi+I=0.
```

## The two possible orbit patterns

If some `t_i` were at least two, the three vectors

```text
dim(I_i), Phi dim(I_i), Phi^2 dim(I_i)
```

would all be nonzero module dimension vectors: they are the first three terms
of the `tau_3` orbit, with the third possibly terminal projective.  Their sum
is zero by `Phi^2+Phi+I=0`, which is impossible for nonnegative nonzero
vectors.  Therefore each `t_i` is zero or one.

- If both `t_i=1`, the algebra is `2`-homogeneous.  This is impossible by the
  integral Cartan obstruction in
  [`2026-08-07-164327-no-rank-two-homogeneous-base.md`](2026-08-07-164327-no-rank-two-homogeneous-base.md).
- If both `t_i=0`, every injective is projective, giving the already excluded
  self-injective case.
- Suppose exactly one `t_i` is zero.  Then `I_i=P_(sigma(i))`.  If `sigma`
  fixes `i`, equality of the corresponding Cartan row and column gives
  `y=z`, contrary to `|y-z|=1`.  Thus `sigma` exchanges the vertices.  Up to
  transposition, equality of the row of `I_i` with the other projective column
  and `det(C)=1` force

  ```text
  C = [1 1]
      [0 1].
  ```

  The algebra then has dimension three.  Split basicness and connectedness
  force it to be the path algebra of the one-arrow `A_2` quiver, of global
  dimension one.  But then `tau_3=D Ext^3(-,Lambda)` is zero, contradicting
  the other orbit length `t_j=1`.

All cases are impossible.

## Scope and consequence

The argument covers split basic algebras over an arbitrary field.  It does not
exclude genuinely nonsplit two-simple species, nor does it obstruct rank-two
self-injective algebras having an isolated module rigid in degrees one through
three without a `4`-cluster-tilting module.

The next construction-led route is therefore not the `4`-preprojective algebra
of a split two-simple `3`-representation-finite base.  The independent
fractional-Calabi--Yau/trivial-extension criterion remains viable and has a
different base of global dimension four.

## Canonical implications

- Close the split two-simple higher-preprojective route uniformly; do not
  enumerate further `3`-representation-finite quiver-algebra bases.
- The earlier homogeneous Cartan obstruction is now a proper subcase of this
  result.
