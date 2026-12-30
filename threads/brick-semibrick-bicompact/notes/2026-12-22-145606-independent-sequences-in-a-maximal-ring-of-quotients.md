# Independent sequences in a maximal ring of quotients

Date: 2026-12-22T14:56:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let R be a simple locally finite-dimensional k-algebra of
countably infinite dimension. Suppose U=E({}_R R) is
superdecomposable and isomorphic to each of its nonzero
summands. These hypotheses hold at the [simple corner of
an infinite label](2026-12-22-092325-the-canonical-superdecomposable-as-an-ordinary-injective-envelope.md).
Let Q=Q_l(R) be the maximal left ring of quotients. We write
U={}_R Q and realize its endomorphisms by right multiplication.

## The assertion

There is a k-subalgebra R⊆S⊆Q of dimension at most
max(ℵ₀,|k|) with both of the following properties.

* For every finite rectangular matrix M over R there is a
  matrix D over S such that MDM=M.
* For a fixed sequence p_n,u_n,v_n∈S, n≥1, we have
  pairwise orthogonal idempotents p_n with essential sum of
  the Qp_n in Q, and

      p_n u_n=u_n,      v_n u_n=1.

  For each i in any given countable set there is an element

      z_i=z(c_i)∈Q,             p_n z(c)=c_n u_n   (c∈k^ℕ).

  If a noncommutative polynomial with coefficients in S
  vanishes at these z_i, it still vanishes after arbitrary
  changes of finitely many coordinates of the c_i sufficiently
  far out. The threshold can depend on the polynomial, and
  the change is made in every occurrence of the given variable.

If R is von Neumann regular one can make dimₖ S countable
over **any** k. In fact the generalized inverses can then
all be taken in R itself by splitting images of finite
matrices. Include those choices in the construction below.

One consequence will be important. For distinct indices i
in a finite list and s_i,t_i∈S,

    Σ_i s_i z_i t_i ∈ S    ⇒    each s_i z_i t_i ∈ S.            (1)

In fact even if s_i is a sum of terms on the left of z_i
in a linear equation, one can vary just the i-th coordinate
sequence and compare. For (1) this gives s_i u_n t_i=0 for
all sufficiently large n. The tail contributes zero. Indeed
after multiplying on the left by every a∈Q for which a s_i
belongs to the direct sum of the Qp_j this follows from the
defining identities. Such a form of testing is faithful by
essentiality. Equivalently the sum in this term is finite,
as one can replace all but finitely many coordinates by zero
by the closedness argument below. Also z_i t∉S whenever
0≠t∈S since u_n t≠0 for all n.

## The coordinates

We recall the elementary facts we need on Q. A nonzero
left ideal of R contains a nonzero idempotent, by taking
a nonnilpotent multiple of a nonzero element and using the
finite-dimensional algebra it generates. Such a multiple
exists by zero Jacobson radical. Thus R is left nonsingular,
since for 0≠x one can lift a nonzero idempotent summand of
Rx through R→Rx. Its injective envelope is nonsingular too,
by essentiality. In particular an element killed by an
essential left ideal of R is zero in Q. Evaluation at 1
identifies the opposite endomorphism ring of U with U, by
injectivity and this uniqueness. The ring is von Neumann
regular since kernels split by taking their injective
envelopes, using nonsingularity, and images then split.
These facts also give a generalized inverse MDM=M over Q
for a matrix, by applying splitting to a map of finite sums
of copies of U, or by regularity.

Take an infinite independent sequence of nonzero summands
of U by successive splitting. The injective envelope of
their direct sum embeds in U and is isomorphic to U.
We can thus suppose the sum essential. The projections on
that sum extend uniquely to U and give the p_n. Then the
summands are Qp_n, isomorphic to U. The isomorphisms and
their inverses extended by projection give v_n,u_n with
v_n u_n=1 and p_n=u_n v_n. In particular D₀=⊕ Qp_n is
essential even as an R-submodule.

For c∈k^ℕ take the homomorphism D₀→Q given by right
multiplication by c_n u_n on the n-th summand. Its unique
extension gives z(c) as claimed. Thus z is linear, and
changing c_n by δ changes z(c) by δ u_n.

## Testing a polynomial by finite coordinates

Fix finitely many words with arbitrary constant coefficients
in Q and finitely many variables z(c_i). For an essential
left ideal of a∈R, multiplying each word on the left by a
makes it a finite ordinary polynomial in scalar coordinates
of the c_i, with coefficients in Q. To see this for one word
write it as

    b₀ z(c₁) b₁ ⋯ z(c_m) b_m

where repetitions are allowed. Require a b₀∈D₀ so the first
variable uses finitely many coordinates. This condition
defines an essential left ideal, as the inverse image of
an essential submodule. If the support is in [1,N], require
the next finite list a b₀ u_n b₁∈D₀ for 1≤n≤N. The
resulting rows are again essential. For any nonzero a
already chosen, impose the finitely many new conditions by
a left multiplier from an essential left ideal, keeping the
product with a nonzero by nonsingularity. Repeat through the
word. The set of good rows is a left ideal since the cutoffs
at each stage can be enlarged to common cutoffs, with the
extra terms zero. Intersect for the finitely many words.

In particular the zero set of a polynomial in any finite
number of these variables is closed in the product topology
on the coordinate sequences with k discrete. Indeed all the
row equations are closed, and they suffice by nonsingularity.
This also proves the closedness used in (1).

## Countable fields

Include in S the specified sequences and one generalized
inverse for each matrix over R. Take the k-algebra generated
by them and R. For countable k it is countable. In the
countable product of copies of the discrete space k, with
coordinates indexed by pairs i,n, avoid the boundaries of
the zero sets of all polynomials over S in the indicated
variables. This is possible since these are countably many
closed nowhere dense sets. One may successively choose
smaller nonempty basic cylinders avoiding the next boundary
and prescribing one more coordinate. At the resulting point
every polynomial relation holds throughout a basic
neighborhood. This proves the assertion.

## Fields of definition for uncountable k

Fix a countable basis of R and a countably infinite subfield
k₀ containing its structure constants and the coordinates of
1. For k₀⊆H⊆k write R_H for the H-form on that basis. This
subscript denotes a subfield in this proof. It is locally
finite-dimensional, by the basis coordinates of products
and finite dimensionality after extending to k.

The Jacobson radical of R_H is zero. Otherwise for a nonzero
radical element x all multiples yx in R_H are nilpotent.
For y in any fixed finite-dimensional H-space the index is
bounded by working in a finite-dimensional subalgebra
containing the space and x. Since H is infinite the polynomial
identity persists after extending this space to k. This would
give a nonzero element of the Jacobson radical of R. Thus
R_H is left nonsingular by the earlier proof.

The natural maps

    Q_l(R_H) ⊗_H k → Q

are injective algebra maps compatible with inclusions of
subfields. Here are details. Each element of Q_l(R_H) is a
map on an essential left ideal into R_H, given by right
multiplication. Its domain can be taken to be all r with
product in R_H, essential by the injective envelope
description. An essential left ideal extends to an essential
left ideal under this scalar extension. For an element
Σ_j λ_j x_j with λ_j independent over H and x_j∈R_H, left
multiply all x_j into the ideal. The possible multipliers
in R_H form an essential left ideal and one can keep a
nonzero coefficient nonzero by nonsingularity. Extend the
given map linearly on the extended ideal and then to the
injective envelope. Uniqueness on essential ideals proves
compatibility with sums, products and nested field changes,
using inverse images of essential ideals when composing.
For injectivity take finitely many elements with independent
scalar multipliers and test on a common essential domain
over H. Independence forces all the original maps to vanish.

Every prescribed countable subset of Q lies in Q_l(R_H)
for some countable H. For each prescribed element take a
countable vector-space basis of an essential domain inside
R and include the coordinates of its basis and the values
on that basis in H. The H-span of the domain basis is a
left ideal by scalar extension and comparison in R. It is
essential since a nonzero left ideal disjoint from it would
stay disjoint upon extending scalars. The maps similarly
descend. Enlarge k₀ in this way for all p_n,u_n,v_n.

For each matrix over R needing a generalized inverse outside
R take one in Q_l(R_H) with H finitely generated over this enlarged k₀,
by taking H to include the coefficients of the matrix.
Take S generated by R, the specified sequences and these
inverses. Thus every finite list from S belongs to Q_l(R_H)
for such a finitely generated H.

## Independent coordinates

Choose the countably many coordinates c_{i,n} algebraically
independent over k₀, possible since k is uncountable. For
any one polynomial over S take H as in the previous paragraph.
Outside of a finite subset the chosen coordinates are still
algebraically independent over H. Indeed extend the whole
list to a transcendence basis over k₀ and use finitely many
basis elements over which the generators of H are algebraic.

In the finite-coordinate test above it suffices to use the
good rows a belonging to R_H. To see this, prescribe each
cutoff in the test. Membership with cutoff N in D₀ for
a product w is the linear equation

    w (1−p₁−⋯−p_N) = 0.

Thus each fixed choice gives finitely many linear equations
in a with coefficients in Q_l(R_H). Their solution space in
R is obtained from the one in R_H by extension of scalars,
by the injective algebra map above. Consequently the good
rows in R_H span an essential left ideal over R in the test.

For those rows the equations are finite polynomials with
coefficients in Q_l(R_H). Using an H-basis and the same
injective map, any vanishing persists under arbitrary changes
of the independent coordinates outside the exceptional finite
list. Here one can put the finitely many exceptional coordinates
in the coefficient field too, retaining independence of the
remaining ones by the transcendence basis choice. The rows
detect equality in Q. This proves the assertion for all k.
