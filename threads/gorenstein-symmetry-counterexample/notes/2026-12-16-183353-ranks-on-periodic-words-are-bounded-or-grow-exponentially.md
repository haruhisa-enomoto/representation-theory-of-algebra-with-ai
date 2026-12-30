# The ranks on periodic words are bounded or grow exponentially

Date: 2026-12-16T18:33:53+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the ring K of [equivariant correspondences](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md) in
its scalar graph coordinates. Let T be strictly positive with
Perron value λ>1. Over an algebraically closed field k work in
K⊗ℤ k. This convention matters in positive characteristic.
Write H_m for the closed-path matrix of a class H on based
periodic words of length m, computed by (8) in the cited note.
The following estimates concern **ordinary matrix ranks over k**.

**Theorem.** For each nonzero H there is a number 1≤Λ(H)≤λ
and an integer d≥0 with

    c Λ(H)^m ≤ max_{m≤j≤m+d} rank H_j ≤ C Λ(H)^m                     (1)

for constants c,C>0. In particular there is no unbounded
subexponential growth. The bounded window is needed because
whole residue classes of lengths can be missed.

* Λ(H) is the maximum of the rates of its simple constituents
  with nonzero coefficients. A simple has rate 1 exactly if the
  cyclic modules of all its elements on the left have finite
  length over the scalar path ring D, equivalently on the right.
  This is precisely the case of an orbit of exterior products
  of periodic one-sided simples, with return.
* Put Λ(0)=0. The inequalities

      Λ(H+J) ≤ max(Λ(H),Λ(J)),         Λ(HJ) ≤ min(Λ(H),Λ(J))

  give two-sided ideals at every threshold. The possible rates
  of idempotents are dense in [1,λ]. The ideal of bounded ranks
  meets every nonzero ideal. Every nonzero central class has
  rate λ.
* Over effectively enumerable algebraically closed fields with
  effective operations and equality the rate is a computable
  real on finite input and it is decidable whether ranks are
  bounded.

The ring for the five levels is identified with this one by the
normalization in (2) of the correspondence calculation. For
every periodic partial diagonal P, using the graph of the period,
the top homology has bounded ranks. In characteristic zero the
Euler class of P has full rate, the Perron value of that graph.

The estimate and alternatives for the matrices themselves work
over any field by extending scalars and discarding a possible
zero trace class. The criterion on simple systems is stated over
the algebraic closure.

## 1. Opening the words and joining two pieces

A scalar system has state space V=⊕ V_{ij} with transitions
B_{e,f}:V_{ij}→V_{i′j′} for pairs of edges. Extend all these
maps by zero on complementary summands, and choose a basis
compatible with the vertex decomposition. For paths γ,η of equal
length let B_{γ,η} be the product, in the order corresponding to
reading the words. Set entries for disallowed words to zero.
For each pair of state indices u,v let

    M_m^{uv} = ((B_{γ,η})_{uv})_{γ,η},          a_m=∑_{u,v} rank M_m^{uv}.

These paths are open, with arbitrary ends. We may index by
all strings of edges by extending by zero. Work first with a
nonnilpotent simple system. In particular a_m≥1 for m≥1. For
otherwise the positive path ideal would have a power acting
by zero and the simple would be a vertex simple. Splitting the
product at a cut gives

    a_{m+n} ≤ a_m a_n.                                                (2)

Indeed for each u,v we sum over the intermediate state and
take the Kronecker product of the two scalar matrices. The
order of the two parts depends on the row convention and does
not affect rank. Noncomposable strings are already killed by the
state decomposition.

For the converse, images of positive length paths span the full
matrix algebra on V. This is the finite-dimensional simple image
theorem over an algebraically closed field, with the positive
path ideal nonzero. Choose once a finite spanning list of such
paths. Take one entry matrix for length m of largest rank and
one for n. Their tensor product is obtained by inserting the
corresponding **single matrix unit on V** between the two
transition products, selecting the desired intermediate indices.
Expand that matrix unit in the spanning list. For a path of
length j the result is a submatrix of a single entry matrix
at length m+n+j, with the intervening words fixed. Hence by (2)

    a_m a_n ≤ B a_{m+n},                                              (3)

where one may take B=(dim V)^4 times the sum of a_j over the
spanning list, with repetitions. The two losses of a factor
(dim V)² allow the choice of the largest entries.

Thus the limit Λ=lim a_m^{1/m} exists and

    Λ^m ≤ a_m ≤ B Λ^m,              1≤Λ≤λ.                           (4)

For instance subadditivity of log a_m gives the infimum limit
by division into blocks, and iterating (3) on a fixed block
gives the upper bound. The number of open paths of length m
is O(λ^m), proving the last estimate.

## 2. Closing and separating the systems

The ring additively has the nonvertex simples as a basis. Take
a finite family of distinct such simples with coefficients nonzero
in k. Images of positive length paths in the simultaneous system
span the product of their full matrix blocks. Indeed the image
algebra acts faithfully on the direct sum of these distinct
simple modules, so it is semisimple, and the ideal of positive
paths surjects onto every block. This argument also proves trace
detection over algebraically closed fields in positive characteristic
after taking K⊗ℤ k.

For any simple in the sum, any one of its entry functionals
is obtained by taking the combined trace against a matrix unit
in that single block, scaled by the inverse coefficient. Expand
this tuple into the finite spanning list of simultaneous path
images. For each intervening path of length j one now takes
a submatrix of H_{m+j}, fixing the **closing** words and extending
by zero on the disallowed rows or columns. Thus each open entry
rank is bounded by a fixed sum of ranks of the H_{m+j}. Conversely
rank H_m is bounded by the sum of the open entry ranks of all
constituents since trace uses only diagonal entries. Equations
(1) and the rule about the maximum follow from (4). In particular
Λ(H)=limsup (rank H_m)^{1/m}.

For one simple, bounded a_m says exactly that every element of
its finite state space has bounded ranks on expansion. Indeed
the coordinate matrices of the expansion of each basis vector
are the indicated M_m^{uv} with v fixed. The map out of the
state space to the next stage is injective by simplicity and
nonnilpotence. Every element at an arbitrary finite stage is a
finite matrix of such vectors. Thus the condition is exactly
that of [bounded ranks on both sides](2026-12-16-183105-bounded-ranks-on-both-sides-and-the-top-homology.md).
By that result each simple bimodule factor is an exterior product
of periodic one-sided simples. Conversely such products have the
finite-length condition on both sides for each element. A simple
equivariant object is a semisimple orbit after forgetting the
return by [the restriction theorem](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md), proving the
simple characterization. This argument concerns the simple
constituents of a class. It makes no assumption of semisimplicity
on an original finite input representing the class.

## 3. The ideals and their range

The two inequalities are immediate from matrix addition and
multiplication at each length. If H_m is nonzero, multiply on
the right by the indicator of a rotation orbit of diagonal pairs
at length m selecting some nonzero column. This is represented by
a single deterministic cycle of the least period of that word
with transport one, acting only on repetitions of the orbit.
It has bounded ranks and the product is nonzero. Thus the first
ideal meets every nonzero ideal.

For a central class the argument of [the rotation bound](2026-12-16-175041-only-rotations-and-scalar-returns-are-central.md#2-a-bound-independent-of-the-length)
gives H_m=∑_{|j|≤b} c_{mj} R_m^j for all large m, with R_m
rotation. It works for our k-linear class since centrality on
each word space gives commutation with the full rotation
commutant over any field, and the cut bound is unchanged.
By (1) the matrix is nonzero for infinitely many m. On each
primitive orbit of size m, a nonzero such Laurent polynomial
has rank ≥m−2b. Indeed after multiplying by a rotation it is a
nonzero polynomial of degree ≤2b acting on k[x]/(x^m−1).
There are asymptotically λ^m primitive based words since their
total number before excluding proper repetitions is tr T^m
and the repetitions contribute O(m λ^{m/2}). This proves full
rate in any characteristic.

For density we construct diagonal projections. Pick a loop a
at a vertex i, an excursion by edges b:i←j and c:j←i with j≠i,
and in the one-vertex case take b,c to be a different loop.
For large q set l=⌈√q⌉ and use the length-q blocks

    a^l b v c,

where v is a path at j of the needed length which does not
contain a^l. There are at least c₀ λ^{q−l−2} such blocks with
c₀>0 independent of large q. Indeed excluding the long run costs
at most O(q λ^{q−2l−2}) by counting paths on its two sides.
In concatenations the run a^l marks exactly the starts of blocks.

Take any s of these blocks. Use a finite system reading the
same word on both tapes, with one common state at block boundaries
and disjoint internal chains for the selected blocks. On closed
words of length m the trace is nonzero only when q divides m and
the cyclic word is a concatenation of selected blocks. In that
case the trace is one. Indeed the run determines the phase and
every complete block determines its chain, even if a word repeats.
Thus the matrix is a diagonal projection, with rank between
s^{m/q} and q s^{m/q} on the multiples of q. Trace detection
makes the class idempotent. Its rate s^{1/q} gives the claimed
density by choosing s near a desired exponential, or using all
blocks to approach λ.

## 4. Effectivity

Over the stated fields decompose the finite input into simple
factors and combine isomorphic nonvertex factors. This can even
be done by enumerating flags until every induced representation
has full matrix image, tested by linear span of products including
the vertex idempotents. Compare simple representations by the
linear equations for an intertwiner. For each remaining simple
the bounds (4) from any computed a_m and B give convergent lower
and upper bounds (a_m/B)^{1/m} and a_m^{1/m}. A witness a_m>B
certifies Λ>1 and must occur in that case.

For a simultaneous positive test for boundedness, enumerate
positive periods h and pairs of finite one-sided systems for
the graph blocked at h. Form their exterior product with the
two returns, and test for a nonzero D-bimodule map from this
product to the simple system under consideration, forgetting
the returns. This is a finite test by [the two-sided application
of the stable Hom formula](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md#1-a-finite-model-for-unrestricted-maps),
using the h-fold coaction on the target. The source is given
on the finite tensor product using paired transitions. Normalize
it first if needed. Every such nonzero image contains a simple
bimodule summand of the target, and the translates of that
summand give the whole target by equivariant simplicity. All its
elements therefore have the required finite length on both sides.
Conversely in the bounded case one simple bimodule summand is
an exterior product, and both of its factors have a return after
a common power. These factors are given by finite systems by
[the generation argument](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md#1-generation-after-forgetting-the-return).
Thus the enumeration eventually succeeds. Interleave this search
with the search for a witness to Λ>1. The zero class is handled
separately.

## 5. Periodic partial diagonals

Use the ring identification [M]↦δ⁻¹[U M]. Thus
the class of M over E maps to δ⁻¹ times its restriction to D,
with δ the restriction of E. Left or right multiplication by
a unit preserves the rate by the two inequalities. The top
homology has the bounded-rank condition on restriction by
[the top homology theorem](2026-12-16-183105-bounded-ranks-on-both-sides-and-the-top-homology.md), also for a blocked
graph. Each simple constituent has the condition on the left
and on the right since it passes to subquotients, hence its
class has bounded ranks.

In characteristic zero, the restriction of the zeroth homology
E contains the unit D as a subobject. Its class has full rate.
The class of the second homology adds nonnegative multiplicities.
The top homology can subtract only simple constituents of rate
one. Consequently the Euler class has full rate by §2. This
argument concerns the ring of equivariant correspondences,
where the homology objects retain their returns. The ordinary
normalized Eᵉ-dimension of each is zero.
