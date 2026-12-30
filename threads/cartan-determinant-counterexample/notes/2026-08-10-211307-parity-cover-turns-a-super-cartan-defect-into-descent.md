# A parity cover turns a super-Cartan defect into quadratic descent

Date: 2026-08-10T21:13:07+09:00

Agent: codex

## Status

The parity-cover compiler and matrix calculation are proved/agent.  The
smallest-correction lattice census and simultaneous Green-factor exclusion are
verified-computationally.  No graded ordinary algebra realizing the input has
been constructed, so this is a sufficient construction criterion and not a
counterexample.

Update 2026-08-18: the displayed input is now proved impossible at finite
global dimension because its parity data forces Gabriel loops at vertices
`1,4`.  The conditional compiler remains valid for different sector data.
See
[`2026-08-18-111145-parity-inputs-meet-forced-loop-obstructions.md`](2026-08-18-111145-parity-inputs-meet-forced-loop-obstructions.md).

## 1. The algebraization idea

The negative Hochschild class of Claim 100 prevents the asymmetric Green dg
category from being derived Morita equivalent to an ordinary algebra.  It does
not prevent using its signs as a grading character.

Let `B=B_0 direct_sum B_1` be a split basic `Z/2`-graded ordinary algebra over
a field of characteristic different from two.  Write

```text
E_ij=dim e_i B_0 e_j,
O_ij=dim e_i B_1 e_j,
H=E+O,
S=E-O.
```

Thus `H` is the ordinary Cartan matrix and `S` is the super Cartan matrix.  The
parity automorphism acts by `+1` on `B_0` and `-1` on `B_1`.  Its skew-group
algebra, equivalently the split `Z/2` grading cover, has primitive idempotents
indexed by a vertex and a parity character, and its Cartan matrix is

```text
K=[E O;O E].                                           (1)
```

The two parity-character sectors of (1) are exactly

```text
K_(parity,+)=H,       K_(parity,-)=S.                  (2)
```

If `B` has finite global dimension, so does the parity cover.  One direct
proof uses separability: every skew-group module is a summand of the module
induced from its restriction to `B`, so a `B`-projective resolution of length
`gldim B` gives the same upper bound over the skew group.

## 2. Adding the free involution

Suppose in addition that a grading-preserving algebra automorphism `q` of
order two freely exchanges the six primitive idempotents by

```text
q=(0 3)(1 4)(2 5).
```

It extends to (1), preserving the two parity sheets.  Since parity and `q`
commute, their four joint lattice sectors are

```text
H_+, H_-, S_+, S_-.
```

If

```text
det H_+=det H_-=+1,
det S_+=det S_-=-1,                                  (3)
```

then the two `q`-sectors of the parity cover have determinants

```text
det K_(q,+)=det H_+ det S_+=-1,
det K_(q,-)=det H_- det S_-=-1.                      (4)
```

Now take a quadratic extension `L/k`, form the algebra over `L`, and combine
`q` with Galois conjugation.  Claim 65 applies to the fixed algebra `A`:
finite global dimension descends, while its Cartan determinant is the first
number in (4), namely `-1`.  Therefore a graded algebra `B` satisfying (3)
would give a genuine Cartan counterexample.

This is the desired Han-shaped construction:

```text
super-Cartan sign defect
  -> ordinary finite-gldim graded algebra
  -> parity cover
  -> quadratic folding/descent
  -> Cartan determinant -1.
```

Unlike an ordinary realization of the Green dg category, it does not claim a
derived Morita equivalence and is therefore not contradicted by Claim 100.

## 3. A dimension-46 input with no negative-self-Euler burden

Take the signed matrix `S=C` of Claim 99 and the `q`-equivariant odd matrix

```text
O = [0 0 1 0 0 0]
    [0 1 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 0 0 0 1]
    [0 0 1 0 1 0]
    [0 0 1 0 0 0].
```

Set `E=C+O` and `H=C+2O`.  Exact calculation gives

```text
H = [1 0 3 2 1 1]
    [0 3 2 2 0 2]
    [1 1 1 1 0 2]
    [2 1 1 1 0 3]
    [2 0 2 0 3 2]
    [1 0 2 1 1 1],                                  (5)
```

with

```text
sum H_ij=46,
det H_+=det H_-=1,
diag(H^(-T))=(1,1,1,1,1,1).                         (6)
```

The super matrix remains `E-O=C`, so its two determinants are `-1`.  The
parity cover (1) has rank 12, dimension 92, determinant one, and the two
`q`-sector determinants in (4).  Thus all numerical and formal descent steps
are complete.  The missing object is precisely a finite-global-dimension
graded algebra with even/odd path-count matrices `(E,O)` and a strict `q`
action.

## 4. Why the next algebra must be noncellular

Write any other smallest `q`-equivariant unsigned correction as

```text
H=C+2[R S;S R],
```

and require every entry of `R+S` to lie in `{0,1}`.  Exactly 135 such matrices
have both sector determinants equal to one.  Their minimum dimension is 34.
Only two have inverse-transpose diagonal identically one; (5) is the smaller
of those two.

For all 135 matrices, an exact reverse-factor search asks whether a single
elementary endpoint word can have unsigned product `H` and signed product
`C`.  At every prefix, the signed path count must have the same parity as the
unsigned count and absolute value at most that count.  These necessary bounds
make the reverse enumeration finite and exact.  Across 245,751 predecessor
states, no simultaneous word exists.

Thus the parity idea does not rescue the generalized Green construction by
simply forgetting degrees.  The source algebra `B` must use genuinely mixed
relations, a non-special twisted product, or another noncellular finite-
global-dimension construction.  This is now the foreground theoretical
construction problem.

Exact data and verification are in
[`parity-cover-compiler.md`](../../../results/cartan-determinant-counterexample/parity-cover-compiler.md).

## Canonical implications

- A `q`-equivariant graded finite-global-dimension algebra with the explicit
  dimension-46 unsigned Cartan and eight-dimensional odd part would formally
  yield a Cartan counterexample by parity cover and quadratic descent.
- This is a genuine pathology-to-algebra-to-folding compiler: its unresolved
  input has ordinary Cartan-sector signs `+1,+1`, while the negative signs live
  only in the grading character.
- No smallest `0/1` correction admits an elementary generalized Green
  realization with the required signed matrix; the next construction must be
  noncellular.
