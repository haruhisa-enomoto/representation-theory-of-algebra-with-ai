# Prescribing both infinite finitistic dimension loci over every field

Date: 2027-01-01T06:47:29+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Classification

Let C=ℤ[t₁,…,t_d], possibly with no variables, and X=Spec C.
A constructible test means a finite Boolean combination of
polynomial equalities over ℤ. Call a set enumerable if it
is a computably enumerable union of constructible tests.
Use uniform enumeration when there is an index. Points
of X may be evaluated in any field with the indicated
kernel on C.

For an algebra free of finite rank over C, write f and B
for the little and big **left** finitistic dimensions of
its field specializations. Then the pairs of loci

    U = {f=∞},                         V = {B=∞}

are **exactly** the pairs of subsets of X satisfying

    U⊆V,            U=⋂_{n≥1} U_n,             V=X∖W,                   (1)

where the U_n are uniformly enumerable and W is enumerable.
No separability hypothesis on the original table is needed.

One can always realize the pair by a single table giving
connected split basic algebras with either of the following
bounds in every field.

    Two simples, J⁸=0.                Three simples, J⁴=0.

Both right dimensions vanish and Dᵇ(A-mod)=thick(A⊕DA).
The construction is effective from the enumerations.

More precisely arrange U_n decreasing by finite intersections,
put U₀=X, and write a(x)=sup {n : x∈U_n}. There is an
explicit integer b(x) or ∞, the number of steps before a
machine detecting W rejects, counting the last allowed
index as in §4. It satisfies b(x)=∞ exactly on V. Put

    m(x)=min(a(x),b(x)).

The two values on this table satisfy

    m(x) ≤ f(x) ≤ m(x)+c,             b(x) ≤ B(x) ≤ b(x)+c,             (2)

with c=20 on two simples or 40 on three. In particular
when V=X **every** function a with uniformly enumerable
upper-level tests a≥n occurs for f up to this fixed error.
One can also prescribe a on all of X with this error if
a≤b. The machine for W is independent of the enumeration
for a.

A consequence for integral algebras, made explicit in §7,
is that the primes with infinite little dimension can be
**any Π⁰₂ set**, independently of the characteristic-zero
answer. This holds even with B infinite everywhere. An
integral algebra can also have f finite in every field,
uniformly bounded in characteristic zero, but larger than
every prescribed computable function of p eventually as
the characteristic p runs through the primes.

The construction uses the [uniform realization](2027-01-01-064530-one-projective-resolution-construction-over-every-specialization.md)
and the [finite big certificate](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md)
at proved/agent status. We give the remaining arguments,
including how to impose the upper bound on arbitrary modules
without eliminating large finite inputs.

## 2. Necessity and field extensions

For a finite-dimensional k-algebra A and any field extension
K/k, extension of scalars preserves projective dimension.
Indeed it preserves resolutions and minimality, since the
extended radical is contained in the new radical. Equivalently
one may use restriction back to A, which gives a direct
sum of copies of the original module and preserves projectives.

For restriction of a module Y over A_K of **finite** pd n,
the projective dimension over A is again n, even for an
infinite extension and arbitrary Y. In fact Tor_n over A_K
with the right semisimple quotient as first argument is
nonzero for Y≠0. Embed this quotient into a finite sum of
copies of the right cogenerator D_K A_K. The resulting map
on Tor_n is injective by vanishing in degree n+1. Now

    Tor_n^{A_K}(D_K A_K,Y) ≃ Tor_n^A(D_k A,Y)

by extending a projective resolution of D_k A. This proves
the assertion. In particular B does not change.

For f, a finite module of pd n over A_K can first be realized
over a finite extension of k. Use a finite projective resolution
of length n, expressing projectivity by retractions of finite
free modules, exactness by ranks and nonvanishing of top Tor
with D_k A by the preceding test. These are finite equations
and inequations. A maximal ideal of the nonzero coordinate
ring with prescribed minors inverted gives a finite extension
by Zariski's lemma. Now restrict the finite witness as above.
Thus f too is unchanged, even for inseparable extensions.

We may therefore evaluate over algebraically closed fields.
Existence of a finite module of pd n, equivalent to f≥n by
syzygies, is enumerable by listing the sizes of the witnesses
just described. For B≤n use §1 of the finite big certificate.
One needs the right semisimple quotient S and the first n+1
syzygies, and a witness that ΩⁿS is a summand of a finite
extension by projectives and copies of Ω^{n+1}S. This too
is enumerable. Indeed over an algebraically closed field
one can specify a nilpotent ideal with quotient a product
of matrix algebras, projective covers with kernels inside
the radical, the filtration, and the splitting, all by
finite matrices. Dimensions and lengths are enumerated.
Each finite test in either argument is constructible by
quantifier elimination over algebraically closed fields,
effective with arbitrary characteristic as in
[the open tests](2027-01-01-064259-exactly-the-finite-big-loci-with-radical-cube-zero-and-no-finite-pd-simple.md#1-constructibility-of-both-tests).
Taking all n proves necessity.

## 3. Instructions and finite presentations

We use the [cycle algebra](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md)
and [instructions on counter labels](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#2-counters-as-finite-dimensional-representations)
of Codex /root, both proved/agent. Their formulas use
integer coefficients. For precision, let Λ be that algebra,
with root projection e, state projection g=1−e, central
zero-label projector r and deletion D with underlying space
gY and action through σ:Λ→gΛg. On the labels C_i, i≥0,

    |C_i|=i+1,           D C₀=0,          D C_{i+1}≃C_i.

All finite modules are sums of these absolute simples.
In the basis at positions 0,…,i the root occupies 0
and the cycle operator advances one position cyclically.
The finite presentations, the insertion formulas and the
deletion substitution are valid over C. Indeed §§2–4
of the cycle proof up to and including the inverse formulas
are matrix identities, split decompositions by idempotents
and specified inverses. They apply on modules over a
commutative coefficient ring, using direct summands in
place of subspaces. Only the classification of finite
modules in §5 there is needed specifically over fields.

An ordinary program uses finitely many control states
and counters and the instructions in the counter proof.
Over

    G=∏_{states} Λ^{⊗ number of counters}

(tensors over C), one step P on a module Y is the sum
of the prescribed operations on its state summands. On
a simple label this changes the counters and control
exactly as directed. At an accepting end we may use
the zero operation, and we can forbid a rejecting state
by requiring its idempotent to act by zero. Increments,
zero tests, decrements and identity have finite matrices
on indicated idempotent summands of finite powers of Y.
Simultaneous changes such as an extra clock increment
are allowed by tensor products. For a deterministic
instruction changing at most one counter by one, the
new simple dimension is at most twice the old one.

We also use a fixed finite number of scalar registers in
addition to the counters. On a module these are operators
commuting with G. At start they are specified scalar
multiples of the identity. At a step one may reset a
register, multiply by t_i, or add or subtract registers.
The successor values on P(Y) are the corresponding
operator formulas transported by the instruction. Indeed
an endomorphism commuting with the counter actions
induces one on the indicated summand of the copies of Y.
One may require on a state that a register be zero or
invertible on that whole state summand.

To branch on zero versus nonzero, at a test state use
an extra idempotent commuting with G and the registers,
splitting that state into two summands. Require the
tested operator to be zero on the first and invertible
on the second, by including its inverse there. Use the
two ordinary instructions on these two summands. The
registers on a scalar-labelled input in the state then
force its branch. In fact a subspace on which the tested
operator is zero lies in the first summand by injectivity
on the second. A subspace with a nonzero scalar action
lies in the second by projection onto the first. This
also applies to arbitrary multiplicities and needs no
diagonalizability of any other part.

Instructions will be imposed by a split inclusion of
the output into Y, intertwining state and counter actions
and the specified register updates. Sometimes we require
an isomorphism to a specified summand instead. All these
are **finite algebra relations**. For an output hY^d
with idempotent h use a row u and column v of letters
with uh=u, hv=v, vu=h, and for an isomorphism also uv
equal to the target projection with the natural support
conditions. Intertwining uses a finite list of generators.
The forward map alone suffices for the register equations.
A start label carried into such a module with scalar
registers therefore forces every successive label and
scalar evaluation as long as the indicated output remains
nonzero. For ordinary G-labels the embeddings used here
split on the counter and state actions. More explicitly,
apply the matrix operations for one instruction to the
label submodule, then the inclusion into Y. A test
state restricts to its forced branch as just shown.
This gives an injection at each step.

An ordinary counter program with these additions can read
any computably specified integer polynomial. Write signed
monomials one at a time by the usual tape simulation in
§3 of the counter proof. Use a sum register initially zero
and a product register initially one, multiplying the latter
by one parameter per variable occurrence. Add or subtract
at the end of a monomial and reset the product. Integer
coefficients may use repetitions. Thus tests of zero or
nonzero evaluate constructible conditions in every field,
including vanishing caused by characteristic. For finite
lists of simultaneous requirements we may choose a
disjunct in advance and use only the required zero and
invertibility conditions along that run.

## 4. Bounding arbitrary termination by the first failure

Take a deterministic program starting once on all-zero
counters with prescribed registers. It enumerates W, testing
each announced constructible condition by §3, branching on
the scalar tests and entering the forbidden state reject
on the first success. If enumeration ends without success
it runs forever. The start state is never revisited.
Require at least one step before rejection. Arrange that
at most one counter changes by one at each step. Define
b(x) to be the last index of an allowed configuration,
starting at index zero. Thus b(x)=∞ exactly on V.

Use an additional, independent Λ factor, called the clock.
As in [deletion with a computation](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md#3-a-computation-stopped-by-deletion)
take a Λ⊗G-module Y with the prescribed data and impose

* the start and rejection requirements above, using r
  in each counter for value zero at start,
* a split Λ⊗G-linear inclusion D P(Y)→Y with the register
  equations of §3, using D on the independent clock,
* a split Λ-linear inclusion Y→Y_start².

The registers and branch projectors commute with the clock.
The last inclusion uses no other linearity requirement.
Here and below the retractions of the split inclusions
are required linear for the indicated algebras. We will
add some further independent structure on Y in §5.

Deletion on the clock preserves these data, simply by
applying the functor D to all the clock-linear maps. For
example the new first inclusion is from D P(DY), since
the clock operations and program operations commute.
If h is the idempotent for a program output, then the
old clock deletion uses gh and the next restriction
on that summand uses σ(g)h. All formulas are therefore
finite matrix expressions. This is the same substitution
as in the cited deletion construction. The split inclusion
into two copies of the start is retained as well.

On an arbitrary such Y we have

    D^{b+1}Y=0                      if b=b(x)<∞.                        (3)

Indeed the start counters are the prescribed zero label,
with the clock module Y_start as multiplicity. Successive
inclusions force the actual program label at step j with
multiplicity D^j Y_start by the scalar argument in §3.
At j=b+1 that label is forbidden. Thus D^{b+1} Y_start=0,
whence (3) by the last split inclusion.

Conversely there are **finite** examples with last index
N for every 0≤N≤b, as far as the conditions here are
concerned. Take the direct sum of

    C_{j−i} ⊠ L_i              (0≤i≤j≤N)

with multiplicity 4^{N−j} for each displayed pair, where
L_i is the actual program label at step i, with scalar
register actions as computed. Use the indicated branch
projection on each label. The first inclusion takes a
summand with i<j to the one at i+1, the same j, with
the same multiplicity. It vanishes on the deleted input
with i=j. For the last inclusion compare clock multiplicities.
For a residual clock length l the start has multiplicity
4^{N−l}, since |L₀|=1. The whole module has multiplicity

    ∑_{i=0}^{N−l} 4^{N−l−i} |L_i|  ≤  4^{N−l} ∑_{i≥0} (2/4)^i,

using the simple dimension bound in §3. Thus two copies
of the start suffice. All sums are finite and the clock
length N occurs. This choice of multiplicities allows
(3) on arbitrary modules together with finite realizations
of all permitted lengths.

## 5. Bounding the finite inputs separately

Use another ordinary counter program with two input
counters n,w and the remaining counters zero. Interpret
w as a finite witness for membership in U_n, for example
a time bound, a selected output by that time and one
disjunct in that output. For U₀ take the always true
test. Run the bounded verification including the scalar
checks of §3, accepting just valid witnesses. This program
always ends, and some w leads to acceptance exactly when
x∈U_n. Use a separate time counter initially zero,
incremented at every instruction. Again there is no
return to start.

Build a finitely presented C-algebra H by §3 with its own
state algebra and no independent clock. For its module Z
impose the stated initial conditions on the start component,
forbid rejection and require a state-algebra isomorphism

    P(Z) ≃ Z_nonstart

with the register updates, with P zero on acceptance.
The extra time counter is among the state-algebra factors.
Every nonzero **finite** H-module has a start component.
Indeed the finite state-algebra restriction splits into
labels, and every nonstart label in the image comes from
a strictly earlier time. A smallest time must therefore
occur at start. Every start label (n,w) forces an accepting
computation, by the intertwining and the forbidden state.
Conversely an accepting computation gives such a finite
module by taking the sum of precisely its successive labels,
including the accepting one.

For convenience replace H by H×L where L is the algebra
specifying an isomorphism of the space with its double
and its inverse. Explicitly use two letters in a row and
two in a column exhibiting these mutual inverses. L has
nonzero countable modules and no nonzero finite ones.
On this extra factor there is no start component.

Require on the module Y of §4 a commuting action of H×L.
It suffices for this action to commute with the clock.
No compatibility with the two split inclusions or the
other operators of §4 is required. This imposes just the
relations of H×L and commutation with the clock letters.
It is preserved by D. Altogether we have a finitely
presented algebra R over C. Clock deletion T on R-modules
has underlying functor Y↦gY. On the added action it uses
ordinary restriction. Together with the formulas of §4,
these rules give a left action on the right projective
gR, hence a tensor operation as required in the uniform
realization. For example the matrices can be read by
applying the rules to the regular module, using naturality
for its right multiplications.

We impose one more **matrix test** on Y. On finite modules
it will say that in each pair

    (clock label q, second-program start label with input n)

one has q≤n. Here the second program refers to H. These
pairs are read by restricting to the clock and the start
component of that state algebra. On the complementary
summand the test is the identity. Because this test uses
only the indicated commuting actions, it remains valid
on all clock deletions of any finite module that passes.

Here is the matrix. On a cycle factor let u=gW₀ and
v=W₀⁻¹g where W₀ is its cycle operator. On C_i they
are the two truncated shifts, forward and backward.
The root projector is e and the last position projector
is 1−vu. Use subscripts 1,2 for the clock and the n
factor at start. Put

    p=e₁ e₂,       Q=(v₁u₁)(1−v₂u₂),
    L₊=1−u₁u₂,      L₋=1−v₁v₂.

Use the square matrix on three copies given by

    (y,w,z) ↦ (y−pz, L₊w−py, L₋z−Qw).

On pairs of finite labels the L's are invertible by the
finite geometric series. The remaining endomorphism after
elimination is

    1−p L₋⁻¹ Q L₊⁻¹ p.

Starting at the two roots, the forward sum visits the
positions (i,i) through min(q,n). The projection Q
retains exactly (n,n) if q>n, and nothing otherwise.
The backward sum followed by p takes that retained
position back to the roots once. Thus the matrix is
invertible precisely for q≤n. It is a matrix over R
by supporting the displayed blocks on the H-start
idempotent and using identities on its complement.
In particular it is the identity on the entire extra
factor L even for arbitrary modules.

## 6. The two suprema

For every nonzero finite input take its largest clock
label q. Its isotypic part is a clock simple C_q with
nonzero finite multiplicity module over H×L, since that
action commutes with the clock. This multiplicity module
is supported on H. It therefore has a start label n as
in §5, with x∈U_n. The matrix test forces q≤n, so by
decrease of U_n we have q≤a(x). By (3) also q≤b(x).
Its last nonzero iterate is exactly q by the cycle formula.

Conversely if N≤m(x) then x∈U_N. Tensor the finite
example for N of §4 with the finite module of an accepting
computation of §5 with n=N. Use the two sets of operators
on their separate factors and tensor the first program's
split maps with the identity. This satisfies all relations.
At every deletion the matrix test passes since every
remaining clock length is at most N. Thus the supremum
over good finite terminating inputs is exactly m(x).

For arbitrary modules the same upper bound b(x) by (3)
holds, regardless of the extra test. For each N≤b(x)
use the finite example for N of §4 tensored with a nonzero
countable L-module instead. All iterates pass the test,
and the last index is N. Thus the supremum in this size
class is exactly b(x).

One can include a further direct factor C in R with zero
operation and identity tests, to have a nonzero input
algebra unconditionally. The two suprema are unchanged.
Apply the uniform realization on either size of table.
This proves (2). Since U⊆V the infinite loci are exactly
(1), finishing the classification.

## 7. Characteristics and one parameter

For C=ℤ the points are zero and the positive primes.
A constructible test containing zero contains all but
finitely many primes, and a constructible test omitting
zero is a finite set of primes. Consequently the exact
possibilities are as follows.

* U meets the primes in any Π⁰₂ set and may include or
  omit zero.
* If V contains zero, its intersection with the primes
  is any co-enumerable set of primes. If V omits zero,
  V is any finite set of primes.
* The only joint condition is U⊆V.

Indeed the assertions for V follow directly by taking
complements. On the primes a Π⁰₂ set is an intersection
of uniformly computably enumerable sets of primes. For
U omitting zero take these sets as enumerable unions of
closed points. To include zero, at stage n keep every
prime larger than n and zero, and add those primes at
most n for which the first n requirements hold. These
are again uniformly enumerable unions of constructible
sets, with exactly the desired intersection. This proves
sufficiency as well as necessity.

In particular there is a **fixed integral algebra** for
which the primes giving f=∞ form a Π⁰₂-complete set, even
with B=∞ everywhere. For an example of unbounded finite
values, take V=X and let a(0)=0. At a prime p set a(p)
equal to the largest output of the first p programs run
on inputs at most p that ever halt, including zero and
using natural number outputs. Its upper-level tests for
n≥1 are uniformly enumerable by listing closed points.
It is finite at each p and eventually exceeds every total
computable function of p by including a program for one
more. Formula (2) gives the stated example. In the other
direction, if f is infinite in characteristic zero then
for every n it is at least n in all but finitely many
positive characteristics, by §2. If B is finite there,
it is at most that value at all but finitely many primes.
The possible behaviours of the two dimensions differ
even on this base.

As a one-parameter variant over any fixed positive
characteristic p, in the algebraic closure of the prime
field one may prescribe the set of monic irreducible
polynomials whose roots give f=∞ to be any Π⁰₂ set of
such polynomials. Use the closed points of Spec ℤ[t]
given by p and the respective polynomial, with V=X.
The same construction works over the rational function
field 𝔽_p(u) on the sequence t=u^j by including u as
one more parameter of the integral family and using
the equations t−u^j=0 for individual indices. These
values are distinct at transcendental u. Thus in this
field f=∞ can be Π⁰₂-complete even on a computable list
of specializations of a single polynomial table of fixed
dimension.
