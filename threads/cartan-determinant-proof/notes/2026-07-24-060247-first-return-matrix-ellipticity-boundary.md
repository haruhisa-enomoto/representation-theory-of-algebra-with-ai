# First-return matrix-ellipticity boundary

Date: 2026-07-24T06:02:47+09:00
Agent: codex

## Outcome

Vertexwise scalarization of the minimal-cobar matrix cannot orient the
Cartan determinant.  It returns an automatically positive factor while
transporting the entire unknown sign to the complementary principal block.

Let

```text
S=k^n,
Gamma=widehat(T)_S(V),
X=chi(V),
P=I-X.
```

For a vertex `i`, the corner of the underlying completed tensor algebra is
a completed free algebra on the space `W_i` of first-return words.  If
`J` is the complementary set of vertices, then

```text
chi(W_i)
 =X_ii+X_iJ(I-X_JJ)^(-1)X_Ji,

1-chi(W_i)=det P/det P_JJ.                            (1)
```

At the Cartan endpoint `P=C(A)^(-1)`, Jacobi's complementary-minor identity
gives

```text
det P_JJ=C_ii det P,
1-chi(W_i)=1/C_ii>0.                                  (2)
```

Equation (2) holds whether `det C` is `+1` or `-1`.  Hence every
one-vertex first-return factor passes the desired positivity test even in
the determinant-negative formal model.  The sign has not been improved:

```text
sign(det P_JJ)=sign(det P).
```

There is also no positive scalar dimension compatible with both direct sum
and tensor product on all `S`-bimodules when `n>1`.  The canonical direct
scalar replacement is therefore to select a vertex and resum first
returns, and actual finite-global-dimension examples show that this
operation can destroy either finite generation or minimality.

Thus scalar rational-homotopy ellipticity, vertex deletion, unsigned
first-return growth, and one-vertex Schur induction cannot prove the sign.
A viable matrix theorem must couple complementary vertex blocks
simultaneously.

## No positive tensor scalarization

The dimension semiring of finite `S`-bimodules is `Mat_n(N)`, with direct
sum and tensor product corresponding to matrix addition and multiplication.
For `n>1`, there is no additive, multiplicative, unital map

```text
phi:Mat_n(N)->R_(>=0).                                (3)
```

Indeed, put `a_i=phi(E_ii)`.  Each `a_i` is an idempotent nonnegative real,
so it is zero or one, and

```text
sum_i a_i=phi(I)=1.
```

Exactly one, say `a_r`, is one.  Since

```text
E_ij=E_ii E_ij E_jj,
```

all off-diagonal matrix units map to zero.  But for `j!=r`,

```text
E_rj E_jr=E_rr
```

would then map both to zero and to one, a contradiction.

Total dimension and trace fail multiplicativity, while determinant fails
additivity.  Multiple positive scalar weights do not change this
obstruction.  To retain paths which leave and return to a selected vertex,
one must perform the first-return construction.

## First-return words and the Schur identity

Fix `i`, put `e=e_i`, `f=1-e`, and let `S_J=fSf`.  The graded space

```text
W_i
 =eVe
  direct_sum
  eVf tensor_(S_J) T_(S_J)(fVf) tensor_(S_J) fVe      (4)
```

consists of nonempty words from `i` to `i` which do not revisit `i`
internally.  Decomposition at successive visits to `i` gives an isomorphism
of underlying complete graded algebras

```text
e widehat(T)_S(V)e ~= widehat(T)_k(W_i).              (5)
```

When a positive weight makes the coefficients locally finite, Euler
characteristics in (4) give the first formula in (1).  Since `P=I-X`, its
complement is precisely the scalar Schur complement

```text
P_ii-P_iJ P_JJ^(-1)P_Ji=det P/det P_JJ,
```

which proves (1).

Now take `P=C^(-1)`.  Jacobi's identity for a singleton complementary
minor says

```text
det P_JJ=C_ii/det C.
```

Finite global dimension gives `det C=+-1`, so

```text
1/det C=det C=det P,
```

and (2) follows.  More generally, for a vertex subset `I` with complement
`J`,

```text
det P_JJ=det C_II/det C.                              (6)
```

The complementary block is generally not another Cartan inverse:
`|det P_JJ|=C_ii`, which need not be one.  Even when `C_ii=1`, the block is
only an Euler restriction and need not be the Euler matrix of a
finite-length heart.  Therefore (2) does not start an induction on the
number of vertices.

## Actual failures of the scalar hypotheses

### Happel: infinitely many first-return generators

For Happel's global-dimension-three algebra, the positive-weight generator
denominator is

```text
P(t)=
 [1+t^2       -t      ]
 [-(2t+t^3)   1+t^2  ],

det P(t)=1.
```

At vertex zero, (1) gives

```text
chi(W_0;t)=t^2/(1+t^2),
(1-chi(W_0;t))^(-1)=1+t^2.
```

The corner remains proper, but `W_0` is infinite because first-return paths
can wind arbitrarily often around a removed-vertex generator.  On removing
cohomological signs,

```text
chi_abs(W_0;t)=3t^2/(1-t^2),
chi_abs(W_0;1/2)=1.                                   (7)
```

Thus unsigned Perron convergence already fails at `t=1/2`, although the
original DGA is finite, minimal, proper, positively weighted, and has
determinant one.  Properness here comes from differential cancellations
among infinitely many first-return generators.

### Cyclic Nakayama: linear pairs after taking the corner

For the finite minimal model of the cyclic Nakayama algebra with Kupisch
series `(3,4,3,5,4)`, the first-return generators at vertex zero are

```text
p=a0a1a2a3a4,       |p|=0,
b=r0a3a4,           |b|=-1,
c=a0a1r2,           |c|=-1,
s,                  |s|=-2.
```

Their differential is

```text
d(b)=p,
d(c)=p,
d(s)=b-c.                                             (8)
```

After the change of variable `z=b-c`, equation (8) is two linear
contractible pairs

```text
b -> p,       s -> z.
```

The completed corner has cohomology `k`, but its first-return presentation
is not minimal.  Its signed first-return generator Euler series is zero and
the scalar factor is one, agreeing with `C_00=1`.

These two examples show that a corner of an actual finite minimal proper
DGA can lose finite generation or minimality.  Minimalizing the linear
pairs does not give a universal contraction estimate: the three-pair
order-resolution stress model has exact correction magnitude three at
`t=1/2`.

## The local test loses global matrix information

For the determinant-negative formal table of Claim 12,

```text
C=
 [2 3]
 [3 4],

P=C^(-1)=
 [-4  3]
 [ 3 -2].
```

Its two first-return Schur factors are

```text
1/2,       1/4,                                      (9)
```

both positive.  This model fails finite-dimensional degree-zero cobar
cohomology, but it passes every vertexwise scalar endpoint test.

Conversely, an actual `17`-dimensional characteristic-zero ADR algebra of
global dimension two has endpoint Euler matrix

```text
P=
 [ 1  0  0 -1 -1  0]
 [ 0  1  0  0  0 -1]
 [ 0  0  1  0  0 -1]
 [ 0  0 -1  1  0  1]
 [ 0 -1  0  0  1  1]
 [-1  0  0  1  1  1].
```

Here `det P=1` and every diagonal entry of `C=P^(-1)` is one, so all six
scalar first-return factors are one.  Nevertheless, the principal Euler
block on vertices `{3,4,5}` is

```text
[1 0 1]
[0 1 1]
[1 1 1],
```

with determinant `-1`.  Its complementary Cartan principal minor also has
determinant `-1` by (6).  Hence positive scalar pivots do not imply
positivity of grouped corners, principal minors, or a sequence of Schur
pivots, even for an actual finite-global-dimension algebra.

The ADR presentation was verified over `Q` using the repository `qpa`
Python binding (`qpa-rust` version `0.1.0`), right modules, and QPA
left-to-right path-product convention.  It has dimension `17`, global
dimension two, simple projective dimensions `[1,1,1,2,2,2]`, and
`det P(u)=1`.

## Exact remaining matrix burden

Every one-vertex factor is already oriented:

```text
det P
 =det P_JJ * (1/C_ii).
```

The entire sign lies in the complementary block.  A successful
matrix-ellipticity invariant must therefore:

1. use the differential rather than only `chi(V)`;
2. couple several vertex blocks before taking first returns;
3. be invariant under the linear pairs created by the corner operation;
4. control infinite first-return systems such as Happel's;
5. fail on Claim 12's zero-differential model; and
6. allow the negative principal block in the ADR example while orienting
   the full determinant.

No such simultaneous invariant is currently known.  The exact no-go is
that positive scalarization and vertexwise rational-homotopy ellipticity
return only the tautologically positive factors `1/C_ii`.

## Verification

The exact symbolic verifier

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  matrix-elliptic-orientation/verify_corner_quasideterminants.py
```

checks all displayed Schur identities, Happel and Nakayama first-return
series, the formal negative pivots, the ADR negative principal block, and
the three-pair correction.  The separate rational QPA verifier certifies
the ADR presentation and global dimension.

## Canonical implications

- Add Claim 28: vertexwise first-return ellipticity transports the Cartan
  sign into a complementary principal block.
- Exclude positive scalar fiber functors, individual-corner ellipticity,
  and principal-block induction from the active matrix route.
- Require any surviving matrix theorem to couple complementary blocks
  simultaneously.
