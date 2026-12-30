# Projectives from peaks and valleys in common string matches

Date: 2026-10-16T09:55:09+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked
Question: simple-projective-recognition

## Result and scope

Let A=kQ/I be a finite-dimensional string algebra over any field, with all
its original monomial relations. The construction below takes two string
words w and x as input. It uses only arrow labels, orientations, substring
occurrences, and avoidance of the forbidden paths in I. Repeated vertices
and arrows are retained as distinct occurrences.

For a representation-finite A and a full additive, summand- and extension-
closed subcategory C, let B be the intrinsic simple strings, recognized by
the allowed-arrow-cut criterion. The resulting projectivity criterion is:

> M(w)∈C is projective in C exactly when every compatible maximal common
> match of w⁺ with a string in B has at least as many peaks as designated
> valleys.

Here w⁺ is obtained by adding at most one outward arrow at each end of w.
The definitions of designated valleys and compatibility are given below.
No projective module, kernel, Hom space, or extension middle term has to be
constructed to apply the criterion. A compatibility check with the relations
is necessary even when testing against intrinsic simples.

Serves: the owner's request for a condition depending only on string
combinatorics and preferably simpler than absence of short exact sequences.
The proof eliminates the auxiliary matching graph of the preceding note.
The resulting condition has one counting inequality, though its setup is
longer than that of the arrow-cut simplicity criterion. No assertion of an
optimal or uniquely simplest formulation is made.

## 1. Outward completion and the distinguished positions

View w as its labelled coefficient path, with each edge carrying its actual
quiver-arrow direction. A **peak** is a position with no incoming coefficient
arrow. An **internal valley** has two incoming coefficient arrows.

At each endpoint, add one arrow pointing from that endpoint to a new outer
position, if this gives a valid string. The arrow must differ from any
already incident outgoing arrow, and the enlarged word must avoid all
relations. Do not continue further along that new arrow. Call the result w⁺.

For a nontrivial string, at most one such choice exists at either end. At
an endpoint with an outgoing edge there is at most one unused outgoing
arrow. At an endpoint with an incoming edge, uniqueness of continuation
gives at most one possible outgoing arrow, which longer relations may
exclude. The two endpoint additions are compatible: if both are possible,
they are separated by a turn. For a trivial string, use all outgoing arrows
at its vertex, placing two on opposite sides, or a single one on either
side. The choice of left and right changes the result only by reversal.

Designate the following positions of w⁺:

- every internal valley of the original w;
- each newly added outer position.

Call these the **designated valleys**. An original endpoint that receives
no new arrow is not designated. The peaks of w⁺ are exactly those of w.
Between consecutive designated valleys there is exactly one peak.

At a designated valley d, its **incoming legs** are the full directed paths
from the adjacent peak or peaks to d. An original internal valley has two
legs; a newly added endpoint has one. All legs have positive length.

## 2. Common matches and the relation check

A **maximal common match** is a pair of occurrences of the same labelled,
oriented interval in w⁺ and x, allowing reversal of how an interval is read,
extended as far as possible at both ends. Match arrow identities as well as
directions and quiver vertices. Distinct occurrences are distinct matches.
A one-vertex match is not maximal if any incident arrow can be matched;
do not create an extra zero-length match by choosing the opposite reading
direction at that vertex.

Equivalently, for a completely unambiguous word-only definition, take pairs
of equal-vertex positions in the two words and join them whenever their
incident arrows have the same label and direction. Each component is a
path projecting injectively to an interval of each word. Its two projected
occurrences are one maximal common match. This is just ordinary substring
matching; it does not use the auxiliary graph from the preceding note.

Suppose d is a designated valley in a match and t its corresponding position
in x. Starting at t, take each maximal nonempty directed run r pointing away
from t in x. There are at most two. Require:

    for each such r, at least one incoming leg p at d
    has concatenation p followed by r avoiding I.                 (2)

There is no requirement when no arrow points away from t. Call the common
match **compatible** when (2) holds at every designated valley it contains.
This checks at most two outgoing runs against at most two incoming legs
at each designated valley. It tests actual forbidden subpaths, including
relations of length greater than two.

Write b(H) for the number of designated valleys and p(H) for the number of
peaks in the w⁺ occurrence of a maximal common match H.

## 3. Counting theorem

**Theorem.** For any two string modules over A,

    dim_k Ext¹_A(M(w),M(x))
      = #{compatible maximal common matches H : b(H)>p(H)}.       (3)

Whenever b(H)>p(H), necessarily b(H)=p(H)+1. In particular, for C and B
as in the scope statement,

    M(w) is projective in C
      iff p(H)≥b(H) for every compatible maximal match
          between w⁺ and every x∈B.                              (4)

The graph construction, projective cover and extension spaces occur only
in the proof, not in the input or procedure of (4).

### Proof

Use the [marked matching-path theorem](2026-10-16-094550-projective-recognition-by-marked-matching-paths.md).
Its kernel generators correspond exactly to the designated valleys d of
w⁺. The paths p_ji in that theorem are exactly the incoming legs p here.
Indeed internal generators are the differences at internal valleys;
outer generators start at the first extra arrow after an endpoint or on
an unused outer arm. Outward completion draws precisely these first
arrows, without drawing any further part of the ambient projective.

An outgoing path q acts nontrivially on the kernel generator at d exactly
when p followed by q is nonzero for at least one incoming leg p. On the
coefficient vector at t in M(x), q acts nontrivially exactly when it is a
prefix of an outgoing directed run from t. It follows that the allowed
matches of the previous theorem are precisely the pairs (d,t) satisfying
(2). Checking maximal outgoing runs suffices: every shorter run is a prefix
and any forbidden subpath remains forbidden on extension.

The old graph joins two such pairs exactly when the entire interval between
consecutive designated valleys, including its unique peak, is matched.
It marks a pair when a peak matches and exactly one of that peak's
neighbouring designated-valley legs matches. A missing neighbouring
designated valley at an original unextended end also counts as the
absence of that leg.

Now fix an ordinary maximal common match H. If it contains a designated
valley and any peak, each designated valley in it is joined by a whole leg
inside H to some peak in H. Every outgoing run from the corresponding
position in x can follow this leg inside x, so (2) holds automatically.
This also follows directly by restricting the corresponding peak map.
In particular, every match containing at least two designated valleys is
automatically compatible. An incompatible match can contain only one
designated valley and no peak.

Consequently a compatible H with b(H)≥1 supplies exactly one component
of the old graph: its b(H) designated matches are joined consecutively
across the intervening b(H)−1 peaks. Conversely, a component of that graph
extends uniquely to one ordinary maximal common match. To see uniqueness,
extend the matched coefficient arrows in both directions. At each position
the arrow identities and directions make this deterministic; all common
incident arrows at a one-vertex match must be included. If the extension
reaches another designated valley, the intervening peak puts it in the
same graph component. No further allowed valley can be skipped.

Of the p(H) peaks, exactly b(H)−1 lie between consecutive designated
valleys. Each remaining peak, before the first or after the last such
valley, gives a mark on that component. There are at most two. Thus the
component is unmarked exactly when

    p(H)=b(H)−1.

Matches with b(H)=0 have no component and cannot satisfy b(H)>p(H).
The marked-path counting theorem now proves (3). Vanishing against B is
equivalent to vanishing against C by finite simple filtrations and the
long exact sequence, as in the preceding note. This proves (4).

### A shorter way to run the relation check

The proof shows that only matches with b(H)=1 and p(H)=0 need the check
(2). A match with more valleys than peaks and at least two valleys already
is compatible. Matches with p(H)≥b(H) cannot obstruct projectivity and
need no relation check. Thus the practical procedure is:

1. Complete the endpoints and list maximal common matches against B.
2. Discard matches with at least as many peaks as designated valleys.
3. A remaining match with at least two valleys is an obstruction. For a
   remaining one-valley match, apply (2); it is an obstruction exactly
   when it passes.

## 4. Illustrations and the necessity of relations

For 1→2→3 and C=add{I12,I23,I123,S2}, all four indecomposables are
intrinsically simple. If w=I12 then w⁺=I123, with peak 1 and designated
valley 3. Its maximal match with I23 is the interval 2→3: one designated
valley, no peak, and no outgoing run at 3. This detects nonprojectivity.
For w=S2, the completion is 2→3, with peak 2 and designated valley 3.
Matches containing 3 against I23 and I123 also contain 2, so the inequality
holds. Matches against the other two simples contain no designated valley.
This detects relative projectivity of S2. For I23 and I123 there are no
designated valleys, so the condition holds immediately.

The compatibility condition cannot simply be dropped, even against
intrinsic simples. Let Q have arrows a:1→2 and b:2→1, with relations
aba=bab=0 (paths are written in traversal order). Let w=a and W=M(w).
The projective cover of W has word ab, with kernel S1. Since the socle
of W is S2, Hom(S1,W)=0, hence Ext¹(W,W)=0. Therefore C=add W is
extension-closed with split exact structure, and W is both intrinsically
simple and relatively projective. This is a symbolic argument over every
field, not a bounded computation.

But w⁺=ab. There is an isolated common match of its final vertex 1 with
the initial vertex 1 of w. It has one designated valley and no peak.
Its incoming leg is ab and its outgoing run in w is a. The concatenation
aba is forbidden, so this match is incompatible and (4) correctly ignores
it. Omitting (2) would falsely declare W nonprojective.

## 5. Dependencies, literature and canonical consequence

The short literature check reused the local catalog entry and source for
Brüstle–Douville–Mousavand–Thomas–Yıldırım,
[*On the combinatorics of gentle algebras*, arXiv:1707.07665v2](https://arxiv.org/abs/1707.07665v2).
Its connecting/two-sided-map and cohook constructions are nearby antecedents,
but the arbitrary monomial relations and arbitrary extension-closed C here
are not replaced by gentleness or torsion-class hypotheses. The checked
source locations and scope distinction are in the preceding note; a focused
public search did not supply a matching full-scope theorem. This is not a
claim of literature novelty.

The load-bearing mathematical inputs are the preceding marked-path proof
and the established finite filtration by the arrow-cut intrinsic simples.
The present passage to maximal common matches and the relation test is a
constructing-agent proof. There is no covering construction or independently
commissioned audit. No code, QPA run, or data output was needed, and no
manuscript was edited.

## Canonical implications

Replace claim 40's auxiliary-graph formulation by the stronger word-only
count (3) and criterion (4), keeping the prior note as proof evidence.
The owner's required string-combinatorial criterion is now available at
proved/agent. Its aesthetic comparison with the much shorter simplicity
criterion remains a matter for the owner; no further research target or
manuscript revision is inferred.
