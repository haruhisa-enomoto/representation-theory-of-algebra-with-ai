# Exceptional modules of a prescribed minimum size by testing returns to a root

Date: 2026-12-24T15:39:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a fixed quiver with relations. Inverting a list of maps
of right projectives on a representation excludes **all**
nonzero representations of dimension below a given threshold.
The one at the threshold is unique and exceptional. The
threshold can depend on the entire output of a program.
We use elementary matrices only. In particular the argument
works over arbitrary fields including those with transcendental
elements.

## 1. The result

There is a fixed connected split basic algebra C with six
simples, radical cube zero and global dimension at most two,
and an infinite list of conditions on left C-modules, in
addition to a fixed initial list. Write 𝒜_t for the full
subcategory satisfying the initial list and the first t further
conditions, for t=0,1,…,∞. Each condition requires invertibility
on tensoring with the module, for maps of right projectives.

* For finite t, every nonzero object of 𝒜_t has dimension at
  least 3(t+1). At that dimension there is exactly one up to
  isomorphism, P_t. Its endomorphism algebra is k, and it has
  no positive self-extensions over C.
* P_n belongs to 𝒜_t for every n≥t. The category 𝒜_∞ is zero.
* The maps fit the [finite output requirements](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#3-precise-output-allowed-in-the-second-test).
  One can use a single program printing tests indexed by any
  computably enumerable set of pairs (i,s) of positive integers.
  At parameter i the tests with that index are active. More
  precisely, if the s printed at i form an initial segment of
  length t, the statements above hold for the selected category
  at i, including the assertion for all n≥t. Tests from other
  indices need not be trivial on arbitrary modules.

The last assertion uses an affine matrix parameter. For a fixed
characteristic use distinct monic irreducibles f_i over the
prime field, given effectively. Use any square L annihilated
by f_i as parameter i, of positive order. In characteristic
zero take f_i=x−i and the scalar parameter L=i. The same
scalar version works over the algebraic closure of a finite
field at any root of f_i. Companion matrices work over the
prime field itself. C and the exceptional modules use only
the prime field.

## 2. Comparing two orders

In the [single comparison equation](2026-12-24-142341-one-comparison-equation-and-a-scalar-test-for-losing-the-first-term.md#2-one-equation)
take g=1 and **h=0**. The scalar test for maps between
different lengths in that note is not needed. We give
the argument, including why the self-extension calculation
works over every field at this scalar.

Use vector spaces E,B, called root and states. Write

    W=(r,b;c,d) on E⊕B,        J on B⊕B,           Z:E→B,    m:B→E

and require W,J,1+mZ invertible. With two copies of B
let W_i act on E and copy i and put j=1_E⊕J. The equation
on E⊕B⊕B is

    j R = D j,                  D=W₂ W₁,
    R(a,s,t)=(r a₁+b t, c a₁+d t, s+Z a₁),      a₁=a+m s.              (1)

Use bars for blocks of W⁻¹. Take p:E→E⊕B the inclusion
and p* the projection, also using them with two lists.
Set

    u_s=p* W^s p,              v_s=p* W^{−s}p           (s≥1).

The further test at s is invertibility of

    1−u_s,                     1+mZ−v_s.                               (2)

On the example of length n use E=k, B=kⁿ, W the forward
cycle on the root and the n states, m=Z=0. In R the two
lists of states alternate, in D the first list is visited
and then the second. Use the unique relabeling j of these
cycles fixing the root. Both returns u_s,v_s are one when
n+1 divides s and zero otherwise. The example passes (2)
through n. It generates all matrices on E⊕B by the conjugate
positions of the root, so its endomorphisms are scalars.

## 3. Deletion

We recall and specialize the [insertion calculation](2026-12-24-142341-one-comparison-equation-and-a-scalar-test-for-losing-the-first-term.md#4-inserting-a-last-state-and-recovering-it).
It works on free modules of finite rank over local commutative
rings as well, which will let us use dual numbers. The first
root entry of (1) and that of the inverse comparison give

    r=r²,                 (1+mZ) r̄ = r̄².

For the second use R⁻¹(x,y,z) obtained from
(a₁,t)=W⁻¹(x,y), s=z−Z a₁ and a=a₁−m s.
Consequently passing (2) at s=1 implies r=r̄=0.

Use primes for an object with these two zero blocks. Since
b′ c̄′=1 and d′ c̄′=0 we can write

    B'=ker b′ ⊕ im c̄′ = B ⊕ E,
    W′(a,s,u)=(u,c a+d s,r a+b s).

Here W on E⊕B given by those four blocks is invertible. Write
Z′=(Z,α)ᵗ and m′=(m,β). The root entries of R′² and D′² are
α and 0, those of R′⁻² and D′⁻² are −β and 0. Indeed the
forward root row reads the extra coordinate on the second
list, and the inverse root column puts the input there. On
the D side, after one step the root has entered just the
first list and in reverse it enters just the second.
Thus α=β=0 by comparison. In particular m′Z′=mZ.

For clarity use coordinates (a,s,t,u,v), keeping both new
E entries at the end. Set

    L₀(a,s,t,u,v)=(a,s,c u+d t,r u+b t,v).

For an operation H taking (a,s,t) to (a₀,s₀,t₀) put
H⁺(a,s,t,u,v)=(v,s₀,t₀,a₀,u). Substitution gives

    R′=R⁺,                     L₀ D′ L₀⁻¹=D⁺.

The comparison L₀ j′ fixes the root by both inclusion and
projection. The first and second inverse images of the
root are the inclusions of v and u. The forward root rows
after one and two steps are their projections. It follows
that L₀ j′=j⊕1⊕1 for a unique old j satisfying (1). All
steps are reversible. Insertion with these formulas takes
the example of length n to that of length n+1, by the
unique relabeling. The comparison on the old spaces and
the splitting are natural in isomorphisms.

For the return tests, W′ is W with a new position before
each arrival at the root. For the inverse it is inserted
immediately after leaving the root. In particular, provided
the old returns u_j vanish for 1≤j<s,

    u′_{s+1}=u_s,

and likewise for v_s assuming the earlier v_j vanish.
For example start W′ on the root. The root remains zero
until the extra coordinate has been nonzero, and that
coordinate carries the successive old returns up to the
first such occurrence. This also follows inductively from
the displayed formula for W′ and

    W′⁻¹(a,s,u)=(r̄ u+b̄ s,c̄ u+d̄ s,a).

It follows by induction on t that passing (2) through t
is equivalent to admitting t successive deletions. Indeed
after the first, the tests at 2 become the old tests at 1,
forcing those first old returns to be zero. Continuing
this argument identifies the tests in succession, since
a first return passing its two tests vanishes at each
deletion. More explicitly the induction assertion also
includes u_s=v_s=0 for s≤t, just proved at t=1. If the
tests through t−1 hold, the old tests through t−2 hold
with zero returns, so the new test at t is exactly the
old test at t−1. The reverse implication is identical.

If E=0, (1) would make (0,d;1,0) similar to diag(d,d).
For invertible d on a nonzero finite space this is
impossible. The former has minimal polynomial degree twice
that of d, since its square is diag(d,d) and the even and
odd powers occupy different blocks. Hence on every nonzero
finite representation E≠0. Each deletion reduces the number
of states by dim E, leaving E unchanged. We obtain

    dim(E⊕B) ≥ (t+1) dim E ≥ t+1.                                      (3)

Equality at t+1 gives just one cycle. After t deletions it
has E=k, B=0, and r=1 by the invertible idempotent equation.
The reversible formulas determine everything else.

## 4. A six-vertex algebra and exceptionality

Use three successive layers, each with two vertices for E,B.
There are links from each vertex to its copy in the next layer.
Use a copy of each letter on both steps between layers according
to its source and target. Here a matrix has one letter per
block. Use the following finite presentation for the letters.

* Use W,J,Z,m and (1). Use also W̄ with the single matrix
  equation W̄W=1. It forces the inverse on finite spaces.
* Introduce a new variable for each intermediate product as
  needed, with one equation defining it. Thus all equations
  have degree at most two, retaining their given sources and
  targets. Include a variable for mZ. Require all the letters
  to commute with the links and impose the equations between
  layers 0 and 2, using links to pad shorter words.

These are the relations of C. The initial invertibility tests
on its representations are the links and J,1+mZ, using the
corresponding arrows on the first step. On passing the tests,
identify the spaces using the links and recover exactly §2.
This is a full subcategory closed under extensions by block
triangularity. A diagram of size dim(E⊕B) now has three times
that dimension. The links and the W letters show connectedness.
Clearly the radical has cube zero. The global dimension is
at most two. In a simple resolution starting at the first
layer the relations give a projective second syzygy supported
at the last layer. The other two layers have shorter resolutions.
In particular the number of second-step projectives between
each pair of vertices is at most the number of listed relations
between them, whether or not those relations are independent.

Call the examples above P_n over C. To see Ext¹_C(P_n,P_n)=0
consider any self-extension as a free diagram over k[ε]/(ε²)
with fixed reduction. Multiplication by ε uses the quotient
onto P_n followed by the inclusion into the extension. Every
invertibility condition valid on the reduction remains valid.
In particular (2) holds through n, so apply §3 over that ring.
Kernels in the splitting are free, being direct summands of
free modules over this local ring, with ranks determined after
reduction. After n steps no states remain, and the only action
has r=1. Thus the deformation is trivial by insertion. An
isomorphism can be made identity on reduction by composing
with the lifted inverse of its reduction. This gives the
desired splitting.

Finally calculate the Euler form at P_n using the bound on
relations. Write e=dim E=1 and b=dim B=n. The three layers
and two sets of links leave e²+b². Each letter occurs twice
and has one commutation relation, so subtract its space of
maps once. Every extra definition cancels its own letter,
including the equation for W̄. For (1) add at most (e+2b)².
Hence the Euler form is at most

    e²+b² − (e+b)² − 4b² − 2eb + (e+2b)² = e² = 1.

Since the endomorphisms are scalars and Ext¹ is zero this
forces Ext²=0 too. This proves exceptionality and the first
two assertions of §1.

## 5. Making the list depend on a parameter

In the test (2) for a printed (i,s) replace it by

    I − (1+f_i(L)) ⊗ u_s,             I ⊗ (1+mZ) − (1+f_i(L)) ⊗ v_s.   (4)

Take the parameter i₀ with f_{i₀}(L)=0. Then the tests with
this index are exactly (2), with repetitions. Other tests
always pass on the cycle examples, since the returns are
either zero or one, m=Z=0 and f_i(L) is invertible for
i≠i₀ by coprimality. Thus (3) and its uniqueness conclusion
remain true at the cutoff, including vanishing of the whole
category when all tests are active.

Here is how to realize these as maps of projectives as
required. After identifying links, work in the space E⊕B,
using the projection onto E on the indicated blocks and
extending each square test by the identity on B. Each letter
acts on this sum by its single block. Include the two vertex
projections. With a matrix parameter of order d use d copies
and include the letter L⊗1. Expressions (4) are polynomials
in this fixed list of matrices with prime-field coefficients.
A polynomial invertibility test is a linear matrix test of
larger order. For example to evaluate on an unknown vector
introduce successive new vectors for each partial product,
with equations setting them equal to the result of the next
letter on an earlier vector. Keep the desired output as first
row. Eliminating the new variables uses a triangular matrix
with identity diagonal. Thus the enlarged matrix is invertible
exactly when the polynomial is. This procedure also handles
sums, constants and both tests together.

Every entry of the enlarged matrix now uses only a linear
combination of the links, first-step arrows and L times the
links. Each is a map of evaluation functors, hence given by
a map of right projectives from the first layer to the second.
Use the sum of both links as the default, repeated d times.
The matrix of scalar coefficients for each fixed arrow block
or parameter block is independent of d and L. The initial
tests can use their own finite shapes. This is exactly the
program format in §1. It proves the remaining assertion,
including affineness in the parameter at fixed d.
