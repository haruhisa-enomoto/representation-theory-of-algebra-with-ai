# Parity-cover compiler for the asymmetric descent lattice

## Exact target

Let the signed (super) Cartan matrix be the Claim-99 matrix

```text
C = [1 0 1 2 1 1]
    [0 1 2 2 0 0]
    [1 1 1 1 0 0]
    [2 1 1 1 0 1]
    [2 0 0 0 1 2]
    [1 0 0 1 1 1].
```

Use the odd path-count matrix

```text
O = [0 0 1 0 0 0]
    [0 1 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 1 0 1 0]
    [0 0 1 0 0 0]
```

and put `E=C+O` and `H=E+O=C+2O`.  Then

```text
H = [1 0 3 2 1 1]
    [0 3 2 2 0 2]
    [1 1 1 1 0 2]
    [2 1 1 1 0 3]
    [2 0 2 0 3 2]
    [1 0 2 1 1 1].
```

For `q=(0 3)(1 4)(2 5)`, the invariant and anti-invariant determinants are

```text
det C_+=det C_-=-1,
det H_+=det H_-=+1.
```

Both `C` and `H` have inverse-transpose diagonal `(1,1,1,1,1,1)`.  The
unsigned dimension is `46`.

## Forced-loop obstruction

The exact target above cannot be the Cartan data of a finite-global-dimension
graded algebra.  At vertices `1` and `4`, the even diagonal corner consists
of the idempotent plus one radical generator and the odd diagonal corner is
one-dimensional.  Nilpotence kills the two mixed local products.  The
displayed off-diagonal parity data also leaves no possible odd two-step return
through another vertex.  Hence the odd diagonal radical class survives
modulo `J^2`, giving an ordinary Gabriel-quiver loop at each vertex.  The
strong no-loop theorem forces infinite global dimension.

The same exact dimensional test closes 10 of the 135 cap-one targets,
including both targets with inverse-transpose diagonal identically one.  The
other 125 pass only this necessary screen; no realization is asserted.

## Parity cover

If a `Z/2`-graded algebra `B=B_even direct_sum B_odd` has even and odd Cartan
matrices `E` and `O`, its split parity cover has Cartan matrix

```text
K = [E O]
    [O E].
```

Thus the parity-character sectors of `K` are `H=E+O` and `C=E-O`.  Here `K`
has rank `12`, dimension `92`, and determinant one.  Extending `q` to both
parity sheets gives

```text
det K_(q,+)=det(H_+) det(C_+)=-1,
det K_(q,-)=det(H_-) det(C_-)=-1.
```

Formally, a `q`-equivariant `Z/2`-graded ordinary algebra of finite global
dimension with the displayed `(E,O)` would produce a Cartan counterexample by
parity cover and semilinear quadratic descent.  The forced-loop argument shows
that this particular antecedent is impossible.  The compiler remains valid
for different sector data.

## Small elementary-cell obstruction

Among all corrections

```text
H=C+2[R S;S R]
```

with every entry of `R+S` in `{0,1}` and both sector determinants of `H`
equal to one, there are exactly 135 distinct unsigned targets.  Their minimum
dimension is `34`; exactly two have inverse-transpose diagonal identically
one, and the displayed dimension-46 target is the smaller of those two.

An exact reverse-factor search tests whether, for a common endpoint word,

```text
product (I+E_ij)=H,
product (I+s_ij E_ij)=C,       s_ij in {+1,-1}.
```

None of the 135 targets admits such a word.  The search visits 245,751 exact
signed/unsigned predecessor states.  Therefore the parity compiler cannot be
implemented by merely forgetting the degrees in a generalized Green word at
this smallest correction scale; the graded algebra must be noncellular.

## Verification

Run

```text
uv run python experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify_parity_cover.py
```

The verifier checks all matrices and sector determinants, exhausts the 135
simultaneous-factorization targets, and applies the exact forced-loop screen.
