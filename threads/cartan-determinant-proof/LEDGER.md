# Thread: Cartan determinant proof

Status: active
Publication (representation-finite case): [`arXiv:2608.23132v1`](https://arxiv.org/abs/2608.23132v1) (2026-08-24)
Active mode: full-resolution campaign, proof or counterexample
Last updated: 2027-01-01T01:54:13+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: [`ACTIVE.md`](ACTIVE.md)
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)

The conjecture remains open. For an algebra A of finite global dimension,
the classes of the indecomposable projectives and of the simples give
integral bases of the Grothendieck group. Its Cartan matrix therefore has
determinant ±1. The conjecture asserts that the sign is positive.

## Owner direction

Owner direction (2026-12-29, renewing the target): “Resolve CDC and any field assumption you like. You can use as many subagents as you like.”

Owner direction (2026-12-29, extending the base): “You can assume over any comm artinian base ring case if it is suitable”

Interpretation (agent): the [shared mandate](CAMPAIGN.md) allows a proof
over a chosen field or commutative Artinian base, or one certified
counterexample over such a base.

Owner direction (2026-12-20, renewing the target): “settle Cartan determinant conjecture. You can assume any field assumption.”

Owner direction (2026-12-20, directing the investigation): “Note that you should not pursue "this algebra this case is excluded", where any of such observations never close the goal. In every 30 minutes from now on, re-consider and assess method and explore repo's other threads and literature searches for fresh air.”

Owner direction (2026-12-20, superseding the cadence above): “Okay from now on review time is 1 hour, instead of 30 minutes”

Interpretation (agent): the [shared mandate](CAMPAIGN.md) keeps the full
conjecture as the target on both sides. The low-rank boundaries below are
background.

Owner direction (2026-12-12, allowing either outcome): “Settle Cartan determinant conjecture. You can assume any field assumption like proof for k=F_2 or counterexample for k=C(t) etc.”

Interpretation (agent): either a field-wide proof or a certified counterexample
over any field settles this request. The
[construction campaign](../cartan-determinant-counterexample/LEDGER.md)
retains the counterexample work.

## Conventions

Cartan entry (i,j) is the multiplicity of the i-th simple left module in
its j-th indecomposable projective cover, with matching labels. Results
using right-projective rows say so explicitly. Splitness and field
hypotheses belong to each statement.

## Current theory map

**Representation-finite algebras.** Chen–Guo prove determinant one for every
representation-finite Artin algebra of finite global dimension, including
nonsplit algebras. Enomoto's earlier algebraically closed-field proof uses
standard mesh categories and also treats endomorphism algebras over standard
representation-finite hosts. The formalization follows that proof in its
specified characteristic range.
[Artin-algebra theorem and source audit](CLAIMS.md#1-representation-finite-artin-algebras-have-cartan-determinant-one)
· [Earlier proof](notes/2026-08-18-204337-representation-finite-algebras-have-cartan-determinant-one.md)
· Formalization scope

**Fields.** The conjecture for all rational algebras is equivalent to the
full characteristic-zero statement. Over a finite field a quadratic
extension already gives the geometric Cartan sign. Passing to an
algebraic closure can discard the distinction between that sign and the
sign of a nonsplit algebra over its ground field. [Claims 2–3](CLAIMS.md)

Over finite fields, [counting epimorphisms with monomorphic adjoint](CLAIMS.md#23-counting-epimorphisms-with-monomorphic-adjoint)
gives a second way to obtain the sign. For a sufficiently high
power of the kernel of induction onto the identity, only modules with
both simple top and simple socle are needed in the determinant.
[Counting through the smallest subobject](CLAIMS.md#27-counting-through-the-smallest-subobject)
also works in infinite categories closed under kernels. In global
dimension three this gives a test by alternating between submodules
and quotients of transposes.

Over finite fields with unit group order divisible by an odd prime,
and over algebraically closed fields of characteristic zero, a negative
sign forces a [cycle of extensions](CLAIMS.md#28-a-count-of-extensions-after-removing-both-socles)
whose ends are nonsimple indecomposables killed by both regular
socles. The middle term has a specified position for the submodule
between its radical and socle.

**Constructions.** A monomial algebra of finite global dimension has a
Cartan matrix given by a product of positive elementary matrices, and
every such word has a quadratic monomial realization. This characterizes
when a second algebra can supply a monomial certificate for the same
matrix. Another approach contracts the original algebra. A quotient of
a projective radical whose resolution avoids the selected vertex gives
a smaller algebra with the same determinant. Such a quotient can cease
to exist in a flat family of global dimension four. Balanced exact
sequences allow simultaneous contractions. [Claims 13–16](CLAIMS.md)

[Star presentations of projective radicals](CLAIMS.md#30-star-presentations-of-projective-radicals)
preserve the sign and can restore finite global dimension after passing
to the radical grading, even for an algebra admitting no positive grading.

**Obstructions.** In the split-basic case a negative sign forces exponential
Betti growth for the simples over the ordinary Yoneda algebra and over a
quadratic algebra containing it, defined by the dual of radical multiplication.
For complex algebras,
formality of the minimal augmented Yoneda algebra forces positive sign.
Interpolation of the simple Betti matrices is weaker: its determinant
can vanish strictly between zero and one even at global dimension three.
For a corner of an algebra of global dimension d, vanishing of the
two-sided Tor groups in d+1 consecutive positive degrees already forces
the corner to have finite global dimension.
Polynomial Euler cancellation alone can occur with nonzero Tor in every
degree. [Claims 4, 5, 7 and 12](CLAIMS.md)

For a split basic algebra, after deleting any one vertex every
nonzero degree-one self-extension of a simple over the remaining
corner has [all its Yoneda powers nonzero](CLAIMS.md#25-yoneda-powers-of-loops-at-a-corner).
This persists on passing to quotients of the corner. If that corner
is [self-injective](CLAIMS.md#26-one-self-extension-and-a-self-injective-corner),
the sign is positive when the deleted simple has total positive
self-Ext dimension one or the original global dimension is at most three.

**Two simples.** In the split basic connected case a projective-injective
with the same top and socle forces the Auslander algebra of the dual
numbers. The [trace argument](CLAIMS.md#24-radical-traces-and-maps-into-syzygies)
at either nonscalar vertex corner also gives a map from the crossing
module into its first syzygy whose successive lifts have nonzero
composite on tops.

**Quotient weights.** Over any field, a negative sign would force
a [mixed weight on the right simples](CLAIMS.md#21-maximum-weights-of-quotients-at-a-negative-cartan-sign)
whose maximum values on projective quotients are proportional to
the negatives of the projective weights. At global dimension three
this weight must be nonpositive on every submodule of a projective.
A negative sign would also require two
different nonzero radical ideals all of whose nonzero right-module
quotients have projective dimension at least two. A further choice
of weight makes the projective coordinates of the maxima positive
exactly at the negative entries of the weight. At global dimension
three the corresponding ideal must have a composition matrix of
spectral radius greater than one on these labels.

A negative sign also forces [two families with ordered tops](CLAIMS.md#29-projective-embeddings-and-ordered-tops)
whose derived tensor vanishes across every pair. At global dimension
three the opposite quotient weight above, negated and divided by the
residue dimensions, lies in the same cone of projective embeddings.

For arbitrary Artin algebras a negative sign forces
[ordered simple-top quotients](CLAIMS.md#31-ordered-projective-quotients-and-the-second-syzygy)
with disjoint first and second projective terms. In one positive
real combination their second syzygies multiply the composition
column by a scalar greater than one. Maps from a first syzygy to
the same or a later quotient vanish. Equality of composition columns
does not identify the modules needed for another iteration.

One can also use [two arbitrary generators](CLAIMS.md#32-chains-on-two-generators-at-negative-sign).
A negative sign forces nested submodules maximizing the same weight.
The first generator supplies composition columns and the second
supplies top labels for a comparison in projective coordinates.
For the basic regular module this produces a chain of two-sided ideals.

**Bar resolution.** In split basic scope the two reductions of a finite
bimodule resolution compute the Cartan sign through a comparison of
determinants. Over ℂ or split ℝ a negative example would force the
[minimum eigenvalue of every open bar Laplacian](CLAIMS.md#33-the-complex-cartan-sign-from-periodic-bar-heat-operators)
to be at most twice the squared norm of radical multiplication, for
every choice of inner products on the radical corners. A contraction
acting on a fixed number of letters gives a uniform positive lower bound
in high degrees. The contraction in such a counterexample would also
satisfy a
[lower bound on correlations](CLAIMS.md#19-a-lower-bound-for-correlations-of-bar-contractions)
at arbitrarily large separations. [The strict bound](notes/2027-01-01-015413-a-scalar-square-in-a-state-of-zero-bar-energy-density.md)
is ||m||² ||Z||>2 even for finite affine combinations Z of translates
of h(1⊗h) using different prefix contractions h. In a suitable stationary
state the averaged differential has nonzero scalar square as a pairing.
The resulting state of zero energy
density would have [no finite matrix product representation](CLAIMS.md#22-positive-bar-energy-density-for-finite-matrix-product-states).
[Local contraction and necessary conditions](CLAIMS.md#18-local-contraction-of-the-bar-complex-and-a-constraint-on-bounded-energy)
· [Sign formula and spectral tests](CLAIMS.md#17-the-cartan-sign-from-the-two-ends-of-the-bar-resolution)

**Bimodule deformations.** In split basic scope, Hochschild homology with
right-projective coefficients is concentrated in degree zero. Comparing
two maps on this space gives a [deformation test](CLAIMS.md#20-one-sided-projective-coefficients-and-a-deformation-test)
for the Cartan sign in odd or zero characteristic. The test allows
arbitrary off-diagonal left modules in each column of the right top.

## Current opportunities

The active [counterexample campaign](../cartan-determinant-counterexample/LEDGER.md)
owns new constructions. For split-basic algebras, the case of two simples at global dimension
four and the case of three simples at global dimension three remain open
without a Loewy-length restriction. The [counterexample catalog](../cartan-determinant-counterexample/CLAIMS.md)
gives the Loewy-length exclusions within those cells.
