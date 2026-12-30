# A generalized Green dg realization of the rank-three permutation core

Date: 2026-08-10T02:46:02+09:00

Agent: codex

## Status

The explicit factorization and Euler calculation are proved/agent.  Smoothness
and properness of the resulting generalized Green dg algebra use Orlov's
proved/literature twisted-tensor theorem.  This realizes the required
rank-three Euler lattice by a finite-dimensional smooth dg algebra, but not
yet by an ordinary algebra.  No counterexample is obtained here.

## 1. Graded elementary factors

Let `S=k^6`, with primitive idempotents indexed by `0,...,5`.  Write `E_ij`
for the six-by-six matrix unit.  For `epsilon in {+1,-1}`, put

```text
T_ij(epsilon)=I+epsilon E_ij.
```

Orlov's elementary generalized Green factor `K_ij[d]` has semisimple part
`S` and one radical arrow between `i` and `j`, placed in cohomological degree
`d`.  Choose the arrow orientation according to the Cartan convention, so
its graded Euler matrix is

```text
I+(-1)^d E_ij.
```

An iterated special twisted tensor product has underlying graded
`S`-bimodule equal to the tensor product of its factors.  Therefore its
graded Euler matrices multiply in the same order.  Orlov's Proposition
`GreenDG` says that every generalized Green dg algebra obtained in this way
is smooth.  It is finite-dimensional, hence also proper.

The source is Dmitri Orlov, *Twisted tensor product, smooth DG algebras, and
noncommutative resolutions of singular curves*, arXiv:2405.04738v1:

- the elementary `K_ij[d]` factors and generalized Green construction are at
  TeX lines 1346--1353;
- smoothness is Proposition `GreenDG`, lines 1354--1358; and
- the twisted-tensor smoothness input is Theorem `DGfinpr`, lines 869--879.

## 2. The permutation core is an elementary signed word

Retain the permutation matrix `Pi` of Claim 67.  For compactness suppress the
argument `+1` and write a superscript minus for `-1`.  Define

```text
W_ij = T_ij T_ji(-1) T_ij.
```

On the `(i,j)` coordinates this is the signed quarter-turn

```text
[0  1]
[-1 0].
```

Consequently

```text
Pi = W_05 W_23 W_02 W_02.                             (1)
```

Indeed, `W_02^2` changes the signs on coordinates `0` and `2`; it converts
the two signed swaps `W_05,W_23` into the unsigned disjoint transpositions
`(0 5)(2 3)`.  Expanded, (1) is the twelve-factor word

```text
T_05 T_50(-1) T_05
T_23 T_32(-1) T_23
T_02 T_20(-1) T_02
T_02 T_20(-1) T_02.
```

Thus `Pi` is already the Euler matrix of a finite-dimensional smooth proper
generalized Green dg algebra: use degree zero for the eight positive factors
and odd degree for the four negative factors.

## 3. The complete six-simple target is smooth and proper at dg level

The positive unimodular matrix of Claim 67 has the elementary factorization

```text
U = T_20 T_53 T_15 T_31 T_42 T_04.                    (2)
```

Therefore

```text
U^T = T_40 T_24 T_13 T_51 T_35 T_02.                  (3)
```

Combining (1)--(3) gives a 24-factor signed elementary word

```text
C = U Pi U^T.                                          (4)
```

Let `G` be the generalized Green dg algebra whose factors are the word in
(4), with degree zero on every positive factor and odd degree on the four
negative factors.  It has zero differential, is finite-dimensional, and is
smooth by Orlov's proposition.  Its six standard representable projectives
give a basis of `K_0(Perf(G))` in which the Euler form is

```text
C = [1 1 1 0 1 1]
    [1 1 1 1 0 1]
    [1 1 1 1 1 2]
    [0 1 1 1 1 1]
    [1 0 1 1 1 1]
    [1 1 2 1 1 1].
```

In particular this is an explicit smooth proper dg category whose Euler
lattice already has the quadratic-descent sector determinants

```text
det(C_+) = det(C_-) = -1
```

for the lattice involution `q=(0 3)(1 4)(2 5)`.

This is the precise dg-level analogue of the pathological categorical input
in the recent counterexample to Han's conjecture.  Here the pathology is not
Hochschild invisibility: it is an orientation defect visible on the integral
Euler lattice.

## 4. Exact ordinary-realization criterion

The matrix involution `q` is presently only an isometry of the Euler lattice;
an order-two dg autoequivalence realizing it has not been constructed.  Also,
the standard projective generator of `G` is not an ordinary tilting object:
the four odd elementary factors produce morphisms outside degree zero.

The remaining compiler can now be stated exactly.  It would suffice to find:

1. an order-two dg autoequivalence `g` of `Perf(G)` inducing `q` on `K_0`;
2. a `g`-linearized tilting generator

   ```text
   T=direct_sum_(i=1)^3 (T_i direct_sum gT_i)
   ```

   whose six indecomposable summands form three free `g`-orbits; and
3. vanishing `Hom(T,T[r])=0` for every `r!=0`.

Then `A=End(T)` would be an ordinary finite-dimensional algebra.  Smoothness
of `Perf(G)` would imply `gldim(A)<infinity`.  In a paired projective basis,
the invariant and anti-invariant Euler determinants are unchanged by a
`g`-equivariant integral basis transformation, because each sector changes by
integral congruence.  Hence both Cartan-sector determinants of `A` would still
be `-1`.  Combining `g` with quadratic Galois conjugation and applying Claim
65 would produce the desired nonsplit counterexample.

Thus the full problem has been reduced from an unrestricted quiver hunt to a
specific tilting-and-equivariance problem in one explicit 24-factor smooth
proper dg category.

## 5. Immediate attack surfaces

There are three concrete ways to continue:

- use the elementary-factor word to construct `g` through braid/twisted-tensor
  equivalences between the word and its `q`-transform;
- mutate the six standard projectives by the six positive shears in `U` and
  test whether the odd morphisms can be paired into contractible cones; or
- add a compatible differential to a quasi-isomorphic finite cell model so
  that cohomology is concentrated in degree zero, while retaining the
  `q`-action.  Such a differential would turn the odd generators into the
  inhomogeneous relations required by Claim 65.

The last two tasks are finite dg calculations.  Computation is useful there
as a verifier of proposed cones or differentials, but repeating the old
rank-two presentation runner does not address the remaining obstruction.

## Canonical implications

- The desired rank-three Euler lattice has an explicit finite-dimensional
  smooth proper dg realization by a generalized Green twisted product.
- The counterexample problem is now concentrated in lifting the lattice
  involution and producing an invariant ordinary tilting generator.
- This validates a theory-first pathology--realization strategy closely
  analogous in shape to the Han construction, while identifying why phantoms
  themselves were the wrong pathology for the Cartan determinant.
