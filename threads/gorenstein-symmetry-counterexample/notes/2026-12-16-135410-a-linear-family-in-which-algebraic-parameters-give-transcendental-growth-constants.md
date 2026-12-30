# A linear family in which algebraic parameters give transcendental growth constants

Date: 2026-12-16T13:54:10+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

For a field k let a list of polynomial systems mean a finite or
countable list of finite systems of polynomial equations with
integer coefficients in r variables. It is **computably enumerable**
if one algorithm prints the systems, with an end marker for each
one. View their union of common zero sets as a subset Z of k^r.
We reduce integer coefficients in k. The empty list is allowed.

**Theorem.** For every such computably enumerable list there is a
connected split basic finite-dimensional algebra R over k with
finite left and infinite right regular injective dimensions, an
infinite sequence G_m of indecomposable Gorenstein-projectives of
least syzygy period two, and a family N(x), x∈k^r, of left R-modules
of a fixed dimension with action matrices affine linear in x.
The modules G_{m+1} are the Auslander–Reiten translates of G_m
in the Gorenstein-projectives. Write

    e_m(x) = dimₖ Ext¹_R(G_m,N(x)),           E_x(z) = Σ e_m(x) zᵐ.

There is a real quadratic unit λ>1 and a positive c∈ℚ(λ) such that
the following alternatives hold.

* For x outside Z the sequence is independent of x, E_x is rational
  and λ^{−m} e_m(x)→c.
* For x in Z the limit exists, is strictly larger than c and is
  **transcendental**. The meromorphic continuation of E_x to the
  open unit disk has the unit circle as a natural boundary.

In particular a single affine line of modules can have a
transcendental limiting coefficient exactly at the elements
algebraic over the prime field. Over ℂ those elements and their
complement are both Zariski dense. In this example even the
indecomposable nonprojective summands, on an open subset of
the parameter line, form a family of constant dimension and
have these same extension dimensions.

The numbers e_m(x) are also Hom dimensions from bricks L(x)
to Φ^{m+1}S_t in [the coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md), where Φ is the
expanding twist. The corresponding arrows y(x) already realize a
transcendental value for the canonical rank of the [infinite
predecessor ring](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) on every x in Z. For these values
y(x) has no inner inverse in the simple quotient of that ring.

This uses a fixed choice of **extra definitions** in the matrix
presentation, as in [the automaton realization](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md).
It is not an assertion about the arithmetic of an arbitrarily
chosen GSC counterexample. The integer linear recursion below is
independent of k. One may make a separate ordinary realization
over each field.

## 1. A matrix on words that evaluates polynomial conditions

We prove the finite automaton assertion used here. Let
H={2^{2^j} : j≥1}. There is a finite alphabet Σ, of size b>2,
and a single integer linear representation on pairs of letters
with initial column affine linear in x, such that its b^h by b^h
matrix D_h(x) on pairs of length h words has

    nullity D_h(x) = 2^h + ε_h(x),                                    (1)

where ε_h=0 off H. For h∈H sufficiently large, ε_h(x)=1 precisely
when x solves one of the systems printed in the first h steps of
the given algorithm, and otherwise is zero. We can require the
same rule or just ε_h=0 on all the remaining finite initial
lengths. In particular there are no false positives.

Here and below the nullity is a dimension over k. We give the
construction of the integer matrices, to make clear why an
arbitrary computation can be used while the size of the alphabet
and of the linear representation stay fixed.

### 1a. Finite calculations with h cells on each of a fixed number of tracks

Fix a deterministic machine implementing the enumerator. Use a finite
alphabet to print every polynomial as a sum of signed monomials,
variables by their indices and multiplication by repetition. One
can expand coefficients and exponents while printing, with no time
bound required of the enumerator. Normalize an empty system to
the single equation 0=0. In h steps at most h letters are printed
and at most h cells visited on each work tape (allow a fixed factor
by using more tracks). Discard the last incomplete system.

Write f_{ij} for polynomial j of the i-th completed system.
The simultaneous vanishing of **all** products

    ∏_i f_{i,j_i},                one choice j_i for each i,         (2)

is equivalent over any field to satisfying at least one system.
Indeed if every system has a nonzero entry, take their product.
For no systems the one empty product is 1. There are at most 2^h
choices since the sum of the list sizes is at most h. Index them
by binary words of length h, using unused words for zero outputs.
For example parse a word into blocks of lengths equal to the list
sizes and choose the first marked position of each block, using
the first position if there is no mark. This repeats some products
and still gives exactly the same vanishing test.

For each such binary word keep a read-only copy on a track of
h cells. Starting from blank work tapes, a fixed deterministic
machine can run these h steps, test the length condition h∈H
and issue a sequence of linear register operations to evaluate
the corresponding product. For the length condition, count h
in binary and check that h is a power of two whose exponent is
a power of two at least two. Use output 1 outside the chosen
lengths, also for any exceptional small positive lengths. There
are only a fixed number of scalar registers. Keep the running
product, a sum and a term. At the start of each signed monomial
copy the running product into the term. Multiply by each variable
in that monomial, with its sign, and add the result to the sum.
Replacing the product by this sum and resetting the sum implements
multiplication by a polynomial. The initial product is 1. These
instructions are matrices with entries affine linear in x over ℤ.
The machine needs no branching on values in k.

All the control steps just described take polynomial time in h
on a fixed number of tracks of length h. For example the control
can make a full scan for every symbol of the bounded computation
and for each selection of a monomial, using binary counters and
a constant number of copies of the output tape. An immutable
length-h track suffices for counting off the simulated steps.
Choose an additional countdown track of h base-d digits starting
at d^h−1, for a fixed integer d large enough to exceed the time
bound at every positive length. The countdown changes simultaneously
with each instruction. This makes the graph of **all** configurations
acyclic, including ones not reachable from a legal start.

### 1b. Turning the computation into a linear representation

For h>0 the word set Σ^h contains disjointly a single start s
(the repetition of a special letter), the 2^h binary output words
O, and words encoding the configurations with one distinguished
scalar register. Enlarge the alphabet to encode a cell of all
tracks, the finite control, head markers, and the register index.
Use a different kind of letter for the configurations. The state
and register index may be repeated in every cell. Let B be the
remaining set after removing s and O, so that B also contains
unused or malformed words.

Let W be the matrix on B having the register transition coefficients
on a machine step, in target rows and source columns, and zero
elsewhere. It is nilpotent by the countdown. Let u insert the
initial register vector in the initial configuration for each
binary word, simultaneously. Let V read the output register at
termination into the corresponding binary output coordinate.
There are no further transitions out of a terminated computation.
Take

    D_h(x) =
        [ I−W    −u     0 ]    B
        [  0      0     0 ]    s
        [  V      0     0 ]    O.

Solving its top rows leaves one column V(I−W)⁻¹u on the start
coordinate, and free output coordinates. Expanding the finite
inverse shows that the column is precisely the vector of outputs
of §1a. For a fixed input, the sums over the register indices
multiply the successive instruction matrices. Hence (1) follows.
In fact elimination works over ℤ[x] with unit pivots: the ideal
of the minors of size |B|+1 is the ideal generated by all outputs.
For h=0 take the single entry zero, giving the baseline 2⁰.

It remains to justify the uniformity on words. Each set of allowed
pairs with a specified coefficient in this block matrix is recognized
by a finite automaton reading the two words in parallel. For the
one-step relation check one of the finitely many instruction types,
the state and the scanned symbols at the marked heads. Every other
tape cell agrees except at a written symbol. Each head moves at
most one place, verifiable by retaining the previous markers in
the scan. The countdown decreases by one by a single borrow bit,
reading least significant digit first. No transition is allowed
from countdown zero. Uniqueness of each head, well-formed tracks,
initial configurations, equality with the immutable input track
and the output test are also finite-state conditions. The h steps
of the enumerator are performed by paths in this graph, never
by a single scan. A finite union of cases or intersection of
conditions uses finite automata by products and determinization.

Thus each matrix entry is a fixed finite sum of indicators of
regular relations times affine linear forms in x. Use the zero-one
transition matrices of deterministic automata for these relations,
the final rows testing their accepting states, and a block direct
sum. Put the coefficient forms in the initial column on the
corresponding starting states. This gives precisely the recursion
D_{h+1}(ξ)=(D_h(B_{ij}ξ)) of the realization note. One can include
extra identically unobserved states with initial entries 1 and
the coordinates of x, ensuring that the columns are nonzero and
pairwise distinct in projective space. This completes the proof
of (1).

## 2. The generating functions

Choose the [ordinary realization](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md) of §1 with λ>b+2.
In its notation set

    V₀(z)=((I−zT₀)⁻¹)_{tt},
    U₀(z)=(T₀(I−zT₀)⁻¹)_{vt} − V₀(z)/(1−bz) + V₀(z)/(1−2z).

Here v is the line vertex 0 and t the sink. Then

    E_x(z)=U₀(z)+V₀(z) Σ_h ε_h(x) z^h.                              (3)

The same equality holds for the Hom series in the theorem. It is an
equality of integer series, also when the modules are in positive
characteristic. Write r₀ for the right Perron column with entry sum
one and ρ for the left Perron row. By §6 of the realization note,

    lim λ^{−m} e_m(x) = c + C Σ_h ε_h(x) λ^{−h},                     (4)

where

    C = ρ_t (r₀)_t / ρ(r₀),
    c = λ ρ_t (r₀)_v / ρ(r₀) − C ((1−b/λ)⁻¹−(1−2/λ)⁻¹).

These constants belong to ℚ(λ). Both are positive since
(r₀)_v≥(r₀)_t and λ>b+2. The series multiplying C has support
empty off Z, and for x∈Z it contains a tail of H and is contained
in H. Monotonicity uses the completed systems printed by time h.
In fact the construction gives a tail, after the harmless cutoff.

For any infinite subsequence h_i of H the number α=Σ_i λ^{−h_i}
is transcendental. Otherwise take a number field containing α and λ,
and an integer M>0 making Mα integral. The nonzero algebraic integers

    M λ^{h_j} (α−Σ_{i≤j} λ^{−h_i})

have size O(λ^{h_j−h_{j+1}}) at the given real embedding. At any
other embedding the size is bounded by O((j+1)λ^{h_j}), since λ
is an algebraic unit with conjugates λ,λ⁻¹. Their absolute norms
tend to zero as h_{j+1}/h_j→∞. This contradicts integrality.

The series Σ_i z^{h_i} has the unit circle as a natural boundary.
Here is a direct proof. If it continued through an open arc, take
a smooth function on the circle supported in a smaller arc with
nonzero integral. Multiply by the radially approached series and
compute the Fourier coefficient of index h_j. The continuation
makes the resulting boundary function smooth, so these coefficients
tend to zero. On the other hand the limit of the radial coefficients
at h_j is the sum of the Fourier coefficients of the test function
at h_j−h_i, by absolute summability. All terms except i=j tend
collectively to zero since the minimum distance to the other
exponents tends to infinity. The term i=j is the nonzero mean,
a contradiction. Since V₀(0)=1, the rational functions in (3)
cannot remove such a natural boundary: any purported open arc
has a smaller arc avoiding their finitely many zeros and poles.
This proves all analytic assertions.

## 3. Rank, parameters and indecomposables

Formula (6) of the [realization note](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md#6-the-limiting-rank)
expresses the rank of y(x) as

    (r₀)_t / λ · ((1−b/λ)⁻¹−(1−2/λ)⁻¹−Σ_h ε_h(x) λ^{−h}).

On Z this is transcendental. All ranks of idempotent matrices over
the infinite predecessor ring E and its simple quotient lie in
ℚ(λ), by the [ordered group and primitive weights](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#5-the-two-orders-on-classes).
An inner inverse would give an idempotent with the same rank by
the two product bounds. Thus even after killing the nilpotent
radical these elements have no inner inverse, although the rank
completion is a regular continuous factor.

For the single-variable algebraicity test enumerate all nonconstant
primitive integer polynomials. None reduces to the zero polynomial
in any characteristic. Every algebraic element over the prime field
is covered, using a primitive defining polynomial in characteristic
zero and lifting a monic one otherwise. This proves the assertion
about algebraic and transcendental parameters.

Finally the construction of the N(x) gives a module free as a
family over k[x] in this one-variable case. At the generic point
over k(x) split off every projective summand. The cone argument of
the realization note works over the extension field too. Indeed its
inputs on the fixed M_i are degree-zero stable maps and ordinary
first extensions, which commute with scalar extension by finite
presentations and the vanishing of positive Ext to R. The
remaining module is indecomposable and has no projective summand.
The matrices of this decomposition and inverse are defined on a
nonempty open set by clearing finitely many denominators. Shrink it
so that the remaining module has no projective summand on any fibre.
Indeed maps to and from each vertex projective are solutions of
linear systems, hence have bases given by rational functions on a
common nonempty open set by row reduction. Every such composite
from the projective to itself reduces to zero modulo its radical
at the generic point, hence identically there, using split basicness.
A projective summand on a fibre would contradict that vanishing.
Since the original module has only one nonprojective summand, the
remaining family is indecomposable throughout this open set.
Its action matrices there are regular functions. The original
affine-linear family did not require shrinking.

## Background

The analogy with the Atiyah problem is the passage from a finite
transition rule to a nonclassical real dimension. Compare
[Łukasz Grabowski, On Turing dynamical systems and the Atiyah problem](https://arxiv.org/abs/1004.2030v4)
(local main.tex lines 345–351) for the use of Turing machines and
transcendental ℓ²-Betti numbers. The argument here takes ranks over
the given field on a sequence of finite word spaces. No analytic
group von Neumann algebra or comparison theorem with ℓ²-Betti
numbers is used.
