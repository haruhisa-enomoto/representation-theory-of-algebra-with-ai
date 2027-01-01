# Every possible interval of Betti root limits on one algebra

Date: 2027-01-01T09:03:54+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Let A be any finite-dimensional algebra over any field k
and X a finite module of infinite projective dimension.
Write β_n(X) for the number of indecomposable projectives
in the n-th term of a minimal projective resolution, with
multiplicity. Its upper root limit is often called the
curvature. The subsequential limits of

    β_n(X)^{1/n}

form an interval [a,b] satisfying exactly the following
restrictions.

* 1≤a≤b<∞.
* The rational strict lower cut of a and the rational strict
  upper cut of b are Σ⁰₂. That is, a>q and b<q have
  definitions of the form ∃i ∀j P(q,i,j) with computable P.

Conversely, fix any integer m≥2. **One connected split basic
algebra over the prime field**, with three simple modules
and radical fifth power zero, realizes **all** of these
intervals in [1,m]. It works after any field extension.
The inputs form a computable list of pairwise Hom-orthogonal
absolutely indecomposable rigid bricks. Here rigid means
Ext¹(X,X)=0. Both right finitistic dimensions of the
algebra vanish, and the resolutions in the assertion
are left resolutions.

There are two variants.

1. One can use just two simple modules and radical eighth
   power zero, with absolutely indecomposable inputs.
2. On a fixed connected algebra with radical fourth power
   zero one can require **every tenth syzygy** of each
   input including the input itself to be absolutely
   indecomposable. Each intermediate syzygy has exactly
   one indecomposable summand of infinite projective
   dimension, with multiplicity one. Its other summands
   die by the next tenth syzygy. In this version the
   images of the inputs in the ordinary singularity
   category are indecomposable.

Across varying algebras one can realize each admissible
interval on a single one-dimensional injective simple.
In particular the upper root limit of a simple can be
noncomputable. Even when the root limit exists it need
not be computable. It can be any limit of a computable
sequence of rationals in [1,∞).

For a module of finite projective dimension the only root
limit is zero. For infinite projective dimension all the
interval assertions hold also for the dimensions of
syzygies and of projective terms in place of β_n.
No assumption of commutativity or locality is made in
the upper bounds. The constructions themselves are
noncommutative and use multiple simples.

Here are decision consequences, on one list of modules
in each of the fixed-algebra versions. Use any fixed
rational q with 1<q<m.

| Test | Complexity |
| --- | --- |
| b<q, or a>q | Σ⁰₂-complete each |
| b≥q, or a≤q | Π⁰₂-complete each |
| b>q, or a<q | Σ⁰₃-complete each |
| b≤q, b=q, a≥q, or a=q | Π⁰₃-complete each |
| a=b | Π⁰₃-complete |
| b=1 | Π⁰₃-complete |
| Some polynomial bounds the Betti numbers | Σ⁰₂-complete |

The last test stays complete **even with a=b=1 promised**.
On these promised inputs one can separate a fixed
polynomial bound up to a module-dependent constant from
growth at least exp(c√n) along a subsequence, with all
sequences at most exp(C√n) eventually. Complexity here
refers to input indices or to prime-field matrix inputs
on the indicated list. One may also test algebra and
module pairs or algebras with a distinguished simple by
the same reductions.

We use the following proved/agent constructions of
Codex /root, always on their specified finite inputs.

* [Counter instructions as tensor products](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md),
  §§2–5, using the [category of cycles](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md).
* [A tensor step per syzygy](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md),
  §§2–6, including its explicit minimal resolution.
* [Indecomposability at every tenth syzygy](2026-12-24-120756-realizing-an-exact-tensor-operation-by-syzygies-of-indecomposables.md),
  §§1–4 and the subsequent realization.
* The growing register in §4 uses the cyclic permutation
  with one inserted position from the
  [tape simulation](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#2-a-finite-list-of-matrices-can-perform-a-tape-computation).

## 2. Necessity for arbitrary modules

Let D=dim A. The top of a minimal syzygy is the top of
its projective cover. For an infinite resolution,

    1 ≤ β_n ≤ dim ΩⁿX ≤ dim P_n ≤ D β_n,       β_{n+1}≤D β_n.

Thus the root limits are unchanged by using either module
dimension. The logarithms divided by n are bounded and
their upward increments tend to at most zero in the sense

    log(β_{n+1})/(n+1) − log(β_n)/n ≤ log(D)/(n+1).

Every intermediate value between their lower and upper
limits is approached during arbitrarily late upward
crossings. This proves the interval statement.

The sequence β_n is computable for each fixed input even
over an arbitrary field. Choose a complete list of right
simples T_i. The dimension of Tor_n^A(T_i,X) divided by
dim End(T_i) is the multiplicity of the corresponding
indecomposable left projective. Indeed a minimal
differential is killed by tensoring with a simple and
tensoring such a projective gives the corresponding
division space or zero. Each rank in the bar calculations
is computed in a finitely generated subfield of k, taking
all finitely many structure coefficients of these tables
and modules. Such a field has a computable presentation,
for example by fixing generators for the prime ideal of
their polynomial relations over the prime field, using
ideal membership and fractions. This is nonuniform in
arbitrary field elements and suffices to bound the class
of possible cuts. For explicit split rational or finite-field
data with the simple quotients supplied there is uniform
computability.

Now b<q means that for some rational r<q, all sufficiently
late roots are less than r. The tail condition uses
computable comparisons by taking n-th powers. The
analogous lower condition gives a>q. This proves both
cut bounds and the matching upper bounds on the two
strict inequalities. Also b>q means b≥r for some
r>q, giving Σ⁰₃, and likewise a<q. Equality of a and b
is Π⁰₃ since failure means a<q<b for some rational q.
All other indicated upper bounds follow by Boolean
operations or by quantifying a polynomial degree and
a constant before the universal degree test.

## 3. Computable frequencies

It suffices to prescribe the lower and upper limits l,u
of the frequencies of ones in a binary signal from a fixed
machine. Then the target endpoints will be m^l,m^u.
For the chosen interval in [1,m], l=log_m(a) and
u=log_m(b) have the same respective Σ⁰₂ cut conditions,
by computable approximation to m^r and rational interpolation
in strict inequalities. We explain why such a pair is the
liminf and limsup of a computable sequence of rational
numbers in [0,1].

First construct x_s with limsup u. Enumerate the rationals
r_i of [0,1] starting at i=1. Each statement u≥r_i has
the form ∀h ∃j P(i,h,j) with computable P. At stage s
let L_i(s) be the largest t≤s for which each h<t has
a witness j≤s. This is nondecreasing and is unbounded
exactly when u≥r_i. Put

    H_i(s)=min {L_j(s) : j≤i and r_j≤r_i}.

At stage s use the largest r_i with i≤s for which H_i
increased from the preceding stage and H_i(s)≥i. If none
qualifies use zero. For every true u≥r_i, the minimum
H_i increases infinitely often. For each false u≥r_j,
all i≥j with r_i≥r_j have bounded H_i≤sup_s L_j(s),
so only finitely many of those i can qualify and each
only finitely often. The earlier i with r_i≥r_j also
qualify only finitely often. This proves the limsup claim.
Reflecting through x↦1−x gives y_s with liminf l.

To keep the other limits inside the interval, enumerate
the candidate witnesses for l>r and u<r, each supplied
with its universal computable checks. At stage s process
the first s candidates in order. For each one passing
its first s checks, intersect the working interval, initially
[0,1], with the corresponding constraint x>r or x<r,
skipping the constraint if the intersection would be empty.
Take c_s any rational in the result. Each true constraint
is eventually always imposed, since all earlier false
candidates eventually fail and the true constraints
contain [l,u]. Thus liminf c_s≥l and limsup c_s≤u.
Interleaving max(x_s,c_s) and min(y_s,c_s) gives the
desired sequence.

This procedure is uniform from the two cut predicates
when they satisfy the endpoint conditions. A real with
both cut conditions is therefore a limit of a computable
rational sequence. The converse follows directly from
the tail inequalities as above.


## 4. Keeping computation time from changing the frequencies

Use a fixed universal finite counter program. At a step
it can test counters for zero, update several counters
simultaneously by fixed bounded increments or unit
decrements when positive, and emit one bit. The ordinary
one-counter instructions already suffice for universal
computation by §3 of the counter reference, using two
stacks in integer notation and a spare register. The
parallel updates here just permit two independent
operations on the same clock. There is an input counter
j coding the program. One of the modes computes a given
sequence of rationals q₁,q₂,… in [0,1]. Even on invalid
programs the underlying simulation can be made to run
forever by idling.

For each phase k choose the integer p_k closest to k q_k.
While the background computes the next value, the
emitted signal comes from two pairs of auxiliary counters.
Initially one pair holds p_k,k−p_k and the other pair
holds zero. Emit one bit per step as follows.

* Emit ones while transferring the first counter to its
  partner one unit at a time, then zeros while transferring
  the second to its partner.
* Reverse the roles of the two pairs and repeat. Use one
  zero output at each switch between transfers. Empty
  transfers work by the same rule.

This gives repeating blocks of length k+2 with p_k ones.
The average over a full block differs from q_k by O(1/k).
Over any initial segment of this phase, the count of
ones differs from the length times p_k/(k+2) by at most
k+2. The program computes k+1 and p_{k+1} and prepares
a second bank for the next phase, then swaps banks by
the finite control. The abandoned bank can be cleared
during the next computation. All work including waiting
and control updates proceeds with an output from the
current phase. The first value is prepared before these
phases start.

Make phase k long enough to occupy at least k times the
total length before it, and at least k² steps. This is
possible even though the actual computation times are
unknown. Keep a clock counter for all elapsed steps.
At the beginning of the phase transfer its prior contents
to a second initially empty counter, using at least k
steps per unit by an inner loop of length k. This loop
can itself use two unary counters transferring k units
back and forth. At every step also increment the second
counter for the elapsed step, making a bounded double
increment when required. After the transfer count every
new step on that second counter and interchange roles
next phase. The separate k² requirement is a pair of
ordinary finite loops. All these actions are fixed
counter instructions in parallel with the signal.
Additional finite setup or computation time causes
no problem.

At a phase end the total frequency differs from q_k
by o(1). At an intermediate time it is a convex combination
of the preceding end frequency and p_k/(k+2) up to an
error at most (k+2) divided by the elapsed time. That
error tends to zero by the phase length bounds. Thus
the signal has the requested lower and upper frequency
limits. All counters have at most linear growth in the
number of steps on each fixed input.

## 5. Turning the signal into syzygies

We describe a tensor operation T whose iterates on a
specified finite-dimensional input V_j are absolutely
simple and have dimensions

    d_n(j)=dim T^n V_j
          = h^{w_n(j)} ∏_{i=1}^c (v_i(n,j)+1)                       (3)

up to a fixed harmless initial factor and a bounded
initial time shift. Here h≥2 is a fixed integer, w_n(j)
is the number of emitted ones through step n and v_i(n,j)
are the values of the finitely many counters. In particular

    log d_n(j) = w_n(j) log h + O_j(log(n+2)).

Use one factor of the category of cycles for each counter
and a finite product of these tensor products for the
control states. Recall the relevant conclusions of
§2 of the counter reference. In each coordinate the finite
category is semisimple, with simple C_v of dimension v+1
realized by prime-field matrices. Insertion, deletion,
identity, and projections onto zero and positive labels
are tensor operations with finitely generated projective
representing right module. Multiple fixed increments
use compositions. Zero choices are selected by the
corresponding projections. Parallel instructions therefore
use exterior products, summed over the possible branches,
with exactly one branch active on a simple configuration.

To implement the factor h^{w_n} **while preserving
simplicity**, tensor every running control component
with a fixed free algebra on finitely many matrix
registers. On the space

    W_s=(k^h)^{⊗s}                (s≥1)

the registers are the cyclic permutation U moving slot
i to slot i−1 modulo s, its inverse, and the matrix units
on slot zero. They generate the full matrix algebra by
conjugation and products. When a zero is emitted keep
the representation unchanged. On a one insert a new
slot just after slot zero, scale the space by h and use

    U' = swap(0,new) (U⊗1),        (U')⁻¹=(U⁻¹⊗1) swap(0,new).

Keep all matrix units on slot zero. This gives the cyclic
permutation for the new order, since the value from slot
one now goes to the inserted slot and the inserted value
to slot zero. It also works when the original slot was
alone. The swap is a sum of products of matrix units
on slot zero and the new slot. These prescriptions are
a homomorphism from the free algebra to its h by h matrices.
Thus this growing operation is tensor with a right free
bimodule, exactly as in the tape simulation. It is defined
on arbitrary modules without imposing any group relations.

Use a separate start component with no free algebra
factor, supplying just the simple counters with input
j and the others zero. The first step into running
components adjoins W₁ by exterior tensor product, still
finite projective on the right. There is no return to
start. The algebra of configurations is finitely presented,
including commuting relations between the tensor factors.
Each finite input under iteration is absolutely simple
since the factors generate full matrix algebras over
the ground field. This gives (3), with the initial W₁
accounting for the fixed factor. The start configurations
are pairwise Hom-orthogonal with scalar endomorphisms
and no self-extensions over the configuration algebra
by the semisimplicity in their component.

Take h=m and use the three-simple realization of §6 of
the one-step syzygy reference. Its graph modules M(V_j)
have the claimed Hom and rigidity properties by §§4–5
of the counter reference. More explicitly the graph
of the generator actions recovers Hom, and extensions
over the three-vertex base are extensions of the initial
configurations. These split. The remaining extensions
are measured by Hom(TV_j,V_j), which is zero since
there is no return to start. The two-simple realization
uses the same inputs and gives absolute indecomposability
by the radical-kernel argument in §4 there.

For either realization the explicit minimal resolution
in §6 of the one-step reference gives

    ∑ β_n(M(V_j)) z^n
        = (1+z+z²) [ d₀(j) + (1+z) ∑_{n≥1} d_n(j) z^n ].             (4)

Indeed the initial projective column has one vertex
projective per dimension in each of three degrees.
The column at n≥1 has this contribution twice, starting
in degrees n and n+1. Formula (3) and the bounded changes
in the counters imply

    log β_n = w_n(j) log m + O_j(log(n+2)),

also directly from (4) since each of the preceding
three values of w differs by at most three. This proves
the realization for the first two algebras.

For the indecomposable version use h=m^{10} and the
tenth-syzygy reference with d=10 and the connected
enlargement. Its modules satisfy

    Ω^{10n} X(V_j) ≃ X(T^n V_j),
    c₀ d_{n+2}(j) ≤ dim X(T^n V_j) ≤ C₀ d_{n+2}(j).

Every T^{n+2} V_j is absolutely simple, so the displayed
syzygies are absolutely indecomposable by that theorem.
The bounds in §2 relate the intermediate Betti numbers
to the adjacent tenth samples in both directions up to
constants over at most ten steps. This gives the same
root intervals and the same polynomial tests. Any
decomposition at an intermediate degree must have
one surviving indecomposable summand, since minimal
syzygy preserves direct sums and the next sample is
indecomposable nonzero. In particular the only
infinite-pd summand occurs once. The stable endomorphism
rings of the tenth samples are local. Endomorphisms
in the ordinary singularity category are their filtered
colimit by the syzygy description, taking a cofinal
sequence. In this unital colimit every element or its
complement to one is invertible, since this holds at
each stage. The identity survives by infinite projective
dimension. Thus the images are indecomposable.

Finally for any one input adjoin a source with radical
of its projective equal to that module, as in §7 of
the counter reference. The old resolutions are unchanged.
The new source simple is one-dimensional injective with
that first syzygy. A fixed shift preserves the root
interval, proving the simple-module version.


## 6. Exact decision bounds

For the lower bounds one can code the following rational
sequences directly by the universal input of §4. We state
their values on the interval [1,m]. Use rational frequency
approximations to their base-m logarithms with error
tending to zero, giving the same limiting endpoints
after exponentiation.

The test that a computably enumerable set W_e is finite
is Σ⁰₂-complete. For completeness, given ∃x ∀y P(e,x,y),
at stage s enumerate the initial segment up to the least
x≤s passing all tests y≤s, or up to s+1 if none does.
The union is finite exactly when a permanent x exists.
Now output 1 except for a term m at each stage with
a new entry, alternating with forced terms 1. Then
b<q holds exactly on finiteness. Reflection gives the
other orientation for a>q, and complements give the
Π⁰₂ assertions.

The test that some row of a uniformly computably
enumerable array of sets is infinite is Σ⁰₃-complete.
This follows by writing the predicate as ∃i followed
by a Π⁰₂ predicate, hence uniformly by the previous
paragraph as infinitude of a row. For row i≥0 use
the value

    q+(m−q)/(i+1)

each time that row gains a new element. Dovetail the
rows with one new pair per event, filling all other
times by q and interleaving an extra q after every
event. The lower limit is q. The upper limit exceeds
q exactly when some row is infinite, and otherwise it
equals q. This gives the tests b>q, b≤q, b=q and
convergence with their stated complexities. Reversing
the perturbations using q−(q−1)/(i+1) gives the remaining
tests on a. Taking baseline 1 instead of q gives
Π⁰₃-completeness of b=1.

These bounds allow genuinely noncomputable endpoints.
For example the real

    ∑_{e in the halting set} 2·4^{−e−1}

in [0,1] is the increasing limit of computable rational
stage sums. Its digits can be read successively from
arbitrarily accurate approximations since the tail
after each position is strictly less than half the
digit gap. A computable value would decide halting.
Using the stage sums as frequencies gives a common
noncomputable Betti root limit.

## 7. Polynomial growth with curvature one

Reserve a mode of the same counter program for a
different emission rule. Run an enumeration of W_e
without repeats in the background. Let a separate
counter process make pulses with one pulse every
successive interval of lengths 1,2,3,… up to fixed
additive overhead per interval. This uses a unary
transfer between two counters, increasing the transferred
amount by one at each switch. Thus the j-th pulse
is at time Θ(j²). This process, the background work
and the rule below run in parallel.

While inactive, count all pulses so far in a counter
C, with D zero. Upon a new entry become active if
C≥1. During activity ignore new entries and emit
one at each of the next C pulses, zero otherwise.
At each such pulse decrement C and increase D by two.
When C reaches zero, D is the count of all pulses so
far, so interchange their roles and become inactive.
Inactivity emits only zeros. The choices at the few
simultaneous boundary steps can be fixed by processing
the pulse before the new entry. Zero tests needed
after an update can instead be made at the next step
or by a bounded extra control phase, as pulses are
separated once initialization is over.

All inputs have w_n=O(√n), hence a=b=1. If the enumerated
set is finite, the number of active pulses is finite.
Equations (3)–(4) give a polynomial upper bound of
degree at most the fixed number of counters, allowing
a different constant per input. The same estimate
holds by the sampled dimension bounds in the tenth-
syzygy version. If W_e is infinite there are infinitely
many completed periods of activity since each one
finishes after finitely many steps. At the end of
one beginning after j pulses, 2j pulses have passed
and at least j ones have just been emitted. This gives
the lower bound exp(c√n) along infinitely many n,
excluding every polynomial upper bound. The upper
bound exp(C√n) eventually follows from (3) and the
polynomial factor, also after the fixed shifts.
Thus even among sequences of curvature one the test
for polynomial growth, equivalently finite complexity
in the usual integer sense, is Σ⁰₂-complete.
