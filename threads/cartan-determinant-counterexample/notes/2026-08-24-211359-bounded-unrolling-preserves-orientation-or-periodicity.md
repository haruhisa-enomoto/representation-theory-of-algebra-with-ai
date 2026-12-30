# Bounded unrolling preserves orientation or the singular recurrence in the first exact tests

Date: 2026-08-24T21:13:59+09:00
Agent: codex

## Status

The Euler-congruence and equivariant sector statements below are
`proved/agent`.  The two finite singular-atom screens are
`verified-computationally` over `GF(2)` in their stated scopes.  No Cartan
determinant counterexample is obtained.

## 1. The Chang--Tang transfer and the Cartan question

Chang--Tang identify modules over

```text
B=A tensor_k R_N
```

with complexes of `A`-modules supported in `[0,N]`, where `R_N` is the
radical-square-zero line.  For a complex `X` with projective terms they prove

```text
pd_B X <= N,
Ext_B^r(X,Y) = Hom_Kb(A)(X,Y[r])       (r>=1).
```

See their source, lines 369--407, 442--500, and 509--569, in
`Tilting-completion-self-orthogonal.tex`.
They then adjoin all nonterminal disk projectives

```text
Q = direct_sum_(i<N,j) D_i(Ae_j)
```

to a presilting complex `P`, obtaining the faithful full-rank pretilting
module `M=P direct_sum Q`; see source lines 576--642.  Crucially, full rank
does **not** imply that this `M` is tilting: the non-generation of `P` is
transported through the construction (lines 687--721).  That failure is the
point of their counterexample and must not be silently replaced by a
Bongartz-completion assumption.

For the Cartan campaign, however, ordinary Hom rather than positive Ext is
the first numerical gate.  It has a rigid congruence form.

## 2. Euler congruence for a pretilting endomorphism algebra

Let `B` be split basic, with indecomposable projective right modules
`P_1,...,P_n`, and define

```text
C(B)_ab = dim_k Hom_B(P_a,P_b).
```

Let `M=M_1 direct_sum ... direct_sum M_m` be basic, suppose each `M_i` has
finite projective dimension, and assume

```text
Ext_B^r(M,M)=0       for every r>0.
```

Write the perfect-class coordinates as

```text
[M_i] = sum_a G_ai [P_a],
```

so `G` is an `n x m` integral matrix.  If

```text
H_ij = dim_k Hom_B(M_i,M_j),
```

then

```text
H = G^T C(B) G.                                      (1)
```

Indeed, the Euler form in the projective basis has matrix `C(B)`, while
self-orthogonality gives

```text
<M_i,M_j> = dim_k Hom_B(M_i,M_j).
```

For `m=n`, the Cartan matrix of `End_B(M)^op` is `H` up to the harmless
transpose imposed by left/right convention.  Therefore

```text
det C(End_B(M)^op) = det C(B) (det G)^2.              (2)
```

No generation or tilting-completion hypothesis occurs in (1)--(2).  Thus the
new Chang--Tang full-rank pathology does not evade this Cartan gate.  In
particular, if `det C(B)=+1`, its ordinary endomorphism Cartan determinant is
a nonnegative square and cannot be `-1`.  In the paper's geometric
application `B` is quasi-hereditary (source lines 727--739), so this already
excludes the direct output as a first Cartan counterexample.

This is subtler than claiming that full-rank pretilting is tilting, which the
paper disproves.  The obstruction uses only the Euler form.

## 3. Equivariant sectors

Suppose an involution freely pairs the indecomposable projectives and the
summands of `M`, and after ordering the pairs write

```text
C(B) = [P Q],       G = [X Y].
       [Q P]            [Y X]
```

Then (1) has the same paired block form and its invariant and anti-invariant
sector matrices are

```text
H_+ = (X+Y)^T (P+Q) (X+Y),
H_- = (X-Y)^T (P-Q) (X-Y).                             (3)
```

Consequently

```text
det H_+ = det(P+Q) det(X+Y)^2,
det H_- = det(P-Q) det(X-Y)^2.                         (4)
```

An equivariant full-rank pretilting endomorphism compiler therefore cannot
reverse either nonzero descent-sector sign.  This strictly extends Claim
69's free-elementary-cell calculation: it applies to every equivariant
self-orthogonal full-rank collection of perfect objects, whether or not it
is assembled from Green cells.

The hypothesis is load-bearing.  Formula (3) does not cover an involution
which appears only on `End_B(M)` and has no compatible action on the ambient
projective lattice, nor does it cover a proper partial sum, where the Cartan
matrix is a minor of the rectangular pairing rather than a square
congruence.  Those are the two genuine escape hatches.

## 4. Why bounded unrolling loses the one-periodic sign

The `A4` example from Claim 71 makes the tradeoff explicit.  For

```text
X=(I_02,I_11,I_13,I_22)
```

one has

```text
Hom = [1 0 0 0]       Ext^1 = [0 0 1 0]
      [0 1 0 0]               [0 0 0 1]
      [1 1 1 0]               [0 0 0 0]
      [1 0 0 1],              [0 0 0 0].
```

The ordinary Hom determinant is `+1`, whereas the one-periodic total matrix
`Hom+Ext^1` has determinant `-1`.  The bounded Chang--Tang realization makes
the complexes honest finite-projective-dimension modules, but its Ext
comparison leaves the odd maps in `Ext^1`; it does not move them into
ordinary Hom.  One-periodic folding moves them into ordinary Hom, but also
turns the same odd cycle into an infinite projective resolution.  The desired
compiler would need a bounded parity collapse, not merely a longer line.

## 5. Exact rank-six gate for the Green target

Let `C` be the symmetric six-by-six Cartan target of Claims 67--68:

```text
C = [1 1 1 0 1 1]
    [1 1 1 1 0 1]
    [1 1 1 1 1 2]
    [0 1 1 1 1 1]
    [1 0 1 1 1 1]
    [1 1 2 1 1 1].
```

A standard rank-six Chang--Tang output has `(N+1)n(A)=6`.  Hence

```text
(n(A),N)=(3,1),(2,2),(1,5).
```

If `N>=2`, the disk projectives include adjacent layers.  Hom between those
layers is zero in one direction and contains the relevant projective
endomorphism in the reverse direction.  Their principal Cartan block is
nonsymmetric, while every principal block of `C` is symmetric.  Thus only
`(n(A),N)=(3,1)` can remain.

For `N=1`, choose which three target vertices are the disk summands.  The
twenty choices split exactly as follows.

- Eight disk blocks are the singular all-ones matrix.  Every column in its
  image is constant, but the target cross block has a nonconstant column.
- Eight invertible disk blocks have determinant `-1`, and solving for the
  degree-zero projective multiplicities forces a negative entry.
- In the remaining four cases, at least two complex columns force the same
  singleton indecomposable projective in degrees zero and one.  Symmetry of
  `C` forces the same multiplicities from the reverse cross block.  The
  differential is therefore either zero, making the complex decomposable, or
  a nonzero scalar identity, making it a disk already present in `Q`.

Both alternatives contradict the basic indecomposable construction.  Hence
the exact Claim-67 target is not the Hom/Cartan matrix of any standard
rank-six bounded unrolling.

## 6. Two singular-atom screens

The first computation uses the seven-dimensional radical-square-zero
bidirected `A3` atom, whose Cartan determinant is `-1`, and `N=1`.  Its
separated differential quiver is two disjoint Dynkin `A3` quivers, so there
are exactly twelve indecomposable minimal two-term complexes.  Of the `220`
triples, `20` are presilting.  After adding all three disks, every Hom
determinant is `+1`, and no Hom matrix admits a compatible free involution.

The sharper computation uses the five-dimensional radical-square-zero
rank-two atom with one arrow forward and two backward, whose Cartan matrix is

```text
[1 2]
[1 1]
```

and `N=2`.  The finite structured pool consists of the indecomposable minimal
complexes with connected support in degrees `0,1,2` and at most one
indecomposable projective in each occupied degree.  Exact `Ext^1` and `Ext^2`
tests leave twelve self-orthogonal catalog objects.  Their compatible basic
subsets of rank at least two number `275`; `136` have Hom determinant `-1`.

All `136` negative endomorphism algebras were converted by QPA to complete
quiver presentations.  Every one has a simple whose nonprojective syzygy-
summand graph contains a directed cycle, proving infinite global dimension.
Every graph closed within four isomorphism classes; the supplied bound of
`128` was never approached.  This closes all nine full-rank standard outputs
and all `127` negative partial-boundary outputs in this exact pool.

The reproducible record is
[`bounded-unrolling-singular-atoms-gf2.md`](../../../results/cartan-determinant-counterexample/bounded-unrolling-singular-atoms-gf2.md).

## 7. Campaign consequence

The direct positive-determinant Chang--Tang compiler is now excluded by the
square-congruence theorem, and the exact six-simple Green target is excluded
even before the global-dimension test.  A singular input can retain the
negative sign in a partial boundary, as the `136` examples demonstrate, but
the first radical-square-zero atoms retain a syzygy cycle in every negative
case.

The credible successor is therefore not another unmodified line unrolling.
It should use a non-radical-square-zero singular atom whose higher relations
can break the recurrence while a proper self-orthogonal boundary retains a
negative Hom minor.  The decisive first test is simultaneous: compute the
minor's sign and the quotient syzygy-transition graph before attempting a
large completion.  An ambiently nonequivariant construction in which the
needed free involution emerges only on the endomorphism algebra is a second,
more categorical escape hatch.

## Canonical implications

- Full-rank self-orthogonal endomorphism Cartan matrices are integral Euler
  congruences, even when the full-rank object has no tilting completion.
- An ambiently equivariant such compiler preserves the sign of each free-
  involution sector.
- The exact rank-six Green target cannot be a standard Chang--Tang output.
- In the two exact radical-square-zero atom screens, bounded unrolling either
  repairs the determinant orientation or preserves an infinite syzygy cycle;
  no Cartan counterexample occurs.
