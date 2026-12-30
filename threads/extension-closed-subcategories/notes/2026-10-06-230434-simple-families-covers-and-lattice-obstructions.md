# Simple families, covers, and the extension-closed lattice

Date: 2026-10-06T23:04:34+09:00
Agent: Codex /root
Status: proved/agent for the deductions and explicit examples below, using
the existing agent string-closure and cut theorems. Not independently
audited or owner-checked. Literature inputs are distinguished below; no
novelty assertion is made.

## Scope

The owner requested investigation of the lattice of extension-closed
subcategories, classification by modules or intrinsic simples, covers,
mutations, convex geometry, and finiteness, using strings as a playground.
Throughout, subcategories are full, additive, isomorphism-closed and
summand-closed. Modules are finite left modules over an Artin algebra,
or finite-dimensional representations of the displayed quiver over a
field. Exact structures are inherited. This note treats the finite
classification and lattice questions. The companion
[finiteness note](2026-10-06-230434-finiteness-and-a-boolean-band-interval.md)
treats approximation and representation-infinite behavior.

## 1. Filtrations and the general lattice

Write L_E(A) for the inclusion poset of extension-closed subcategories,
and e(X) for extension-and-summand closure. Write Filt X for modules
admitting a finite filtration with factors in X. Then

    e(X) = add Filt X,
    meet_i C_i = intersection_i C_i,
    join_i C_i = e(union_i C_i).

For the first equality, extensions of filtered objects are filtered.
If U and V are summands of filtered U'=U+U'ᶜ and V'=V+V'ᶜ, an
extension E of V by U becomes an extension with endpoints U',V' after
adjoining the split complements U'ᶜ+V'ᶜ to E. Thus add Filt X is
extension-closed. This also proves the finitary property: membership
in e(X) uses only finitely many members of X. Consequently L_E(A) is
a complete algebraic lattice; its compact elements are exactly e(M)
for finite modules M. Here compact means that containment in a join
already holds in the join of finitely many of its terms.

Every C satisfies

    C = Filt simp(C).

Indeed, a nonsimple nonzero object has a nontrivial exact decomposition
inside C, and induction on ambient composition length constructs a
simple filtration. This includes representation-infinite C. Thus the
intrinsic simples really determine C, without taking extra summands.

This does not say that simp(C) is the unique irredundant set generating
C under e. Summand extraction can create intrinsic simples absent from
an original generating family. Nor must intrinsic simples be bricks:
the sole simple of add A for A=k[x]/(x^n), n>1, is A itself.

Enomoto, *Schur's lemma for exact categories implies abelian*,
arXiv:2002.09241v1, `source/arxiv-source.tex`, lines 299–374,
checks the precise distinction: semibricks correspond to length wide
subcategories, and a length exact category has a semibrick of simples
exactly when it is abelian with its standard exact structure. The
filtration observation above also appears there at lines 320–321.
Thus imposing a semibrick condition would classify a proper special
case of the present problem.

## 2. A classification by families of strings

Let A be a representation-finite string algebra over any field. A family
B consists of distinct strings modulo inversion. Define T(B) as follows:
a string w belongs to T(B) if its coefficient vertices can be partitioned
into consecutive nonempty pieces, each spelling a member of B or its
inverse. The separating coefficient edges are deleted. A one-piece
partition is allowed, and trivial vertex strings are allowed pieces.
Every w must obey the original relations of A. Equivalently, T(B) is
the closure under admissible arrow joins alone.

**Theorem.** Families B which occur as simp(C) are exactly those satisfying:

1. No member of B has a partition into two or more B-pieces.
2. Whenever two words in T(B) admit an admissible elementary overlap,
   both crossed middle words belong to T(B).

For such B the corresponding category is

    C_B = add{M(w): w in T(B)} = Filt{M(b): b in B}.

In particular, taking the basic direct sum of the members of B gives
a module parametrization of every extension-closed C in this finite
setting. It is a filtration parametrization, not a rigidity condition.

**Proof.** T(B) is arrow-closed by concatenating partitions. Condition 2
and the established local closure theorem make C_B extension-closed.
Condition 1 says exactly that a word b in B has no cut into two members
of T(B): a cut would concatenate their B-partitions, and a nontrivial
partition yields such a cut. Every w in T(B) outside B has such a cut.
The full string cut theorem therefore identifies simp(C_B) with B.
Each chosen partition can be built by arrow sequences, so C_B=Filt B.

Conversely, take B=simp(C). Repeated allowed cuts express every selected
string as a partition into members of B. Hence ind C=T(B), condition 1
holds by simplicity, and condition 2 holds by extension closure. ∎

The dependencies are the
[local closure theorem](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md)
and the [full cut theorem](2026-10-03-000616-cut-propagation-and-string-simples.md).
Neither an elementary monoid presentation nor Jordan–Hölder is assumed.
The criterion includes repeated arrows and is finite since A has only
finitely many strings. It starts from proposed simples and uses word
partitions and overlaps; it does not assume a selected closed support.
No reduction to pairwise conditions on B alone is established.

### Equioriented type A

For Q:1→2→…→n, represent I[i,j-1] by an edge i→j on {1,…,n+1}.
Given an increasing directed graph H, let R be its strict reachability
relation. Then H parametrizes an intrinsic-simple family precisely when:

- H is the transitive reduction of R;
- whenever i<k<j<l, i R j and k R l imply i R l and k R j.

The indecomposables of C are I[i,j-1] for i R j; the simple modules
are the edges of H. Reachability is the partition condition, and the
displayed crossing completion is exactly overlap closure. Adjacent
intervals are handled by transitivity. Thus this is a concrete class
of naturally labelled posets with a condition on crossing edges.

The underlying interval extension criterion is already in Mazorchuk,
*On the number of extension closed additive subcategories for uniformly
oriented A_n quivers*, arXiv:2607.00651v1, `source/paper.tex`, lines
439–471. That source uses complex representations; our arbitrary-field
scope here follows from the existing string theorems. Section 12 of
that paper, lines 2366–2837, studies atoms, coatoms and irreducibles of
the same lattice. Its convex topologies should not be confused with
anti-exchange convex geometries.

## 3. Covers and what a mutation must change

For C⊊D, every object of D\C of smallest ambient length is an intrinsic
simple of D. Otherwise both terms of a proper exact decomposition are
shorter and belong to C, forcing its middle into C. In particular,
simp(D)\C is nonempty.

If C⋖D is a cover, then for every indecomposable X in D\C,

    D=e(C union {X}).

Thus a missing intrinsic simple of D always generates an upper cover
over C, but it need not be the only such simple.

There is a complete finite recognition rule. For fixed C set
D_X=e(C union {X}), X outside C. The upper covers of C are exactly
the inclusion-minimal members of {D_X}. If D_X is minimal, every
Y in D_X\C has D_Y=D_X; conversely a cover clearly has this property.
Equivalently, under the preorder X≤_C Y iff X∈D_Y, its minimal
equivalence classes are the sets ind(D)\ind(C) of cover additions.
For finite-type strings these sets can be computed by arrow and overlap
closure, and the new simple family is then given by the cut test.

This is an exact cover construction, not a local exchange-sequence
theorem. In particular it does not identify covers by deleting a
single indecomposable, and it does not claim a bounded-size exchange
of intrinsic simples.

### One cover replaces arbitrarily many simples

For n≥3 and Q:1→…→n, put

    C_n = add{I[1,j], I[2,j] : 2≤j≤n},
    D_n = add(C_n union {S_1}).

The interval extension formula shows that both are extension-closed:
overlap middles still start at 1 or 2 and end at least at 2; after
adding S_1 the only new arrow middles I[1,j] are already present.
Their supports differ only by S_1, so C_n⋖D_n.

Every displayed interval is simple in C_n. A cut at 1 would require
S_1, while any later cut requires a suffix starting at least at 3,
which is absent. In D_n each I[1,j] has the cut S_1,I[2,j]; the
I[2,j] remain uncut. Therefore

    simp(C_n) = {I[1,j], I[2,j]:2≤j≤n},
    simp(D_n) = {S_1} union {I[2,j]:2≤j≤n}.

A single upward cover removes n−1 old simples and inserts one new
simple. This is unbounded even in hereditary type A. A mutation theory
on the basic sums of intrinsic simples must allow such exchanges.

### A cover can have two missing upper simples

Take the gentle algebra with α:2→1, a loop β at 1, and β²=0.
Put R=k[β]/(β²), with basis u=β,v=1. Consider representations

    P=(R,0),
    Q=(R,k),     α(1)=v,
    M=(R,k),     α(1)=u,
    I=(R,k²),    α the vector-space isomorphism k²→R.

The order in each pair is (vertex 1,vertex 2). The seven indecomposables
are these four, the two ambient simples, and the length-two arrow
module with β=0. This list follows directly from the strings:
two trivial words, β, α, αβ, αβ⁻¹, and αβα⁻¹, modulo inversion.

E=add{P,Q,M,I} is the class where vertex 1 is free over R and α is
injective. Both conditions are preserved by extensions and summands:
extensions of free R-modules split, and injectivity is preserved by
the diagram of the two vertex exact sequences. The list proves the
description. All four are intrinsically simple in E, because every
nonzero object of E has vertex-1 dimension at least two, while each
of the four has that dimension exactly two.

Let C=add{P,Q}, the category of projectives. There are exact sequences

    0→M→P+I→M→0,
    0→P→M+Q→I→0.

For the first, use r↦(βr,r) at vertex 1 and the line ku at vertex 2;
its quotient is M. For the second, embed P diagonally in R+R at
vertex 1; the quotient arrow has independent images of the two
vertex-2 basis vectors and hence is I. Thus adding either M or I to C
forces the other, and C⋖E. Both M and I belong to simp(E)\C.

This is the four-object example in Enomoto,
*The Jordan–Hölder property and Grothendieck monoids of exact categories*,
arXiv:1908.05446v3, `source/arxiv-source.tex`, lines 3031–3168.
The source records the category and sequences for monoid noncancellation;
the cover interpretation here is a deduction. A unique simple label
for every extension-lattice cover is therefore false, even for a
representation-finite gentle algebra.

## 4. Convex geometry and semidistributivity fail already in A₃

Again use 1→2→3, and abbreviate I[i,j] by ij and S_i by i. Put

    C=add{1,3,12,123},    X=2,    Y=23.

The interval criterion shows C is extension-closed. The sequences

    0→3→23→2→0,
    0→23→123+2→12→0

give

    e(C+X)=mod A=e(C+Y),     X,Y outside C.

This violates anti-exchange. It also proves that C is a coatom adding
two indecomposables at once. The join-semidistributive law fails with
C, add X and add Y: the two joins equal mod A but add X∩add Y=0.
The meet-semidistributive law already fails in A₂: for
Z=add 12, U=add 1, V=add 2 one has Z∩U=Z∩V=0 but
Z∩(U∨V)=Z. Hence the full extension lattice is not generally
semidistributive in either direction.

It need not be graded either. In A₃ there are saturated chains of
length five and six. For length five add, in order, 123,12,3,1, then
pass from C to mod A. For length six add, in order,
123,2,12,23,1,3. Every intermediate support is closed by the same
interval criterion; all steps except C⋖mod A add one object.

The first warning also appears in the one-loop string algebra
k[x]/(x³): its extension lattice is 0<add A<mod A, while both
k and A/(x²) generate mod A. The self-extension with middle
k+A gives the latter assertion. This example separates intrinsic
simples from irredundant extension-and-summand generators.

A useful positive boundary remains. Suppose that, over an Artin
algebra, every nonsplit extension between indecomposable endpoints
has indecomposable middle. Binary detection then generates e using
rules whose conclusions have strictly larger composition length than
each premise. If Y∈e(C+X)\C with Y≠X, a finite derivation has a
dependency path from X to Y, so length(Y)>length(X). The reverse
containment is impossible. Thus e is anti-exchange, and in finite
type its closed supports form a convex geometry. More generally the
same proof applies to any complete implication basis admitting a
strictly increasing rank on dependency edges. No necessity is claimed.

For example, k(1→…→n)/rad² has only vertex simples and length-two
edge modules, and its sole nonsplit binary rules adjoin an edge module
from its two endpoint simples. It lies in this positive boundary.

For a finite closure system, anti-exchange is equivalent to every
cover adding exactly one ground element. One direction follows by
applying anti-exchange to two elements in a cover difference. For the
other, a mutual-forcing pair over C generates D; any maximal proper
closed subset of D containing C must omit both elements, producing
a cover with difference at least two. This explains precisely what
the A₃ example obstructs.

## Research boundary

The finite string classification by proposed simple families is complete
at the existing agent evidence level. The cover construction is also
complete but requires closure computation. A categorical mutation rule
using module maps or approximations, avoiding that global saturation,
is not supplied. The examples require such a rule to allow multiple
upper simple labels and unbounded changes of simple generators.
Characterizing the algebras for which the natural extension closure is
anti-exchange remains open in this investigation. These are structural
questions, separate from the shelved generic-overlap monoid route.

## Canonical implications

Record the proposed-simple-family classification, the complete cover
construction with its mutation obstructions, and the failure of convex
geometry and semidistributivity in finite-type strings. Record the new
owner-directed lattice investigation without changing the status of the
completed intrinsic-simple/JHP theorem or resuming the shelved route.
No computation, manuscript edit, or data artifact was used.
