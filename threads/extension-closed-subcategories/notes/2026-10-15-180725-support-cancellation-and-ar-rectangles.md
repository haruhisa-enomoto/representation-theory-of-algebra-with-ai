# Support cancellation for elementary overlaps and AR rectangles

Date: 2026-10-15T18:07:25+09:00
Agent: OpenAI coding agent
Status: proved/agent; not independently audited or owner-checked
Question: covering-free-string-closure

## Result and role in the numerical attack

Let A=kQ/I be a representation-finite string algebra over any field. All words
below must satisfy the original monomial relations, with no bound on relation
length or arrow repetition. Trivial strings denote nonzero vertex simples.

**Cancellation lemma.** Suppose an admissible elementary overlap has endpoints
X,Y and middle X⊕Z, where the displayed X is a common indecomposable isomorphism
class, not necessarily the same orientation of a word. Then the local overlap
closure of {Y} contains both X and Z. At most two overlap steps suffice:

1. a self-overlap of Y produces X as one of its middle summands;
2. the given overlap of X,Y produces Z.

This is cancellation **at the level of selected support**, not cancellation of
short exact sequences or of their endpoint multiplicities. It uses no chosen
coordinates of a general extension class.

The [direct mesh formulation](2026-10-15-172808-direct-rank-additive-mesh-separation.md)
reduces the outstanding numerical task to excluding nonnegative combinations
of two-middle meshes whose positive coordinates are selected but whose negative
coordinates include an unselected string. The present lemma handles one
cancellation pattern that a single elementary overlap can already exhibit.
Section 5 extends this to canonical two-middle AR rectangles, including repeated
module labels. It does not exclude general combinations of mesh columns.

## 1. Occurrence convention and reduction of cases

Write an admissible overlap as

    x=L m R,   y=P m Q,
    e=L m Q,   f=P m R,                                  (1)

where m is a factor occurrence in x and a submodule occurrence in y. At its
boundaries, the arrows point out of m in x and into m in y. At least one of L,P
and at least one of R,Q is nonempty. These are coefficient occurrences, not
just arrow labels. All four strings in (1) are valid.

First suppose M(e)≅M(x). The case M(f)≅M(x) reduces to this case by inverting
all four words, which exchanges the left and right sides of the overlap. If
the common endpoint is M(y), use vector-space duality over the opposite algebra
and, if necessary, the same left-right exchange. Duality transports elementary
overlaps and their support closure, and the conclusion transports back.

We therefore prove the result when e is isomorphic to the factor endpoint x.
String isomorphism classification says e=x or e=x^(-1) as words, including
starting vertices. The equality e=x would give Q=R. If that common arm were
nonempty, its first letter would have to point both into and out of m, which
is impossible. If it were empty, both right arms would be empty, contrary to
two-sidedness of the overlap. Consequently

    e=x^(-1).                                           (2)

In particular x is not a trivial string.

## 2. The folded word form

Put p=L m and q=P m. Both x and x^(-1) begin with p. A nontrivial reduced word
cannot have a common prefix with its inverse of length at least half its own
length. Indeed, such a prefix would make the entire word equal to its inverse;
an even-length reduced word would then have an adjacent inverse pair in the
middle, and an odd-length word would have a central letter equal to its own
formal inverse.

It follows that x has the form

    x=p h p^(-1)

with a nonempty word h. Since e and x have the same starting vertex, (2)
also makes x a closed word. The word h is closed at the terminal vertex of p. From (1)–(2) we obtain

    R=h p^(-1),           Q=h^(-1) p^(-1),
    y=q h^(-1) p^(-1),    f=q h p^(-1).                  (3)

The first letter of h is an arrow: R begins at the right factor boundary of m
in x. The last letter of h is also an arrow: the first letter of Q is an inverse
arrow because Q enters m in y. Thus

    h begins and ends with direct arrows.                (4)

No bound on the length or repeated occurrences inside h is used. The word h
is not asserted to be a band or to admit arbitrary powers.

## 3. A valid self-overlap of y

Consider the word

    u=q h q^(-1).                                        (5)

We first verify it is a string for the original ideal I. If q is empty, this
is the substring h. Otherwise its prefix q h occurs in the valid word f,
and its suffix h q^(-1) occurs in the valid word y^(-1). Hence both joins are
reduced, and a new forbidden monomial relation could only cross both joins.
By (4), such a directed relation would require both the last letter of q and
the first letter of q^(-1) to be direct arrows. These are inverse letters,
so that is impossible. An inverse-directed relation likewise cannot cross
both joins, since h starts and ends with direct arrows. Thus every potential
relation lies in one of the two already valid pieces. This proves validity of
u, including for longer monomial relations.

Now use the two occurrences of m in

    y^(-1)=L m h q^(-1),
    y     =P m h^(-1) p^(-1).                            (6)

The first is a factor occurrence: its left boundary is the original L boundary,
and its right arm starts with the direct first letter of h. The second is the
original submodule occurrence in y. The left arms L,P are not both empty,
and both right arms are nonempty because h is nonempty. The crossed words are

    L m h^(-1) p^(-1) = x^(-1),
    P m h q^(-1)      = u.

Both are valid, as just checked. Therefore (6) is an admissible self-overlap
of the module Y=M(y), with exact sequence

    0 → Y → X⊕M(u) → Y → 0.                              (7)

A support closed under all overlaps and containing Y must contain X and M(u).
Applying the original overlap (1) now also puts Z=M(f) in that support.
This proves the cancellation lemma.

## 4. Reduced sign-support consequence

Let

    r=[M(x)]+[M(y)]−[M(e)]−[M(f)]

be the split-coordinate relation of any admissible overlap. Cancel all common
isomorphism classes and write r=r_+−r_− with disjoint nonnegative supports.
If an overlap-closed S contains the support of r_+, then it contains the
support of r_−.

If no input/output class cancels, this is precisely the original local closure
rule. If r is zero there is nothing to prove. Otherwise the only remaining
possibility, since there are two indecomposable terms on each side, is one
cancelled class X and a residual relation [Y]−[Z]. The lemma applies.
Repeated isomorphism classes and multiplicities cause no additional case:
cancelling two terms from both sides leaves r=0.

Consequently, for D=Ω\S and any single overlap column r,

    r_D≤0  implies  r_D=0.                               (8)

In particular, no single two-middle mesh column, or positive multiple of one,
can be a negative separation certificate for an overlap-closed support. A
remaining obstruction in the reduced mesh system would have to involve at
least two distinct mesh columns and cancellations between them.

## 5. Canonical two-middle AR rectangles

Consider a finite rectangular diagram of actual indecomposable string modules
X_(i,j), for 0≤i≤r and 0≤j≤s, with r,s≥1. Suppose each cell is a canonical
AR sequence

    0 → X_(i,j) → X_(i+1,j)⊕X_(i,j+1) → X_(i+1,j+1) → 0,  (9)

and the edge maps are the canonical string end maps, with compatible signs.
All cells have two nonzero middle summands. Module isomorphism classes may
repeat anywhere in this diagram; no distinctness assumption is made.

**Rectangle lemma.** Its corner sequence

    0 → X_(0,0) → X_(r,0)⊕X_(0,s) → X_(r,s) → 0          (10)

is an admissible elementary overlap, up to word orientations and signs.
Consequently the reduced sign-support implication in Section 4 holds for the
sum of all its mesh columns, including their actual repetition multiplicities.

Here are the details needed to avoid a hidden no-sectional-cycle assumption.
The direct string AR formulas describe the two outgoing canonical maps as
changes at the two ends of a word. A left-end map identifies a suffix with a
suffix, and a right-end map identifies a prefix with a prefix. The opposite
edges of a two-middle mesh change the same end. A trivial word retains the
end-choice marker of those formulas; it still represents a nonzero simple.
These are properties of the direct hook/cohook maps, not a global Hom-basis
or covering assertion.

Choose the horizontal end at X_(0,0) to be the left end and the vertical one
to be the right end. Propagating the direct formulas across the diagram makes
the bottom boundary a sequence of left-end changes and the left boundary a
sequence of right-end changes. A change never removes the opposite endpoint:
otherwise it would give the zero module, excluded in (9). Compositions of
these partial identity maps therefore remain nonzero graph maps. The bottom
boundary identifies a suffix of X_(0,0) with a suffix of X_(r,0); the left
boundary identifies a prefix of X_(0,0) with a prefix of X_(0,s). Repeated
isomorphism classes may have different word orientations at different places
in the diagram. Nothing identifies their coefficient positions.

For completeness, corner exactness is elementary matrix gluing. Given exact
sequences with matching shared map

    0 → A --(u1,f1)→ B⊕C --(f2,v1)→ D → 0,
    0 → B --(u2,f2)→ E⊕D --(f3,v2)→ F → 0,

one obtains

    0 → A --(u2u1,f1)→ E⊕C --(f3,−v2v1)→ F → 0.         (11)

The displayed composite is zero. If both components of its injection vanish,
first use the first sequence to obtain f2u1=0, then the second injection to
obtain u1=0, and finally the first injection. For surjectivity, lift an element
of F to (e,d), lift d to (b,c), and use (e−u2b,−c) in E⊕C. Dimension equality
then proves middle exactness. This argument applies vertexwise to modules.
Iterate (11) first across rows and then across the resulting strips. It gives
(10), with its injection components exactly the two boundary compositions.
Compatible signs are supplied by the canonical mesh maps; scalar sign changes
do not alter their supporting intervals.

Write the word for X_(0,0) as x. The two boundary graph maps have a prefix and
a suffix as their source supports. Their union is all of x, by injectivity of
(10). They cannot be disjoint adjacent pieces: for the prefix and suffix both
to be factor occurrences, their separating coefficient arrow would have to
point in opposite directions simultaneously. Thus they intersect in a nonzero
substring occurrence m. Write

    x=L m R,
    X_(r,0)=M(P m R),   X_(0,s)=M(L m Q).

The source-factor and target-submodule conditions on the two graph maps give
exactly the outgoing boundaries for m in x and incoming boundaries for m in
P m Q. The usual diagonal/difference coefficient calculation identifies the
cokernel with the path representation of P m Q. This word is valid: that
cokernel is an A-module, and a forbidden monomial in a string-shaped coefficient
path would act nontrivially. By (10), this is the string X_(r,s).

Neither pair of corresponding outer arms is simultaneously empty. If L=P
were empty, the bottom boundary composition would be an isomorphism; if R=Q
were empty, the left boundary composition would be an isomorphism. Both are
compositions of at least one irreducible map and belong to the categorical
radical, so neither can be invertible. This proves two-sidedness and the
rectangle lemma.

Finally, summing the split-coordinate relations of (9) telescopes to

    [X_(0,0)]+[X_(r,s)]−[X_(r,0)]−[X_(0,s)].             (12)

This identity retains repeated labels and their multiplicities. Apply the
cancellation lemma if a corner on one side is isomorphic to a corner on the
other. Thus an overlap-closed support containing the positive support of (12)
contains its negative support. In particular, neither a canonical AR rectangle
sum nor a positive multiple of one can be a negative separation certificate.

This is a statement about a finite diagram of actual modules and their end
maps. It does not lift the algebra or modules to a covering quiver, nor replace
repeated labels by independent module isomorphism classes. The coefficient
identifications and cancellations in (12) remain downstairs throughout.

## 6. A small illustration, not a proof input

Take a loop b at vertex 0, an arrow c:1→0, and relation b²=0. The words below
are valid; in particular cb is not a relation. Set

    X=M(b),   Y=M(c b^(-1)),   Z=M(cb).

The vertex overlap of b with c b^(-1) has middle
M(b^(-1))⊕M(cb)≅X⊕Z. Here p is trivial, q=c, and h=b. The self-overlap (7)
has middle

    M(b) ⊕ M(c b c^(-1)).

Thus the cancelled X is recovered from two copies of Y before the original
overlap produces Z. No computation or Ext-coordinate choice is needed.

## Dependencies and canonical implications

The proof uses direct string isomorphism classification, the explicit
coefficient exact sequence for an admissible overlap, word inversion and
duality, the word checks in Sections 2–3, and the direct canonical AR end maps
already documented in the [covering-free simplicity proof](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md).
The rectangle gluing
is proved explicitly in (11). None uses a covering. No global
Hom-basis theorem, Hom/extension-order identification, or existing local
extension-closure theorem is invoked.

This supplies constructing-agent cancellation lemmas for the resumed numerical
attack. They rule out single-column and canonical rectangle-sum separation
obstructions even when the uncancelled endpoints were not all selected. They
do not establish closure under arbitrary rank-additive extensions or rule out
general multi-column certificates.
Keep the full proof-replacement question open; no claim-catalog promotion,
completion declaration, or manuscript edit is warranted.

No `data/` files were produced.
