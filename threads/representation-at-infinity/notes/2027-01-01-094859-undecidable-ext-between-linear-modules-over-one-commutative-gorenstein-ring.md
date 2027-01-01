# Undecidable Ext between linear modules over one commutative Gorenstein ring

Date: 2027-01-01T09:48:59+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Main assertions

Work over any field k and put

    B=k[x₀,x₁]/(x₀,x₁)²,           A=B⋉B^*,          R=A⊗A.

Here * means k-duality. A is the commutative split
local Gorenstein ring of Hilbert function (1,4,1)
with hyperbolic multiplication. Explicitly, with
basis x₀,x₁,y₀,y₁ in degree one and s in degree two,

    x_i y_j=δ_{ij}s,        x_i x_j=y_i y_j=0.

Thus R is a **fixed commutative local symmetric
Koszul algebra of dimension 36**, of Hilbert function
(1,8,18,8,1). Use A as the cyclic diagonal module
over R. The other input P is an absolutely indecomposable
A-bimodule, free on the left over A, with scalar
graded endomorphisms. It is given explicitly by
matrices over the prime field in the all-field version.
Use graded shifts making the dual modules generated
in degree zero.

Consider the following numbers, equal for every n≥0,

    b_n = dim Ext_R^n(A,P^*) = dim Ext_R^n(P,A^*)
        = dim Tor_n^R(A,P) = dim HH_n(A,P) = dim HH^n(A,P^*).           (1)

In positive degrees these Ext groups are also stable
morphism spaces from the indicated syzygies, all
indecomposable. The individual resolutions of
A, P and both duals are linear, with Betti series

    1/(1−4z+z²)     for A and its dual,
    a/(1−4z+z²)     for P and its dual,     a=rank_A P on the left.

We prove the following.

* On one computable list of the P, simultaneously
  over all fields, **positive Ext vanishing** in (1)
  is Π⁰₁-complete. Either b_n=0 for all n≥1 or there
  is exponential growth. Eventual vanishing is thus
  undecidable as well. With κ=limsup b_n^{1/n},
  testing whether κ is algebraic is Σ⁰₂-complete on
  this list. The integer series in this version is
  D-finite exactly when all positive groups vanish,
  so even this question is undecidable.
* Where k is not algebraic over a finite field,
  another version has each b_n≤1 in positive degrees.
  Eventual vanishing, rationality, algebraicity and
  D-finiteness of the integer series ∑ b_n zⁿ are
  Σ⁰₂-complete, and positive vanishing is Π⁰₁-complete.
  In characteristic zero these tests work on the
  points t=2^{−j}, j≥1, of **one rational affine
  line in one dimension**. In positive characteristic
  this version uses one fixed transcendental
  coefficient over the prime field.
* For the pairs in (1), finite generation of the Ext
  module over HH^*(R) is equivalent to eventual
  vanishing, and the same holds for HH^*(A,P^*) over
  HH^*(A). These statements give the corresponding
  membership tests over one fixed ring. Neither
  ambient ring has the global finite generation
  property of support variety theory.

The argument about the Hochschild action also applies
to the [cyclic pair over the ring of length nine](2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md).
Thus in that case the same module finite-generation
tests are Σ⁰₂-complete in **all** characteristics,
including with only the prime of reduction as input.
Here and below all cited repository inputs have
status proved/agent.

The two constructions are related. In the length-nine
note arbitrary two-sided movement on a circular word
was realized by Schur complements. To pass to a
commutative Gorenstein ring we use coefficients free
on one side, which give just forward movement in that
description. The use of a second label on each mark
below permits us to separate a single segment over
an infinite-order coefficient field. Over every field,
counting all segments together gives the curvature
test.


## 2. Trace and the fixed algebra

Use any finite space V and four matrices T_{ji}
on V for bits i,j. Take the B-bimodule Q=B⊗V with
ordinary left action and with right multiplication
by x_i determined by

    (1⊗v)x_i = −∑_j x_j⊗T_{ji} v.

This is well defined since the products in the
radical of B vanish. Let A act on the right through
its projection to B and set

    P=A⊗_B Q,

using the subalgebra B⊆A on the left. Thus P=A⊗V
with the same right action formula extended by left
A-linearity. There are natural identifications

    HH_n(A,P) ≅ HH_n(B,Q)                                              (2)

for all n. Indeed write M=A⊗_B Q as an A–B-bimodule
and N=B as a B–A-bimodule using the projection on
the right. Then M⊗_B^L N=P by left freeness of N
and N⊗_A^L M=Q by left freeness of M. Taking the
derived trace in the two orders gives (2). For a
direct proof resolve M and N over their enveloping
pairs by bounded-above complexes of finite bimodule
projectives. The two tensor products are termwise
projective over the respective enveloping algebras,
as one sees on free bimodules. After applying the
trace to the resulting complexes, both are tensor
products over k modulo balancing at the two seams.
Graded permutation of the two complexes identifies
them. There are only finitely many summands in any
fixed degree of these products.

A is Koszul. One verification uses the bar normal
form for a trivial extension in
[the simple-summand note, §§2–3](2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md#2-trivial-extensions).
B is Koszul and its dual placed with generators in
degree one is linear in those shifted degrees. Its
first syzygy is three simples in degree two, by
taking the cover on the two generators and counting
the radical. That normal form therefore has only
diagonal classes. It gives

    E_A=Ext_A^*(k,k)
       = k⟨u₀,u₁,v₀,v₁⟩/(∑_i(u_i v_i+v_i u_i)),
    H_{E_A}(z)=1/(1−4z+z²).

The presentation follows by dualizing multiplication
and the series by a normal-word count. Orient the
relation with leading word u₁v₁, which has no
self-overlaps. The words avoiding this pair form
a basis by reduction in a degree-lexicographic
order with u₁ largest. The recurrence is four
extensions per word minus one per word two steps
earlier, since a forbidden last pair starts in u₁.
Tensoring the two linear resolutions gives Koszulness
of R. Symmetry of both rings follows from the pairing
to s on A and its tensor square.

The minimal Betti numbers over R for A and P are
computed by taking the derived tensor with k over
the first A, then over the second. The first operation
is ordinary by freeness on that side and gives one
or dim V copies of k over the remaining side. This
proves linearity and the formulas in §1. A and P
are free over A on the indicated side, so their
duals are free on the other side by symmetry. For
P^*, reducing on its free side also gives copies
of the simple on the remaining side. Indeed the
right radical of P carries P into its left radical,
and the transposed matrices on the dual, under the
symmetric identification, still have entries in
the radical of the free factor. This proves the
dual assertions.

As in [the cyclic-pair note, §2](2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md#2-the-hochschild-boundary-as-a-matrix),
the normalized Hochschild boundary of B with Q
has just one square nonzero block in each positive
degree. On V tensored with the bit words of length n,
put

    L_n(v,a₁…a_n) = ∑_j (T_{j,a₁} v, a₂…a_n j),
    ν_n = nullity(I−(−1)^n L_n).

The minus sign in the right action was included
for this formula. Then

    b_n = ν_n + ν_{n+1}             for n≥1.                            (3)

The equalities in (1) are the bar interpretation of
Tor and k-duality. We next construct the four matrices
by specifying a finite-state rule for L_n.


## 3. A computation on the segments between marks

Take a machine printing at assigned steps ℓ≥1,
all odd and separated by ratios tending to infinity
if there are infinitely many. Use the calculation
of [the free-kernel note, §§2 and 5](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md).
One can impose odd parity by slowing the successive
steps by a factor two and testing only on the
first part of a step. On each length ℓ a partial
function F_ℓ on words of length ℓ over a finite
alphabet Γ has exactly one cycle of length ℓ at
a print and no cycle otherwise. Write F_ℓ also
for the linear map, with undefined columns zero.
The entries are given by a common finite-state
computation on input and output letters in parallel.
Indeed the graph tests one ordinary step of the
machine and an advancing clock mark, with a reset
to the initial word at the last position only for
a print. All cycles pass through the initial word.
The reset can be given a scalar weight β_ℓ from
a polynomial prepared on an output track, as in
[the cyclic-pair proof, §4](2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md#4-a-finite-state-matrix-in-the-projected-space).
All other steps have weight one. Use β_ℓ=1 unless
otherwise specified. At an ordinary or a weighted
step a word still has at most one output after
summing the finite-state paths. At length zero
use the zero map.

Initially work with a larger alphabet and a rotation
updating one whole symbol at a time. There are
marked symbols m_a indexed by a finite set J and
data symbols (c,γ), where c is a bit and γ∈Γ.
Choose weights w_a with ∑ w_a=1. The controller
has a state for each a∈J and a separate state
space for carrying out the computation of F_ℓ
for each bit c and each b∈J. Specify the following
linear rule, with every unspecified transition zero.

* In state a require input m_a. For every b∈J
  emit m_b with weight w_b and start a computation
  of F on the following data. Branch over the two
  possible colors c, storing b as well.
* At a computation step require data of color c.
  Read γ, emit the output data of the opposite color
  and perform the corresponding matrix update of
  the finite-state computation of F. After each
  such step include two branches, continuation and
  ending. The ending branch applies the final
  functional and goes to the state b. Thus at
  least one data letter was processed.

These are finite matrix rules. We explain precisely
their effect on the kernel of identity minus the
rotation operator. The block keeping only computation
states is nilpotent at every positive length. Any
path staying there reads only data of a fixed color
and writes the other color, so cannot continue past
a full turn. Eliminate these states using the finite
geometric series inverse. The remaining operator is
identity minus the **first return** to a state in J.
This is immediate by substitution in the two block
equations for a fixed vector. In particular the
nullity is unchanged.

Only a state a with current symbol m_a can continue.
Other columns of the return operator are zero, so
for nullity we may discard their rows and columns.
A contributing return must process exactly the
nonempty data segment up to the next marked symbol,
all of one color. Earlier ending gives no usable
state there. Continuing past a mark is impossible.
The first return therefore moves that segment and
its starting mark to the rear, applying F_ℓ to
its ℓ letters and toggling the color. The new mark
is m_b and the new controller state is b. If there
are two or more marks the next mark already present
determines b, and the branch has the additional
weight w_b. With exactly one mark the return
arrives back at the newly written mark and all b
are allowed. Thus on this sector the mark-label
operator is the rank-one matrix (w_b)_{b,a} with
every column equal, tensor the update of the segment.
It is idempotent of rank one. No empty segment,
word without a mark, or malformed segment can lie
on a return cycle. With several marks this follows
also by rotating through every segment in order.

For a weighted partial function, the dimension of
the fixed space equals the number of cycles whose
weight product is one. To see this, discard zero
weights and take sufficiently high powers to put
the image in the span of cycles. On a cycle the
fixed-vector equations then give the condition
on the product and leave one scalar free. This
also applies on the one-mark sector after restriction
to the one-dimensional image of the label idempotent.


## 4. Two bits and indecomposability

Let K be the finite controller space just constructed.
For every matrix unit on its fixed basis add an
extra input symbol and send it to a common extra
output symbol with that matrix unit as coefficient.
None of the added inputs ever occurs as output,
and the added output permits no continuation.
These changes create no cycle at positive lengths,
since each output is read after a full turn in any
periodic trajectory. For clarity, when a linear
operator on a finite basis has some vertices of
its nonzero-entry graph on no directed cycle, they
do not in general have to be discarded simultaneously
without checking for paths between the other vertices.
Here the original alphabet sector is invariant
and **no** path ever returns from a word containing
an added symbol to that sector. Indeed a processed
extra input creates the dead output. The other
sector has acyclic graph, so the nullity in §3
is unchanged.

Encode all inputs and outputs by distinct bit codes
of the same even length q≥4, with the same code for
a symbol used in both roles. Use the codes of §3
of the cyclic-pair note. They start with 11, end with
0 and have no other 11. The new controller V has K
at block boundaries and, for each pair of allowed
nonempty proper input and output prefixes of equal
length, a separate copy of K. At a bit update extend
both prefixes by the two bits, retaining the vector.
At the final bit apply the old coefficient for that
complete pair of codes and return to K. Use zero
for invalid prefixes. This defines the four matrices
in §2.

On any periodic path of bit updates, the emitted
sequence is read with delay n. Both sequences consist
of complete code blocks in the block phases, with 11
precisely at the starts. Hence q divides n. This
argument uses a periodic path extended in both
directions and covers n<q as well. Without such
divisibility the graph is acyclic and L_n nilpotent.
When n=q m, the sign in (3)'s nullity formula is
positive. The phase decomposition shows that fixed
vectors of L_n correspond bijectively to fixed vectors
of L_n^q on K at the block boundary. Each of the
intermediate components is determined by the preceding
one. At the boundary the old rule acts on length m,
since a fixed pair of codes has just one path of
prefixes. Incorrectly coded words cannot persist
past a full turn, and the correctly coded sector
is invariant. This proves the claimed reduction
without any factor from the q phases.

Products of the T_{ji} along a pair of complete
codes for an added matrix unit act by that unit on K
and vanish on every proper-prefix copy. Indeed starting
the input 11 inside a legal block at a noninitial
position is impossible. Thus all the matrix units
on K extended by zero are products. Every proper-
prefix copy is reached from K by the corresponding
partial product. It follows that the commutant on V
is scalar, over any extension of k.

An endomorphism of P is left A-linear, and its map
on the left top V must commute with the T_{ji} by
the right radical actions, read modulo the second
left radical layer. Its top map is therefore scalar
and the kernel of passing to the top is nilpotent
by the left radical filtration. This proves absolute
indecomposability and the graded assertion. The
module P is nonprojective by its Betti series,
as is A over R. Over the self-injective R the
syzygy equivalence in the stable category preserves
indecomposability. Minimal syzygies have no projective
summands, since the latter would split in the
ambient projective while lying in its radical.
This proves the assertions about stable maps.



## 5. The count over every field

First use one label of weight one and all resets of
weight one. Let S be the set of print times. For r
marks the vertices on return cycles are exactly the
ordered r-tuples of the following choices. A segment
of size ℓ+1, including its mark, uses ℓ∈S, one of
the ℓ configurations on the cycle of F_ℓ, and one
of the two colors. In fact a return cycle must visit
every segment periodically, and after r returns each
has undergone one update. Conversely these choices
give a permutation under the return map. The roots
of the words are at the current mark, so there is
no initial division by cyclic permutations. The
return rotates the list by one and applies to the
moved segment a permutation σ, consisting at each
size ℓ+1 of a single cycle of length 2ℓ since ℓ
is odd.

Let v_m count all such vertices of total size m,
and let a_m count the cycles of the return. The
preceding sections give

    ν_{q m} = a_m,           ν_n=0 if q does not divide n,
    F(z)=∑_{ℓ∈S} 2ℓ z^{ℓ+1},         ∑_{m≥1} v_m z^m = F(z)/(1−F(z)).  (4)

A cycle on r segments of lengths ℓ_i+1 has length
at most 2r lcm_i ℓ_i. This is exp(o(m)) uniformly.
Indeed for the distinct ℓ_i≤√m bound their product
by m^{√m}, and there are at most √m larger ones
since their sum is at most m. Thus a_m and v_m
have the same limsup of m-th roots, including
vanishing indices. When S is empty all are zero.
Otherwise F(ρ)=1 at a unique 0<ρ<1 by nonnegativity
and the coefficient 2ℓ at any print. This is the
radius for v_m by (4), since F is holomorphic in
the open disk and the denominator cannot vanish
at smaller modulus. By (3),

    κ = ρ^{−1/q} > 1.

For finite S this number is algebraic. For infinite
S it is transcendental. In fact if ρ were algebraic,
the equality F(ρ)=1 would contradict the norm
estimate in [the short-ring calculation, §6](2027-01-01-092302-undecidability-for-short-commutative-local-rings-and-cubic-jacobian-algebras.md#6-curvature).
To recall it, truncate at ℓ_j+1 and multiply the
positive error by b^{ℓ_j+1} for a positive integer b
with bρ integral over ℤ. This is a nonzero algebraic
integer. Each conjugate has size exp(O(ℓ_j)), but
the error in the given embedding has size at most
C b^{ℓ_j+1}(ℓ_{j+1}+1)ρ^{ℓ_{j+1}+1}.
The spacing ℓ_{j+1}/ℓ_j→∞ makes the norm tend
to zero. The polynomial coefficients 2ℓ do not
affect the argument.

In this all-field version there is a stronger series
test. The integer series in (1) is **not D-finite**
whenever S is nonempty. For infinite S the positive
finite radius is transcendental, whereas a D-finite
integer series of positive finite radius has a
singularity at an algebraic point of that modulus.
Indeed a rational-coefficient differential equation
permits continuation except at the finitely many
zeros of its leading coefficient, and a complex
equation on a rational series can be chosen over ℚ
by linear algebra on the coefficients of the equation.

For finite nonempty S, let d be the least common
multiple of the 2ℓ. Define

    F_a(z) = ∑_{ℓ∈S, 2ℓ | a} 2ℓ z^{ℓ+1}.

We show that the derivative of ∑ a_m z^m has
infinitely many poles in the open unit disk after
meromorphic continuation. Use the cyclic group
of order rd acting on r segments by the return.
Its number of orbits is the average number of
fixed points. This is an ordinary identity of
integers, independent of the field. For the j-th
power, 0≤j<rd, put h=gcd(r,j), p=r/h, a=j/h.
The permutation of the r positions has h cycles
of size p. Around each of them the state update
is σ^a since the number of crossings of the end
of the list is a. Thus the generating series of
the fixed points of that power is F_a(z^p)^h.
Sum first over h≥1 to obtain

    ∑_{m≥1} a_m z^m
      = −(1/d) ∑_{p≥1} (1/p) ∑_{0≤a<pd, gcd(a,p)=1}
                                  log(1−F_a(z^p)).                    (5)

This is an identity of formal series near zero.
After differentiation the tail over large p converges
normally on compact subsets of |z|<1, since the
polynomials F_a form a finite set with zero constant
term. Every pole of an individual logarithmic
derivative has negative real residue with the
displayed sign and positive weight, so no such
poles cancel. For primes p>d the choice a=d is
allowed, producing a pole at ρ^{1/p}. This proves
the assertion for the orbit series. The desired
series, up to its constant, is (1+z⁻¹) times that
series evaluated at z^q. If it were D-finite,
then multiplication by a rational function and
substitution z↦z^{1/q} would give a D-finite orbit
series. These closure properties follow by taking
the span of derivatives over the rational function
field and using the finite extension adjoining
z^{1/q}. This is impossible by the infinitely many
poles of its derivative. Hence rationality, algebraicity
and D-finiteness on this promised list are all
equivalent to having no prints.

Use one print per new member of a computably
enumerable set. The no-print condition is
Π⁰₁-complete and finite printing is Σ⁰₂-complete,
as in [the free-kernel proof, §6](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md#6-applications-over-the-fixed-d).
Here a list input is the index used to obtain its
module. The results on the promised families in
§1 now follow. In particular the positive-vanishing
test has its universal upper bound even on arbitrary
prime-field inputs by computing each individual
Ext group.


## 6. A single contributing mark

In characteristic zero use two labels of weight
1/2 each. First take all reset weights one. A
cycle with several marks cannot contribute a fixed
vector, since a whole return step on that sector
has just one permitted label choice and contributes
the factor 1/2. With one mark the label operator
has rank one as in §3. The data contributes a
single cycle of length 2ℓ when ℓ is a print,
since ℓ is odd and the color flips. The result is
exactly

    ν_n = 1 if n=q(ℓ+1) for a print ℓ, and zero otherwise.             (6)

This holds also over a positive-characteristic field
containing a transcendental ξ over its prime field.
Use the two weights ξ and 1−ξ. A cycle with several
marks has weight a product of positive total degree
in these two factors, which cannot equal one at ξ.

For the single rational line in characteristic zero,
dovetail all computably enumerable sets indexed
by j≥1. At each new report in row j print the
polynomial prescribing the reset weight

    β_ℓ = 1−(t−2^{−j})².

The finite-state calculation uses rational affine
entries, allowing the constant 1/2 in the elementary
transvections of the free-kernel note. Equivalently
the output track gives a product for the displayed
polynomial by repeated multiplications using 1/2.
The formula in §3 puts the label weights only on
the first mark step and evaluates the polynomial
through the separate finite-state updates on the
data. At t=2^{−i} all β_ℓ are rational numbers in
(0,1], and equality to one occurs exactly for i=j.
Thus multiple marks still have cycle product
strictly less than one. In the one-mark sector
the product on the data and color cycle is β_ℓ²,
so (6) holds just for the reports of row i. Every
integer-indexed specialization and the tests are
unchanged on extension of the characteristic-zero
field.

Now (3) gives the sparse alternatives of §1.
As in [the cyclic-pair proof, §7](2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md#7-vanishing-and-series-tests),
an infinite set of such reports gives a natural
boundary on the unit circle by the Fourier gap
argument, while finitely many give a polynomial.
This proves the decision bounds by the same index
problems as in §5. Coefficient equations and finite
rank computations give the upper bounds, using the
computable rational function field in ξ in the
positive-characteristic version.


## 7. The Hochschild actions

We include the argument for the module generation
condition since it distinguishes that condition from
generation of the full Yoneda algebra. Let Λ be
one of B,A,B⊗B,A⊗A. The graded center of its
Yoneda algebra of k is just k.

For B use the free algebra on two letters. For A
use the normal words of §2. Prepending or appending
u₀ or v₀ preserves the normal-word condition.
A homogeneous element commuting up to a sign with
u₀ can involve only powers of u₀, as follows by
comparing the two word expansions. A word occurring
on one side must start with u₀ on the other.
Removing that first u₀ and appending it to the end
gives another word in the support. Iteration forces
all letters to be u₀. Commuting up to sign also
with v₀ then excludes every positive power. For
a tensor square the Yoneda algebra is the graded
tensor product by tensoring resolutions and
comparison maps. Commuting with the first factor
and taking coefficients on the second leaves only
scalars in the first factor. The same for the
second gives the assertion.

For a positive-degree Hochschild class α of Λ,
the action on k is therefore zero. Indeed applying
a bimodule morphism Λ→Λ[i] by derived tensor with
modules gives a natural degree-i operation, commuting
with a shift by the usual graded sign. Applied to
the maps from k to its shifts it lies in the graded
center. A product of l such operations acts by zero
on any module of Loewy length at most l. To check
this, the first action factors through the shifted
radical of the module since its composite with
projection onto the shifted semisimple top vanishes
by naturality. Compose with the next actions and
use naturality at the radical inclusion, then
induct. Take l the Loewy length of Λ.

Consequently the positive ideal of HH^*(Λ) acts
nilpotently, with bounded exponent, on each Ext
module from one finite module to another. This alone
would not imply that a finitely generated Ext module
has finite total dimension, since the acting algebra
can have infinitely many generators. For our pairs
we show instead that the quotient by the positive
ideal is already infinite-dimensional whenever the
whole Ext module is.

In the ring of length nine let Q be any of the
two-layer bimodules in the cyclic-pair note. The
image of

    Ext^n_{B⊗B}(B,Q^*) → Ext^n_{B⊗B}(B,top Q^*)

has dimension ν_{n+1} in positive degrees, by
dualizing the inclusion of the degree-one coefficient
layer into Q in the Hochschild complex. Indeed the
cycles in that layer modulo boundaries there are
exactly the cokernel of the next square map.
Every product with a positive-degree operation
maps to zero on the top by naturality. Thus infinite
support of (3) gives infinitely many generators.

For A in this note the projection A→B and P→Q
gives split surjections HH_n(A,P)→HH_n(B,Q).
The maps are induced by applying the projections
to every factor, and the section uses B⊆A and
B⊗V⊆A⊗V. They are therefore isomorphisms by the
dimension equality (2). In particular the socle
of P, equal to s⊗V by left freeness and the right
action, maps to zero in HH_n(A,P) in every degree.
Every class of Ext_R^n(A,P^*) consequently comes
from Ext_R^n(A,rad P^*) by k-duality and the exact
sequence of the top. Applying any positive-degree
operation to such a lift gives a class coming from
the second radical layer by the same naturality.
Hence products by positive-degree operations are
in the image of

    Ext_R^n(A,rad² P^*) → Ext_R^n(A,P^*)

at the resulting degree n. This image has codimension
at least ν_{n+1}. Indeed the classes represented in
HH_n(B,Q) by the radical of Q give ν_{n+1} independent
classes in HH_n(A,P) from the radical of P, by the
section. They pair to zero with the displayed image
since rad² P^* annihilates rad P. This proves the
infinite-generator assertion. Finite total dimension
always suffices for finite generation.

For Ext_R^*(P,A^*) use the same criterion by dualizing
to Tor_R(P,A) and swapping the two tensor factors.
The operation on Tor inserts the Hochschild morphism
P⊗^L_R R⊗^L_R A → P⊗^L_R R[i]⊗^L_R A. Swapping the
factors replaces it by the corresponding operation
for the opposite algebra, reversing the two bimodule
actions and preserving positive degrees. Thus the
spaces tested modulo positive operations correspond
under these identifications.

Finally the HH^*(A)-action on HH^*(A,P^*) by splicing
is covered by the action of HH^*(R). For a morphism
α:A→A[i] of bimodules in the derived category, use
its exterior tensor product with the identity on
A^op to obtain a Hochschild class of R. Evaluation
on the diagonal A gives α, since the unchanged
factor gives the ordinary right action and the
remaining operation is tensoring over A with the
regular module A. Thus every splicing action used
here is included. The same argument applies to B.
This proves the stated module finite-generation
criteria. The ambient algebras themselves all
fail the support variety finite generation property
already because the action on the infinite-dimensional
Yoneda algebra of k factors through degree zero.
