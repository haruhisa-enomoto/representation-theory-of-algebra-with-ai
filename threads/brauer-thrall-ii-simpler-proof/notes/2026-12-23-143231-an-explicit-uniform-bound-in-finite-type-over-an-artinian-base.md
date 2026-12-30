# An explicit uniform bound in finite type over an Artinian base

Date: 2026-12-23T14:32:31+09:00
Agent: Codex
Status: proved/agent, using the existing agent proofs of the subspace theorem and the right-socle reduction

Let O be any commutative Artinian ring, A a nonzero unital algebra
module-finite over O with central action, and n = length_O A. No field
of coefficients or restriction on residue fields is required.

**Theorem.** The bounds below are primitive recursive in n.

* If A has finite representation type, the N(n)-th power of the
  categorical radical in mod A vanishes.
* For any positive h, set s(n,h) = n (1+n²)^h. If A has infinite
  representation type, there is a nonzero composite of h radical maps
  between finite indecomposables, starting at a projective, with all
  terms of O-length at most s(n,h).
* In finite type every indecomposable has O-length at most s(n,N(n)),
  and their number is at most N(n) s(n,N(n)).

In particular there is a bounded procedure to recover *all* finite
indecomposables in finite type, or to witness infinite type. It only
needs the ordinary Artin-algebra operations of taking almost split
maps, indecomposable summands, isomorphisms and composites. These
operations are mathematical inputs to the procedure. No general
computability assumption is made on a presentation of O.

Over fields recursive bounds were obtained in
[hexagon:2612.04906v1](https://hexagonmath.org/2612.04906v1),
uniform.tex 1–121, by compactness and proof enumeration
([Claim 18](../CLAIMS.md#18-uniform-bounds-and-definability-of-representation-type)).
Here we use explicit numbers, also in mixed characteristic. They are
far too large for typical computations.

## 1. The size of one subspace step

Use the finite-type case of the [discrete subspace theorem](2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md),
Sections 1–5. Suppose that the initial lower category has at most b
indecomposable classes, b ≥ 1, over a local Artinian base with
separably closed residue K. The upper spaces are over a finite extension
D of K, and the central action on the fibres is through K. Suppose the
subspace category has finite type. Then both the number of its
indecomposable classes and the sum of lower multiplicities of any one
of them are at most the following integer P(b):

    m = (1+3b+9b²)^{9(12b+4)}
    c = (m+1)! 8192^{m+1}
    u = 18c
    P(b) = b+1 + m u + ∑_{j=1}^m (b+1)^j 2^{3j²} (u+1)^j.

Subspaces correspond to injective maps from upper spaces. Allowing
arbitrary maps adds at most a pure upper indecomposable and does not
impair finiteness.

Here are details extracting both bounds from the cited proof.
Set aside zero fibres and use the effective problem there. Each label
has at most three positions, the dimension of a single fibre over D
is at most three, and the scalar-derivation removal of Section 2
preserves the shapes and direct sums. That replacement is done once
in the original problem. We count classes after it.

By Sections 3–5 every nonpure indecomposable is the sum over sheets of
an indecomposable in a final problem on its occupied vertices.
In the terminology there, there are at most 3b original positions.
A vertex meets at most 3b incidences and positive pairings require a
common upper vertex. Thus the support graph has degree at most 3b+9b².
The no-positive-edge bound is H ≤ 6b. In the rescaled form Q of
Section 5 the weights are powers of p with exponents at most two,
with p = 2 or 3 if unequal weights occur. By the [diameter bound](2026-12-16-090803-grow-two-roots-inside-one-multiplicity-vector.md)
the diameter is at most 9(12b+4)−1. Hence at most m vertices occur.

For precision, the positive form q before rescaling has diagonal
coefficients among 1, p and 1/p and its off-diagonal coefficients have
absolute values at most 9. Indeed the lower maps act faithfully on
fibres of dimension at most three over D, the radical goes in only
one direction in the final problem, and an incidence uses at most a
three-dimensional fibre. The occurrence of a residue field other than
D forces the index 2 or 3 in Section 1. The rescaling in Section 5
divides by a number at least 1/3 and multiplies each coordinate by
an integer at most 9. Consequently the polar matrix of Q has integral
entries of absolute value at most 8192.

The minimum of Q on the nonnegative simplex of coordinate sum one is
at least 1/(2c). Indeed it is positive. On the support of a minimizer
solve the linear equations

    (polar matrix on the support) y = a 1,     ∑ y_i = 1,     y ≥ 0.

These equations have the minimizer as a solution. All solutions have
the same a by pairing each with the other. The solution polytope is
bounded. At a vertex, Cramer's rule bounds the denominator of a by c,
including when the equations are dependent before imposing zero
coordinates. The minimum is a/2. Thus the sum of coordinates of a root
of value one is at most √(2c), and the original multiplicities are
bounded even in sum by u. The numerical slack lets us also use m u.

We need a bound on the **number** of classes, since subspace steps
are iterated. Record the following data of a final lift with j occupied
vertices in a chosen order:

* the original lower label of each vertex, or the mark for the upper
  vertex,
* for each lower and upper pair the subset of the at most three original
  positions of that lower label joining these two copies,
* the multiplicities at the vertices.

These give at most the j-th summand of the displayed count. No index
of a covering or choice of a prime occurs in this bound. To see that
these data suffice, fix bases for the original fibres. For the indicated
data there is one affine space of row matrices, including at the unequal
positions, with all missing entries zero. The operation of summing them
into an original object is the same for every lift history: concatenate
the indicated blocks, using independent basis permutations on the
multiplicity spaces if necessary.

For any history producing the data, the final object has zero
self-extension by Section 4. Its orbit therefore contains an open set
of K-points in that same affine space. More explicitly the tangent
map is onto by the extension formula there. In the linear equations
for a commuting square from the fixed object to a variable one,
keep a full row rank minor and solve with free coordinates set to
the values at the identity. On a neighborhood of the fixed object
both parts of the solution remain invertible. This proves the open
set assertion over K itself. The open sets for two histories intersect
because K is infinite. Their sums are isomorphic, as the forgetful
functors preserve isomorphisms. Thus there is at most one original
class for the data. This avoids having to count the possible spaces
of lower operations on graded problems. The term b+1 includes pure
objects and the set-aside labels.

## 2. A bound over a separably closed residue

Assume O local with separably closed residue. Set F(1)=1 and for n>1 put

    a = F(n−1),     b₀ = a,     b_{i+1} = P(b_i)  (0 ≤ i < a),
    F(n) = n + a + b_a + a(1+n a⁴) ∏_{i=1}^a b_i.

In finite type F(n) bounds both the number of indecomposables and their
O-lengths. Work by induction on n. With one simple type, the
[local argument in Section 3](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md)
shows the basic algebra is uniserial on both sides. Every indecomposable
is a quotient of one indecomposable projective, so n suffices, also
before passing to the basic algebra.

With more than one simple use [the right-socle reduction](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md).
Both U = Fac(Ae) and W = mod(A/AeA) are contained in module categories
of strictly shorter quotients. In finite type these quotients are of
finite type. Thus the initial lower labels and the labels of W each
number at most a and have length at most a. There are at most a
subspace steps. Every intermediate category is of finite type by the
zero-choice embeddings in that reduction. The division rings are
finite extensions of the separably closed residue field. Section 1
therefore bounds the number of final labels by b_a, and the underlying
X ∈ U of any final indecomposable pair has length at most

    a ∏_{i=1}^a b_i.

The last category is the quotient by maps through W. Indecomposables
outside W remain indecomposable and are identified only with themselves
up to isomorphism: on their finite sums the ideal is radical.
To bound the length of the original middle term, take an additive
generator G of W of length at most a². The subfunctor to be realized
has value at G of length at most

    length_O Ext¹_A(G,X) ≤ n a² length_O X.

Indeed use a presentation starting with a free module of rank at most
a² and bound the length of Hom from the kernel by the product of
lengths. At most this many copies of G realize the subfunctor,
by taking generators of its value on G. The indecomposable sought
is a summand of the resulting extension, of length at most
(1+n a⁴) length_O X. This proves the recurrence, including the
indecomposables from W.

## 3. Descent of a radical power

For local O pass to its strict henselization O′, with separably closed
residue field. The base length of A is unchanged. Finite type ascends:
every finite module over A′ = O′ ⊗_O A descends by finite presentation
to a finite local étale stage, and there is a summand splitting after
restriction and extension by separability. Hence a generator over A
extends to a generator over A′. See also the [Artin companion](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md)
for the base-change setup.

The extended algebra thus has an additive generator of length ≤ F(n)².
The length of its endomorphism ring over O′ is at most F(n)⁴, so the
radical of that ring to this power is zero. The same power kills the
categorical radical on all finite modules, by taking matrices and
summands. This descends: on any finite sum of A-modules the endomorphism
ring commutes with this flat base extension, and the original radical
generates a nilpotent ideal in the extended endomorphism ring. Faithful
flatness detects the vanishing of composites. For products of local
bases work separately on the components. We may take

    N(n) = F(n)⁴.

This argument avoids any estimate on the number of isomorphic summands
appearing when a particular indecomposable splits over a larger field.

## 4. The bounded search

For an indecomposable X of length l, all middle summands of a minimal
left almost split map together have base length at most (1+n²)l.
Indeed for a noninjective X the other end is Tr D X. The Artin dual
preserves base length, and the first relation projective in a minimal
presentation of D X is a summand of a free module of rank ≤ nl.
Its projective dual has length ≤ n²l. For an indecomposable injective
the left almost split map is the quotient by the socle.

Start with the indecomposable summands of A and follow components of
these maps, keeping multiplicities. The sum of lengths at depth i is
at most n(1+n²)^i. If an indecomposable Y is missed at depths 0,…,h−1,
take a nonzero map from an initial projective to Y. This map is a
nonsection and factors through the left almost split map. A nonzero
composite to Y through one summand remains. Factor the last map
again, since the summand is still outside the isomorphism class of Y.
After h steps we have a nonzero composite of h radical maps with all
objects in the indicated bounds. This works even when the original
map to Y belongs to the infinite radical.

In infinite type the finite tree always misses some Y. In finite type
take h=N(n) and invoke Section 3. No indecomposable can be missed.
This gives the two stated bounds and the finite search criterion.

The tree can stop sooner if all successors of the types found are
already on the list. Indeed compositions confined to a finite list
vanish at the radical exponent of the endomorphism ring of its sum.
The same factorization proves there is no missing type.
