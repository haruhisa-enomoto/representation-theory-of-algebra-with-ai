# Audit of the frozen mathematical proof v1

Date: 2026-09-12T10:10:53+09:00
Agent: Claude Fable 5.1
Type: independent full proof audit
Audited target: [frozen proof v1](2026-09-11-093138-frozen-mathematical-proof-v1.md), 709 lines, unchanged by this audit.
Evidence status of the theorem after this audit: proved/agent. An agent audit does not establish owner-checked status.

## Scope

This audit reads the frozen note as a standalone proof, in dependency
order, and checks two things: whether each agent-proved step in
Sections 1 and 3--10 is correct as written, and whether the three
external inputs E1--E3 are faithfully extracted from the cited sources
at the cited locators. The sources were read in the local copies named
in the note's Section 11: the Göbel--Simson page derivative and the
Bongartz arXiv TeX source `1611.02017v5`. Two further local sources
were consulted for the provenance of E2: Bongartz, "Indecomposables
live in all smaller lengths" (`arxiv:0904.4609v2`) and Bongartz, "On
representation-finite algebras and beyond" (`arxiv:1301.4088v2`).

Not in scope: re-proving the classification-level theorems that E2
rests on, novelty, exposition of the TeX manuscript, and computation.
No subagents and no computations were used.

## Result

**No mathematical error was found.** Every agent-proved step in
Sections 1 and 3--10 was checked line by line and holds as written.
The inputs E1 and E3 match their sources exactly. Input E2 is a
faithful case split of the source proof, but it is a composite of
several theorem-level results, and two of its clauses are the note's
own derivations from the source rather than statements printed there.
These are provenance findings, not gaps in the argument. The seven
findings below are graded; none is blocking.

## Findings

Severity: **provenance** means the mathematics is fine but the record
of what is cited should improve; **exposition** means a correct step
is written too tersely for an outside reader.

**F1, provenance, the most important finding. E2 bundles five
theorem-level inputs that should be cited individually.** The note
cites only the proof of Theorem 7 in [BO23], lines 855--860 and
883--896. That proof itself invokes, in order:

1. Standardness and the covering data. [BO23] line 855 cites Theorem 2
   of "Indecomposables live in all smaller lengths". The local source
   `arxiv:0904.4609v2`, lines 52--58, states it exactly: for a
   distributive basic minimal representation-infinite algebra A, the ray
   category has an interval-finite universal cover, the fundamental
   group is free, and A is isomorphic to the linearization of its ray
   category. Line 91 of that source fixes an algebraically closed field
   of arbitrary characteristic. This is the one place in the whole proof
   where the characteristic-free scope of the theorem is decided, and
   the frozen note does not say so.
2. Gabriel's covering theorem, cited as [GABU] at line 856: the
   universal cover is not locally representation-finite.
3. The critical-subcategory step at lines 857--858: a finite convex
   subcategory that is representation-infinite with a minimal number of
   points is critical, hence tame concealed, by "theorem 22 in
   [BOsurvey]". This is the Bongartz--Happel--Vossieck classification.
4. The line theorem and the periodic-line lemma. [BO23] lines 883--886
   say only that the cover "contains a line of length 2d" and that a
   subline "can be prolonged on both sides to an infinite periodic
   line". Both facts are the survey's Theorem `ssc` and Lemma `line`,
   local source `arxiv:1301.4088v2`, lines 1107--1108 and 1204--1230.
5. Ringel's special-biserial result, cited only as a remark and not
   needed here.

Recommendation: Section 11 should list items 1--4 with these locators
and say that E2 is their conjunction. The manuscript should cite them
directly rather than a proof. The mathematical content of E2 as stated
is consistent with all four.

**F2, provenance. The "every positive power of w" clause of E2(2) is
the note's derivation, not a source statement.** Lines 894--896 of
[BO23] say "no subpath of the subline is a zero-relation" and that the
subline extends to an infinite periodic line. The frozen note needs the
stronger statement that no directed segment of any power of w lies in
I. This follows because the periodic line is a union of finite lines,
each a convex relation-free subcategory of the cover by Lemma `line`(a)
of the survey, and every power of w lifts into it; a directed segment
of a power of w lifts to a path in such a line, hence is nonzero
upstairs and therefore nonzero downstairs, since a covering of ray
categories is bijective on morphisms with a fixed source. This
derivation is correct and short. It should be written into Section 2
or Section 11 so that E2(2) is not read as a quotation.

**F3, provenance. The Galois-covering property assumed in Section 8.1
is not located.** E2(1) asserts that the linearized universal cover is
a Galois covering with the two fibre-sum isomorphisms of Section 8.1.
This is standard for the linearization of the universal cover of a ray
category, and [BO23] uses the push-down functor freely, but neither
[BO23] nor the frozen note gives a locator. A citation to Gabriel's
Puebla paper or to Bautista--Gabriel--Roiter--Salmerón is needed.

**F4, exposition. Section 9.2 for r = 2 is covered vacuously.** With
two positions, both edges of D leave the source and enter the sink, so
the off-diagonal pairs (1,2) and (2,1) have no incident matching arrows
and are isolated vertices of H. The general argument needs a connected
component with r vertices, which cannot exist here, so the conclusion
holds. The sentence "The argument includes r=2 with its two edges
distinguished" should say this instead.

**F5, exposition. The vertex-injectivity proof in Section 9.1 is
compressed.** The intended argument: take a shortest path in H between
two vertices with the same second coordinate; it is simple and has no
backtracking; its second projection is a non-backtracking closed walk
in the cycle graph, so its length is a multiple of r; but after r steps
both coordinates return, so a simple path has length below r; hence the
length is zero. Writing these four clauses would help a reader.

**F6, exposition. Section 8.3 should name its convexity convention.**
The note says "usual convexity, requiring paths between its objects to
stay inside C". This is the definition used by the source, survey
`arxiv:1301.4088v2` line 104, so the consequence used in 8.3 is
correctly derived. A one-line citation closes the loop.

**F7, confirmation. E1 and E3 match their sources.** E1: Corollary 1.3
on printed page 296 of [GS99], with the algebra k as input, gives a
Kronecker module with both vertex dimensions equal to any infinite
cardinal and endomorphism algebra k; the injectivity and spanning
properties are stated there and are correctly unused. E3: the lemma at
[BO23] lines 803--809 gives exactly the displayed sequence with the
simple at a sink or source, dimension one of N at that vertex, bricks,
and Ext dimension two. I also spot-checked the source's Ext
computation at lines 826--828 and it is consistent. The disjoint-support
consequence and the duality transfer in Section 2 are correct.

## Section-by-section check

| Section | Checked | Result |
|---|---|---|
| 1 | local-ring observation, idempotent remark | correct |
| 3 | Morita dimension transport, minimal quotient, connectedness | correct |
| 4 | corner reduction, layer argument, socle pair normal form, both x=y and x!=y | correct |
| 5 | kernel intersection, R_T, submodule j(R_T), dimension, naturality of delta, kernel N, nilpotence | correct |
| 6 | block form, linearity of relations, Baer sum, Hom of tensor products in infinite dimension, block-diagonality, coefficient extraction | correct |
| 7 | zero-diagonal of products, N ideal, chain repetition, exponent m, case m=1 | correct |
| 8.1 | lift uniqueness, incoming agreement, composition | correct |
| 8.2 | equation (8.1), component decomposition, torsion-free zero column, application of Section 7 | correct |
| 8.3 | extension by zero, endomorphism restriction | correct, see F6 |
| 9.1 | root, winding injectivity, acyclicity, matching quiver degree, component injectivity, diagonal component | correct, see F5 |
| 9.2 | spanning path, reflection exclusion, rotation exclusion by primitivity | correct, see F4 |
| 9.3 | equation (9.1), component decomposition, application of Section 7 | correct |
| 10.1 | E3 to Section 6 to 8.3 to 8.2, exponent | correct |
| 10.2 | thin brick Q_0, extension space k^2, X = F(T), relations by lifted paths, exponent | correct |
| 10.3 | independence from kappa, transport to A | correct |

Two details worth recording as confirmed rather than assumed. In
Section 4 the descending chain D_i and the identity
e_x K e_y = D_(i+1) were recomputed; the ideal K = JH + HJ gives exactly
the next layer, which is what makes s,t a socle pair. In Section 6 the
identification Hom_k(P_i tensor V, Q_j tensor W') =
Hom_k(P_i,Q_j) tensor Hom_k(V,W') holds because P_i and Q_j are
finite-dimensional, which is what the coefficient-extraction step
needs; the note states this correctly.

## What this audit does not establish

It does not certify the theorem-level inputs listed in F1; those are
accepted as literature with the scope stated there. It does not upgrade
the evidence status. It does not assess novelty or the manuscript.

## Canonical implications

The ledger's audit-target line should point to this report and record
that the audit found no mathematical error and three provenance items
for the citation record. Claim 1 remains proved/agent. No change to
CLAIMS.md. The frozen v1 file is unchanged.
