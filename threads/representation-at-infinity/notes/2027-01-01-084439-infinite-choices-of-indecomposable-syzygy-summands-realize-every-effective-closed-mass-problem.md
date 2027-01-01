# Infinite choices of indecomposable syzygy summands realize every effective closed mass problem

Date: 2027-01-01T08:44:39+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result

Fix a finite field. Start with a simple right module X over a
finite-dimensional algebra and consider the task of choosing

    X₀=X,       X_{n+1} a nonzero indecomposable summand of Ω X_n       (1)

forever. We use minimal syzygies. One can output canonical
representatives of isomorphism classes, or vertices in a
computably listed finite-branching tree of choices. Either
description can be converted effectively to the other.

**Theorem.** The possible Muchnik degrees of this problem
are exactly the Muchnik degrees of effectively closed subsets
of binary sequence space. Two sets of solutions have the same
Muchnik degree if each individual solution on either side
computes some solution on the other, with no requirement of
one uniform algorithm for all solutions.

The realizing algebras can be connected split basic of Loewy
length 8 with loopless quiver. The same integral tables work
over all finite fields. If the given set has no recursive
member the algebras can also have zero positive Hochschild
homology and positively graded Cartan determinant one.
One can take the empty set, corresponding to finite projective
dimension. In the nonempty case X has infinite projective
dimension.

In particular **there need be no computable infinite choice
of indecomposable syzygy summands**, even though the entire
minimal resolution is computable. There is one fixed algebra
over each finite field such that for every simple of infinite
projective dimension the following two assertions hold.

* Every infinite sequence (1) computes a binary diagonally
  nonrecursive function, hence is nonrecursive.
* Deciding finite projective dimension, even just among
  indecomposable summands of the syzygies of that one simple,
  is Turing-complete among computably enumerable problems.

The latter statement is about Turing reductions. It does
not assert many-one completeness. The same algebra may have
all four finitistic dimensions infinite and the Hochschild
vanishing above.

We use [the ordinary global dimension proof](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
with its [stack identities](2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md),
both proved/agent. We first relate actual syzygies to walks.
The reverse direction needs some care because a decomposition
at each finite level need not in general give a computable
choice of an infinite branch.

## 2. Resolutions indexed by walks

Take the graph with node algebra product G, edge sum I and
A=G⋉I from §§3–4 of the global dimension proof, now for any
binary machine. One can equally use the two-bit implementation
of [the four infinite dimensions proof, §2](2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md#2-a-reserved-stack-symbol).
No assumption about periodic walks is needed in §§2–4 here.
Write I_a for the bimodule of edge a. The global dimension of
every node algebra is at most six. We use right modules and
homological degrees.

For a finite module Y on one node, inflated to A, take a minimal
projective resolution P_∅ over the node. For each walk w from
it choose recursively a minimal complex of projectives P_{wa}
over the next node with a quasi-isomorphism

    P_{wa} → P_w ⊗_G I_a.                                             (2)

All are bounded in degrees 0 through 6(|w|+1) for P_w.
Indeed tensoring with an edge does not enlarge the range of
terms before replacement, and projective replacement costs at
most six. A bounded complex of finite modules over a node
admits such a replacement, for example by the usual successive
construction of a projective resolution of a complex, using
the global dimension at the top and splitting identity disks.
All choices can be made effectively over a finite field.

Induce each row P_w to A and shift by |w|. In addition to the
internal shifted differentials put a differential from wa to
w by (2) followed by inclusion of the edge summand in the
induction, extending A-linearly. Consecutive such differentials
multiply to zero by I²=0, and the shifts make the mixed terms
cancel. The resulting complex Q is a minimal A-projective
resolution of Y. Indeed over G each row before differential
splits as P_w plus P_w⊗_G I. Its latter pieces pair by (2)
with the first pieces of the successor rows in acyclic cones.
This leaves just P_∅. The augmentation to Y is A-linear.
Minimality follows from that of the rows and the edge images
in the radical.

For n≥7k all rows occurring in Q_n have length at least k,
by the bound above. The tail in degrees at least 7k therefore
splits into direct sums indexed by the walk prefixes of length
k. Here and below a tail has no differential out of its bottom
term. Passing to

    Ωⁿ Y = coker(Q_{n+1}→Q_n)

gives a decomposition by the same prefixes. Further syzygies
respect it, and at 7(k+1) it refines to the prefix decomposition
of length k+1.

## 3. A branch computes a surviving walk

Suppose (1) starts at an indecomposable inflated Y. Given its
sequence, choose at stage k a prefix w of length k such that
X_{7k} is a summand of the part of Ω^{7k}Y for that prefix.
At the next stage choose a one-edge extension with the same
property. This is possible since X_{7(k+1)} is a summand of
Ω⁷ X_{7k}, and is indecomposable, so Krull–Schmidt applies
to the refinement. Matching summands is effective over the
finite field. Each selected prefix has nonzero derived tensor
on Y. Indeed if its minimal P_w were zero, all descendant rows
would be zero.

In particular this works from every simple of A. Every simple
is inflated from one node. An infinite walk obtained this way
has all finite subwalks surviving. After a finite initial part
it runs through control nodes by whole instructions. Compactness
gives a realizing machine configuration. Moreover the walk
computes such a configuration in the Muchnik sense. The
interval of visited cells has at most two finite endpoints
which may be fixed as constants. Read each initial symbol
on its first visit, filling unused cells by zeros. This uses
the actual recorded states and symbols on the walk.

## 4. A surviving walk computes a branch

Start at a control node, of algebra R=B⊗B, with any indecomposable
projective Y of R inflated to A. Let ξ be an infinite walk
through whole instructions that is realizable on some tape.
We construct a branch from Y computable in ξ.

### The diagonal components of a map on a tail

Given an endomorphism E of the tail of Q in degrees ≥n, reduce
it modulo I. On each row with |w|>n the diagonal component is,
up to the shift, a chain endomorphism

    f_w:P_w→P_w.

For every extension wa with |w|>n one has in the derived category

    f_{wa} = f_w ⊗_G^L I_a                                            (3)

under the identification (2). Here and later a missing row
is regarded as zero.

For a proof write the differential as d₀+d₁ and the map as
f+g, separating the node entries from the edge entries in
the induced projectives. Thus d₀ is internal to the rows and
d₁ is the map to the preceding rows. The equality in edge
entries says that d₁ f and (f⊗1_I)d₁, as maps from the
reduction into its tensor with I, are homotopic by g. This is
just the degree-one part in I of the chain-map equation, since
I²=0. Restrict to the source row wa and project onto the w row
with the specific edge component I_a in the target. On the
first side only f_{wa} contributes, and on the second only f_w.
The internal differentials respect these projections. The rows
are above the cutoff, so the resulting homotopy is on the full
row complexes. This proves (3), with the shifts of (2).

### A persistence test along ξ

For each prefix w ending at a control node, reduce the two
binary stack words separately. There are no mismatches.
The remaining letters in each stack consist of pops followed
by pushes. Append in each stack the pops matching all its
remaining pushes, in the required order. Call this auxiliary
tensor Z_w. It is an R-bimodule. These additional operations
are used only for a test of the map, without any need for
those edges in the graph.

Then P_w⊗_R^L Z_w is a nonzero sum of shifts of projective
right R-modules. Indeed the products of matching pairs give
regular plus shifted regular. Only initial unmatched pop
modules F_i can remain. Tensoring any vertex projective on
its active B factor with F_i gives the free module B^r, by
the explicit left action on F_i. We started with such an
exterior tensor of vertex projectives. Call f_w successful
if it gives a nonzero map on homology after these auxiliary
pops and one further derived tensor with R/rad R.

Success persists at all later control prefixes of ξ. To see
this let wv be one. In each stack, v followed by the auxiliary
pops for wv reduces by internal matches to the auxiliary pops
for w, followed possibly by some additional pops. In detail,
the pushes pending at w must all be consumed, either during v
or by the final test. After deletion of pairs internal to the
suffix, these pending pushes require the first remaining pops,
in their fixed order. The pushes created in v cannot remain.
Thus by (3) the new tested map before semisimple reduction is
obtained from the previous one by further pops and sums with
shifts. A successful map on a sum of shifted projectives has
a nonzero scalar component between copies of a single vertex
projective in one degree, in a decomposition into indecomposables.
Indeed these projectives have endomorphism ring k and after
semisimple reduction only such components can be detected.
On further tensor by pops that component becomes a nonzero
scalar identity on a nonzero projective, so remains detectable.
All identifications used here act on input and output by the
same isomorphism. This proves persistence.

### Choosing the next summand

Begin with the identity on Q, successful at every control
prefix by the preceding calculation. Inductively keep an
idempotent endomorphism E of the tail in degrees ≥n selecting
a minimal resolution of the chosen X_n, and a control prefix
w with |w|>n witnessing success. Truncate one more degree
and decompose the selected resolution of Ω X_n into resolutions
of its indecomposable summands. This splits the truncated E
into a finite sum of orthogonal idempotents. Choose a longer
control prefix w' of ξ with |w'|>n+1. By persistence the
truncated E is successful there. The test is additive on maps,
so at least one of the summand idempotents succeeds there.
Use the first such to choose X_{n+1} and the next E.

These are finite computations at a time. More explicitly,
to split the tail of a minimal resolution for a decomposition
of its bottom cokernel, take the direct sum of the minimal
resolutions of those summands and lift the given isomorphism.
The comparison maps are isomorphisms degree by degree by
minimality. They can be chosen by projective lifting successively
in each degree, in a fixed order, without deciding anything
about the infinite future. This gives computable idempotents
in each requested degree. Only finitely many degrees of E
are needed to test a given finite prefix. The rows and all
auxiliary tensor computations are bounded. It follows that
the construction really computes a sequence (1) in ξ.


## 5. Realizing the degrees

Use Jeandel, [*On Immortal Configurations in Turing Machines*,
HAL lirmm-00663457v1](https://hal.science/lirmm-00663457v1/document),
§1.1 and Theorem 2, printed pp. 2,4,8–9. For every effectively
closed set P of binary sequences there is a machine whose
immortal configurations have exactly its Muchnik degree.
The conversion to a binary tape in §2 of the global dimension
proof respects the degree. An encoded configuration is computable
in its original, and from any immortal encoded configuration
one reaches a block boundary in bounded time and can decode
the tape, replacing unused encodings by a fixed letter.

Make A as above. To allow all control-node choices from **one
simple**, take the one-point triangular extension adding a new
right projective whose radical is

    Y = ⨁_v R_v,

one regular right module per control node, inflated to A.
Concretely use the algebra with diagonal k,A, upper right Y
and lower left zero. The new vertex simple X has ΩX=Y,
and old right projective resolutions persist. The extension
remains split basic connected and loopless. Its Loewy length
is still 8, since Y(rad A)⁵=0, with at least one ordinary
pop edge ensured by including a finite transition if necessary.
All the operations have the same integral definitions as before.

Given any solution of (1), after the first step §3 computes
an immortal configuration, hence a member of P. Given a
member of P, take a configuration computable in it and the
resulting walk, choose an indecomposable projective at its
starting control, and use §4. This gives the reverse reduction.
If P has no recursive member there is no recursive immortal
configuration and hence no recursive sequence of transitions.
Thus §§5–6 of the global dimension proof apply. The one-point
extension preserves the determinant by triangularity and
positive-degree Hochschild homology by the normalized cyclic
complex since the new vertex belongs to no directed cycle.
One can extend the positive grading by the usual grading of
each node regular projective on the right, shifted to positive
degrees in Y. The one-point extension has the same determinant
calculation for this grading. If P is empty there is no infinite
walk and the algebra has finite global dimension.

Conversely for a finite algebra over a finite field and a
chosen simple, list indecomposable summands at each step by
finite search. The tree is computable and finitely branching
with a computable list at every vertex. Its infinite paths
can be coded as a closed set of binary sequences with
computably enumerable forbidden prefixes. For instance use
a block of at least one bit at every stage large enough for
the listed alternatives and reject unused codes. This proves
the claimed classification. Nonemptiness is equivalent to
infinite projective dimension, since at least one summand of
every infinite-pd syzygy has infinite pd.

## 6. The finite-pd problem along one resolution

Take P to consist of binary functions f with

    f(j) ≠ φ_j(j)     whenever φ_j(j) is defined,

for an effective standard enumeration of partial recursive
functions. This is a nonempty effectively closed set and has
no recursive member. Use the two-bit version if desired.
By §3 every sequence (1) from any simple of infinite pd
computes such a function. For the added vertex this was
just proved, and the old simples all start on individual
nodes, possibly at an intermediate instruction.

For completeness, the proof of infinite finitistic dimensions
in §§3–4 of the [four dimensions note](2027-01-01-083838-all-four-finitistic-dimensions-infinite-with-zero-positive-hochschild-homology.md)
uses only immortality and the nonexistence of recursive
immortal configurations. Thus before the optional one-point
extension all four dimensions are infinite with the asserted
Hochschild vanishing. One may use this original algebra for
the assertion about **every** simple of infinite pd.

Fix any such simple. Code every vertex of its summand tree
by a finite list of child indices, and let W be the set of
valid vertices with finite-pd endpoint. This is computably
enumerable by computing resolutions. An oracle for W computes
an infinite branch by always choosing the first successor
outside W. Thus W computes a binary function f as above.

We recall the short diagonal argument giving Turing completeness
in this case. Let f=Γ^W and W_s be the increasing finite stage
approximations. For each program e use the recursion theorem
to get an index j of a partial program which ignores its input,
waits for e to halt on empty input, and then at the first stage
s at or after this halt where Γ^{W_s}(j) terminates within s
steps, outputs that answer. With oracle W one can simulate
Γ^W(j) to completion and find a stage t after its running
time when all its positive oracle answers have entered W_t.
At every s≥t its computation with W_s is then identical.
Consequently e cannot halt later than t, since this would
give φ_j(j)=f(j). Testing e up to t decides its halting with
oracle W. This proves the claimed lower bound. A code for
an indecomposable module alone in place of a tree vertex
also suffices as an oracle query, by computing that module
from the vertex. In either coding the promised positive
instances are enumerable.

All computability assertions in this note are mathematical
existence and reduction statements. No bounded computation
or empirical claim is used.
