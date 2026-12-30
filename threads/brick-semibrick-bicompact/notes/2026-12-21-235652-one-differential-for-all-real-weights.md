# One differential for all real weights

Date: 2026-12-21T23:56:52+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over an infinite field k.
Write P₁,…,P_n for the different indecomposable projective left
modules and P=⊕P_i. We use a rank completion R of matrices over k.
An object of real multiplicity t∈[0,1] will be a fixed projective
right R-module E_t. Inclusions for t≤u are specified. Write
P_i[t]=P_i⊗ₖE_t in this note, where the square brackets on t
denote multiplicity, **not** homological shift.

## A simultaneous realization

There is one A-linear, right R-linear map

    d : P⊗R → P⊗R

with the following property. For every vector of column and row
sizes c,r∈[0,1]ⁿ, put x=r−c and compress d to

    d(c,r) : ⊕ P_i[c_i] → ⊕ P_i[r_i]

by inclusion followed by projection. On any finite test module Z
the induced map Hom_A(d(c,r),Z) has kernel and cokernel of left
R-dimensions

    H_x(Z)=max_{U⊆Z} x[U],            B_x(Z)=H_x(Z)−x[Z].

Here and below maps into Z with continuous multiplicities mean
maps into Z⊗R, A-linear and right R-linear. Equivalently one
takes the ordinary k-Hom spaces on the fixed projectives and
multiplies by the duals of the variable projectives. There is
no condition that the row and column supports be disjoint.

In particular for all x in the unit cube of the ℓ^∞ norm one may
use c=x⁻, r=x⁺, the negative and positive parts. After extension
by zero between the same ambient terms these maps are Lipschitz
in rank. Arbitrary real weights are obtained by taking finite
direct sums after rescaling into this cube. The same construction
works with a separate **interval** of rows and columns at each
vertex, allowing both endpoints to move. The assertion uses
intervals in a fixed diagonal coordinate system.

## Linear algebra in the completion

Take the direct limit of M_{2^j}(k) under a↦a⊗I₂. Use normalized
matrix rank, also on rectangular block matrices, dividing ordinary
rank by 2^j. Let R be the completion for the distance given by
the rank of a difference. Addition and multiplication extend
by the rank inequalities. At each finite level use the first
⌊t 2^j⌋ coordinates to form a diagonal idempotent. Their limit
e_t defines E_t=e_t R. Differences e_b−e_a give the interval
(a,b]. The dimension of any image of a matrix is defined by
its rank. Here are details justifying this calculus.

* A matrix A has a reflexive generalized inverse G with AGA=A,
  GAG=G. At finite levels, after a change A→B of rank δ, a
  chosen inverse can be changed by rank at most 2δ. Indeed
  G inverts A on a chosen complement of ker A and is zero on
  a chosen complement of im A. In the former domain keep its
  intersection with ker(A−B), losing at most δ dimensions.
  On the zero side keep a subspace of codimension at most δ
  disjoint from im B, since im B⊆im A+im(B−A). Extend the two
  choices to complements for B. The resulting inverse agrees
  on subspaces of total codimension at most 2δ. Successive
  approximation with summable errors therefore gives an inverse
  in the completion. For projective summands compress a generalized
  inverse by the two idempotents and make it reflexive.
* Consequently kernels, images and cokernels on finitely generated
  projectives are again projective, and each short exact sequence
  there splits. Dimension is additive and faithful. Indeed
  multiplication by invertibles preserves rank and direct sums
  add ranks. The image idempotent and the original map have the
  same rank by factorization both ways. This also gives invariance
  of dimension under isomorphism and applies on either side.
* Idempotents can be approximated by finite idempotents. For a
  finite matrix a use its restriction on ker(a²−a), an invariant
  subspace, and extend by zero from a complement. The cost is at
  most rank(a²−a). Two projectives of the same dimension are
  isomorphic. Indeed on projectives with idempotents p,q one can
  find a map of rank arbitrarily close to the smaller dimension,
  by using maximum-rank maps between finite approximations and
  compressing with q and p. Split its image off both, and repeat
  on the remaining projectives, at least halving their common
  remaining dimension. The maps and their inverse blocks sum
  in rank to mutually inverse maps, since the complementary
  idempotents have rank tending to zero.

For maps in a fixed finite system of projective terms, the rank
of the difference on a fixed Hom test is bounded by a constant
times the sum of the ranks of the coefficient differences.
This is immediate by taking bases of the finite Hom spaces.
Kernels and cokernels change in dimension by at most the rank
of the difference on fixed terms. A change in the term projections
costs at most their rank changes times the corresponding finite
test dimensions. These facts justify taking limits of tests.

## Refining a finite grid

Use all the intervals with endpoints in the grid of mesh 1/N,
N=2^j, at each vertex. At a finite stage each entry of the large
map is a sum of fixed basis morphisms P_i→P_l with N-by-N scalar
coefficient matrices. Require that **every** indicated compression
be presilting over k. This is a finite collection of nonempty
Zariski open conditions on the map. Each compression is onto
the space of all differentials on the selected terms. On any
terms there exists a presilting differential by E-finiteness,
adding contractible summands for common copies. The condition
is surjectivity of the linear map

    (a,b) ↦ b d − d a

to the space of differentials, an open rank condition. This
starts the construction over the infinite field k.

Suppose a stage has been chosen. Amplify by I₂ to size 2N.
We will change **each scalar coefficient matrix by rank at most
four** so that all the refined open conditions hold at once.
The product of such perturbation spaces has a parametrization
by pairs of rectangular matrices of inner size four, via their
products. It suffices to check nonemptiness of each individual
condition on this common affine parameter space.

Fix one refined rectangle, with separate intervals at the
vertices. Round each interval inward to the old grid, allowing
the empty interval. This loses at most two rows or columns per
vertex. The inner differential is presilting by the preceding
stage and amplification. It can be extended to a presilting
differential on the refined rectangle without changing its inner
block. To prove this, first work over an algebraic closure. There
is a general differential with both the whole and the inner
block presilting, by the two open conditions. The inner
presilting orbit is unique since a surjective orbit differential
gives an open orbit in an irreducible affine space. Transport
that block to the specified inner differential by base changes
on the inner summands, extended by identities. This proves
nonemptiness over the algebraic closure, sufficient for the
open condition over infinite k.

The required change is supported on the lost rows and columns,
hence has rank at most four per coefficient matrix, regardless
of N. This proves the individual nonemptiness. Intersecting
the finitely many open sets in the common parameters now gives
one perturbation over k. Its normalized rank per coefficient
is at most 4/(2N). These errors are summable as N doubles, so
the differentials converge to a map d over R.

## All tests at once

Approximate any given intervals at each grid level by intervals
on that grid. The stage compressions converge to the claimed
compression of d in rank, since endpoints affect only the
corresponding projections. They are presilting finite maps.
Their normalized test values are exactly H and B at their
normalized weights by the [trace formula](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md).
These weights tend to r−c, and all finite tests are continuous
as above. The same sequence of grids works for every test and
all interval choices. In particular no countability hypothesis
on the module category was used.

The Lipschitz assertion follows directly by changing the input
and output projections in the product defining the compression.
The ordinary rank over R of the difference, acting on the
underlying right modules of P⊗R, is at most

    Σ_i (dimₖ P_i)(|r_i−r'_i|+|c_i−c'_i|)

for initial intervals. This realizes the changes of weight by
changes of the actual differentials in one fixed algebra.
