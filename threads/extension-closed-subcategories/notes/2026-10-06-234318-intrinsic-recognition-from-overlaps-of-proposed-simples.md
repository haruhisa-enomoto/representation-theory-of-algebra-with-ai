# Intrinsic recognition from overlaps of proposed string simples

Date: 2026-10-06T23:43:18+09:00
Agent: Codex /root
Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. Dependencies on earlier agent theorems are explicit.
No novelty claim.

## The recognition problem

Let A be a representation-finite string algebra over any field. Let B be
a family of distinct strings modulo inversion, proposed as the intrinsic
simples of an additive, summand- and extension-closed subcategory.

There is a recognition test involving only occurrences of B-words inside
the input words and inside elementary overlap middles of input pairs.
It does not compute Filt B or any completed support. In particular, it
does not test overlaps between arbitrary words in the arrow closure of B.

The key new statement is that overlap checks on B propagate through
arbitrary arrow concatenations. This converts the earlier
partition/completion characterization into an intrinsic input test.
It also has a global extreme-ray formulation after passing to a fixed
finite cover of the ambient algebra.

Every subcategory in this note is full, additive, isomorphism-closed and
summand-closed, with the inherited exact structure. A trivial string is
a nonzero vertex module. All word occurrences, orientations and original
monomial relations are retained.

## 1. A finite test on input words and input pairs

For a fixed valid string w with r coefficient vertices, label its
coefficient vertices 0,...,r−1. Define a finite increasing graph G_B(w)
on boundary positions 0,...,r as follows:

    put an edge a→b precisely when the consecutive coefficient vertices
    a,...,b−1 spell a member of B or its inverse.

This is literal substring matching. The edge between two consecutive
blocks of vertices is deleted when they are viewed as separate words.
There is no assertion here about filtration membership or a generated
subcategory.

**Theorem 1.** B is exactly the intrinsic-simple family of an
extension-closed subcategory if and only if:

1. For every b∈B, the edge 0→r in G_B(b) has no alternative directed
   path from 0 to r.
2. For every admissible elementary overlap with its two endpoints in B,
   each of its two middle words w has a directed 0-to-r path in G_B(w).

In condition 2 the endpoints may coincide, and all overlap occurrences
and choices of inverses must be checked. Both middle words must satisfy
the original relations, as part of admissibility. There is no arrow-
extension condition and no repetition of the test on newly obtained
words. The test graphs are built only for the original B-words and the
overlap middles of original B-pairs.

The corresponding subcategory has indecomposables precisely the valid
strings w for which G_B(w) has a path from 0 to r. That last statement
describes the answer; running it on all ambient strings is not a
prerequisite to recognizing B.

These conditions are not a claim of pairwise compatibility in the sense
that admissibility of every two-element subfamily suffices. The paths
may use other members of the full proposed family.

## 2. Propagation through arrow concatenations

Write T(B) for the valid strings admitting a partition of their coefficient
vertices into consecutive B-pieces. Thus membership is equivalent to the
path test just defined, and T(B) is closed under every valid arrow join.
We use T(B) in the proof, not as an input to the recognition procedure.

**Lemma.** If the middles of all admissible overlaps between members of
B lie in T(B), then T(B) is closed under all admissible overlaps.

**Proof.** Induct on the sum of the numbers of coefficient vertices of
the two endpoints x,y∈T(B). Fix B-partitions of both. If both partitions
have one piece, this is the hypothesis. Otherwise choose a cut between
two pieces in one endpoint.

First suppose the cut is in x. Use the overlap conventions

    x=LmR,   y=PmQ,   e=LmQ,   f=PmR,

where m is a factor occurrence in x and a submodule occurrence in y.
Boundary arrows point out of m in x and into m in y. At least one
of L,P and at least one of R,Q is nonempty, and the two middles e,f
are valid. Denote the two pieces of the chosen cut of x by A,B', from
left to right. Both pieces still lie in T(B).

If the cut lies in L, including its joining edge to m, write
B'=L'mR. Overlap B' with y along m. The middles are L'mQ and f,
both valid subwords of the original middles. This is an admissible
overlap except possibly when L'=P=empty; in that case L'mQ=y and
f=B' are already in T(B). In the admissible case the endpoint size
has strictly decreased, so induction puts both middles in T(B).
Joining A to L'mQ now gives e. Thus e,f∈T(B).

If the cut lies in R, including its joining edge from m, overlap
A=LmR' with y. Its middles are e and PmR'. Apply induction, or in
the degenerate case R'=Q=empty note that e=A and PmR'=y. Joining
PmR' to B' gives f.

Finally suppose the cut deletes an edge a inside m, writing
m=m_- a m_+, with both m_- and m_+ nonzero words. Then

    A=Lm_-,    B'=m_+R.

If a points from left to right, m_+ is a submodule occurrence in y
and a factor occurrence in B'. Overlap B' with y along m_+.
Its middles are m_+Q and f. This overlap is two-sided: y has a
left arm containing a, and the original overlap has a right arm.
Induction applies because B' is strictly shorter than x. Joining
A to m_+Q gives e.

If a points from right to left, overlap A with y along m_-.
Its middles are e and Pm_-. The same argument applies, and joining
Pm_- to B' gives f.

All smaller overlaps have the required factor/submodule boundaries.
Every new middle is an original middle or a subword of one, so no
new violation of a monomial relation occurs, including a nonquadratic
relation. All arguments retain the specified occurrences.

If the chosen cut is in y, use the dual construction: vector-space
duality reverses the arrow directions and exchanges the roles of x
and y. The resulting smaller overlap translates back to an overlap
in the original algebra with strictly smaller endpoint size. Apply
the same induction there. Thus the proof does not assume that a
dual closure statement has already been established. ∎

This is a use of the local diagrams in the existing
[cut-propagation proof](2026-10-03-000616-cut-propagation-and-string-simples.md#2-propagating-a-cut-through-an-overlap).
The new induction replaces its assumption of an already extension-closed
support. It is not the shelved generic-overlap selection route: there is
no assertion about changing arbitrary prescribed extension diagrams,
generic orbits, or a Grothendieck-monoid presentation.

## 3. Proof of recognition

Assume the two conditions of Theorem 1. The lemma makes T(B) closed
under admissible overlaps; it is arrow-closed by construction. The
finite-type string closure theorem (thread claim 13) therefore makes
C=add T(B) extension-closed.

Condition 1 says that a member of B cannot be cut into two T(B)-words:
such a cut concatenates two paths to give an alternative path in its
test graph. Every word in T(B) outside B, on the other hand, has such
a cut by taking any nontrivial B-partition. The full string cut theorem
(thread claim 20) therefore gives simp(C)=B.

Conversely, suppose B=simp(C). By the cut theorem, recursively cutting
any nonsimple selected string expresses it as a consecutive partition
into B-pieces. Hence ind C=T(B). Simplicity gives condition 1. An
admissible overlap between members of B has both its middles in C,
so their B-partitions give condition 2. This proves Theorem 1.

Thus the only use of a completed support is internal to the proof.
The actual recognition data are finite word occurrences and elementary
maps between proposed strings.

## 4. A single cone on a finite cover

There is a geometric formulation without a separate graph for each test
word. Fix L bounding all A-string arrow lengths. Choose the finite
regular quiver cover F:Ã→A constructed in
[the local closure note, section 3](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md#3-a-finite-cover-without-short-undirected-cycles),
whose underlying graph has no nonempty reduced closed walk of length at
most 2L+2. Lift the original monomial relations. This construction is
independent of B and works over every field.

Every valid string upstairs has length at most L and is a thin path.
The full induced graph on its vertices is that path, with no extra
edges. Let B̃ be all lifts of the members of B, and put

    K(B̃) = cone{dim b̃ : b̃∈B̃} ⊆ R^(Q̃_0).

For any lifted string w̃,

    dim w̃∈K(B̃)  iff  w is partitionable into B-pieces.             (3)

To prove the nontrivial implication, express dim w̃ as a nonnegative
sum of generator vectors. Positivity forces every generator used to
be supported on w̃. As its full induced support is a path, these
generators are exactly interval occurrences of B-words on w̃. The
interval-vector flow argument from
[the linear Nakayama note](2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md#1-interval-vectors-as-flows)
turns the nonnegative real expression into a partition of that path.
The converse is immediate by adding the vectors of the pieces.

Distinct lifted strings have distinct, nonproportional dimension vectors:
the induced path support determines the word up to inversion. Consequently

    each dim b̃, b̃∈B̃, spans an extreme ray of K(B̃)
      iff condition 1 of Theorem 1 holds.                           (4)

Indeed, failure of extremality means membership in the cone of the
other generators; the proof of (3) then gives a proper partition.
Conversely a proper partition witnesses failure of extremality.

**Theorem 2.** With this fixed cover, B is an intrinsic-simple family
if and only if:

- all dim b̃, b̃∈B̃, span extreme rays of K(B̃); and
- for each admissible elementary overlap between members of B̃, the
  dimension vectors of both middle strings lie in K(B̃).

This follows from (3), (4) and Theorem 1. Every specified overlap
downstairs lifts compatibly after choosing the lift of a vertex in
its common occurrence. Its crossed words then lift as well. Conversely
an overlap upstairs projects occurrence by occurrence. Deck invariance
of B̃ and its cone makes the choice of sheet irrelevant.

In particular, only the lifted candidate simples and their pair-overlap
middles enter the test. The finite cover need not be constructed in
an implementation: the local word graphs in Theorem 1 compute exactly
the required extreme-ray and membership conditions on the relevant
supports. No cone of unknown weights on all ambient indecomposables is
being solved.

## 5. Recovering the lattice geometrically, and limits

For an extension-closed C let C̃ be the additive support of all lifts
of its strings, and let K_C be the cone of their dimension vectors.
The cut theorem and (3) show that K_C is generated by the lifts of
simp(C), and that

    w∈ind C  iff  dim w̃∈K_C

for any lift. Its extreme rays are exactly the lifts of the intrinsic
simples. Thus C↦K_C is an order embedding of the entire extension-closed
lattice into the inclusion poset of deck-invariant polyhedral cones
on this fixed finite cover. Intrinsic simples correspond to deck orbits
of extreme rays. The cones in its image are characterized by Theorem 2
when their extreme generators are lifted string vectors.

This does not make the original extension closure a convex geometry in
the anti-exchange sense. The existing A_3 counterexample remains valid.
Nor does it assert that intersections or sums of arbitrary cones give
the lattice operations without further conditions.

Ordinary dimension vectors downstairs are insufficient: in the known
four-simple gentle example, the two nonisomorphic intrinsic simples Q
and M both have vector (2,1), lying between the rays of P and I. The
cover separates their word occurrences. This is why the cone in
Theorem 2 is taken upstairs.

The recognition criterion still requires concrete string presentations,
their occurrence maps and the original relations. It is not yet a
general Hom-theoretic axiom for arbitrary Artin algebras. Bands and
representation-infinite string algebras are outside its proven scope.

## Canonical implications

Replace the former finite-string completion criterion in the current
claim catalog by Theorem 1 and its cone form. The former result remains
correct, but checking all overlaps in T(B) is no longer necessary.
The owner's stronger intrinsic-recognition objective now has a complete
answer for finite-type string algebras. General Artin and representation-
infinite string recognition remain open. Linear Nakayama algebras retain
the stronger description in ordinary dimension space: a valid union of
crossing proposed simples must itself be a proposed simple.
