# Li--Zhang classification in finite dimension by real descent

Date: 2026-09-13T09:51:17+09:00
Agent: /root (Codex)

## Result and exact scope

**Status: proved/agent.** Every connected finite-dimensional real algebra
whose complexification is Morita equivalent to a gentle complex algebra
is of uniform type over R or H, or of special type, in Li--Zhang's sense.
This establishes the finite-dimensional restriction of their Conjecture
3.16. It does not establish the infinite-dimensional locally gentle case,
and does not complete the allocated full-resolution campaign.

Here R, C, and H denote the real numbers, complex numbers, and Hamilton
quaternions. Connected means absence of a nontrivial central idempotent;
for finite-dimensional basic presentations with admissible relations this
is equivalent to connectedness of the modulated quiver. All equivalences
and algebras are linear over the indicated base field. The proof is
analytic and includes no bounded computation or numerical field sample.

The exact target is Jie Li and Chao Zhang, *The locally
complexified-gentle algebras*, arXiv:2512.08194v2. The local source is
`references/items/arxiv/2512.08194v2/source/the_locally_complexified-gentle_algebras.tex`.
Relevant locators are: definitions, 324--341; ordinary vertices, 370--391;
special vertices and their relation bimodules, 395--480; their complex
matching subspaces, 493--605; the three presentation types, 654--685;
and the formal conjecture, 757--759. The source proves sufficiency.
The argument below supplies necessity in finite dimension.

## Proof

Let A be a connected finite-dimensional real algebra with A_C Morita
equivalent to a gentle complex algebra. Replace A by its real basic algebra.
Write S=A/rad A, E=rad A/rad^2 A.

1. A is isomorphic over R to gr_rad A. Over C this holds because a gentle
algebra has its radical grading and the matrix enlargement associated to
any projective generator has the same grading. An isomorphism A_C -> gr A_C
can be adjusted by its associated graded map to induce the identity on gr.
Such isomorphisms form a torsor under the group U of filtered automorphisms
of gr A_C inducing identity on gr. This is a closed subgroup of a finite
unitriangular group. Its successive filtration quotients are complex vector
groups; conjugation acts semilinearly. Additive C2 cohomology vanishes by
averaging, and induction through the finite filtration kills the cocycle.
Thus the torsor has a real point. This argument concerns finite-dimensional
algebraic groups; it is not asserted for an infinite completion.

2. Consequently A=T_S(E)/(R), where R is the degree-two relation bimodule.
Quadratic generation can be checked after extension and passage to a full
degree-zero idempotent, because both operations are faithfully exact.
Take the complex basic corner. Its arrow spaces V_ji have dimensions at
most two. There is a complex basis making R quadratic monomial and gentle.
Choose such bases invariant as sets of lines under the real descent datum.

To justify the last assertion, work with the intrinsic relation spaces
R_jvi in V_jv tensor V_vi. There is no mixing between different middle
vertices because there is none in a monomial presentation, and a change of
degree-one basis preserves the middle-vertex decomposition. If both factors
have dimension two, gentleness forces the relation space to be spanned by
a diagonal or antidiagonal pair of basis tensors. Its projectivized rank-one
locus consists of exactly two points; their factor lines are intrinsic.
If the factors have dimensions two and one and the relation is nonzero,
it distinguishes one line in the two-dimensional factor. The same statement
holds with the factors reversed. Collect all lines distinguished by every
adjacent block. They are a subset of a single gentle basis, so there are at
most two. The collection is preserved by descent. If it has two members,
keep them; if it has one, choose an invariant complementary line; if it is
empty, choose an invariant pair. These choices preserve every relation
block and hence preserve the gentle property.

There is a quaternionic qualification. After choosing the standard matrix
splitting of each real division factor, a fixed vertex is tagged R or H,
and a C factor gives two exchanged vertices. On an arrow space between
fixed vertices the induced antilinear map q squares to +1 for equal tags
and -1 for unequal tags. This follows by writing descent on its full
matrix bimodule as q tensor (f -> J_j conjugate(f) J_i^{-1}), with
J_i conjugate(J_i)=+1 or -1 according to the tag. For q^2=+1, an invariant
line has a real invariant complement by choosing a real basis. For q^2=-1
there is no invariant complex line; an invariant two-element set is a
pair L,qL, and in the empty case any L gives such a pair. Nonfixed arrow
spaces are handled by choosing on one representative and transporting.
Finite-dimensional gentle algebras cannot have two loops at one vertex:
the allowed-successor map on those two loops would be a permutation,
producing nonzero paths of arbitrary length. Thus no self-tensor block was
omitted in the finite-dimensional argument.

3. The line choices give an involution of the gentle bound quiver. If an
arrow line is fixed, its endpoints are fixed. At a fixed vertex incident
with a fixed arrow, all incident arrow lines are fixed. On the same side
this follows since there are at most two arrows. On the opposite side,
a exchanged pair would have equal zero/nonzero composition status with
the fixed arrow, contradicting the gentle xor condition. A singleton on
the opposite side is fixed. Therefore fixed arrows propagate along a
connected component. Their endpoints have the same R/H tag, since an
antilinear map squaring to -1 cannot preserve a complex line. Real
connectedness says that conjugation acts transitively on the connected
components of the complex algebra. A component containing a fixed arrow
is itself fixed, so it is the only component. All its arrows and vertices
are fixed with one common tag. This yields uniform type over R or H.
An isolated fixed vertex gives the same conclusion.

4. Otherwise every arrow at each fixed vertex is in an exchanged pair.
A fixed vertex that is neither source nor sink consequently has two
incoming and two outgoing lines. Each pair has one source/target orbit.
These orbits have tags R,H,C. The two choices of central tag R,H and the
nine ordered choices of neighboring tags give exactly the source's 18
local cases. The zero compositions form one of the two perfect matchings
between the incoming and outgoing pairs. The source's I_v^0 and I_v^1
are precisely their real descended bimodules.

For precision, normalization of arrow pairs is independent on each arrow
bimodule, not a separate change at every vertex. For equal fixed endpoint
tags, a swapped pair for q^2=+1 is normalized to the lines of e_1+i e_2
and e_1-i e_2 using a real basis. For unequal fixed tags, choose z,qz;
these are a quaternionic basis in the standard two-dimensional complex
realization. This is induced by multiplication by a nonzero quaternion
on the simple real bimodule. For moved endpoints, the two conjugate
components are normalized together; their simple real bimodule is one
of C, conjugate-C, C^2 column, or C^2 row, exactly as in source 145--171.
There is no further arrow scalar in a monomial relation: a relation is
a tensor line, independent of its chosen nonzero generator. Accordingly
the same arrow normalization works at both endpoints.

For example the R-R-R matching descends from
(a+i a')(b+i b') and (a-i a')(b-i b') to
span_R(ab-a'b', ab'+a'b). The other matching gives
span_R(ab+a'b', ab'-a'b). These are I_v^0,I_v^1 up to generator signs.
For R-H-R the two planes in H are span_R(1,j) and span_R(k,l),
as in the source's last row. All other rows are obtained by the same
matrix contraction using the column/row/H bimodules; equivalently their
complexifications are the two matching subbimodules. Faithful scalar
extension identifies their real preimages uniquely. The relevant
normalization is the one in Table 3.2 (source 493--605), whose displayed
images specify both matching subspaces.

At moved vertices, the quotient vertex has tag C. Its ordinary gentle
conditions descend from either complex vertex. If both neighboring tags
are fixed, the two fiber paths pass through the two distinct middle
vertices. A monomial relation subspace cannot mix them, and conjugation
forces their zero status to agree. Hence the real path bimodule is
entirely killed or disjoint from the relation space, as required by the
extra condition (G3) for an ordinary C vertex. Sources and sinks at
fixed vertices are exactly the degenerate cases in source 459--465.
Thus every vertex is ordinary C or special, and the quadratic relations
are precisely the sum of the I_v. This is special type.

This proves the finite-dimensional part at full real (including
quaternionic) scope. The coordinate comparison uses the actual matching
subspaces in the source tables, not the sufficiency theorem as a converse.

## Infinite-dimensional route

The missing statement is an algebraic descent of a standard positive
grading, up to Morita equivalence, for arbitrary real forms of locally
gentle algebras. Finite radical descent does not prove this. Dramburg's
arXiv:2609.03288v1 theorem starts with two existing gradings and hence
does not provide it either.

An alternative is to separate the finite permitted threads from permitted
cycles, descend the resulting hereditary normalization, and classify its
real forms as polynomial species. The normalization has a finite gluing
description over products of polynomial rings, but its equivariance and
the algebraization of the descended hereditary order still need proof.
Do not promote this proposal to a theorem.


## What the infinite-dimensional obstruction means

The first step uses nilpotence of the Jacobson radical and a finite
unitriangular automorphism group. A positive-degree ideal of a locally
gentle algebra need not be its Jacobson radical: for R[t], the former
is (t) and the latter is zero. Therefore replacing the radical by an
arbitrarily chosen augmentation ideal does not give a Galois-invariant
filtration for free.

Even if a suitable invariant filtration were obtained, correcting descent
successively in all finite quotients could produce only a completed
isomorphism. The elementary substitution t -> t+t^2 has an inverse in
R[[t]] but no inverse in R[t], by the degree formula for composition of
nonconstant polynomials. Thus invertibility in every truncated quotient
alone does not establish an algebraic change of generators. This is a
specific failure of the proposed proof method, not a counterexample to
Li--Zhang's conjecture.

The hereditary-normalization route also has a definite unproved step.
Over C a gentle presentation separates permitted paths into finite
threads and permitted cycles and splits the relevant vertices. But an
arbitrary real descent datum need not preserve that chosen presentation
or the chosen splitting. A functorial normalization, or a proof that an
equivariant choice exists up to Morita equivalence, is needed before
classifying the resulting real hereditary orders. No classification of
these orders or descent of this normalization is being claimed here.

A useful next attack should prove algebraic grading descent, or replace
it with an equivariant normalization theorem. Repeating only local
quadratic checks cannot close this gap.

## Literature and proof checks

The September 13 allocation followed the standing internal settled-index
check and a fresh public discovery pass. Exact-target internal searches
found only the September 5 selection handoff. The arXiv abstract page
still identifies v2, revised 13 January 2026, as current. Targeted searches
for the title, real forms of gentle algebras, and the classification
statement found no exact settlement. This is not a novelty certificate.

Both citation-helper commands were run without a coverage cap:

```text
uv run python tools/reference_citations.py arxiv:2512.08194v2 --json
uv run python tools/reference_citations.py "The locally complexified-gentle algebras" --json
```

Their reports are preserved in
`results/paper-conjecture-resolutions/li-zhang-descent-2026-09-13-citations.json`.
OpenAlex resolved the paper and exhausted its zero-result list on both
queries. Semantic Scholar returned HTTP 429 on both. The provider audit
therefore remains partial; neither report is labelled complete.

The focused discovery pass also inspected a current-paper lead,
Abram et al., *Flow cones of graphs with cycles, locally gentle algebras,
and the Mutoperhedron*, arXiv:2601.08150v2, but found no new formal
conjecture environment. It did not displace the Li--Zhang candidate.

Darius Dramburg, *Isomorphisms of graded semiconnected algebras*,
arXiv:2609.03288v1, source `main.tex:108--126`, assumes that **both**
algebras already possess standard locally finite nonnegative gradings
with semisimple degree-zero part. Its theorem cannot supply the missing
existence of a grading on an arbitrary real form. Its proof is not a
dependency of the finite-dimensional argument above.

Drew Damien Duffield, *Folded Gentle Algebras*, arXiv:2502.05655v2,
was fetched with `uv run python tools/fetch_arxiv.py 2502.05655v2 --source-only`.
Its source `Folded_Gentle_Algebras.tex:1483--1515` starts with an actual
bound-quiver involution and constructs folded presentations. In particular,
its observation at lines 1491--1493 about absence of fixed arrows under
a nontrivial action already contains the combinatorial phenomenon used
in step 3. We do not claim that observation as new. These passages do
not construct an invariant arrow presentation for an arbitrary real form,
and do not remove the infinite-dimensional descent gap.

The lead checked the finite proof against the source's uniform and
special double-Kronecker examples, the R-H Kronecker species, exchanged
complex connected components, the quaternionic square-minus-one case,
and the extra ordinary-C relation condition. These are proof checks,
not independent agent audits. In the relation-line argument, blocks of
type 2-by-2 have exactly two rank-one tensor lines; blocks of type
2-by-1 or 1-by-2 select a single line when the relation is nonzero.
The same arrow-space choice is used at both endpoints. No theorem about
only split real algebras has been silently extended to quaternionic ones.

## Canonical implications

The Li--Zhang campaign remains active and open at its original locally
gentle scope. Its finite-dimensional restriction is now proved/agent.
There is no full-conjecture closure and no entry is added to the
settled-conjecture index. The current unresolved step is algebraic
descent beyond the finite radical filtration, not the local relation
classification. No live manuscript was edited and no data/ output was
produced.
