# Standard realization compilers repair orientation; an asymmetric descent target

Date: 2026-08-10T20:18:21+09:00

Agent: codex

## Status

The radical-embedding exclusion is proved/literature for the realization
theorem and proved/agent for its determinant consequence.  The new matrix,
factorization, and Euler calculations are proved/agent; smoothness of its
generalized Green dg realization is proved/literature from Orlov.  No
ordinary finite-global-dimension realization and no counterexample are
obtained here.

## 1. Why a standard Han-like realization theorem is determinant-neutral

Erdmann--Holm--Iyama--Schroer give a particularly strong ordinary realization
compiler.  Let `f:A->B` be a radical embedding with `B`
representation-finite, let `N` be the sum of all indecomposable `B`-modules,
restricted to `A`, and put

```text
C_f=A direct_sum D(A) direct_sum N.
```

Their Theorems 1.1 and 1.4 prove

```text
gldim End_A(C_f)<=3
```

and, more sharply, that `End_A(C_f)` is quasi-hereditary.  The source is
K. Erdmann, T. Holm, O. Iyama, and J. Schroer, *Radical embeddings and
representation dimension*, Adv. Math. 185 (2004), 159--177; see the local
page-delimited derivative
`references/derived/text/erdmann-holm-iyama-schroer-radical-embeddings.txt`,
lines 45--60, 126--136, 238--318, and 356--451.

For a basic quasi-hereditary algebra, order the simples compatibly with the
weight poset.  The standard-composition matrix and the projective-standard
filtration matrix are unitriangular.  Their product is the Cartan matrix, so
its determinant is one.  Therefore

```text
det C(End_A(C_f))=1.                                  (1)
```

Thus radical embedding really does turn a pathological algebra into an
ordinary algebra of global dimension at most three, but the mechanism also
installs a highest-weight filtration which repairs the Cartan orientation.
It cannot be the missing Cartan analogue of the Han compiler.

The same warning applies to the explicit wild-tilted-type Auslander
generators of Assem--Skowronski--Trepode: they are assembled from complete
slices and finite Auslander--Reiten regions.  Claim 63 shows that moving the
region boundary by AR knitting is determinant-neutral.  This explains why
changing the canonical three-Kronecker completion only within those standard
slice constructions is not expected to cross from determinant `+1` to
`-1`; a nonstandard relative compiler such as the unresolved Claim-74 route
is still required.

## 2. The symmetric Green target carried an unnecessary extra burden

Claim 68 used a symmetric Cartan matrix with signature `(4,2)`.  An ordinary
realization would therefore give a finite-global-dimension algebra with an
indefinite symmetric Cartan matrix.  Symmetry was convenient for the
factorization but is not required by quadratic descent.  It makes the
ordinary-tilting step stronger than necessary.

To remove that burden, retain the free involution

```text
q=(0 3)(1 4)(2 5)
```

but use different equivariant positive modifiers on the left and right of a
duplicated odd permutation.

## 3. A dimension-30 nonsymmetric target

Let

```text
sigma=(0 2) on three letters,
Pi=diag(sigma,sigma).
```

For paired positive shears, write `parallel(i,j)` for

```text
I+E_ij+E_(i+3,j+3)
```

and `crossed(i,j)` for

```text
I+E_(i,j+3)+E_(i+3,j).
```

Set

```text
U=crossed(0,2) parallel(1,0),
V=crossed(0,2) parallel(2,1) parallel(1,0).
```

Every factor commutes with `q`, and its invariant and anti-invariant
determinants are one.  Exact multiplication gives

```text
C=U Pi V^T
 =[1 0 1 2 1 1]
  [0 1 2 2 0 0]
  [1 1 1 1 0 0]
  [2 1 1 1 0 1]
  [2 0 0 0 1 2]
  [1 0 0 1 1 1].                                    (2)
```

This is nonnegative, nonsymmetric, commutes with `q`, has determinant one,
and has total dimension `30`.  In paired form `C=[P Q;Q P]`, its sectors are

```text
F=P+Q=[3 1 2;2 1 2;2 1 1],
D=P-Q=[-1 -1 0;-2 1 2;0 1 1],
```

with

```text
det F=det D=-1.                                      (3)
```

Moreover

```text
diag(C^(-T))=(1,1,1,1,1,1).                         (4)
```

Thus the rank-two negative-self-Euler obstruction is still absent.  The
Coxeter polynomial is `(lambda+1)^6`, but the Coxeter matrix is not `-I`, so
the new target also avoids the numerically trivial Serre action forced by a
symmetric Cartan matrix.

## 4. A shorter generalized Green dg realization

As in Claim 68, put

```text
W_ij=T_ij(+1) T_ji(-1) T_ij(+1).
```

The exact signed word

```text
Pi=W_02 W_35 W_03 W_03                              (5)
```

implements the two unsigned transpositions: the last square changes the
signs on coordinates `0` and `3`.  Expanding `U`, (5), and `V^T` gives a
22-factor word, with four negative elementary factors.  Orlov's generalized
Green construction produces a finite-dimensional smooth proper dg algebra
whose standard-projective Euler matrix is (2).

The remaining compiler is the same kind of categorical problem as before:
lift `q` to an order-two dg autoequivalence and find a `q`-linearized ordinary
tilting generator in three free pairs.  The improvement is material but not a
resolution: the target is smaller, nonsymmetric, and no longer asks the
ordinary realization to solve an independent symmetric-positivity problem.

Exact verification is recorded in
[`asymmetric-rank-three-descent-target.md`](../../../results/cartan-determinant-counterexample/asymmetric-rank-three-descent-target.md).

## Canonical implications

- Radical-embedding/representation-finite realization is a positive compiler:
  its endomorphism algebra is quasi-hereditary and has Cartan determinant one.
- Replace the symmetric Claim-68 lattice as the preferred quadratic-descent
  target by the nonsymmetric dimension-30 lattice (2).
- The foreground remains an equivariant ordinary-tilting realization, but it
  should now be attempted on the asymmetric 22-factor Green model or through a
  genuinely nonstandard relative-resolution compiler, not through standard
  quasi-hereditary or AR-knitting completions.
