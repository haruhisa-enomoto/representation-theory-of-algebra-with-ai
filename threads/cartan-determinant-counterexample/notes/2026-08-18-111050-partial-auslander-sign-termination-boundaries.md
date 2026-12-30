# Partial-Auslander sign-versus-termination boundaries

Date: 2026-08-18T11:10:50+09:00

Agent: codex; theory attack supplied by internal agent `sign_termination`,
three-Kronecker probe supplied by internal agent `counterexample_compiler`,
and both independently audited by lead codex

## Status

The matrix theorems are proved/agent.  The enlarged three-Kronecker example
is verified-computationally over `GF(5)` with the `qpa` Python package `0.1.0`,
right modules, and QPA path-order conventions.  These results narrow the
partial-Auslander compiler; they do not settle the Cartan determinant
conjecture.

Update (2026-08-18): the exceptional rank-three case left open in this note
is now closed by the valued-mesh argument in
[`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md).
The present note remains the evidence for the preliminary cases and the
three-Kronecker computation.

## Setup

Use Claims 77, 81, and 82.  Let `A` be split basic and representation-finite,
let `N` be a basic generator, and let `J={X_1,...,X_r}` be the indecomposable
modules omitted from `add(N)`.  Write

```text
F>=0  for the omitted-summand relative-kernel transition,
R     for the principal AR-relation block on J,
D>=0  for the Hom matrix in mod(A)/[add(N)].
```

Then

```text
I+F=RD,       D_jj>=1.                                (1)
```

The endomorphism algebra has finite global dimension exactly when `F` is
nilpotent.  In that case `det(I+F)=1`, so a Cartan counterexample from this
compiler would have

```text
det R=det D=-1.                                       (2)
```

No indecomposable finite-length module has an irreducible endomorphism: a
nonzero noninvertible endomorphism factors nontrivially through its proper
image.  Therefore

```text
R_jj is 1 or 2,
R_ij<=1 for i!=j,
R_ij>0 implies R_ij=1 and X_i=tau X_j.                (3)
```

The diagonal value is two precisely when `tau X_j=X_j`.

## Z-matrix positivity

If every off-diagonal entry of `R` is nonpositive, then `det R>0`.  Put
`y=D 1`; the diagonal bound on `D` makes `y>0`, while (1) gives

```text
Ry=(I+F)1>0.
```

Thus `R diag(y)` has positive diagonal, nonpositive off-diagonal entries, and
strictly positive row sums.  It is strictly row-diagonally dominant.  Scaling
all off-diagonal entries continuously to zero preserves strict diagonal
dominance, so the determinant keeps the positive sign of the diagonal
matrix.  This is the elementary nonsingular-M-matrix argument.

Consequently, a negative `R` requires a distinct omitted pair
`X_i=tau X_j`; otherwise (3) makes `R` a Z-matrix.  When `F` is nilpotent,
integrality in (1) then gives `det R=det D=1` in the Z-matrix case.

## At most three omitted objects

If `r<=2` and `F` is nilpotent, then `det R=det D=1`.  The only nontrivial
case is `r=2`.  Topologically order the support so that one column of `F` is
zero.  If `det R<0`, both off-diagonal entries of the two-by-two `R` must be
negative by (3).  Its inverse is then strictly negative, so multiplying the
zero-transition column of `I+F` makes the corresponding column of
`D=R^(-1)(I+F)` negative, contradicting `D>=0`.

For `r=3,F=0`, equation (2) would make `D=R^(-1)>=0`.  Each diagonal entry of
`D` is at least one, so every complementary principal two-by-two minor of
`R` is negative.  By (3), the two entries in every off-diagonal pair must
then both be negative.  This makes `R` a Z-matrix, again a contradiction.

There is a sharper rank-three boundary.  Suppose `F` is acyclic and none of
the three omitted modules is fixed by `tau`.  After topological ordering,

```text
F=[0 x y;0 0 z;0 0 0],
R=[1 a b;c 1 d;e f 1].                                (4)
```

Assume (2).  The first column of `D` is the first column of `R^(-1)` and
`D_11>=1`, giving

```text
df-1>=1.
```

Hence `d=-p,f=-q` for positive integers `p,q`, and nonnegativity of the rest
of that inverse column gives

```text
c+pe>=0,       e+qc>=0.                               (5)
```

There is at most one positive entry in the first AR column.  The only
solutions of (5), apart from the pure positive columns already incompatible
with the zero first column of `F`, are

```text
(c,e)=(0,0),       (1,-1) with p=1,
                   (-1,1) with q=1.
```

In the first case `det R=-1` forces `pq=2`, and a column of `D` contains the
negative first column of the inverse lower block.  In the second case the
determinant forces `q=2,b=0`, and the second row of `R^(-1)` is
`(0,-1,-1)`.  The third case is the dual calculation.  Each contradicts
`D>=0`.

Therefore a rank-three counterexample in this compiler must have all of:

```text
nonzero acyclic F,
a distinct omitted tau-pair,
a tau-fixed omitted module,
cyclic off-diagonal support in D.                     (6)
```

The last condition follows because an acyclic support would triangularize
the nonnegative matrix `D` and make its determinant positive.  Bounded
integer synthesis produces formal matrices satisfying all elementary
conditions in the remaining rank-three case, so matrix inequalities alone
cannot finish the argument; composition and approximation data are now
load-bearing.

## The indirect three-Kronecker enlargement

In Claim 74, over `GF(5)` and for right modules over the trivial extension
`T_3` of the three-arrow Kronecker algebra, put

```text
N=T_1 direct_sum T_2 direct_sum I_2 direct_sum X
  direct_sum Omega(I_1) direct_sum Omega(X).
```

The first theory-selected indirect enlargement

```text
N'=N direct_sum Omega^2(X),       dim Omega^2(X)=(5,2)
```

does preserve the negative Cartan sign.  Its Hom matrix is

```text
[2 3 3 1 1 1 5]
[3 2 1 1 3 2 2]
[3 1 1 0 3 3 0]
[1 1 1 1 1 1 2]
[1 3 3 3 1 0 6]
[1 2 2 2 1 1 4]
[5 2 2 0 5 5 1],
```

with determinant `-1` and total dimension `99`.  Five simples have finite
projective dimensions `2,2,3,2,2`.  The two remaining relative kernels still
satisfy exact QPA module isomorphisms

```text
Omega(U) ~= V^2,       Omega(V) ~= U,
```

and hence the same alternating doubling recurrence as Claim 74.  Thus
`End_(T_3)(N')` has infinite global dimension.  The indirect summand passes
the Schur determinant gate but is invisible to the bad quotient dynamics.

Reproduce this calculation with

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/three-kronecker-relative-completion-qpa.py
```

## Canonical implications

- A partial-Auslander counterexample cannot omit only one or two objects.
- The argument in this note reduces three omitted objects to the exceptional
  shape (6); the later valued-mesh closure excludes that shape as well.
- The first indirect determinant-preserving enlargement of the
  three-Kronecker atom does not change its nonterminating kernel core.
- Further computation should first impose both a Schur factor `+1` and a
  nonfactoring quotient map into `U` or `V`; following the exponentially
  growing AR component without those gates has low expected value.
