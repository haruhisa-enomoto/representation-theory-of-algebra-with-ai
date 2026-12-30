# Classification of convex rank-four g-fans

Date: 2026-09-06T11:34:56.793829+09:00
Agent: Codex
Status: proved/agent, with verified computational premises; not owner-checked

For every field k, there are exactly **395** convex g-fan classes of basic
finite-dimensional k-algebras of rank four, when equivalence preserves
the unordered pair of projective cones. There are 307 connected classes
and 88 decomposable classes. The same integral fans occur over every
field, and each has an explicit elementary realizing algebra.

The four labelled rank-three idempotent-corner fans determine the full
rank-four fan in fixed projective coordinates. Every primitive g-vector
has coordinates in {−2,−1,0,1,2}, and the bound two is attained.

A full set of representatives, their rays and maximal cones, explicit
realizing algebra expressions, and coordinate maps is in
`data/g-fan-classification/rank-four-classification.json`. The
[classification manifest](../../../results/g-fan-classification/rank-four-classification.md)
gives the reproducible evidence chain. This is a computation-assisted
proof of the finite classification, not a sampled-family extrapolation.

## Conventions and literature premises

We use right modules, ordered projectives P_i=e_iA, and
`g(T)=[T⁰]−[T⁻¹]` for a two-term complex. Rank is the number of simple
isomorphism classes. Convexity means that the union of the simplices
`conv(0,g(T₁),…,g(T₄))` for basic two-term silting T is convex.
The fan, including its maximal cones, is retained throughout; a polytope
without its fan structure is not the classification object.

An integral fan isomorphism preserving the unordered positive/negative
projective cone pair acts in these coordinates by `G=S₄×{±1}`.
The sign reverses all coordinates simultaneously. Independent opposites
of product factors must therefore be retained until the final G-test.

The literature premises are AHIKM I (arXiv:2203.15213v4), II
(arXiv:2301.01498v2), and III (arXiv:2508.18678v1), at the arbitrary-field
scope recorded in the [baseline](2026-09-06-063455-classification-baseline-and-rank-four-mandate.md).
In particular, convex g-fans are finite, complete, flag, unimodular,
and sign-coherent; their polytopes are reflexive. There are seven
rank-two classes and 61 rank-three classes. Idempotent corners and
silting reductions preserve convexity. In an adjacent mutation, the
nonnegative integral coefficients have total at most two.

III `2_Preliminaries.tex:3–6` fixes an arbitrary field and the right
projective basis. The wall-normal condition is at lines 132–146;
the reduction map is at 175–219 and its preservation of convexity at
277–309. The integral quotient convention is explained in the
[reduction evidence](2026-09-06-084732-rank-three-reductions-exclude-five-completions.md).
Taking a cone basis containing a primitive ray gives a unimodular basis
of its quotient lattice. Thus each rank-four ray reduction must be
GL₃(ℤ)-equivalent to a published rank-three fan, without a presumed
projective cone pair on that quotient.

## Exhaustiveness: the finite necessary list

The [ray-bound proof](2026-09-06-070438-finite-rank-four-candidate-bounds.md)
starts with facet normals in {−1,0,1}⁴, forced by reflexivity and the
presence of ±e_i. A determinant bound and independent exact vertex
enumerations, followed by the rank-three corner inequalities, bound
all coordinates by eight. They give a necessary finite universe U of
3,786 primitive vectors, containing every target g-ray. This preliminary
bound applies to every point of the polytope, so it does not mistake
nonvertex g-rays for polytope vertices.

The [corner enumeration](2026-09-06-080954-corner-atlases-and-exact-completion.md)
uses all 486 labelled rank-three fans and their 16 labelled rank-two
sections. The exact compatibility join has 557,779 labelled collections,
or 12,419 G-orbits. An independent tensor contraction and orbit expansion
check that count. A section facet must extend to a ternary supporting
normal of the rank-four polytope; failure of all three lifts excludes
10,314 collections. Of the remaining 2,105, precisely 88 have decomposable
support and agree with the product list. There are 2,017 connected ones.

For every convex algebra, each nonzero off-diagonal Peirce bimodule is
cyclic on at least one side by the rank-two classification. The
[global-arrow proof](2026-09-06-082233-global-arrows-from-cyclic-corners.md)
then recovers its arrow indicator as the minimum over containing
three-vertex corners. Convex mutation bounds the number of distinct
incoming and outgoing neighbours by two. Nonzero Peirce components
require directed reachability. These necessary conditions exclude
848 connected collections, leaving 1,169. The arguments use local
rings and their simple tops and do not require split division rings.

For each of these 1,169 collections, the finite completion algorithm
uses its prescribed boundary rays and the full-support vectors in U
satisfying every corner inequality. Candidate cone generation by mutation
closure is exhaustive because the dual graph of a finite complete fan
is connected. Each wall exchange has the prescribed bounded coefficients.
The [mutation-closure argument](2026-09-06-084732-rank-three-reductions-exclude-five-completions.md)
and [inverse propagation check](2026-09-06-094756-corner-determination-through-fifty-candidate-rays.md)
justify the optimized implementation.

The finite Boolean formulation enforces convex support, unimodularity,
wall incidence, allowed mutations, flagness, cone intersections, and exact
orthant coverage. Rational separation cuts lose no valid fan. Every
selected whole corner collection was exhausted to solver UNSAT after
all emitted completions were blocked; no search cap remains.

The [complete computation](2026-09-06-104254-complete-connected-corner-determination.md)
leaves 307 collections with one fan each and 862 with none after the
necessary reduction and wall tests. Eight collections originally have
multiple geometric completions; precisely 26 alternatives fail the
rank-three reduction test. The 307 survivors are pairwise inequivalent,
and all 103,688 inverse-cone rows pass sign coherence. This proves that
there are at most 307 connected target classes, over every field.

A product algebra has the product fan, and each connected block of a
rank-four decomposable algebra has rank at most three. The
[product proof](2026-09-06-070438-decomposable-rank-four-classification.md)
therefore exhausts the remaining case using the complete lower-rank
classifications. Exact G-deduplication gives 88 decomposable classes:
54 of block sizes 3+1, 27 of sizes 2+2, six of sizes 2+1+1, and one
of sizes 1+1+1+1. Thus the overall upper bound is 395.

## Realizing every connected candidate

Every one of the 307 connected survivors now has an explicit admissible
string presentation. The checked construction sources are the four
representation-finite quadratic-string strata, the
[additional string presentations](../../../results/g-fan-classification/rank-four-additional-string-realizations.md),
and the [26 higher-relation presentations](../../../results/g-fan-classification/rank-four-higher-string-realizations.md).
The complete matching certificate has no unresolved candidate.

For a fixed string algebra A and target ray v, the
[finite-witness argument](2026-09-06-102327-finite-string-realization-certificates.md)
bounds its module dimension by `Σ_i max(v_i,0) dim_k P_i`.
Disjointness of the projective terms of a minimal τ-rigid presentation
proves the bound. Bands are τ-fixed and cannot be τ-rigid; therefore
finite string-word search suffices even for representation-infinite A.

For every positive certificate, QPA reconstructs the module witnesses,
checks indecomposability, τ-rigidity, exact g-vectors, and compatibility
on every maximal cone. Rank-many compatible indecomposable summands give
an actual two-term silting cone. Actual g-cones have disjoint interiors.
Their exact normalized ℓ¹-section volumes sum to one in every orthant,
so they cover the whole space. This certifies the entire fan, not a
bounded portion of its exchange graph. Convexity is then checked by
supporting hyperplanes and mutation relations.

The computations use GF(5). The
[field-independence proof](2026-09-06-095734-field-independence-of-all-string-g-fans.md)
transfers the full integral fan for each fixed string presentation to
an arbitrary field. Its inputs are the arbitrary-field string/band
classification and almost-split constructions of Butler–Ringel. String
Hom equations only identify scalar entries or force them to zero;
the corresponding simple-extension equations and g-vectors are also
field-independent. Consequently the positive certificates establish
307 realizations over every field, including all characteristics.

The generator-number filter in `lib/g_fan_algebra_data_qpa.py` accelerates
construction search. Since `Hom(P_j,P_i)=e_iAe_j`, minimal left
add(P_i)-approximations of P_j and minimal right add(P_j)-approximations
of P_i recover its left/right generator numbers from their projective
target/source multiplicities. QPA performs these operations. This filter
is not needed for the validity of any final positive certificate, which
checks its complete fan directly.

## Explicit product realizations and the final catalog

The final catalog gives literal algebra expressions for the 88 products,
using corners and opposites of its listed ambient bound-quiver algebras.
Its ambient examples come from the verified rank-four constructions and
seven explicit rank-three source presentations, numbered 11, 40, 43,
46, 47, 48, and 51 in Paper III. Their arrows and zero paths are written
out in the assembler and in the output, rather than represented only
by bibliographic identifiers.

For these seven literature presentations, III
`5_proof_mainthm.tex:239–244` supplies arbitrary-field g-convexity and
`1_Introduction.tex:86–92`, `5_proof_mainthm.tex:11–21` supply the
labelled fan/data correspondence. The exact quiver/relation locators
are their `Tables/Figures_61alg_poly/polyNv*.tex` files; for entries
40, 43, 46, 47, 48, and 51 the relation lines are respectively 111,
112, 113, 114, 112, and 118. QPA checks their numerical data and the
coordinate transport to the published fans.

These data are independent of the field for an admissible monomial
presentation. Its Peirce component has an admissible-path basis; the
left radical span consists of the basis paths with a nontrivial closed
prefix at the initial vertex, and the right radical span is described
by closed suffixes at the terminal vertex. The two minimal generator
numbers count the respective complementary paths. Arrow indicators
are fixed by the admissible quiver. Thus the checked numerical transport
also holds over every field. Entries 43 and 48 are not string
presentations: their algebraic premise is the source's realization
theorem, not the string field-transfer lemma.

All 486 labelled rank-three fans and all 16 labelled rank-two fans occur
as corners of these ambient examples. Idempotent-corner and product
transport (I `arxiv-source.tex:3128–3145`, III
`2_Preliminaries.tex:330–343`) therefore gives explicit realizing
algebras for all products over every field. The final verifier evaluates
every algebra expression at the fan level and checks its exact coordinate
map to its listed representative. The 395 representatives are distinct
under G and have the asserted block counts.

## Consequences, audit scope, and literature coverage

The upper and lower bounds agree: there are exactly 395 classes.
The connected corner enumeration has one survivor per admitted corner
collection. Transporting two equal labelled corner collections to the
same stored representative therefore gives the same fan. Decomposable
fans have their support blocks and factor fans recovered from the corners,
so corner determination holds for every rank-four target fan.

The final representative list has maximum coordinate absolute value two.
Coordinate permutations and simultaneous sign reversal preserve this
bound; hence it applies to every target fan in projective coordinates.
It is sharp because listed representatives contain coordinates ±2.

The final audit checked the preliminary ray bound, global-arrow argument,
mutation-closure completeness, integral reduction convention, field
transfer, and the complete realization/candidate matching. It checked
all 395 explicit algebra expressions and their coordinate maps. The
finite impossibility steps rely on the recorded exact enumeration and
solver exhaustion; their verifiers and precise scopes are identified in
the manifests. This proof remains `proved/agent` until owner-checked.

A fresh search on 2026-09-06 checked the current
[arXiv page for Paper III](https://arxiv.org/abs/2508.18678), which still
lists version 1, and the current paper lists of
[Iyama](https://www.ms.u-tokyo.ac.jp/~iyama/papers.html) and
[Higashitani](https://sv2-mat.ist.osaka-u.ac.jp/~higashitani/papers.html),
plus targeted rank-four and four-dimensional g-fan queries. No existing
rank-four classification was found in that search. This does not certify
priority or the absence of an unpublished result. The result here is
the independently obtained proof and explicit catalog.

## Canonical implications

The owner-authorized convex rank-four campaign is resolved at the
`proved/agent` evidence level. No realization or exhaustiveness case
remains open in its stated scope. This does not classify arbitrary
nonconvex rank-four g-fans, and it does not create a manuscript or authorize
a campaign in another rank.
