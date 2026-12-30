# Balanced opposed cuts: restrictions and the finite-type boundary

Date: 2026-10-16T09:02:26+09:00
Agent: OpenAI coding agent
Status: proved/agent for the propositions and explicit word example below;
the finite-type balanced-diamond question remains open. Constructing-agent
arguments, not independently audited or owner-checked.
Question: balanced-string-diamonds

## Question and outcome

Let A be a representation-finite string algebra over any field, let C be
full, additive, summand- and extension-closed, and let B be its intrinsic
simple strings. The [structural JHP theorem](2026-10-15-220928-simple-overlaps-and-opposed-cut-diamonds.md)
excludes simple-pair overlaps and unbalanced partition diamonds. When simple
overlaps are absent, the two sides of every diamond cut arrows in opposite
directions along the displayed word. A diamond is balanced when its two
partitions have the same multiset of B-labels, with inversion identified.

Serves: remove the label-multiset comparison from this general string JHP
criterion. Success would show that balanced opposed diamonds are impossible;
a finite-type example would show that the stronger geometric exclusion is
not necessary on an individual word. The latter would not, by itself,
refute an unlabelled JHP criterion: the same category might have another,
unbalanced diamond.

This investigation establishes the following restrictions without using
representation finiteness:

1. In a balanced opposed diamond, each arrow is cut equally often on both
   sides. Thus every cut-arrow label occurs in both traversal directions.
2. A matching of its equal factors must reverse at least one nontrivial word.
3. An opposed diamond with two factors on each side is always unbalanced.

Consequently, a remaining example must have at least three factors on each
side and involve repeated arrows in opposite directions. If no selected
string traverses the same arrow in both directions, the JHP criterion can
already exclude all diamonds, without comparing their labels.

The local word conditions alone do not rule out balanced diamonds. Section 4
gives a valid, irredundant, overlap-free family over a finite-dimensional
representation-infinite string algebra with a balanced opposed diamond.
It is not asserted to be the intrinsic-simple family of an extension-closed
category in that infinite-type algebra. It is a boundary example for the
word argument, not a counterexample to the finite-type question.

## 1. Short literature check

The local catalog was checked for string-algebra references before public
discovery. Butler--Ringel and the existing string classification sources
provide the background distinction between finite strings and bands, but no
matched-occurrence band-extraction statement was identified in this check.

Paul C. Bell, Daniel Reidenbach and Jeffrey O. Shallit, *Unique Decipherability
in Formal Languages*, preprint dated 16 September 2019, distinguishes ordinary
unique decipherability from multiset decipherability. Its Example 18, on
printed page 11, reproduces a proper multiset-decipherable code attributed
to Lempel. The [author-hosted preprint](https://researchonline.ljmu.ac.uk/id/eprint/11801/1/BelReiSha.pdf)
was inspected at the definitions and that example. This is a warning against
identifying the two notions by a general coding argument; it is not a theorem
about string modules or an input to the proofs below. No novelty assertion
or complete literature audit is made.

## 2. Arrow counts and reversed matches

For an arrow a and an unoriented string x, let n_a(x) be the number of
occurrences of a or a⁻¹ in x. This is invariant under inversion. For a
partition P of w into vertex-disjoint consecutive pieces, let c_a(P) count
the cut edges labelled by a. Then

    n_a(w) = Σ_{x in P} n_a(x) + c_a(P).

**Proposition 1.** If two partitions have the same multiset of string labels,
then c_a(P)=c_a(Q) for every arrow a. If all P-cuts point right and all
Q-cuts point left, every arrow occurring among the cuts occurs in both
directions in w.

**Proof.** Subtract the two displayed identities. The second assertion uses
the opposed orientations of the paired cut labels. In particular, a
nontrivial opposed diamond cannot be balanced if every arrow in its host
word is traversed in only one direction. Repeated occurrences in that one
direction are permitted. ∎

There is a second, signed count. On an oriented word x, let e_a(x) be the
number of a's minus the number of a⁻¹'s. Unlike n_a, this changes sign under
inversion.

**Proposition 2.** In every factor matching witnessing a balanced opposed
diamond, some nontrivial matched pair is displayed in opposite orientations.

**Proof.** Suppose that every matched pair has the same displayed word.
The sums of its e_a-values then agree. Computing e_a(w) from the right-cut
partition gives this common sum plus c_a(P), while computing it from the
left-cut partition gives the sum minus c_a(Q). Hence c_a(P)+c_a(Q)=0 for
every a. There were no cuts, a contradiction. Trivial words have no signed
letters and do not affect the argument. ∎

These propositions do not manufacture a band. A closed reduced walk can
fail to be a band because a power introduces a monomial zero-relation at
the cyclic seam. Repeated arrows alone do not repair that gap.

## 3. Two-factor diamonds cannot be balanced

**Proposition 3.** In any reduced quiver word, two distinct single cuts of
opposite orientation give different unordered pairs of string labels.
No finite-type, simplicity or overlap hypothesis is needed.

**Proof.** Put the earlier cut first. By reversing all arrow orientations
if necessary, its arrow is a and the later cut is b⁻¹, with a,b arrows.
Write the displayed word as

    w = x a m b⁻¹ v.

Here x,m,v are the edge words of the three nonempty vertex intervals;
an interval with one vertex has empty edge word. The two pairs of pieces are

    {x, m b⁻¹ v},       {x a m, v}.

The first prefix has fewer coefficient vertices than the second prefix.
Equality of these unordered pairs would therefore require the crossed
matching: v is x or x⁻¹, and x a m is either m b⁻¹ v or its inverse.
Forget vertex labels and work in the free group on the arrows. This only
weakens the equalities under consideration. Every displayed substring of w
is still freely reduced.

The four possibilities are impossible:

1. v=x and x a m=m b⁻¹ x. Abelianization gives e_a=−e_b, impossible for
   two positive basis vectors.
2. v=x⁻¹ and x a m=m b⁻¹ x⁻¹. Abelianization modulo two gives a=b.
   Thus x a is conjugate to its inverse. The nonempty reduced word x a
   cannot have this property in a free group.
3. v=x⁻¹ and x a m=x b m⁻¹. Again reduction modulo two gives a=b, and
   cancellation gives m=m⁻¹. Thus m is empty, and w contains a a⁻¹.
4. v=x and x a m=x⁻¹ b m⁻¹. Reduction modulo two gives a=b. Rearranging,

       x² = a m⁻² a⁻¹ = (a m⁻¹ a⁻¹)².

   Uniqueness of square roots in a free group gives x=a m⁻¹ a⁻¹, and hence
   x a m=a. Since the left side is a literal reduced substring, both x and
   m must be empty. Once more w contains a a⁻¹.

For completeness, the elementary free-group facts used here can be read
directly from reduced words. If g=tut⁻¹ is its cyclic reduction, then
g²=tuut⁻¹ with u cyclically reduced; cyclic reduction of the square recovers
the same t. Equality of squares therefore reduces to equality of the literal
words uu and vv, whence u=v. This also gives torsion-freeness. If a nontrivial
element were conjugate to its inverse, a cyclically reduced representative
would be a cyclic rotation of its inverse. The resulting reflection of its
cyclic letter positions either fixes a letter or exchanges two adjacent
letters. The first would identify a letter with its inverse; the second
would give adjacent inverse letters. Both contradict cyclic reduction.
Thus none of the four cases can occur. ∎

For the finite-type JHP theorem, this makes every opposed two-factor diamond
an immediate obstruction. A hypothetical balanced diamond must have at least
three factors on both sides: balance forces equal factor counts, and a
one-factor side would contradict intrinsic simplicity.

## 4. An overlap-free word family with a balanced diamond outside finite type

Take vertices 0,1,2, arrows q:0→1 and p:1→2, a loop b at 0 and a loop a at 2.
Let

    A = kQ/(a²,b²).

Paths are written in traversal order, so bqpa goes from 0 to 2. This is a
finite-dimensional string algebra over every field: the directed paths have
length at most four, and each arrow has at most one allowed predecessor and
successor. Consider the five unoriented strings

    A₀=S₁,   B₀=bqpa,   C₀=p,   D₀=qp,   E₀=qpa.

This family is partition-irredundant. A proper partition of p would require
S₂. A proper partition of qp would require a piece starting with q shorter
than qp, absent from the family. For qpa, the only proper initial family
piece is qp, leaving S₂ after the joining arrow a. For bqpa there is no
proper initial family piece. The singleton vertex word S₁ has no proper cut.

It also has no two-sided elementary overlap. All nontrivial displayed words
are directed and end at 2. For equally oriented directed words a two-sided
overlap requires a proper prefix of one to equal a proper suffix of the
other. A suffix starting at 1 is p or pa; a family word starting at 1 is
only p, which is not a proper extension of that suffix. A proper suffix
starting at 0 can only be qpa inside bqpa; no family word has qpa as a proper
prefix. The trivial common vertex cannot meet both arm requirements.
Inverting both words gives the same test. Oppositely oriented nontrivial
words can share only a vertex; the factor/submodule boundary conditions then
leave the same side without an arm. The word S₁ similarly cannot supply
a two-sided overlap with a directed word. Thus the assertion includes
self-pairs, both orientations and trivial common substrings.

Now take the valid word

    w = p a⁻¹ p⁻¹ q⁻¹ b⁻¹ q p a p⁻¹ q⁻¹ b q p a.

Its two partitions, with joining arrows displayed between the pieces, are

    A₀  p     B₀⁻¹  q     C₀  a     D₀⁻¹  b     E₀,
    C₀  a⁻¹   D₀⁻¹  b⁻¹   E₀  p⁻¹   A₀    q⁻¹   B₀.

Both use each of the five labels once. On the fifteen coefficient vertices,
their internal boundary positions are respectively

    {1,6,8,11},       {2,5,9,10}.

They are disjoint, and the joining arrows point right on the first path
and left on the second. This is a balanced opposed diamond. Validity of w
is immediate: it has no cancellation and contains neither a² nor b² nor
their inverses.

This does not give a finite-type example. The cyclic word

    c = b q p a⁻¹ p⁻¹ q⁻¹

is a band: its powers are reduced, the cyclic seam changes orientation,
and neither zero-relation occurs. It is not a proper power, since b occurs
once. Equivalently, the valid strings cⁿ already have unbounded lengths.
No appeal to a covering or a computational representation-type test is used.

Nor does this example separate multiset uniqueness from cut uniqueness for
the whole family. The first five coefficient vertices of w form

    z = p a⁻¹ p⁻¹ q⁻¹,

with the two-factor partitions

    A₀ | E₀⁻¹,       C₀ | D₀⁻¹.

Their label multisets differ. Thus this balanced diamond coexists with a
smaller unbalanced one. In particular, showing that balanced diamonds can
exist and disproving an unlabelled global JHP criterion are distinct tasks.

## 5. What remains open

The finite-type question is not settled. Matching equal factors gives a
permutation of the coefficient vertices and a partial matching of their
edges. Edge chains connect oppositely traversed occurrences of cut arrows.
What is missing is a proof that these identifications force a closed word
whose every power satisfies the original monomial relations. A closed walk
without a check of the cyclic seam is insufficient, especially for longer
relations. The example above realizes the band mechanism but does not prove
its necessity.

A weaker result would suffice for the intended JHP simplification: under
the finite-type hypotheses, any partition diamond could force some
unbalanced diamond, possibly on a different substring or selected word.
Section 4 illustrates this alternative but does not establish it generally.

Exploratory word and presentation probes guided this investigation. They
remain disposable scratch; no search completeness, census, or finite
computational verification is claimed. The assertions in this note are
supported by the symbolic arguments above. No QPA computation or `data/`
output was produced.

## Canonical implications

Retain claim 20's balanced/unbalanced distinction in full generality. Record
the two-factor exclusion and the one-direction-per-arrow sufficient boundary
as supporting results, without promoting them to a full unlabelled theorem.
Keep `balanced-string-diamonds` live, with the band-extraction and
smaller-unbalanced-diamond alternatives explicit. The other general
simple-recognition and mutation questions are unchanged and were not worked
on in this owner-directed follow-up; they have been skipped for at least two
runs. No parked-question reopening condition was met. No manuscript change
is part of this checkpoint.
