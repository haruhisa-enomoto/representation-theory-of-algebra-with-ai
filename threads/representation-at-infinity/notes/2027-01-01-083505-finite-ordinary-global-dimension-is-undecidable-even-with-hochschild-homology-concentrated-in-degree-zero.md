# Finite ordinary global dimension is undecidable even with Hochschild homology concentrated in degree zero

Date: 2027-01-01T08:35:05+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result

There is a computable map from programs e on empty input to
finite free **integral** multiplication tables A_e such that over
**every field simultaneously**

    gl.dim A_e < ∞       iff       e halts.                           (1)

The same tables have all the following properties on every fiber.

* They are connected split basic, of **Loewy length exactly 8**.
  The Gabriel quiver has no loops.
* The Cartan determinant is 1, also for the graded Cartan matrix
  of a specified positive grading. Its inverse has degree at most
  3(N−1)+6 for N simple modules.
* HH_n(A_e)=0 for every n≥1 and HH₀(A_e)=k^N.

One can instead use loopless quivers without parallel arrows
and Loewy length at most 17, preserving connectedness, (1),
the ungraded Cartan determinant and the Hochschild assertions.
In another version one can in addition use **homogeneous path
relations** with the usual length grading and graded Cartan
determinant 1, with Loewy length at most 29.

Consequently finite global dimension is Σ⁰₁-complete on
prime-field tables interpreted over any fixed field, even
with the indicated promises. The same holds for integral
tables with the displayed construction valid uniformly in
the characteristic. No computable function of dimension,
number of simples or input length bounds the finite values.
In fact, among tables of **each exact dimension n**, the finite
global dimensions eventually exceed every given computable
bound in n, in the sense of their maximum. This last assertion
also holds under either of the two additional quiver restrictions.

For the existence of bounds in terms of dimension, the earlier
tower lower bounds and the relation to Schofield and
[FDA23-043](../../fd-atlas-problem-resolution/status/FDA23-043.md)
see the [tower theorem of /root](2027-01-01-071604-finite-global-dimension-beyond-every-fixed-tower-of-exponentials.md).
We use its derived tensor criterion for ordinary square-zero
extensions in §1 there, based on the earlier
[line calculation](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md#2-a-sharp-bound-for-the-construction),
both proved/agent. The edge operations here are the
[stack identities](2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md)
at the same status. In particular a surviving product does
not require a realization by paths of points in a projective
variety. No difference Nullstellensatz is used.

For comparison, the [Kong–Liu–Shen source record](../../han-counterexample-paper-review/LEDGER.md)
gives infinite global dimension with the same positive-degree
Hochschild vanishing over ℂ by a different method. Our negative
instances give such examples by integral tables with a uniform
radical bound in every characteristic. The decision problem
persists when all the inputs have this vanishing.

## 2. Machines with no recursive infinite runs

We use the immortality problem for a Turing machine with a
two-sided infinite tape, a finite alphabet and a partial
deterministic transition. Every state and tape is a possible
start. A transition reads the scanned letter, writes a letter,
changes state and moves by −1,0 or 1. An undefined transition
stops the machine. Immortality means existence of some infinite
run. By compactness this is equivalent to arbitrarily long
finite runs. Indeed the starting configurations permitting h
steps form a nested sequence of closed sets in the compact
product of the state set and the tape space, determined by
the interval [−h,h] and the state.

The undecidability theorem is due to
[Hooper (1966)](https://doi.org/10.2307/2269811).
For the precise strengthening used here we use
[Jeandel, *On Immortal Configurations in Turing Machines*, HAL lirmm-00663457v1](https://hal.science/lirmm-00663457v1/document),
§1.1 and Theorem 1 on printed p. 2 and the construction of
Theorem 2 on printed pp. 5–9, particularly Lemmas 2–4 and
the two implications of the proof on p. 9. We spell out the
uniformity needed in the reduction. The construction there
starting with a **recursive forbidden language L** gives an
effective machine with the following properties.

1. A two-sided word avoiding L gives an immortal configuration.
2. Every immortal configuration computes a one-sided word,
   infinite to the left or right, avoiding L.

These statements are used in the proof there before deducing
the Muchnik equivalence. The counter machines are obtained from
the tests for a forbidden factor, in the two orientations. Thus
one can supply the decider for L directly, without any uniform
choice of the auxiliary subshift in Jeandel's Theorem 3.
The machine has finite control and one head on two tracks,
that is, a single finite product alphabet. The choice of a
half-line in the second assertion need not be computable
uniformly in the configuration. The source of the immortality
model was also compared with
[hexagon:2612.00734v1](https://hexagonmath.org/pdf/2612.00734v1#page=92),
TeX lines 2268–2314. The Jeandel construction gives the
additional exclusion of recursive configurations needed below.

Here is a direct choice of forbidden language. Let D₀,D₁ be
disjoint computably enumerable sets such that no recursive
binary sequence w satisfies w_j=b on D_b for b=0,1. For example
if the j-th partial program on input j produces a bit, put j
in the set asking for its opposite. There are sequences w
satisfying the requirements, without the recursiveness condition.

For a word of length n≥1 put r=⌈log₂ n⌉. Allow the word if for
some a modulo 2^r and some w₀,…,w_{r−1} satisfying the requirements
enumerated in the first n steps, its letters at positions
0≤i<n are

    w_j    whenever    i−a ≡ 2^j  modulo 2^{j+1},       j<r.

At a residue equal to a modulo 2^r impose nothing. This is a
finite test. Forbid words failing it. Some two-sided word
avoids all these bans, by taking a fixed w satisfying all
requirements and assigning w_j to integers of 2-adic valuation
j with either bit at zero. The test allows translation of
the residue a, so every factor passes.

No recursive word infinite in either direction avoids the
bans. Indeed apply the tests to increasing intervals exhausting
the word, translating the residues to its fixed coordinates.
By a diagonal subsequence one obtains compatible residues a
modulo every power of two and a single sequence w satisfying
all requirements, with the indicated letters at all positions
having a finite valuation relative to a. If the word were
recursive then w would be recursive. Of the two parity
classes, one has constant value w₀ and the other contains all
the later values, hence is nonconstant. Search for differing
values to determine the nonconstant class and read the other
one. Within the nonconstant class repeat on its two subclasses
modulo four and so on. Each search terminates since a sequence
satisfying the requirements cannot be eventually constant.

For program e augment the bans by all length n words whenever
e halts within n steps. Denote the resulting recursive language
by L_e. The machine from Jeandel is immortal iff e never halts
and has **no recursive immortal configuration** in either case.

We may take a binary alphabet. Encode a tape letter in a fixed
positive number of bits and use bounded sequences of states to
read a block, stop on unused codes, write a block and move to
the next prescribed block. The private states of a single
instruction have an acyclic control graph. Every infinite
computation reaches a block boundary in its designated initial
phase, enabling projection to a genuine computation. Unvisited
blocks with unused codes may be replaced by a fixed valid letter.
This projection preserves existence of an immortal configuration
and takes recursive tapes to recursive tapes. The converse
simulation is immediate.

Finally **no infinite transition sequence is recursive** if
it records the states and scanned symbols. Otherwise the
visited positions form an interval, whose finite endpoints,
if any, may be fixed as constants. The original symbols at
visited positions can be obtained on their first visit by
simulating that sequence. Filling the rest by zeros would
give a recursive immortal configuration.

## 3. Ordinary edges

Use homological grading. Let B,F_i,U_i be as in the stack
identities including the integral construction in §6 there.
Write b=dim B, r for its matrix multiplicity, and
u_i=∑_j dim (U_i)_j. These are absolute constants. Use

    R=B⊗B,        D=k(2→1→0)/(paths of length two),
    L=R⊗D.

These directed algebras have respectively 9,3,27 simples,
dimensions b²,5,5b², global dimensions ≤4,2,6, and Loewy
lengths 5,2,6. Indeed tensor products of the simple resolutions
give the bounds, and the radicals are sums of the radical ideals
from the factors by the split semisimple quotients. Their
vertex heights are the sums of the individual vertex heights
0,1,2 on B and 0,1,2 along the indicated D line. We use
these heights in §5.

In a directed graph of algebras, an edge v→w carries a
B_v–B_w-bimodule for action on right modules. Products are
derived tensors in traversal order. At nodes with algebra R
each stack uses its own tensor factor. A pop acts by F_i
on its factor with the ordinary regular bimodule on the
other. For a push use the three-term complex Y given by U_i
on its factor with regular on the other. The two factors
compose independently by exterior tensor products of resolutions.
A walk of such operations has nonzero product exactly when
executable on some pair of stacks, by (1) of the stack proof.

To use only ordinary bimodules, implement Y by two successive
edges through a private copy of L. More generally **any**
R–R-complex in degrees 2,1,0 works here. Use

    R → L       V=R⊗S,
    L → R       W=Y₂ ⊕ Y₁ ⊕ Y₀,

where S is the simple **right** D-module at vertex 0 and W
uses the left D-action with spaces Y_i at i and differential
as arrow actions. This commutes with both R-actions, and d²=0
gives the relation. The right projective resolution of S is

    e₂D → e₁D → e₀D.

Tensored with R it gives V⊗_L^L W ≃ Y as R-bimodules, with
the superscript L denoting derived tensor. Thus the two edges
have the required effect in every surrounding product.

An edge from R to R doing nothing uses R. All the displayed
ordinary modules are finite free over the integral base before
specialization, with bases in their vertex components.


## 4. The graph and its size

Keep the current state and scanned bit in finite control.
Two stacks hold the cells strictly to the left and strictly
to the right, nearest first. At a step right, push the written
symbol onto the left stack and pop the next bit from the
right stack. Do the reverse at a step left. At a stationary
step push the written bit onto the left stack and immediately
pop the same bit, recording that bit as the new scanned bit.
These rules work for arbitrary infinite stacks. Add a disjoint
finite control state with transitions directly to a stopping
state if necessary, to ensure at least one defined instruction.

Use a node R for each state-bit pair v, including the stopping
pairs. For each defined instruction at v use nodes and edges

    R_v → L_v → R'_v → R_{v'},

the first two edges implementing the push, the third the pop.
At a moving step there are two possible last edges for the two
symbols, each going to the corresponding successor control.
At a stationary step include just the specified last edge.
This graph exactly simulates the instructions between the
control nodes R_v. Add one more R node for each control pair,
arrange the new nodes in a directed chain and draw an edge
from each new node to its corresponding control node. Use
identity operations on all these new edges.

Let n be the number of state-bit pairs, p the number with
defined instruction, p_i the number pushing i, and a the
number of last edges (p≤a≤2p). Set

    G = product of all node algebras,
    I = sum of all edge bimodules with their given supports,
    A = G ⋉ I,                      I²=0.

This is an ordinary finite free integral table. At every fiber

    N = number of simples = 18n+36p,
    dim A = b²(4n−1+7p+3ra) + b(p₀u₀+p₁u₁).                         (2)

Indeed there are 2n+p copies of R and p of L. There are
2n−1 identity edges, p copies of V of dimension b², p edges
of dimension b u_i and a edges of dimension 3r b². The radical
is rad G⊕I. The split basic condition follows, and the Gabriel
quiver is connected since the node quivers are connected
and every nonzero edge contributes to the radical modulo
its square by Nakayama. It is loopless since the node algebras
are directed and every graph edge joins distinct nodes. Using
composition order the quiver arrows across nodes go opposite
the direction in which right modules traverse the edges.

Let m be the supremum of the ordinary walk lengths with nonzero
derived tensor, including the zero-length walk. Then

    m ≤ gl.dim A ≤ m+6(m+1).                                         (3)

This is the [path rule](2027-01-01-071604-finite-global-dimension-beyond-every-fixed-tower-of-exponentials.md#1-a-path-rule-for-square-zero-extensions)
with sides exchanged. For the argument, the derived tensor
powers of I over G are sums over all walks. For a bounded
complex X over G inflated to A, resolve by a bounded complex
P of G-projectives. Use the exact sequence of complexes

    0 → P⊗_G I → P⊗_G A → P → 0.

After derived tensor with the semisimple quotient the first
map is zero. Indeed its target is already projective termwise
and the inclusion is into the radical, so precomposing with
a projective replacement and reducing gives zero. This yields
the recurrence for the highest nonzero degree of the derived
semisimple tensor

    p_A(X)=max{p_G(X), 1+p_A(X⊗_G^L I)}.

Start with G for the lower bound since the walk products have
nonnegative homological degrees and nonzero ones have a nonzero
semisimple tensor. Start with each simple for the upper bound,
using at most six new resolution degrees at each step and at
most six for the last semisimple tensor.

If h is the supremum of run lengths from arbitrary configurations,
then

    3h ≤ m ≤ 3h+n+4,                                                 (4)

with the infinite convention. Indeed every run gives a surviving
walk. Conversely a surviving walk has all subwalks surviving,
by associativity. Remove at most n initial chain edges and at
most two edges at either end to obtain whole instructions.
The stack criterion realizes this segment from an actual
configuration. By §2, h is finite exactly on halting inputs,
proving (1).

The algebra has (rad A)⁸=0. For a product using I there can be
only one such factor. On identity edges the radical factors on
either side number at most four in total for a nonzero product,
and similarly for V since S is simple. For a pop the active
B factor allows at most two radical factors on each side,
the passive regular B factor at most two altogether. For W,
the active left B allows at most two, and the passive regular
B at most two altogether. On Y_j the active right module is
a sum of Q_{2−j} and so admits at most 2−j right radical factors.
One D radical factor on the left is possible only starting
at j≥1, since it acts by the differential. These last two
bounds still total at most two, since right actions commute
with left actions. Thus at most six radical factors accompany
the one from I. Equality occurs on a pop edge. The two unit
arrows on the left of F_i compose to the identity of the
common right module, which admits a nonzero radical-square
action on the right. Use also a nonzero radical-square action
on the passive regular factor. This proves the exact length.

## 5. The absence of periodic products and the Cartan matrix

No nonempty closed walk has nonzero derived tensor on all its
repetitions. Otherwise rotate the walk to start at a control
node, using the subwalk property on arbitrary repetitions.
All repetitions of the prescribed periodic transition
sequence are realizable by the stack criterion. The closed
conditions on the initial tape are nested and have a common
solution by compactness. This gives a recursive infinite
transition sequence, contrary to §2. In fact there is no
recursive infinite walk all of whose finite subwalks survive,
by the same argument.

Write C_X for the matrix (dim e_i X e_j) over the vertex
idempotents, for X=G,I or A. Then

    T = C_I C_G⁻¹

is nilpotent. Indeed C_G is triangular with diagonal ones
in a vertex order. On rows of right projective classes
T is the map of −⊗_G^L I, by evaluation on projectives.
Its powers sum the maps of the walks. Each complete push
followed by a pop on the same stack, with no intervening
operation on that stack, makes the entire walk map on
classes zero. The passive operations on that segment
act on the other tensor factor and the active pair gives
either zero or the sum of the regular bimodule and its
shift.

Remove partial pushes at the ends of a walk if necessary.
If no such pair occurs, the signs on each stack are first
all pops then all pushes, allowing empty parts. Split the
walk at the changes of sign, into at most three intervals.
In each interval no R node can repeat. A repetition would
give a closed walk of whole operations where each stack
only pushes or only pops. Every repetition of that closed
walk would survive, since all required initial symbols can
be supplied. This has just been excluded. Hence walks with
nonzero map on classes have bounded length, as asserted.
In particular T^N=0.

Give each vertex its ordinary height l in the node algebra,
using 0,1,2 in order along each of the three-vertex lines and
adding on tensor factors. Thus 0≤l≤6. Give e_i G e_j degree
l(i)−l(j), and give e_i I e_j degree 3+l(i)−l(j).
Multiplication is homogeneous. This is positive off the
semisimple diagonal. Indeed for a pop the active difference
is at least −2 and the passive difference nonnegative.
On V the D vertex in the right support has height two and
the R difference is nonnegative. On W a summand at D vertex
j has left D height 2−j and active right B support of height
at most 2−j since it uses Q_{2−j}. Thus the height difference
is nonnegative there. Identity edges also have nonnegative
difference.

For the graded Cartan matrix let Δ=diag(t^{l(i)}). Then

    C_A(t) = Δ (1+t³T) C_G Δ⁻¹.

Consequently its determinant is 1, with inverse of degree
at most 3(N−1)+6. Evaluation at t=1 gives the ungraded
assertion.


## 6. Hochschild homology

We give the trace argument to cover arbitrary characteristic,
including closed walks with a nontrivial period. Write

    Tr_C(M) = M ⊗_{Cᵉ}^L C

for the derived trace of a C-bimodule complex, using the
left-right actions in the appropriate order. For a cyclic
list of composable bimodules one can take this trace after
their derived product starting at any cut. The result is
unchanged by cyclic rotation. Indeed choose bounded bimodule
projective replacements, possible here since the node algebras
are split of finite global dimension, as are their tensor
products with the opposite node algebras. Ordinary tensor
products of successive such projectives are projective over
the endpoint pair, as seen on free bimodules. Now the ordinary
trace is the tensor product over k modulo balancing at every
junction, including the last, and graded cyclic permutation
gives the isomorphism. The same argument with exterior
products gives

    Tr_{B⊗B}(M⊗_k N) ≃ Tr_B(M) ⊗_k Tr_B(N).

The derived trace along **every nonempty closed walk** is
zero. Rotate to a control node and compose the pairs
implementing pushes. In either stack separately one can now
cyclically reduce adjacent push-pop pairs inside the trace.
Discard identities, and on a match use (1) of the stack
proof, retaining the sum with a shift. On a mismatch the
trace vanishes. If neither stack has a cyclic mismatch, each
reduces to a circle of only pushes or only pops, or the empty
circle. Then all repetitions are executable. In detail,
rotate a stack word to cut away from a selected pair and
delete the pair in each period. Arbitrary repetitions of
the reduced word being executable implies the same for the
word with the pair reinserted. Rotation does not affect
the all-repetitions test by taking subwords of longer
repetitions. Induct on the deletions and combine the two
independent stacks. The resulting all-repetitions conclusion
contradicts §5.

Here is why the closed-walk traces suffice. Let S be the span
of all vertex idempotents in A and J=rad G. The relative
normalized Hochschild complex has terms

    A ⊗_{Sᵉ} (J⊕I)^{⊗_S h},                h≥0,

with the usual product differential including the last face.
It computes ordinary Hochschild homology since S is split
semisimple, by the normalized relative bar resolution.
Decompose according to the total number d of factors in I,
including the marked first factor A. The differential preserves
d because I²=0 and JI+IJ⊆I. At d=0 one obtains the complex
for G. Its positive terms vanish since its quivers are directed,
and degree zero gives the span of the vertex idempotents after
taking the S-balancing.

For d>0 first take the subcomplex where the marked coefficient
is in I. Its summands are indexed by ordered closed walks with
that first edge specified. Between two successive edge factors
are any number of factors J from the intervening node. This
is the multiple normalized bar complex for the cyclic tensor
of the indicated edges, shifted by d−1. In the quotient the
marked coefficient is in G. The same description now inserts
one additional regular node bimodule at the mark, with shift d.
Faces multiplying the marked coefficient and an adjacent I
factor have disappeared in the quotient, precisely as required
for the normalized bar complex with that additional bimodule.

For an explicit verification, at each junction use the normalized
node resolution with terms C⊗_{S_C}(rad C)^{⊗_{S_C} j}⊗_{S_C}C
for its node C and its vertex algebra S_C. Balance the outer
factors with the adjoining edge modules and use the same
construction at the last junction. Its faces multiply neighboring
radical factors or act at either end. These are exactly the
surviving Hochschild faces. The degree shift counts the unmarked
distinguished bimodule factors, each contributing one to the
Hochschild degree. Equivalently suspend those factors in the
total complex to obtain the alternating Hochschild signs,
including the rightmost face acting on the mark. Inserting
projective resolutions of the edge modules before doing this
does not change homology, since each fixed tuple of junction
degrees uses just tensors over split vertex algebras. With
these resolutions in place one may contract the junction
resolutions to their augmentations to compute the derived
cyclic trace. This follows first for free edge bimodules,
where the adjacent copies of the node algebras are independent
regular factors, then for projectives and bounded complexes
by summands and totalization. All resolutions at the junctions
are bounded by directedness.

Both parts at d>0 therefore vanish in homology by the trace
calculation. There is no division by the length of a walk or
by a stabilizer. This proves the Hochschild assertion.

## 7. Removing parallel arrows, and a homogeneous version

We describe the subdivision in detail since we want one integral
table with a quiver independent of the characteristic. Choose a
basis of rad A in all vertex components over ℤ, using the paths
in the node tables and bases in the edge terms. In this sentence
rad A refers to the integral summand specializing to the radical.
Use **one formal arrow for each basis vector**, even for vectors
that lie in higher powers of the radical. The old presentation
has laws replacing each composable pair by its product in this
basis, possibly zero. They present A since they reduce each
word of length at least two to a linear combination of single
arrows or zero. Each arrow has distinct endpoints,
though several may have the same ordered pair of endpoints.

Replace each formal arrow α by its own chain of length q_α≥2,
and expand the laws using complete chains. Write A' for the
result and e for the sum of the old vertices. All relations are
between old endpoints and lie in the arrow ideal squared.
There are no loops and no parallel arrows. Between old vertices
the algebra is exactly A. More generally a path going through
old vertices has unique initial and terminal incomplete pieces,
with the span of the middle part given by the corresponding
vertex component of A. The other paths lie entirely inside
one chain. This describes a direct basis. Indeed multiples
of the expanded relations act only on the middle part, with
the specified incomplete pieces fixed. Paths avoiding old
vertices occur in no relation. In particular this construction
again gives a free integral table with these same descriptions
after specialization.

Write C=C_A. For a new vertex on the chain of α let its old
source and target be those of α. Let P be the matrix selecting
the old source in the row of each new vertex and Q the matrix
selecting the old target in its column. Then, with old vertices
listed first,

    C_{A'} = ( C    C Q     )
             ( P C  H+P C Q ),

where H is block triangular with one block per chain, the
path matrix for its new internal vertices, with ones on the
diagonal. This follows by the path description, including the
zero-length path at an old vertex in the middle. Hence the
determinant is one. The same formula, weighting the incomplete
pieces by their lengths and H by internal lengths, gives the
graded determinant statement when the expanded laws are
homogeneous and C uses the grading by chain lengths.

As left A=eA'e module, eA' is projective by the incomplete
pieces, and likewise A'e as right A-module. Thus restriction
X↦eX takes projectives to projectives, and induction A'e⊗_A−
is exact, preserves projectives and restricts back to the
identity. In particular gl.dim A'≥gl.dim A. Each new vertex
simple has projective dimension one. Indeed the unique arrow
leaving the vertex identifies the next vertex projective with
the radical of its projective by the path description. The
kernel and cokernel of A'e⊗_A eX→X are supported on new
vertices only, so have projective dimension at most one.
This gives

    gl.dim A ≤ gl.dim A' ≤ max{gl.dim A,2}.

For Hochschild homology in positive degrees use the normalized
complex relative to all vertices. Alternatively the following
bimodule calculation also accounts for degree zero. Multiplication

    A'e ⊗_A eA' → A'

is injective with image the span of paths going through an old
vertex, by exactly the basis above. The derived tensor on the
left gives the same result. Taking derived trace over A' gives
the derived trace of eA'⊗_{A'}^L A'e=A over A, by cyclic
rotation. This identity also holds here without a finite global
dimension assumption. Resolve the two bimodules by bounded-below
complexes of bimodule projectives in homological grading and
use the same degreewise cyclic tensor argument as in §6.

The quotient of A' by the image is the product H' of the path
algebras on the internal chains. Its derived trace as an A'-
bimodule is the Hochschild complex of H'. For detail, tensoring
the displayed multiplication triangle with H' over A' gives
H'⊗_{A'}^L H'≃H', since H'e=0. Thus by cyclic rotation the
trace of H'=H'⊗_{H'}^L H' over A' gives the trace of H' over
itself. This has homology only in degree zero, of dimension
the number of new vertices. The trace triangle now gives all
the Hochschild assertions for A'.

For constant q_α=2 any nonzero path has at most seven complete
chains between old vertices and at most two extra arrows, so
the radical seventeenth power vanishes. For homogeneous relations
take q_α twice the degree in §5. This is at least two and
the expansions are homogeneous. A complete segment between old
vertices with nonzero product has at most one edge factor from
I, with the other arrows inside nodes. Enlarge a path by the
missing parts of its at most two end chains **for counting
length only**. This word has at most three edge factors in
total. Its expanded length is at most 2(3·3+6)=30, by telescoping
the heights. If there are three edge factors at least two
arrows have been added at the ends, and otherwise the same
bound improves to 2(2·3+6)=24. A path lying inside one chain
satisfies the bound as well. Hence the radical twenty-ninth
power vanishes. This proves admissibility of both quivers.

## 8. Computability and growth in every dimension

The positive test is enumerable by computing projective
resolutions of the simples, or the bimodule resolution of the
diagonal over a perfect prime field. Over a prime field, finite
global dimension is equivalent to finite bimodule projective
dimension of the diagonal, by separability of the semisimple
quotient, and is unchanged under arbitrary field extension.
Equivalently use minimal resolutions of simples after splitting
over an algebraic closure. For the constructed split tables
one can just use the displayed radical and resolutions of the
vertex simples. Thus (1) proves completeness as stated.

Here are details of the growth quantifier. Use ordinary program
codes permitting a literal binary constant, and any one of the
constructions above. There is a computable strictly increasing
sequence d_m exceeding by at least two the dimensions of all
tables obtained from programs of length at most m. One can
compute this by the finite list of constructions, without
running the programs. Given a total computable bound f, put

    g(m)=max{f(n): 1≤n≤d_{m+1}}.

By the parameterized recursion theorem there are programs
e_m of length O(log(m+2)) that construct their own machine
of §2, test whether its h in (4) satisfies h≤g(m), and
**halt exactly when that test fails**. The test is finite
by trying all starts on the interval visible in g(m)+1
steps. Explicitly a fixed program template on its own text
and a literal m can form the code consisting of the template
applied to that same text and m. This is the usual self-
application proof and only the literal varies.

The test must fail by (1), since success would mean finite
global dimension and a nonhalting program. Hence the global
dimension is finite and by (3)–(4) exceeds g(m) over every
field simultaneously, also after either subdivision. For all sufficiently
large m the length of e_m is at most m. For d_m≤n<d_{m+1}
pad the table to dimension n. Each increment of two or three
is obtained by adding a new source with one or two arrows
into distinct old vertices and killing all products involving
a new arrow and another radical element. All increments of
at least two are possible. Old projective resolutions persist
and the new simple has finite projective dimension. The new
vertices do not enter a positive-degree cyclic Hochschild
chain, and the Cartan calculation only adds a triangular
block. The quiver and radical bounds persist, as does
homogeneity in the path-graded version. The padded global
dimension therefore exceeds f(n), proving eventual domination.
