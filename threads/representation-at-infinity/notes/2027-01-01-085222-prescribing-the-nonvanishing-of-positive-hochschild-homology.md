# Prescribing the nonvanishing of positive Hochschild homology

Date: 2027-01-01T08:52:22+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Let C=ℤ[t₁,…,t_s]. Use arbitrary field points of Spec C, and
give each finite free C-algebra by its multiplication table.
The following describe **exactly the same loci**.

1. A computably enumerable union of closed sets V(p₁,…,p_m),
   given by enumerating finite lists of polynomials from C.
2. The points at which HH_n of a fiber is nonzero for some n>0.

The realization is effective from an enumerator. It can be
made with the following stronger dichotomy on every fiber,
where N is the number of simple modules. Always HH₀=k^N.
Off the locus, HH_n=0 for all n>0. On it,

    dim_k HH_n ≥ 2^{n/6}          for every sufficiently large n.      (1)

In particular finite total Hochschild homology and vanishing
of all positive Hochschild homology have the same answer for
these tables.

All fibers are connected split basic, of Loewy length exactly
**9**, with loopless quiver and positively graded Cartan
determinant one. All four finitistic dimensions are **infinite**.
One can exclude parallel arrows at Loewy length at most 19,
and in addition impose homogeneous path relations with graded
Cartan determinant one for the length grading at Loewy length
at most 31.

In particular there is **one integral table** with (1) precisely
in any prescribed computably enumerable set of positive
characteristics, and with positive Hochschild homology zero
in every other characteristic. Also one table over ℤ[t] can
encode the halting set on t=0,1,2,… over ℚ. Even on integral
tables whose answers agree in **all fields simultaneously**,
the test for a nonzero positive group is Σ⁰₁-complete. For
this last assertion Loewy length **8** suffices. There is no
computable bound in terms of dimension on the first nonzero
positive degree where one exists.

We use the following dependencies, all proved/agent.

* The [stack identities](2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md)
  over the directed three-vertex algebra B.
* The [ordinary global dimension proof](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md),
  notably the Jeandel machine in §2, ordinary implementations
  in §3, the Cartan argument in §5, the normalized cyclic trace
  calculation in §6 and the subdivision in §7. See §2 there
  for the exact literature dependency on
  [Jeandel](https://hal.science/lirmm-00663457v1/document).
* The [four dimensions proof](2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md)
  to supply a fixed component with the indicated infinitudes.

The easy implication 2 ⇒ 1 holds without restrictions on the
algebra. Use the ordinary Hochschild chain complex over C,
whose fibers are the complexes over the fields. In degree n
the condition is that the sum of the ranks of two adjacent
differentials is less than the rank of the chain module.
Use minors of the block sum of these differentials. Enumerate
the resulting lists over n>0.

## 2. Finite acceptance while excluding periodic computations

We need the following form of a machine simulation. It has
finite control, one head moving by −1,0,1 on a two-sided
infinite tape, a finite alphabet, and possibly nondeterministic
transitions. Each transition may emit one letter of a separate
finite output alphabet, or nothing. There are designated start
and accept controls. The start has no incoming transitions
and acceptance has no outgoing transitions. Require a
mandatory stationary transition on leaving the start.

Given any computably enumerable language, effectively construct
such a machine for which

* the finite paths from start to acceptance, allowing all
  tapes, emit exactly the words of that language,
* **no infinite periodic sequence of transitions**, specifying
  also the scanned symbols, is possible from any configuration.

The second requirement includes arbitrary incorrect starting
states and tapes. We give details of the simulation.

By §2 of the global dimension proof fix once and for all an
immortal deterministic machine Q with no recursive infinite
transition sequence. In particular there is no periodic one.
There is a choice of Q or its mirror and an immortal run starting
at cell 0 which never goes to a negative cell and visits every
nonnegative cell. Indeed an immortal run is unbounded in some
direction since confinement to a finite interval gives a
recursive transition sequence. Reflect if necessary so it is
unbounded to the right. In finite segments ending far to the
right start anew at a minimum position on the segment. These
give arbitrarily long runs avoiding the negative cells after
recentering, and compactness gives an immortal run there.
Such a run again cannot be bounded. No effective choice of
its tape is required.

Begin with an ordinary machine on a one-sided tape starting
blank, emitting the desired language on its accepting runs.
It may guess an integer and simulate an enumerator up to its
indicated output, then emit that word. Equivalently it may
nondeterministically decide to print one enumerated word
and accept. The left endpoint is respected. We use a
distinguished initial step so that acceptance takes at least
one transition.

Simulate one step of this machine per pass over a growing
interval of a data track. A second track holds the tape of Q.
Each pass begins at a cell marked as origin and uses an end
mark. At the actual start initialize the origin and end at
the same cell with a blank, the simulated state and the head.
The actual contents of the data track beyond the interval do
not matter. The following operations are finite-state rules
with the indicated bounded local modifications.

* In the forward part of a pass choose Q or its mirror and
  a starting state for it and follow its transitions on the
  second track. Disallow left moves from a cell bearing an
  origin mark. On first reaching a cell bearing an end mark,
  including possibly the initial cell, finish the forward
  part there before taking another Q step.
* During the forward part execute a simulated transition on
  the first encounter with the simulated head, **including**
  the test at the end cell. A control flag prevents any
  further simulated step on the same pass. The simulation
  writes, changes the head tag and state, and emits as
  requested. It may make a bounded detour to the neighboring
  cell and back, leaving the Q track untouched on the detour.
  Disallow crossing an origin to the left. If the step moves
  right from the end, retain that head and state for the
  expansion described next. Acceptance of the simulated
  machine gives immediate acceptance, and there are no other
  ways to accept.
* Require a simulated step to have occurred before continuing
  past the end test. Erase the end mark, initialize the next
  cell on the right as a fresh blank with end mark and no
  origin, placing a pending head there if necessary. Return
  the actual head to the old end. This expansion is done
  even if the simulated head stayed strictly to the left.
* In the backward part follow nondeterministically chosen
  inverse Q transitions on the second track with the same
  orientation. Disallow passing an origin to the left or
  the new end to the right. At an origin one may finish the
  backward part and begin a new forward pass there. The
  data track, including its marks, is untouched throughout
  this return.

Here transitions of Q or their inverses are simulated by
bounded sequences of ordinary transitions. For an inverse
transition guess the original rule, move back by its stated
displacement, test the written symbol and restore the old
one and the old state. Use private acyclic intermediate states
for each bounded operation. The data track carries marks
separately from head tags and tape symbols, so that no
simulated transition itself can modify the marks.

On inputs at the designated start, the marks confine every
pass to the initialized interval and, after expansion, its
one fresh cell. Every completed pass makes exactly the stated
step. Thus any acceptance is correct. Conversely choose the
one-sided immortal tape and state of Q or its mirror for the
first pass and reverse each Q segment exactly on return.
The same second tape and state can be used at the start of
every pass. The path visits the required end and hence the
simulated head, so any requested finite computation is possible.

For an arbitrary initialization, a periodic infinite transition
sequence confined eventually to one part would give a periodic
sequence for Q or its mirror. In the backward case reverse
arbitrarily many periods to obtain finite forward runs, and
apply compactness. In both directions the bounded auxiliary
operations cannot sustain an infinite sequence by themselves.
If infinitely many passes finish, consider a forward part
beginning at some origin x and reaching an end y. It must
reach the first such end at or to the right of x. The next
forward part starts at an origin between x and y, because
the return cannot cross x or the new end y+1, which carries
no origin. All later expansions advance that end one cell
each time and introduce no new origins. Successive starting
origins form a nondecreasing sequence among the finitely
many in [x,y], hence stabilize. Thus distances to the end
tend to infinity, which contradicts periodicity of the
transition sequence with its distinguished pass boundaries.
This proves both requirements.


## 3. Testing a finite list of polynomials

For operation on right modules take the three-arrow Kronecker
algebra K over C, with arrows a,b,c from vertex i to vertex j,
using composition order for multiplication. Its fibers have
radical square zero and global dimension one. Write Q_i=e_i K
and Q_j=e_j K. Let L be the right module with presentation

    0 → Q_i  —a→  Q_j → L → 0,

and M the left module with one-dimensional spaces, b acting
by the identity and a,c by zero. Use the ordinary K-bimodule

    J = M ⊗_C L

as a test in the construction. For an invertible three by
three matrix g on the span of a,b,c, take the regular right
module K with left action twisted by the corresponding
automorphism, denoted K_g. A sequence of these twists acts
on L by replacing the arrow a in the presentation by g a,
where g is the product acting in traversal order. If the
b-coordinate of g a is p, the resulting right module
tensored in the derived sense with M gives, on every fiber,

    k —p→ k                      in degrees 1,0.                      (2)

Thus between successive occurrences of J one can test the
condition p=0. On a cyclic list with at least one J the
derived trace in the K factor is the tensor product of (2)
for all the intervening segments, by cutting the separated
outer factors of J and balancing at all junctions. This can
also be seen by replacing J by the exterior product of
projective resolutions of M and L. In particular the trace
vanishes upon failure of any test, and it has nonzero degree
zero homology when all the tests pass.

Use the finite alphabet of elementary transvections

    E_{uv}(z)=1+z e_{uv},       u≠v,       z=±1, ±t_i,

and a separator acting by J. Every polynomial p can be
effectively encoded by a word with product E_{21}(p).
Indeed for any pair of distinct indices, use multiplication
of transvections in that position for addition, and for
distinct u,v,w use

    [E_{uv}(p),E_{vw}(q)]=E_{uw}(pq),

with commutator XYX⁻¹Y⁻¹. Reverse the word for the desired
order of application when needed. The empty word gives zero
for the coordinate test. Encode each polynomial on a list,
followed by a separator each time. An empty list may be
replaced by the singleton zero. Feed the resulting computably
enumerable language to §2. No bound on the lengths of the
lists or their polynomial degrees is required.


## 4. Forward and reverse transitions

Use the two stacks of the global dimension proof. The current
state and scanned tape symbol are recorded in a control node.
The two stacks hold the tape on the two sides of the head.
The finite alphabet of §2 uses an injective encoding by h-bit
symbols with h≥1. At a moving transition push the written
symbol on the stack behind the move, and pop the guessed
next scanned symbol from the stack ahead. At a stationary
transition push and pop the written symbol on the same
stack. In each case a whole-symbol push uses h binary pushes
in reverse code order and a whole-symbol pop uses h binary
pops in code order. Successive controls record the successor
state and symbol. Nondeterminism is accommodated by giving
each choice its own chain of operations. All whole paths are
realizable exactly when the binary operations are executable
on some stacks. Only valid codes are ever read by an entire
pop, so unused tails may always be filled in with valid codes.

Make a **second copy** of all controls with all arrows of
this simulation reversed, using inverse operations in reverse
order. That is, a tested pop becomes the matching push, a
push becomes a tested pop. In the combinatorial stack model
these operations are mutually inverse partial bijections.
Thus an executable finite path in the second copy reverses
to an executable finite path in the first.

For each accepting control join the first copy to its second
copy by a pair of identity operations on the stacks, through
a private node. For each start control insert a single edge
from its second copy back to the first, also the identity on
the stacks. Call this last edge a restart. An infinite periodic
sequence of whole transitions executable on the stacks cannot
stay within one of the copies by §2, using compactness to
reverse repetitions for the second copy. Consequently any
closed walk executable under all repetitions crosses a restart
and contains a forward path from start to acceptance.

Use ordinary bimodules as in §3 of the global dimension proof.
More explicitly, the algebra at a control or other node between
binary operations is

    R = B ⊗ B ⊗ K.

A binary pop is one edge using F_i on its active B factor.
A binary push uses two edges through a private R⊗D, where
D=k(2→1→0)/(paths of length two). Take the corresponding
V,W of that proof on the active B and D. Use regular
bimodules on passive factors, except as follows.

* On one prescribed ordinary edge of each forward transition
  act in the K factor by the operation of its output letter
  if it has one.
* Use the test J in the K factor at each restart.

All other K actions, in particular all those for the reverse
transitions, use the regular bimodule. In the first item
always put emitted letters **on pop edges if they are
transvections**. For emitted separators insert an extra
ordinary identity edge on the two stacks, carrying J.
This last convention keeps the radical bound uniform.
The graph is finite. Its table is G⋉I for the product G of
node algebras and direct sum I of edge bimodules, with I²=0.
All data are free over C, including their vertex components.
The same construction can omit K and all its operations
when acceptance alone is to be tested. A transition takes
3h ordinary edges, plus at most one extra edge for output.

For later use, call the closed list of edges obtained by
taking **one** accepting path, the two connecting edges,
the precise reversed path, and the restart, W. If there
are m≥1 simulated transitions on that path in the machine
of §2 and s emitted separators, then

    d = length of W = 6hm+s+3,            0≤s≤m.

The word W is primitive as a cyclic list, since its particular
restart occurs just once. On each stack its word is a legal
word followed by the inverse word. It can be cyclically
reduced to the empty word by deleting matching push-pop
pairs. Indeed reduce the legal word to unmatched pops
followed by unmatched pushes, reducing its inverse in
parallel. The pushes cancel in the middle and the pops
cancel at the cyclic junction. In total over the two stacks
there are

    P = 2hm                matching pairs per period,        P/d≥1/5.  (3)

Here the h pushes and h pops of a forward transition supply
2h binary operations and its inverse supplies another 2h.
Each deletion contributes a direct sum with a shift by the
bimodule identity of the stack proof.


## 5. The positive Hochschild groups off the prescribed locus

Decompose the normalized Hochschild complex relative to the
split vertex algebra by the total number of I factors and
then by cyclic classes of their lists of edges. This is §6
of the global dimension proof. For d>0 there are two parts,
the subcomplex with marked coefficient in I and quotient
with marked coefficient in G. Their homology consists of
the derived cyclic tensors of the indicated edge lists,
shifted by d−1 and d respectively. For a fixed list one
can rotate the tensor, group operations, and separate the
factors B,B,K as in that proof.

If the B traces do not vanish, no cyclic mismatch occurs
on either stack. Thus the stack word is executable under
all repetitions, as in §6 there. Any closed walk can be
cut at an ordinary control to make this test, since the
intermediate chains are private and acyclic. Hence a
restart must occur, and a full accepting path must follow
it. Apply §3 on the K factor, cutting just at that restart.
The next list of tests is exactly the output on that
accepting path. Its polynomials must all vanish for the
K trace to be nonzero.

Off the prescribed locus, all the d>0 parts are therefore
acyclic. For d=0 the node algebras are directed, giving
just k in degree zero per vertex. Even on the locus the
degree zero group is unchanged since there are no
one-edge circuits of nodes.


## 6. The connecting map for a cyclic list

We give details to handle the possibility of repeated periods
and arbitrary characteristic. Fix a cyclic class with l>0
edge factors. In the two-part decomposition in §5 call the
subcomplex Z and the quotient Y. Write H for Hochschild
homology on this cyclic summand. Denote by T the operator
on Z rotating the last edge and all its following node
radicals to the front. On a tensor of length a including
the marked coefficient, moving b final entries this way
has sign (−1)^{b(a−b)}.

There is an injection

    coker(1−T on H_n(Z))  ↪  H_n.                                    (4)

Here H_n on the right means the indicated summand of the
ordinary Hochschild homology of the table. To verify this,
write Z tensors starting at the marked edge, with node
radical factors in all the gaps. T is the graded rotation
of these blocks with every edge suspended. In detail, the
multiple normalized bar description in the global dimension
proof, with each of the l distinguished edge factors placed
in degree one, gives Z up to the one overall shift. Each
face in a gap has the sum of the degrees of the preceding
blocks plus its within-gap sign, with the overall sign
adjusted by the shift. The rotation is therefore a chain
map, and T^l=1.

A tensor in Y has a marked G coefficient between two groups
of radicals in one gap. In the connecting map there are
only two faces leaving Y. First multiply that coefficient
onto the next edge if immediately adjacent, or otherwise
give zero. Call this part β. The other face multiplies
it onto the final edge if immediately adjacent, with the
last Hochschild sign. The first part β induces a homology
isomorphism H_{n+1}(Y)→H_n(Z), as it augments the added
normalized bar resolution of the regular node bimodule
at that cut. Explicitly, in that gap the terms use

    … ⊗ J₀^{⊗u} ⊗ G₀ ⊗ J₀^{⊗v} ⊗ E …,

where G₀ is the node algebra, J₀ its radical, E the next
edge, and the tensors in the gap use its vertex algebra.
The augmentation of the complex in v to E gives β.
It is a quasi-isomorphism by exactness of the left module
bar resolution, with all other factors tensored over split
vertex algebras. Filtering by the other gap degrees including
u gives the assertion.

For an explicit inverse on homology, take a Z tensor z of
length a and split its last gap in every possible way.
For each r from zero to the number of radicals in that
gap, move its last r radicals to the front and insert the
appropriate vertex idempotent **before** them as the marked
coefficient in Y, with sign (−1)^{r(a−r)}. Sum to give σz.
Use tensors in vertex components throughout. The map σ
anticommutes with differentials. Indeed faces multiplying
the inserted idempotent by a neighboring radical cancel
between successive splits, since consecutive signs have
ratio (−1)^{a−1} and the cyclic last face has sign (−1)^a.
The remaining faces combine as the negative of σ applied
to the original differential. For a multiplication inside
the first a−r entries its index increases by 1+r and the
split sign changes by (−1)^r on reducing length by one.
For a multiplication starting among the last r entries
its index changes by 1−(a−r), including the former cyclic
last face, and the resulting split has r−1 moved radicals
and sign differing by (−1)^{a−r}. The face across the split
itself is absent. This accounts for every split of a
multiplied tensor. Products of two edge factors are zero.

Now βσ=1. The other connecting face occurs just when r
is the full final gap, moving the last edge along with it.
Its sign (−1)^{a+r(a−r)} is the negative of the rotation
sign (−1)^{(1+r)(a−1−r)}. Thus the connecting homomorphism
after σ is 1−T. The homology exact sequence proves (4).

If the cyclic word has primitive period d and is repeated r
times, there are d distinct ordered edge lists. T permutes
their summands cyclically. The cokernel in (4) is equivalently
the cokernel of 1−T^d on the homology for **one** ordered
list. This follows by successively identifying the summands
by T. In particular it does not involve division by r.


## 7. Exponential lower bounds on the prescribed locus

Fix a point on the locus and an accepting path whose list
vanishes there. Use W, d and P from §4 and take the cyclic
class of W^r. All K tests pass, including the empty segment
between the final separator and the next restart. Consider
Z for one ordered list in this class. Its homology contains
direct summands indexed by assignments of 0 or 1 to the
Pr matched pairs, with the following properties.

* The summand for j assigned ones has nonzero contribution
  to H_{dr−1+j}(Z).
* T^d carries the summands by the cyclic turn of the r
  periods, carrying the P choices within each period along
  with it.

Here are details of the equivariance used in this assertion.
In the multiple bar calculation of §6 one may insert the
same projective bimodule replacement at each occurrence
of a given edge, and then augment the gap bars. The first
comparison is a quasi-isomorphism by tensoring over split
vertex algebras at fixed gap degrees. For projective
bimodules the second is a quasi-isomorphism by the
independent regular factors at each junction on free
bimodules, then passage to summands and totalization.
These are the comparisons in §6 of the global dimension
proof, now made simultaneously at each period, so they
commute with the graded period turn. The operator on the
resulting cyclic tensor is the turn by one whole block
of suspended edge factors, with its graded signs.

Regroup the factors V,W implementing each binary push,
using here W in the sense of the second edge module from
that construction. The resulting trace separates as the two
stack traces and the K trace, by the exterior tensor product
description of their node algebras and operations. All
regroupings and replacements are made identically in the
r copies. For each stack separately the cut in its circular
word can be chosen so that its entire matching reduction in
§4 takes place within one period. Indeed after removing
internal pairs, cut between the remaining pops and pushes
and then reinsert the internal pairs. For an already empty
reduction no change of cut is needed. A cyclic change of
cut commutes with the full period turn, being rotation of
the same list of suspended factors. Thus on each stack one
may reduce each single period, then take r copies in the
trace. To see naturality under these reductions directly,
choose projective representatives for the period products.
An isomorphism with a sum of shifts of the regular bimodule
is represented by homotopy equivalences on such resolutions.
Use the identical equivalence on all r periods. Tensoring
and taking the ordinary cyclic trace on these projective
complexes then commutes with the graded turn by one period.
The same argument applies to the separated K factors at
the tests.

After reduction the two stack traces together give

    HH_*(B⊗B) ⊗ (k⊕k[1])^{⊗Pr}

before the overall shift. Each matching pair has supplied
one direct sum, with P positions repeated r times. The K
trace has a nonzero degree zero part by §3 and its grading
is preserved under the period turn. The node Hochschild
groups in this display are concentrated in degree zero.
These descriptions give precisely the two asserted properties.
Any graded signs are immaterial for the following count.

Choose r so that n+1 is as close as possible to r(d+P/2).
Set j=n+1−dr. Then j differs from Pr/2 by a bounded amount
as n tends to infinity for this chosen W. Among the

    binom(Pr,j)

assignments with j ones, at most r 2^{Pr/2} have period
strictly smaller than r, by summing over proper divisors.
Every free orbit contributes at least one dimension to the
cokernel of 1−T^d. Indeed successive summands in that orbit
are identified isomorphically and (T^d)^r=1. This works
also in characteristics dividing r. It follows from (4) that

    dim HH_n ≥ (binom(Pr,j) − r 2^{Pr/2}) / r.

The central binomial coefficient of order Pr is at least
2^{Pr}/(Pr+1). Moving a bounded distance from the middle
changes it by a factor bounded below by a positive constant
for large r, by adjacent coefficient ratios. Finally

    Pr/n → P/(d+P/2) ≥ 2/11

by (3). This proves (1).


## 8. Algebra restrictions and computability

Add the fixed table of the four dimensions proof for any
fixed nonhalting input as another component. Use no K
factor on this component. The fixed table is connected. Join
each weak component of the graph of §4 to it by one new
source with node algebra k and two outgoing edges. There
are no other edges at those sources. On the edge to the
component of §4 use a right vertex simple at an ordinary
control node of height zero. On the edge to the fixed
table use an indecomposable right projective at a stopping
control R with no outgoing edges. The latter projective
is simultaneously a projective over R and over the entire
fixed table. Ensure such a stop when choosing the input
for the fixed table, using the separate transition to a
stop in its construction.

By the cyclic calculation no new edge affects positive
Hochschild homology. On the right, projective resolutions
supported on the fixed component remain projective
resolutions since no new edge leaves it. Write e for
the sum of the vertex idempotents of the fixed component.
The right module A e
over the fixed table eAe is projective by this choice, and
the left module eA is its regular module over eAe. Thus
left induction A e ⊗_{eAe} − is exact and preserves
projectives, and restriction by e preserves projectives
and is a left inverse to induction. This verifies the left
infinite little dimension as well. Both big assertions follow.

The radical bound of §4 of the global dimension proof
increases by at most one when K is present. Indeed regular
K and twisted regular K contribute at most one radical
factor in total on the two sides. The separate edges
using J with two regular B factors admit at most 2+2+2
radical factors in addition to the edge itself. The new
source edges do not increase the bound. The full length
is attained on a binary pop with regular or twisted K,
as in that proof, since twisting preserves the radical.
Add a harmless isolated transition with its own source
and target before connecting if necessary to ensure such
a pop. This gives length 9 with K and 8 without.

Use vertex heights from §5 there, adding the K height 0 or 1
on the new graph and using height 2 for the extra sources.
Give an edge entry from vertex f on the left to vertex g
on the right degree 3+height(f)−height(g). This is
positive on the new source edges since the right support
in the fixed component has height at most 4 and the other
right support has height zero.
The heights are all between 0 and 7. The differences on
regular and twisted K are nonnegative, on a J edge at
least −1 since both B factors are regular there. Thus
the grading is positive, with the usual height grading
inside the nodes. The Gabriel quiver is loopless and
connected.

For the determinant calculation use the action of derived
tensor by I on projective classes of G, as in §5 there.
As before a long walk with nonzero action must avoid any
consecutive push then pop on either stack after erasing
operations on the other stack and ignoring identities.
Otherwise the product contains zero or a sum with a
shift. A walk with this avoidance consists, apart from
bounded end pieces and the acyclic connecting sources,
of at most three intervals where each stack has a fixed
sign. No node between operations can repeat within such
an interval. Such a repetition would give a closed walk
with all its repetitions executable on the stacks, since
each stack has at most one sign there. This is impossible
in either single copy by §2. A closed walk using both
copies must pass through an accepting path and a reversed
accepting path. The mandatory
stationary step from the start makes a push and pop on
the same stack, excluding constant signs. The fixed component
already has the required exclusion. Consequently the action
is nilpotent, giving graded Cartan determinant one and
inverse of degree at most 3(N−1)+7.

Finally §7 of the global dimension proof gives the two
subdivision versions. For chain length two use at most
eight complete chains and two extra arrows in a nonzero
path. For chain lengths twice the grading degrees, completing
the end pieces for counting purposes gives a bound
2(3·3+7)=32. With three edge factors at least two arrows
have been added at the ends. With fewer the bound is
at most 26. These descriptions give the asserted Loewy
and homogeneous bounds. For a family, formal arrows are
taken from the fixed vertex bases of the free radical
summand as in that proof, so specialization commutes
with the construction. Induction and restriction preserve
the infinitudes and the trace argument there preserves
all the positive groups.

For the claimed integral examples use lists consisting
of individual primes, or over ℤ[t] individual t−m for
the desired nonnegative integers m. To obtain the
field-independent undecidability result use the language
consisting of the empty word on halting and empty
otherwise, omitting K and the separators. The proof of
§7 is unchanged. The positive test is enumerable by
computing each finite Hochschild chain group over a
fixed prime field and its homology. No computable bound
on its first successful degree in terms of algebra
dimension could hold even on the tables with this
dichotomy, since testing to that bound would decide
halting.

All reductions are mathematical constructions of finite
tables from finite programs. No bounded computational
claim is needed.
