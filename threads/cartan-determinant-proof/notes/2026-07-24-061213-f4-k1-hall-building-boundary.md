# F4 K1 parity and Hall/building boundary

Date: 2026-07-24T06:12:13+09:00
Agent: codex

## Outcome

Over `F_4`, finite-field algebraic K-theory gives an exact finite
permutation whose parity is the Cartan determinant.  It detects the sign
without orienting it.

Let `A` be a split-basic finite-dimensional `F_4`-algebra of finite global
dimension with `n` simples.  The projective and simple descriptions of
`K(A)` as `K(F_4)^n` differ by the Cartan matrix.  On

```text
K_1(F_4)^n=(F_4^x)^n ~= (F_3)^n,
```

the comparison is the exponent action of `C(A)` modulo three.  Its
permutation sign on the underlying finite set is

```text
sgn(C(A) acting on (F_3)^n)=det C(A) in {+1,-1}.       (1)
```

Thus the conjecture over `F_4` is equivalent to evenness of this particular
finite permutation.

Standard Hall and building constructions do not prove that evenness.
Unsigned Hall and derived-Hall coefficients are positive cardinalities;
the determinant-negative formal DGA of Claim 12 already has a locally
finite derived Hall algebra; determinant-negative radical-square-zero
algebras already have ordinary Hall algebras; nonsemisimple projective
submodule buildings are contractible; and vector-space buildings carry an
orientation torsor which semisimple factor swaps reverse.

The missing datum is a paired orientation using both actual
finite-dimensional multiplication and perfection of all simples.  Either
input separately permits an odd comparison.

## Permutation parity on a ternary vector space

For `g in GL_n(F_3)`, let `epsilon(g)` be the sign of its permutation of
the `3^n` elements of `(F_3)^n`.  Then

```text
epsilon(g)=chi_3(det g),                               (2)
```

where `chi_3` is the quadratic character of `F_3^x`.

The sign is a group homomorphism.  An elementary transvection fixes all
fibers with the controlling coordinate zero and acts as a three-cycle on
each other coordinate fiber, so it is even.  The diagonal map

```text
(x_1,x_2,...,x_n) |-> (-x_1,x_2,...,x_n)
```

is a product of `3^(n-1)` transpositions and is odd.  Transvections and
diagonal scalings generate `GL_n(F_3)`, and `-1` is its unique nonsquare
scalar.  This proves (2).

If `M in GL_n(Z)` has determinant `+1` or `-1`, reduction modulo three
therefore gives

```text
epsilon(M mod 3)=det M.                                (3)
```

## Application to the projective/simple comparison

For a nonnegative integral matrix `M`, the exact direct-sum functor on
`Vect_(F_4)^n`

```text
(V_j)_j |-> (direct_sum_j V_j^(direct-sum M_ij))_i
```

acts on `K_1` by

```text
(g_j)_j |-> (product_j g_j^(M_ij))_i.                 (4)
```

After choosing a generator of the cyclic group `F_4^x`, equation (4) is
the linear map `M mod 3`.  Changing that generator conjugates the
permutation and does not change its sign.

Let

```text
p,s:Vect_(F_4)^n -> Perf(A)
```

send the standard factors to the matched projectives and simples.
Finite global dimension makes all simples perfect.  Devissage and the
theorem of the heart make `p_K` and `s_K` equivalences, and
composition-series additivity gives

```text
s_K^(-1)p_K=C(A)                                      (5)
```

on the `K(F_4)`-module spectrum, up to the fixed transpose convention.
Equations (3)--(5) prove (1).  Simultaneously reordering the matched simple
and projective factors conjugates the finite permutation, so the detector
is independent of their ordering.

Quillen's calculation

```text
K_(2r)(F_q)=0,
K_(2r-1)(F_q)=Z/(q^r-1)
```

shows that higher odd K-groups of `F_4` contain the same order-three
detector.  Frobenius acts diagonally and commutes with every integral
matrix, so it does not force the comparison into `SL_n`.

The exact finite-field K-theory source is Quillen,
*On the cohomology and K-theory of the general linear groups over a finite
field*,
`references/derived/text/quillen-gl-finite-field-k-theory-theorem7-final.txt`,
lines 159--224, especially lines 216--224.

## Hall cardinality remains unsigned

Ordinary Hall coefficients count subobjects, possibly divided by finite
automorphism-group orders.  Derived Hall coefficients similarly multiply
and divide finite group cardinalities with alternating exponents.  Every
nonzero coefficient remains a positive rational number; no negative sign
is created.

The relevant homotopy-cardinality construction and ordinary Hall formula
are in Cooper--Young, *Hall algebras via 2-Segal spaces*,
`references/items/arxiv/2409.19384v1/source/arxiv-source.tex`, lines
744--829.  Toën's derived Hall construction, positive formula, derived
invariance, and heart inclusion are in
`references/items/arxiv/math/0501343v3/source/arxiv-source.tex`, lines
118--180 and 841--973.

This is a no-go for raw unsigned Hall transfer, not for every possible
cohomological Hall argument.  A sign-sensitive proof would have to add a
local system, orientation, or new vanishing theorem.

The limitation is exact.  Over `F_4`, Claim 12's finite graded category can
be made a strictly unital square-zero DGA with finite total Hom
cohomology.  Its Euler matrix is

```text
[[-4, 3],
 [ 3,-2]],
```

of determinant `-1`, so `Perf(E)` satisfies the local finiteness needed for
Toën's derived Hall algebra.  Its completed cobar has infinite-dimensional
`H^0`, which is precisely why it is not an ordinary-algebra
counterexample.

In the complementary direction, the radical-square-zero algebras with
Cartan matrices

```text
[[2,3],[3,4]],       [[1,2],[1,1]]
```

have finite-dimensional multiplication and genuine ordinary Hall
algebras, but determinant `-1` and infinite global dimension.  The second
has no loops; its two simple syzygies alternate indefinitely.  Hence
ordinary Hall structure and no-loop shape do not replace perfection of the
simples.

## Building and Möbius no-gos

Let `M` be a finite-length module with nonzero radical `R`.  On the poset of
nonzero proper submodules, the map

```text
N |-> N+R                                               (6)
```

is pointwise above the identity.  Nakayama's lemma makes `N+R` proper, and
the image lies in the subposet of modules containing `R`, which has least
element `R`.  Therefore the order complex of nonzero proper submodules is
contractible and

```text
mu(0,M)=0.                                             (7)
```

In particular, the direct submodule building of every nonsemisimple
projective cover vanishes.

For a `d`-dimensional vector space over `F_q`, by contrast,

```text
mu(0,V)=(-1)^d q^(d choose 2).
```

Its building has a top orientation class, but ordering a basis chooses its
orientation and an odd basis permutation reverses it.  The factor swap on
`Vect_(F_4)^2` is an exact symmetric-monoidal, duality-preserving
autoequivalence and an odd permutation of `(F_3)^2`.  It reverses every
separate determinant/building orientation while preserving unsigned Hall
data.

For an actual semisimple algebra the projective and simple bases coincide,
so the simultaneous swap reverses both and the relative Cartan sign stays
positive.  This leaves open only a paired construction from the full
projective/simple comparison.

## Exact remaining finite-field burden

The finite vector spaces

```text
L_P=K_1(F_4)^n,       L_S=K_1(F_4)^n
```

have one-dimensional top exterior lines over `F_3`.  The comparison

```text
Lambda^n L_P -> Lambda^n L_S
```

is multiplication by `det C mod 3`.  A successful finite-field proof must
canonically pair their orientations, using both multiplication in the
finite ordinary heart and the bounded resolutions of all simples.  It must
fail for Claim 12 because its cobar `H^0` is infinite and for the
radical-square-zero examples because their simples are not perfect.

Without such a paired orientation, saying that (1) is even is an
equivalent-strength restatement of the conjecture.

## Verification

The exact verifier

```text
uv run python \
  .research-scratch/cartan-determinant-proof/finite-field-hall-orientation/\
  verify_f4_k1_parity.py
```

checks all `48` matrices in `GL_2(F_3)` and the semisimple swap, both
negative stress matrices, Happel's algebra, and the cyclic Nakayama
example.

## Canonical implications

- Add Claim 29: the `F_4` K1 comparison has permutation parity exactly the
  Cartan sign.
- Treat finite-field K-theory as an exact detector, not an orientation.
- Exclude raw unsigned Hall cardinality and separate projective/vector-space
  building orientations from the active proof routes.
