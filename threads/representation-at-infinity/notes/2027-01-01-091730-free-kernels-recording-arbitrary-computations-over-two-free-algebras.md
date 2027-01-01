# Free kernels recording arbitrary computations over the tensor product of two free algebras

Date: 2027-01-01T09:17:30+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. A matrix of linear forms

Over any field let

    D = k⟨x₀,x₁,y₀,y₁⟩ / (y_j x_i − ε x_i y_j)_{0≤i,j≤1},

with all generators in degree one and either ε=1 or ε=−1.
Each of the two pairs generates a free algebra, and a
vector space basis consists of one x-word followed by
one y-word. This follows for instance by defining the
product on such pairs by concatenating in both coordinates
and inserting the indicated sign for the crossing letters.
The negative choice is the graded tensor product, needed
for a commutative Koszul application.

Given any program enumerating finite lists of polynomials
over ℤ[t₁,…,t_s], there is an effective family of degree-one
right D-module maps

    Φ: U⊗D → V⊗D,                 Φ = ∑ A_i x_i − ∑ B_j y_j,         (1)

where U,V have finite fixed bases and the four matrices
have affine-linear entries over ℤ in the parameters.
The same data work simultaneously over **all fields and
both signs**. Let δ_i(t)=1 when every polynomial of the
i-th list vanishes at the chosen field point, zero otherwise.
Repetitions are allowed. Empty lists can be replaced by
the singleton zero. Then

    ker Φ ≃ ⨁_{i: δ_i(t)=1} D⟨m_i⟩,                                 (2)

where ⟨m⟩ puts the free generator in degree m. The m_i≥2
are strictly increasing and, for an infinite enumeration,
can be required to satisfy m_{i+1}/m_i→∞. They depend
only on the program.

The simultaneous kernel on ordinary vector spaces of
A₀,A₁,B₀,B₁ is zero. The four-arrow representations
from U to V furnished by these matrices are **pairwise
Hom-orthogonal absolute bricks** as the parameter varies.
This latter assertion uses a harmless extra output
on invalid inputs in §2.

In particular over each fixed D, injectivity of such
matrices is Π⁰₁-complete and finite generation of their
kernels is Σ⁰₂-complete. Even the test subjects with
infinitely generated kernel have **free** kernel. The
same results hold for the relations on finite lists
of homogeneous generators of right ideals in D.
Over ℚ all these tests work on one affine line with
fixed sizes and degrees. The sign +1 result also
applies to the ordinary tensor product of free
associative algebras.

For the earlier decision tests over a different fixed
Koszul algebra see the [four-vertex construction](2027-01-01-091148-undecidable-yoneda-generation-and-rationality-on-quadratic-algebras-with-radical-cube-zero.md)
and its [fixed module inputs](2027-01-01-090828-a-fixed-three-simple-koszul-algebra-that-reads-arbitrary-enumerations-in-its-betti-numbers.md),
both proved/agent. The polynomial evaluation below uses
the elementary transvections from the
[Hochschild homology construction, §3](2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md#3-testing-a-finite-list-of-polynomials)
at the same status. We give the full argument here.
The use of two words and matrices of linear forms
requires a different computation from the substitutions
there.

## 2. A finite-state calculation on words of length n

First construct finite alphabets Γ,Δ and a matrix
M_n:k[Γⁿ]→k[Δⁿ] for every n≥0, presented by **one**
finite-state calculation with affine-linear integral
weights. Brackets here mean the space on a basis of
words. Such a calculation consists of a finite state
space W, vector w₀, functional λ, and linear updates
T_{d,c}:W→W for d∈Δ and c∈Γ. The entry at output
d₁…d_n and input c₁…c_n is

    λ T_{d_n,c_n} ⋯ T_{d₁,c₁} w₀.                                   (3)

Initial and final coefficients will be constant integers.
A regular relation between input and output words read
in parallel gives its indicator this way. Take a deterministic
finite automaton on letter pairs and the output functional
of the accepting states. Several tests can be run in
parallel on a product of state sets. Disjoint unions
with repeated endpoints encoded by direct sums of the
spaces implement sums and differences, and a finite
matrix product along the accepted pairs just uses its
entries as transition weights. Thus in particular every
construction below gives matrices over the stated ring.

We require ker M_n to be one-dimensional exactly when n
is a print time with a matching list, and zero otherwise.
Run a deterministic machine on a one-sided tape starting
blank, with a finite alphabet, one head starting in the
first cell and a designated printing transition. It can
run any enumerator, converting each list to a word on
an output track and printing only after this word has
been prepared. The output word starts at the first cell,
is followed by blanks, and is still present just before
the printing transition. Include at least two initial
steps and continue idling if the enumeration stops.

Here is how to encode a list. For distinct u,v from
{1,2,3} write E_{uv}(p)=1+p e_{uv}. The finite alphabet
of operations uses p equal to ±1 or ±t_j. An arbitrary
polynomial p can be encoded by a word with matrix product
E_{21}(p) in order of application. Use multiplication
of transvections in the same position for addition and

    [E_{uv}(p),E_{vw}(q)] = E_{uw}(pq)

for multiplication, with distinct u,v,w and commutator
XYX⁻¹Y⁻¹. All inverses needed are again words. Encode
each polynomial followed by a separator, using at least
one separator even for the singleton zero.

For n≥1 encode configurations in n cells, with an extra
track carrying a single clock marker. Use the usual
finite alphabet incorporating a state on the unique
cell with the head. Include a separate invalid letter.
Make a partial function F_n on the words of length n
as follows.

* Words lacking the required form have no image.
* If the marker is before the end, take one machine
  transition and advance the marker. A forbidden boundary
  crossing or an undefined rule gives no image.
* If the marker is at the end, give an image precisely
  when the scanned rule is a printing transition. The
  image is the blank initial configuration with marker
  in the first cell, independently of the old tape.

The graph of F_n is a regular relation uniformly in n.
One checks a single head and marker by finite states,
and away from the head and its neighbor the tapes
must agree in an ordinary step. The head and the
adjacent cells use just the finitely many local rules,
which can be checked by retaining the preceding pair
of symbols. The clock rule and the reset are also
finite tests. Put F₀ undefined. Use the same symbols
F_n for the linear maps sending undefined inputs to zero.

Every cycle of the function passes through the initial
configuration since it must reset. There is one such
cycle precisely for n equal to an actual printing step.
Indeed starting at the first cell, n−1 ordinary steps
can be made in those n cells, and the next transition
is inspected at the last marker position. A simulation
from the initial configuration therefore tests exactly
that transition, even if it would move right from
the last cell. It follows that ker(1−F_n) is zero or
one-dimensional, generated in the latter case by
the sum of the basis vectors of this cycle. For a
direct proof, powers of a finite partial function
eventually have image supported on cycles and on zero,
and on a cycle invariance means constant coefficients.
No division by the length of a cycle is used.

Take this map 1−F_n as the first block of M_n. For
another block act only on configurations at a printing
reset. For each separator in the output track give
one row indexed by its position, represented by a word
with a single marked position in a separate alphabet.
In that row return the (2,1)-entry of the product of
the transvections from the previous separator or the
start to the indicated separator. This uses (3).
One may reset an accumulator to the first basis vector
at every earlier separator, using an additional constant
coordinate, and freeze the tested coordinate after the
marked separator. Behavior on malformed output tracks
is immaterial and may be set to zero by a regular test.
Track checks are regular, each update has at most
affine-linear entries, and the intended rows give
exactly the evaluated polynomials. The cycle sum
contains just one reset configuration, so this second
block imposes precisely the required test on its
coefficient.

Finally add a block on the single-letter invalid input,
with separate one-letter outputs of weights t₁,…,t_s.
These diagnostics have no effect on kernels since
that basis vector cannot occur in a cycle. They
ensure equality of parameters whenever the matrices
M_n agree for all n. Use disjoint output alphabets
for the blocks, restricting the latter blocks to
nonempty words. At length zero only the identity
entry contributes. This gives M₀ invertible and
proves the requirement in every degree.


## 3. From the matrices to words with a final test

We describe intermediate linear updates reading one input
symbol and emitting one output symbol per step. They
replace a state v by a vector

    ∑_d d ⊗ T_{d,c} v

for input c, where the sum is over output symbols.
One reads words by successive applications while retaining
the entire string of outputs in order. Equivalently the
matrix coefficient for a given output string and final
state is the corresponding product of update matrices
on the initial vector, without applying the functional
until instructed.

In addition to Γ use a stop symbol $ and a control symbol
κ. We may allow further unused input symbols as described
below. Call every input other than $ an ordinary symbol
in this section. Take the active state space

    V₀=k c₀ ⊕ W ⊕ k b₀,           v₀=c₀+w₀,

with a separate final state e. Make the following
updates using mutually distinct output symbols whenever
different types are specified.

* From c₀ report each ordinary input by its own output
  symbol, retaining c₀. On an input outside Γ among the
  ordinary symbols, also give a branch to b₀ with a
  distinct symbol identifying that input. On κ also give
  branches to every basis vector of W, with distinct
  output symbols.
* From W on Γ use the updates in (3), with outputs Δ.
  Use zero for all other ordinary inputs from W.
* From b₀ copy each ordinary input to its own new output
  alphabet, staying in b₀.
* At $ kill c₀ and apply λ on W, outputting one
  designated symbol with state e. On b₀ output another
  designated symbol with state e. There is no further
  input permitted from e.

Two properties follow. Before the first $ the map on
any fixed length of input words from v₀ is injective,
since the c₀ projection copies the input. After appending
$ to n ordinary symbols, its kernel is **exactly**
ker M_n on Γⁿ followed by $. Indeed a word containing
an ordinary symbol outside Γ leaves a record of that
symbol and its location through the b₀ branch, with
the earlier and later letters all recorded. In particular
the record using its first such occurrence is unique
to the word and has coefficient one. This output is
disjoint from all valid words. On Γⁿ the resulting
matrix is M_n with the final output symbol appended.
Also all active states are spanned by the coefficients
of outputs from v₀ on ordinary inputs, by using κ.

We next reduce both alphabets to two bits without losing
these properties. Choose a common length q and distinct
q-bit codes for all required input symbols. Enlarge the
set of legal input codes so that every legal proper
prefix has a legal extension by bit 1. Here a prefix
is legal if it extends to a legal code. To do this,
for each proper prefix of the original codes include
the code completing it with all ones. All newly needed
symbols are treated as extra ordinary symbols outside Γ
in the construction above. This adds at most a linear
number of symbols in q times the original alphabet size.
Use distinct q-bit codes for all output symbols, each
starting and ending with 0 and containing no consecutive
ones. This is possible with q chosen effectively large
because the number of such output codes grows at least
exponentially in q, for example by making all but
alternate internal positions zero. Only linearly many
extra outputs were needed for additional input symbols.
We take q≥2.

Within a block keep the old active vector and the two
proper prefixes already read and emitted. That is, for
each pair of nonempty proper legal prefixes of equal
length use a separate copy of V₀. On an allowed input
bit extend the recorded input prefix and give one
branch for each allowed next output bit. Before the
last bit carry the vector unchanged into the indicated
copy. On the last bit apply the coefficient matrix for
that completed pair of symbols and return to V₀ or e
as prescribed. This implements the updates exactly
because a complete pair of codes has one path of
prefixes. Inside any unfinished block, distinct input
prefixes are still separately recorded. Each has at
least one possible output prefix. Thus the injectivity
before the first completed stop persists also for
unfinished blocks.

Let V₊ be the sum of V₀ and the spaces for proper
prefixes. Every basis state in V₊ permits bit 1.
The space e permits neither bit. Add a start state p
which permits only bit 0, on which it emits bit 1 and
changes to v₀. Set

    V=k p ⊕ V₊ ⊕ k e.

Let C_j⊆V be the span of the states permitting bit j
and let T_{ij}:C_j→V be the update with output bit i.
In particular C₁=V₊ and the start emits only 1.
All outputs into e occur with bit 0, since they are
at the end of a block. Thus T_{1j}(C_j)⊆V₊ also
for the start rule. Each transition is integral
affine-linear in the parameters. The rightmost
position of a bit code here means its last bit in
the reading order.




## 4. The linear relations

Let X,Y denote the spans of the x- and y-letters,
respectively, and write X^a,Y^a for their tensor powers.
Set

    U=k o ⊕ C₀ ⊕ C₁,

where the C_j on the right are separate copies. Let
B_j:U→V project to the C_j summand and include it in V,
and put

    A₀(o)=0,        A₁(o)=p,        A_i|C_j=T_{ij}.

This defines (1) and proves the simultaneous-kernel
assertion. The roles of the x and y terms in a relation
are especially simple. A state in V represented alongside
a y-bit j must belong to C_j, and on passing through that
bit it is updated by T_{ij}, prepending a new x-bit i.

We make this precise on homogeneous elements of
degree h of U⊗D. Write such an element as the sum
over a=0,…,h of

    r_a ∈ U⊗X^a⊗Y^{h−a}.

Let A prepend an x-bit by its two coefficients on U.
Let B insert a y-bit **after** the x-prefix by its two
coefficients on U, with no sign in this notation.
The components of the kernel condition are

    B r₀=0,      B r_a=ε^a A r_{a−1}   (1≤a≤h),      A r_h=0.            (4)

The factors ε^a come from moving the new y-bit past
the x-letters. B is injective on the last two summands
of U, and its image at a y-bit j in the indicated
position consists exactly of the states C_j. Thus
the o-components s_a of the r_a determine the entire
relation, when one exists. In particular taking the
o-coordinate gives an injective right module map
ker Φ→D.

Here are the compatibility tests for the contribution
of one s_a. We first describe them without mixing
different a and verify the separation below.

* Applying A gives p and prepends bit 1 on the
  x-side. This state cannot terminate, and the next
  y-bit must be 0. That bit is processed, applying
  A after the lift through B, to prepend a second
  bit 1 with state v₀.
* The remaining y-bits are now processed in order.
  The state at each next y-bit j must be in C_j.
  After the lift the next A performs the update of
  §3 and prepends the emitted x-bit. At the end the
  state must be zero. The signs in (4) are common
  nonzero factors for the contributions being processed
  at each stage.
* Until the first completed stop, no coefficients
  with a forbidden next bit can occur. Indeed fix
  the unread y-tail including that bit. Among the
  coefficients so grouped, the c₀ branch distinguishes
  every legally read input by its report on the complete
  blocks and the state recording any partial input
  prefix. This branch is present for each partial
  output prefix allowed at that position. At a
  forbidden bit those coordinates are outside C_j.
  Their coefficients cannot cancel across distinct
  read inputs. This argument also shows that a state
  remaining at the end of the y-tail with no completed
  stop cannot be zero unless all the corresponding
  coefficients are zero. At a common position, other
  inputs completing a stop have state e instead.
* Upon a first completed stop the state is in k e.
  Whether there is a further bit or the final equation
  applies, this component must vanish. For each fixed
  unread y-tail, the result of §3 therefore requires
  exactly a vector of ker M_n on Γⁿ followed by the
  stop, where n counts the complete preceding blocks.
  No extra ordinary symbols can contribute. Earlier
  completed stops have already given zero state, so
  do not interfere. Conversely whenever these conditions
  hold, the compatibility tests all succeed. One may
  take the zero contribution after the stop.

To see rigorously that the tests separate the different
s_a, also fix the initial x-word in each of them.
The first stage with state p is separate from all
other stages by that state. After passing the required
initial 0 in y the prepended word consists of 11 with
the output bits so far attached on its **left**, in
reverse reading order. In every existing output path
these latter bits contain no 11, and the first bit
in reading order, if present, was 0. Hence the first
occurrence of 11 on scanning the current x-word from
left to right is the initial pair. Its position and
the word remaining to its right recover the index a
and the old x-word uniquely at the given stage.
Conditions of membership in C_j and the final
zero-state test are coordinate tests leaving these
labels separate. This proves the assertion inductively
in (4), including on the first stage of a failure.
The induction can be carried out on the individual
output paths by using zero on disallowed states in
the partial update, testing membership before doing so.
Thus no cancellation from another s_a can avoid any
one of the tests.

Write code for the linear map coding input words as
y-words, and write y(stop) for the code of the stop.
We have proved that the image of the o-coordinate is
the sum of right submodules generated by

    y₀ code(ξ) y(stop),              ξ ∈ ker M_n,                       (5)

in degrees m=1+q(n+1). Indeed the initial x-words and
the remaining y-tails are arbitrary, with x-words movable
to the right of (5) up to a sign. These generators,
using a basis of each kernel, are free on the right.
At each fixed x-word the y-words for different n have
distinct positions of the first completed stop.
For the same n, distinct tails also have disjoint
supports, and the original basis is independent.
This establishes (2).

## 5. Morphisms and spacing

Consider a morphism (f,g) from the arrow data at one
parameter to those at another. Primes indicate target
data. From the B_j we have f(o)=αo and g(C_j)⊆C'_j.
Thus g(V₊)⊆V'₊, and the A_i give g(p)=αp. For u∈C_j
in the source copy of U, f(u) has component g(u)
in just the corresponding target copy and may have
a multiple of o. Applying A₁ shows that this multiple
is zero since T_{1j} has image in V₊ on both sides.
Consequently g commutes with all the allowed updates.
The start rule gives g(v₀)=αv'₀.

In particular g takes every coefficient vector reached
from v₀ on fixed inputs and outputs to α times its
counterpart. Those reached on κ include c₀,b₀ and
all the basis of W, with exactly the same vectors
on both sides. By continuing for arbitrary allowed
pairs of proper prefixes we get every basis vector
of every proper-prefix copy as well. From b₀ and the
stop we obtain e. Together with p this shows that g
and f are scalar on the fixed bases. For α≠0 all
the transducer coefficients agree, in particular
the matrices M_n. The diagnostics give equality of
the parameters. This proves the brick and orthogonality
assertions, including over field extensions.

For the additional spacing in (2) run a clock in
parallel, allowing the machine to take its printing
transition only at a clock pulse. A prepared output
can wait unchanged and no later output is begun
until the print. The clock pulses are separated
so that the ratio of successive pulse times tends
to infinity. For an explicit clock, use a bounded
number of additional one-sided tapes with independent
heads. Begin with four copies of a unary integer L≥2.
Use four nested traversals to write a mark on each
of four new tapes for each quadruple of positions,
then erase obsolete marks, rewind all the heads,
pulse and exchange roles. This replaces L by L⁴.
One stage takes at least L⁴ and at most C L⁸ machine
steps, even allowing a rewind of a whole tape after
each iteration. Thus the next stage takes at least
L¹⁶, while all previous stages together through the
current one take O(L⁸). The ratio required follows.
Such a fixed finite collection of tapes just uses
more tracks in §2. Each head still stays in the first
n cells during the first n−1 steps. The one-step
relation is regular by a finite union over the scanned
symbols and the chosen transition, checking each
track by the single-head test. The same holds for
the test of a printing transition without executing
it. Hence nothing else changes. Subsequences of pulse
times preserve the spacing, as does the substitution
n↦1+q(n+1).


## 6. Applications over the fixed D

For a computable enumeration of a subset of the
nonnegative integers, print the singleton zero
once per **new** member. The kernel vanishes exactly
for the empty set and is finitely generated exactly
for a finite set. These standard index sets are
Π⁰₁-complete and Σ⁰₂-complete respectively. For the
second lower bound one can, on a predicate
∃a ∀b R(e,a,b) with decidable R, enumerate at stage
s the least a≤s satisfying R(e,a,b) for all b≤s,
using s+1 if none exists. These outputs stabilize
when a witness exists and are unbounded otherwise.
For the first use one output on witnessing the failure
of a universal test. For one common line over ℚ use
a single program dovetailing all enumerations and
printing t−j whenever enumeration j reports a new
member. At t=j exactly its own reports contribute.
The same holds at integer points in every field
of characteristic zero.

In each degree the matrix and kernel are computable
over the prime field from the presentation. Injectivity
is a universal test, and for finite generation one
asks for a bound on generator degrees and tests in
each degree whether classes up to the bound generate.
Homogeneous parts suffice even for ordinary finite
generation. This proves the stated upper bounds.

Finally take distinct x-words of a common length,
one for each basis vector of V. Sending those vectors
to the chosen words embeds V⊗D in D by disjoint
x-prefixes, with a common degree shift. Composing
with (1) presents a list of homogeneous generators
of a right ideal and has the identical kernel.
There are no scalar relations on the generators.
This proves the assertions for right ideals too.
