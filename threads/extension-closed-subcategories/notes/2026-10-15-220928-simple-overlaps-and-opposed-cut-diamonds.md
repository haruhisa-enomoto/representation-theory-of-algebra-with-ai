# Two structural obstructions to Jordan–Hölder for string subcategories

Date: 2026-10-15T22:09:28+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked
Question: structural-string-jhp

## Scope and theorem

Let A=kQ/I be a representation-finite string algebra over any field, and let
C be full, additive, isomorphism-, summand- and extension-closed in mod A.
Representations use maps M(a):M_s→M_t. Arbitrary monomial relations and repeated
arrows or vertices are allowed. Write B for the intrinsic-simple strings of
C, modulo inversion. By the covering-free simplicity theorem these are
exactly the selected strings with no allowed arrow cut.

The owner requested a structural JHP criterion beyond chosen recursive factor
vectors and tests on every elementary relation. We prove that only two kinds
of obstruction are needed: an elementary overlap between simple strings, or
an incompatible pair of factorizations of one word into simple strings.
The latter has a precise orientation restriction once the first is excluded.

For a valid word w with n coefficient vertices, number its boundary positions
0,…,n. Put an edge i→j when its coefficient positions i,…,j−1 form a word in
B, and label that edge by the corresponding member of B. This is the
**occurrence graph** G_B(w). A path describes a consecutive partition into
simple strings; its labels form a multiset, with inversion identified.

A **directed diamond** is a pair of distinct directed paths with the same
initial and terminal positions and with no common internal vertex. It is
**unbalanced** if its two edge-label multisets differ. These words describe
ordinary configurations in a labelled graph; no categorical intersection
property is being assumed.

**Theorem.** The following are equivalent:

1. C has the Jordan–Hölder property.
2. Both of the following obstructions are absent:
   - an admissible elementary overlap with both endpoints in B;
   - an unbalanced directed diamond in G_B(w), for any valid ambient string w.

If the first obstruction is absent, every directed diamond has all its cuts
on one path pointing in one direction along w, and all its cuts on the other
path pointing in the opposite direction. Thus, in condition 2, it suffices to
exclude unbalanced diamonds of this opposed orientation.

All occurrences and both extension orientations are included in the overlap
test, and the two endpoint modules may be isomorphic. An overlap is admissible
only when both crossed words satisfy I. The diamond concerns a literal word
interval; equality of labels always means isomorphism of strings, not equality
of their positions.

Equivalently, B has no admissible mutual overlap and is uniquely decipherable
**up to permutation of factors**, among valid concatenations with joining
arrows. This is not a claim of uniqueness of the cut positions themselves.

Serves: the owner's directed investigation of a structural obstruction
criterion in general string scope. Success identifies actual configurations
causing failure, rather than just rewriting the K₀ rank condition. A failure
of sufficiency would identify a third obstruction involving composite endpoints.

## 1. Literature and dependency check

The local catalog contains Enomoto's *The Jordan–Hölder property and
Grothendieck monoids of exact categories*, arXiv:1908.05446v3. Its source
`references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 1147–1187,
gives the simple-class independence and free-rank criteria. These supply the
standard categorical background, not the two-configuration classification.

A focused public search found Brüstle–Hassoun–Tattar, *Intersections, sums,
and the Jordan–Hölder property for exact categories*, arXiv:2006.03505, as
related work on Diamond and Artin–Wedderburn exact categories. Its abstract
was inspected as a discovery lead; no theorem from it is used here, and our
occurrence-graph diamonds are not asserted to be its categorical diamonds.
The bounded search did not supply this precise finite-string classification;
no literature-novelty claim is made.

The proof below uses the established covering-free simplicity theorem,
the elementary integral K₀ presentation, and the direct local shortening of
overlaps. Their evidence is linked in Sections 3 and 7. It neither uses a
covering nor assumes the unknown elementary monoid presentation.

## 2. Why an overlap between simples is always an obstruction

Suppose there is an admissible overlap sequence

    0 → B₁ → E₁⊕E₂ → B₂ → 0,       B₁,B₂∈B.             (1)

It is nonsplit, and each E_i is a nonzero indecomposable in C. Concatenating
the endpoint filtrations gives a length-two intrinsic composition filtration
of its middle. Choose cut filtrations of E₁ and E₂. If either has more than
one simple factor, their direct sum gives a filtration of length at least
three, already violating JHP and unique length.

Otherwise E₁,E₂ are intrinsic simples. Their multiset cannot equal {B₁,B₂}:
if E₁⊕E₂≅B₁⊕B₂, applying Hom(B₂,−) to (1) and comparing dimensions would
make Hom(B₂,E₁⊕E₂)→End(B₂) surjective. The identity would lift and (1) would
split. Thus the two length-two filtrations have different simple multisets.

This is a general observation for finite-length module categories: a
nonsplit extension between intrinsic simples with decomposable middle cannot
occur in a summand-closed JHP subcategory. The string overlap supplies exactly
such an extension. No Schur lemma for intrinsic simples is assumed.

## 3. Word partitions and sufficiency

Every consecutive partition of a selected string into B-pieces gives an
actual composition filtration: join adjacent pieces by the arrow sequences
and splice their filtrations. The direction of each arrow decides the order
of subobject and quotient, but not the resulting multiset.

Any valid string admitting such a partition belongs to C, by extension
closure. Conversely every selected string admits a partition into B-pieces
by recursive cuts. Thus the selected support is T(B), the valid B-partitionable
strings, independently of which cuts are chosen.

Two paths with equal endpoints can be divided at their common vertices.
Their multiset difference is the sum of the differences of these segments.
Consequently, if their multisets differ, at least one segment is an unbalanced
directed diamond. Conversely a diamond is itself such a pair of paths.
Its endpoint interval is a valid substring with a B-partition, hence belongs
to C. Therefore absence of unbalanced diamonds is precisely:

    every selected string has one well-defined B-multiset
    among all its consecutive B-partitions.                         (2)

Assume (2) and absence of simple overlaps. Let f(x) denote that well-defined
multiset, regarded in the free abelian group on B, and extend f additively to
direct sums. Concatenating partitions shows that f is additive on every
elementary arrow sequence in C.

We prove additivity on every elementary overlap by induction on the sum of
the dimensions of its endpoint strings. Use occurrence notation

    x=LmR,  y=PmQ,  e=LmQ,  h=PmR.

If both endpoints belong to B, the overlap is excluded by hypothesis. Otherwise
choose a cut between consecutive B-pieces of an endpoint, say x=A|D.
The direct shortening construction in
[the cut-minimization proof](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md#3-cut-minimization-preserves-overlap-inequalities)
has the following consequences:

- A cut in L shortens the overlap to endpoints D,y, with middles e',h,
  and e=A|e'. Induction gives f(e')+f(h)=f(D)+f(y); arrow additivity gives
  f(e)+f(h)=f(x)+f(y).
- A cut in R gives endpoints A,y and middles e,h', with h=h'|D, and the
  same equality follows.
- A cut inside m gives one of these two forms, chosen by the orientation of
  the cut arrow. The common substring is shortened on the corresponding side.

When a shortened overlap loses two-sidedness, its middles are just its
endpoints, so the smaller equality is tautological. All other new middles
are original middles or their substrings and the endpoint dimension sum
strictly decreases. All new endpoints and middles lie in C: cut pieces do
by their B-partitions, and overlap middles do by extension closure. If the
chosen cut is in y, apply the dual construction. Thus longer monomial
relations, repeated occurrences and arbitrary fields introduce no exception.

This proves elementary overlap additivity. The
[covering-free integral presentation](2026-10-15-213805-relative-almost-split-sequences-and-elementary-k0.md)
then makes f additive on every exact sequence. Since f(b)=e_b for b∈B,
every composition filtration of any object has the same multiset. C has JHP.

Necessity of (2) follows from the actual filtrations supplied by the paths;
necessity of excluding simple overlaps was proved in Section 2. This proves
the equivalence and shows that composite-endpoint overlaps add no third
obstruction.

## 4. Opposed orientations in a minimal partition diamond

Assume no simple pair admits an admissible overlap. Restrict a directed
diamond to its endpoint interval and mark its internal cut positions red or
blue according to its path. There are no common internal cuts. Both colours
occur: if one path had just one edge, its B-labelled word would have a proper
partition into B-pieces along the other path, contradicting intrinsic simplicity.

At a cut position give its arrow the sign + when it points to the right along
the displayed word, and − when it points to the left. List all internal cuts
in increasing order. Consider two consecutive cuts p<q in this combined list.

**Same colour.** The B-piece between p and q on that path lies strictly inside
one B-piece of the other path: the other path has no cut between them, and its
endpoints do not equal p or q. If the arrows at p and q have opposite signs,
both point into the smaller piece or both point out of it. The inner and outer
pieces therefore give an elementary vertex/subword overlap. Its crossed words
are substrings of the outer word and are valid. This contradicts absence of
simple overlaps. Hence consecutive cuts of the same colour have the same sign.

**Different colours.** The B-piece ending at q and the B-piece starting at p
cross along the interval [p,q). Their other endpoints lie strictly outside
that interval. If the arrows at p and q have equal signs, that common interval
is a factor occurrence in one piece and a submodule occurrence in the other.
This gives a two-sided elementary overlap, with middles their union and
intersection, both valid substrings of the host word. Hence the signs must
be opposite.

It follows along the entire ordered list that sign times colour is constant
(assign colours the values +1 and −1). All red cuts have one orientation,
and all blue cuts have the other. This proves the stated restriction.

The theorem excludes only unbalanced opposed diamonds. It does not silently
replace multiset equality by uniqueness of cut positions. Whether balanced
opposed diamonds can occur under the full finite-type hypotheses is a further
question, not needed for the theorem.

## 5. The two obstructions are independent

These small all-field examples illustrate general mechanisms; they are not
an allocation to type-A-specific research. They are proved directly, with no
computational evidence needed.

**Overlap without partition ambiguity.** For 1→2→3 take

    C=add{I[1,2], I[2,3], I[1,3], S₂}.

This is the previously recorded four-simple example in the
[endpoint-graph note](2026-10-02-231523-type-a-simples-and-jordan-holder.md#5-two-small-obstructions).
All four strings are intrinsically simple, so every selected string has only
its one-piece B-partition. Nevertheless the elementary overlap

    0→I[2,3]→I[1,3]⊕S₂→I[1,2]→0

violates JHP. Thus absence of partition diamonds alone does not suffice.

**Partition ambiguity without simple overlaps.** For 1→2←3 put

    X=I[1,2],  Y=I[2,3],  Z=I[1,3],
    C=add{S₁,S₃,X,Y,Z}.

Here X,Y are ambient projectives and S₁,S₃,Z are ambient injectives. The
projective resolutions are 0→S₂→X→S₁→0, 0→S₂→Y→S₃→0, and
0→S₂→X⊕Y→Z→0. Applying Hom(−,X) and Hom(−,Y) shows that among ordered
pairs from C the only nonzero Ext¹ spaces are Ext¹(S₁,Y) and Ext¹(S₃,X),
both one dimensional. Indeed Hom(S₂,X)=Hom(S₂,Y)=k, the identity of X
or Y restricts nontrivially, and Hom(X,Y)=Hom(Y,X)=0. Their nonsplit
sequences are

    0→Y→Z→S₁→0,          0→X→Z→S₃→0.

The binary extension-closure theorem therefore proves that C is
extension-closed. Its intrinsic simples are B={S₁,S₃,X,Y}; only Z has
allowed cuts. No pair from B admits an overlap, since all its nonsplit
extensions have the single middle Z.

The two partitions of Z are

    S₁ | Y,             X | S₃.

They give the diamond 0→1→3 versus 0→2→3 on coefficient boundary positions.
Its two internal cuts point in opposite directions, and its label multisets
differ. Thus JHP fails despite absence of simple overlaps. The displayed
sequences give the witness over every field.

## 6. The counting criterion as an additional corollary

Let n=|ind C| and let p be the number of indecomposable relative projectives,
where P is relative projective when Ext¹_A(P,C)=0. There is one relative
almost-split relation r_T for each of the n−p nonprojective indecomposables.
Define a homomorphism on the split group by the incoming Hom dimensions at
these nonprojectives. Then

    H(r_T)=e_T.

This is the simple-defect identity. Normalization is unnecessary for strings:
End(T)/rad End(T)=k by the direct graph-map basis. Thus the map sending e_T
to r_T is a split injection of free abelian groups. Since its image is the
whole exact-relation subgroup, K₀(C) is free of rank p.

Simple classes generate K₀(C), and the standard JHP criterion now gives

    C has JHP  iff  |B|=p.                               (3)

Alternatively, when |B|=p, the surjection Z^B→K₀(C) is an isomorphism;
factor multisets of all filtrations must agree. Duality gives the same count
using relative injectives. Relative projectives can be recognized by absence
of an elementary arrow or overlap sequence ending at that string with its
other endpoint selected: every nonprojective has a relative almost-split
sequence and the new theorem says that it is elementary.

The counting principle is standard in origin; the purpose of Sections 2–4
is to identify what its failure looks like directly in the string words.

## 7. Evidence, limits and canonical implications

All proofs are covering-free. The inputs are direct string simplicity,
elementary integral relations, local overlap shortening, and finite exact-
category almost-split theory at their recorded evidence levels. The theorem
is not a finite computation and is not independently audited or owner-checked.

The structural improvement is that all overlaps with composite endpoints
disappear from the test, and no recursive factor-vector choices are required.
The remaining obstructions are a simple-pair overlap or a visibly labelled
opposed partition diamond. Diamond sizes are not bounded here, and balanced
diamonds are not declared impossible. This is not yet a finite list of
bounded-size forbidden patterns or an unlabelled forest theorem.

Update claim 20 with the two-obstruction and counting criteria, retaining its
independent unique-length test. In particular, do not impose the no-overlap
condition on unique length: the first example has unique length but not JHP.
Record the owner's general structural direction and the remaining question
about balanced diamonds. No manuscript edit is authorized by this checkpoint.

No `data/` files were produced.
