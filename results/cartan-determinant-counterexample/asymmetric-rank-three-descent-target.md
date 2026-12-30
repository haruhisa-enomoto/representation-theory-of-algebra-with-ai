# Asymmetric rank-three quadratic-descent target

## Outcome

There is an explicit nonsymmetric six-by-six nonnegative Cartan target

```text
C = [1 0 1 2 1 1]
    [0 1 2 2 0 0]
    [1 1 1 1 0 0]
    [2 1 1 1 0 1]
    [2 0 0 0 1 2]
    [1 0 0 1 1 1]
```

which commutes with `q=(0 3)(1 4)(2 5)` and has paired form
`[P Q;Q P]`.  Its two quadratic-descent sectors are

```text
P+Q = [ 3  1 2]       P-Q = [-1 -1 0]
      [ 2  1 2]             [-2  1 2]
      [ 2  1 1],            [ 0  1 1],
```

and both have determinant `-1`.  Thus `det C=1`.  The total dimension is
`30`, and `C^(-T)` has diagonal `(1,1,1,1,1,1)`.

Unlike the earlier symmetric target, this one has a nontrivial Coxeter
matrix; its characteristic polynomial is `(lambda+1)^6`, but the matrix is
not `-I`.

## Exact factorization

Put `W_ij=T_ij(+1)T_ji(-1)T_ij(+1)`.  The duplicated odd permutation is

```text
Pi=diag((0 2),(3 5))=W_02 W_35 W_03 W_03.
```

Let a parallel paired shear apply the same `T_ij(+1)` in the two conjugate
blocks, and let a crossed paired shear use `T_(i,j+3)(+1)` and
`T_(i+3,j)(+1)`.  Then

```text
U = crossed(0,2) parallel(1,0),
V = crossed(0,2) parallel(2,1) parallel(1,0),
C = U Pi V^T.
```

Both sectors of `U` and `V` have determinant one.  Expanding the paired
shears and the four `W` factors gives 22 signed elementary factors, exactly
four negative.  Orlov's generalized Green construction therefore gives a
finite-dimensional smooth proper dg algebra with Euler matrix `C`.

This is a dg realization, not an ordinary algebra and not a counterexample.
Moreover, this exact ordered-path dg category has no ordinary tilting
generator: the increasing path through factors `1,9,10,22` is a nonzero
degree-`-1` graded-central element and gives `HH^(-1) != 0`.  The asymmetric
Euler lattice remains viable, but it needs a different dg realization or a
larger differential model.

The obstruction persists under every natural reordering of this factorization.
Among the 24 signed-swap cores which still multiply to `Pi` and the `2^5`
orders of the arrows within the five paired shears, all 768 resulting words
have a negative-degree central socle cycle; the minimum number is four.

## Verification

Run

```text
uv run python experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify.py
uv run python experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify_negative_center.py
```

The verifier checks the factorization, the signed permutation word, the free
involution, both sector determinants, the Euler diagonal, and the Coxeter
polynomial exactly over the integers.  The second verifier checks the explicit
negative central class and exhausts the 768 natural word variants.
