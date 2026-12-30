# One counter instruction per syzygy and undecidable projective dimension over a fixed algebra

Date: 2026-12-24T14:09:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is an application of [the category of cycles](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md).
Insertion, deletion and testing whether the origin has been
reached are exact tensor operations. They can therefore be
combined into arbitrary counter programs. In particular we can
require the running time itself to occur as a **finite projective
dimension**, up to a constant, on specified modules. Neither
a search for other modules nor a parameter in the algebra is
needed.

## 1. Consequences

Over every field k there is a **fixed** connected split basic
algebra A, given by a prime-field table, such that finiteness
of the projective dimension on input finite left A-modules is
undecidable. One has the following additional properties.

* A can have just **two simple modules and radical eighth power
  zero**. With three simples and radical fifth power zero the
  test modules can be taken to be pairwise Hom-orthogonal
  bricks. In either case the test modules are absolutely
  indecomposable and have zero first self-extension in the
  three-simple case. In both cases the right little and big
  finitistic dimensions vanish and Dᵇ(A-mod)=thick(A⊕DA).
* Over the prime field the decision problem is Σ⁰₁-complete,
  already on a computable sequence M_j, j≥1. Scalar extension
  to any fixed k preserves all the answers. The sizes of M_j
  are bounded above and below by fixed positive multiples of
  j+1.
* There is no computable bound in the input module size,
  or even in its full description, for its **finite** pd.
  More strongly write

      p_A(d) = sup {pd X finite | 0<dim X≤d}.

  For d large this is a finite integer and it eventually
  exceeds **every** total computable function of d. Here we
  allow all modules over k in the supremum.
* Nevertheless, for some constant C, all finite left modules
  of finite pd satisfy

      dim Ωⁿ X ≤ C (n+1)² dim X,                        n≥0.             (1)

  The test modules satisfy this bound also in the cases of
  infinite pd. The finite-pd radius is one.

Further, one can have a varying multiplication table with
one more simple, a distinguished one-dimensional injective
simple and undecidable finiteness of the pd of that simple,
with no increase of the stated radical bounds. There is also
a version of the fixed-algebra undecidability with radical
fourth power zero, more simples and polynomial bounds as in
(1). These are existence statements over a specified computable
field with an effective construction of the fixed table.
Arbitrary ground-field elements never need to be encoded.

## 2. Counters as finite-dimensional representations

Recall that the finitely presented algebra Λ in the
[deletion theorem](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#1-the-theorem)
has a central idempotent r and an equivalence on **all**
left modules

    Λ-Mod → k-Vect × Λ-Mod,            X ↦ (rX, DX).

Here D in this section means deletion. The whole finite category
is semisimple, with absolutely simple C_n of dimension n+1 for
n≥0. In the equivalence C₀ goes to (k,0) and C_{n+1} goes to
(0,C_n). The inclusion of the second factor will be written I,
so I C_n=C_{n+1}. In particular the following operations are
available:

    identity,      I,      D,      r(−),      (1−r)(−).

In this line rX is a Λ-module via the original action.
All five are tensor by bimodules finite projective on the
right. The only one needing comment is I. If f is the state
idempotent then Λ≃fΛf and Λ f Λ=(1−r)Λ. Insertion is tensor
by Λ f with right action via this isomorphism, by the full
corner equivalence on (1−r)Λ. Explicitly if
1−r=∑ a_i f b_i, the maps

    x ↦ (f b_i x)_i,               (y_i) ↦ ∑ a_i y_i

split Λ f off a finite free module on the right. These formulas
are effective since 1−r=f+b c̄ in the notation of the proof,
and the substitution and its inverse use finite formulas.
Alternatively insertion on arbitrary vector spaces simply adds
a copy of the root, giving the underlying right module Λ⊕eΛ
and the finite matrices of [§4 there](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#4-insertion-and-deletion-on-the-whole-category).

For a finite set Q of control states and c counters take

    B=∏_{q∈Q} Λ^{⊗ c}.

It is finitely presented, by taking the separate generators
and adding commutation relations across tensor factors,
orthogonal central units and their sum. Its finite category
is again semisimple, with simple labels

    V(q,n₁,…,n_c) = C_{n₁} ⊠ … ⊠ C_{n_c}     in component q.

Indeed the central projectors for lengths split any finite
input into finitely many parts in each coordinate. A fixed
tuple of lengths leaves only a module over a tensor product
of full matrix algebras. This argument also gives scalar
endomorphisms, unchanged over field extensions.

A program uses increments, a branch which decrements a
positive counter and branches separately at zero, unconditional
jumps, and halt. Each instruction gives a tensor operation
on the summand of B-modules at that state, changing to the
new state. For the two branches use D and r(−) on the tested
factor, sending the results into the two prescribed states.
This implements a test followed by decrement in the positive
case. A test without change is just (1−r)(−) and r(−).
An increment uses I and an unconditional jump uses identity.
Halt sends everything to zero. Taking the finite sum over
instructions gives **one** B-bimodule finite projective on
the right. Write T for the resulting functor. On a simple
it takes precisely one step, including the rule that the
simple at halt has output zero. In particular

    dim TⁿV ≤ (n+1)^c dim V                                          (2)

on every finite B-module since each counter can increase by
at most n. No assertion of termination on arbitrary-dimensional
B-modules is needed.

## 3. A fixed program and two registers

We spell out the computability used here. A fixed program on
a tape can simulate a machine with an input described by its
initial finite string. For example it keeps the table of
transitions on part of its tape and scans it for the current
state and scanned symbol. A step rewrites the corresponding
symbol on the simulated tape, moves the marker and records
the new state, extending the used string by a blank when
necessary. A finite set of delimiters suffices. A unary
number can specify the string via its binary expansion,
computed by successive divisions by two. Thus the halting
set on unary inputs can be taken complete among computably
enumerable sets by putting a program and its input together
in that string. Undecidability follows by applying a supposed
decider to a program acting oppositely to the prediction on
its own code.

A fixed finite collection of counters suffices. Store the
parts of a tape on either side as stacks, and the symbol
at the head in the control. A nonempty stack is an integer
in base b with digits in 1,…,b−1, the last pushed digit
least significant. Empty is zero. Multiplying by b and
adding a digit is push, taking quotient and remainder by b
is pop. These routines use just a spare zero counter, the
finite control and the operations of §2. Transfer one unit
at a time to the spare with b increments per unit, or count
groups of b units in the control, then transfer back.
An empty pop supplies a blank. A read of the initial unary
counter can be implemented by building a stack of that many
identical symbols. In particular the number of counters is
fixed independently of the input.

Replace those counters m₁,…,m_s by the single positive
integer ∏ p_i^{m_i} with p₁=2 and distinct fixed primes.
A second register is a spare initially zero. Increment is
multiplication by p_i using the transfer just described.
To test and decrement, transfer the quotient by p_i to
the spare, keeping the remainder in the control. If zero,
transfer the quotient back and take the positive branch.
Otherwise restore the original number by multiplication and
addition of the remainder, and take the zero branch. This
leaves the spare zero. Consequently there is a **fixed**
two-counter program whose behavior on (j,0), j=2^m,
simulates the universal computation on m. We allow all
j≥1 as inputs, with no promise on those that are not powers
of two. Use a separate start state which is never revisited
and two extra initial steps. All simulations can use at least
one step per simulated step.

## 4. Realization and the pd test

Use [the one-step construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#6-one-step-of-minimal-syzygy)
on B and T with different actions and the extra disks. Write

    V_j=V(start,j,0),                  M_j=M(V_j).

Here M is the inflation from the graph presentation on the
first factor of B×B. Its dimension is a fixed multiple of
dim V_j=j+1. The pd is exactly t+3 if the program reaches
halt after t steps, and infinite otherwise. Indeed t is the
last nonzero iterate, and our input uses t≥2 in the finite
case. From the fourth syzygy on, **one step is one syzygy**
on the realized modules X(V), with Ω X(V)=X(TV). Their
sizes are comparable to dim TV. Equation (2) proves (1)
on these tests including infinite runs, after adjusting C
for the fixed initial segment.

We justify the assertions about Hom. In the three-vertex
presentation N(L) is generated at the first vertex with
space L, and the kernel of the map from the arrow copies
to the next space is the graph of the actions of all the
letters. Thus the map at the first vertex determines an
intertwiner and conversely. In particular M is fully
faithful. In the two-vertex version take the top at the
first vertex and the arrows into the first radical layer
to recover the same graph. The induced endomorphism map
onto End_B(V_j) splits by functoriality and has nilpotent
kernel, since a map zero on the top carries each radical
power to the next. This proves absolute indecomposability
in either case.

For the zero self-Ext¹ in the three-vertex case, any extension
over the three-vertex base between graph modules comes from
an extension of their matrix representations. Indeed choose
splittings at the vertices. The arrow map from all copies of
the first vertex space onto the second stays onto and its
kernel still projects isomorphically onto the zeroth copy.
The second part of the graph, the relations and the forced
module at the third vertex are checked in §5 below. Thus
such extensions split by semisimplicity. The extra extensions
from the square-zero ideal are Hom_B(TV_j,V_j), zero since
the start state is not revisited.

The polynomial bound for **all** finite-pd modules now follows
from [the control theorem](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md#1-results)
and (2), with a change of constant for the fixed shift.
The finite-pd radius is at most one. It is at least one since
the fixed program can delay for arbitrarily many steps and
we can take inputs that both halt and have size ≥n+1 in
the first register. During the first n steps with initial
size ≥2n+1 there can be at most n decrements. Thus on
terminating inputs the size ratio for n steps is at least
one half, and the rate formula of the control theorem
applies. There are arbitrarily large such halting inputs
with time ≥n by the universal simulation.

All substitutions are over the prime field and effective as
in the cited constructions. The formulas survive scalar
extension. Testing finite pd by computing successive minimal
syzygies over the prime field is a semidecision procedure
and gives the matching upper bound. Equivalently compute
successive Tor against the semisimple quotient on the split
basic tables.


## 5. The graph subcategory and the extra Ext¹

Here are the extension details for the three-simple assertion.
We use notation (3) of [the graph presentation](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#2-a-three-vertex-algebra-determined-by-a-presentation).
Use L,L' for modules over the presented algebra R, here B×B.
For an extension of N(L) by N(L') over Γ the module Z is
generated at 0 and the kernel of its first arrow row projects
isomorphically onto the zeroth copy of Z₀ by the kernel exact
sequence. Call the entries of that graph x_i with x₀=1.

The presentation P₁⊗Z₀ → P₀⊗Z₀ → Z → 0 using these entries
is exact also at vertex 2. Indeed the kernels of the two
outer covers are generated by their relations at vertex 1.
The kernel for the middle cover is an extension of those
two kernels, hence also generated there. Write m for the
number of letters and q for the dimension of the space E
of equations including slides. At vertex 2 the arrow of the
presentation therefore has rank

    q dim Z₀ − dim Z₂ = m dim Z₀.

Its kernel in (Z₀)^{m+1} has dimension dim Z₀. The slides
force v_i=x_i v₀ on every kernel vector. So every v₀ occurs.
Evaluating the other equations on these vectors says exactly
that the actions x_i satisfy the presentation. This proves
the extension assertion, with the given submodule and quotient
by the graph description of maps.

Over A=Γ⋉I take two inflations M(V),M(W) as in §4, using
the first factor B of R. Every extension splits on restriction
to Γ, by this argument and §2. Up to equivalence the remaining
datum is exactly a Γ-map I ⊗_Γ M(V)→M(W). Indeed the ideal
takes the quotient into the submodule and kills the latter,
so every such map defines an action, unchanged by changing
the splitting. The Baer sum adds the maps. In homological
degree zero [the two actions](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#3-a-three-term-complex-for-the-two-actions)
give I ⊗_Γ M(V) ≃ N((TV,0)), naturally. Therefore

    Ext¹_A(M(V),M(W)) ≃ Hom_B(TV,W).                                   (3)

This proves the promised first self-extension vanishing.
If V runs through simple configurations, equation (3)
actually gives the step graph of the entire computation,
including configurations not on the chosen runs.

## 6. The magnitude of the finite answer

For a fixed finite-dimensional algebra over any field the
modules of any given dimension d have a uniform bound on
their **finite** projective dimensions. For completeness
write them as the solutions in matrices of the unit and
multiplication laws. The subset with pd<n is open for every
n≥1. Indeed Tor_n(A/rad A,X)=0 is equivalent to this condition
by minimal resolutions. Compute that Tor with a fixed
resolution on the right with finite free terms. Vanishing
means maximal possible sum of the two adjacent ranks,
an open condition since the product is zero. The open sets
increase and stabilize by Noetherianity of the space of
matrices. Taking finitely many dimensions proves finiteness
of p_A(d) when its indexing set is nonempty.

We give the stronger lower bound from §1. Arrange the fixed
universal program in §3 so that the unary input

    m=2^u (2h+1)

runs program number u on the integer h. This is effective
by repeated divisions. For any total computable function
f on natural numbers choose a program u which, on h, runs
longer than

    max { f(d) | d≤2^{ 2^{(h+1)²} } }

and then halts. It can compute the maximum and then run a
loop of one greater length. With j_h=2^{ 2^u (2h+1) }
our actual modules have sizes d_h=C₀(j_h+1) for a fixed
integer C₀>0. For sufficiently large h, d_{h+1} is below
the bound on d in the maximum. Therefore for d_h≤d<d_{h+1}
the finite pd of M_{j_h} exceeds f(d). This proves eventual
domination. The same argument works if the module sizes
are merely bounded above by C₀(j+1), using these upper
bounds as d_h. Impossibility of a computable finite bound
even in the full input also follows immediately from the
halting reduction.

## 7. One varying source and the other radical bound

Add one source with projective radical M_j. Its one-dimensional
simple has pd equal to pd M_j + 1, since the old projectives
stay projective with the same covers and syzygies. The
simple is injective as its right projective is one-dimensional.
The new algebra is connected, and the radical bound persists:
the old radical kills M_j in at most three or four powers
in the three- or two-vertex case respectively, since M_j is
inflated from the graph presentation. The claim about zero
right finitistic dimensions concerns the fixed algebra.

For the fourth-power bound use instead [the realization on
indecomposables](2026-12-24-120756-realizing-an-exact-tensor-operation-by-syzygies-of-indecomposables.md#1-statement)
with d=10 and the extra vertex, giving 93 simples. On inputs
X(V_j), the tenth syzygy takes one step and the size is
comparable to that of T²V_j. This is nonzero and comparable
to j+1 by the two initial steps. One has finite pd exactly
for halting and pd at least 10(t−2) then. The construction
uses finite linear algebra over the prime field, and absolute
indecomposability follows from that of T²V_j. For (1) use
(2) and the bounds for all resolutions with different
actions in [the finite projective matrix construction](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md).
Thus the undecidability and the conclusion of §6 survive
also in this version.
