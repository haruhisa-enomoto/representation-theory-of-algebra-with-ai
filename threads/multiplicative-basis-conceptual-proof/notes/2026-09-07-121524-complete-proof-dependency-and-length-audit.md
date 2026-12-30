Date: 2026-09-07T12:15:24+09:00
Agent: Codex

# Complete proof: dependencies, scope, and length

Status: proved/agent for the assembled theorem; this is the author's proof
audit, not an independent review or owner check.

The [complete proof](../COMPLETE-PROOF.md) proves the full basic theorem:
for representation-finite finite-dimensional A over algebraically closed k
of characteristic different from two, it constructs a normed multiplicative
basis containing primitive identities, exactly one representative per nonzero
ray, and a basis on intersection with every radical power. It proves
k ray(A) -> A is an isomorphism. The elementary nonbasic corollary is also
included. No manuscript was edited.

The starting knowledge is elementary finite-dimensional algebra and Morita
theory, ordinary textbook Auslander-Reiten theory, and the precisely stated
Iyama tau-category machinery. This is a complete proof relative to that
accepted baseline, not a claim to reprove Iyama's theorems.

## 1. Dependency audit

| Step | Exact input and verification in the complete proof |
| --- | --- |
| Associated graded module category | Part A.7-8: Iyama I, Theorems 5.2 and 9.2, preserving tau-sequence objects and identifying the scalar mesh presentation. Square-freeness is proved by increasing dimensions along repeated almost split sequences. |
| Module realization and bricks | Part A.7-8: Iyama's realization Theorem 3.3, condition (5), with the original module length and both boundary defects checked. The least-length surviving object proves the brick property after every deletion. Grading is not commuted with deletion. |
| Correction localization | Part B: literal path incidences give chains and cycles; projection of contextual relations is checked. This works over every field. Finite arrow correction then normalizes the whole module category. |
| Stable mesh structure | Part A.2-5: finite sectional-path tree, local path lifting, exact projective-presentation inequality, elementary ADE test, regularity of fibres, and explicit cyclic group actions. No covering classification is imported. |
| Positive mesh vanishing | Part C: scalar gauges, twisted path rotation, A and D arm reductions, E6 words, and odd loop folds. Coinvariants are not assumed exact and no automorphism order is inverted. |
| Exceptional periods | Parts C.8 and D: all-degree cyclic-word upper bounds; D4 degree-four returns; E7 matrix lower bound for degree-sixteen returns; brickless deletion quotients exclude the exceptional periods. Only two is inverted in trace calculations. |
| Endpoint and normed assertions | Part E.1: finite ideals, local corners, endpoint chains, ray transversals, homogeneous representatives, ray products, and all radical powers. Scalar removal is a separate step. |
| Actual projective cover | Part E.2-3: mesh-walk group is free by explicit edge/triangle elimination and periodic tree strips. Projective evaluation is fully faithful; fibre sums and local endomorphism rings prove density. This supplies a uniform indecomposable dimension bound. |
| Homology of the cover | Part E.4-5: poset homology is proved using vertex deletion and thin modules. Extremal additions give free H_1 and vanishing higher homology. A nonzero H_1 yields a cyclic grading cover, with prime larger than the dimension bound, contradicting simple connectedness of the module-category cover. |
| Invariant descent | Part E.6: the Cayley-tree length-one resolution kills invariant two-cocycles. The cochain is made invariant before descending. Its basis orbits are exactly the original homogeneous ray lines. |

The two Iyama sources are the only specialized literature results retained
as results. Their bibliographic identities, exact locators, hypotheses,
and conventions are in Part A.8. The book-level AR and Morita facts used
above are also retained and counted as baseline. Classical constructions
from Amiot/Riedtmann, Bongartz-Gabriel, Bretscher-Gabriel, and Schedler are
acknowledged for provenance; the portions needed here are reconstructed.
There is no novelty claim for those constructions.

## 2. Load-bearing checks in the final passage

The cover is constructed from the already normalized category of **all**
indecomposable modules. Its restriction to projectives does not by itself
justify module density: the proof first establishes full faithfulness of
projective evaluation by separating deck blocks, and then uses the two
fibre-sum identities. Thus neither covering density nor preservation of
almost split sequences is being assumed.

For the auxiliary cyclic cover, every indecomposable is invariant under
the grading automorphisms because k^* is divisible and its permutation
image on the finite set with fixed support is trivial. An intertwiner for
a primitive p-th root is normalized to have p-th power one by a polynomial
in its p-th power. This works because p differs from char k. The extra
choice p greater than the uniform dimension bound rules out isomorphisms
with nontrivial degree shifts. These facts establish the radical and
irreducible-morphism decompositions needed for the covering of mesh walk
complexes. Homogeneity is applied to the quadratic **initial** relations;
exact quadratic relations after arbitrary arrow changes are not asserted.

The endpoint chain makes homogeneous spaces one-dimensional, but alone
only gives a proportional basis. Part E.6 explicitly removes its scalar
two-cocycle. The action on the cover is free on every simplex, and H_1 as
well as the higher homology has been proved zero before using the free
resolution. Descending an arbitrarily chosen basis would be invalid; the
cochain used here is invariant.

The assembled proof includes both radical filtrations with their different
roles. Categorical radical powers on ind(mod A) control normalization.
Ordinary radical powers of A are handled by endpoint chains. The statement
A is isomorphic to its ordinary radical associated graded is not used and
is false in general.

## 3. Actual assembled length and remaining technical work

A whitespace-word count of the complete Markdown proof gives 12,929 words
and 82,932 Unicode characters. The segment of the current parent body
before its nonbasic-algebra subsection gives 36,432 whitespace words and
291,022 characters. The entire parent body gives 40,591 whitespace words.
These are source-text measurements in different formats, not typeset page
counts or an assertion that a Markdown word equals a TeX word. They support
substantial compression of the assembled argument; they do not establish
a final manuscript length.

The main architectural reduction is more decisive than the raw counts:
the complete argument has no cleaving-diagram verification and no catalogue
of ten, twenty, or twenty-nine ray-category configurations. It uses ray
language only at the endpoint and final basis identification. Its remaining
case work is the finite ADE branch: elementary A/D arguments, E6, one
common E7/E8 word reduction, and the E7 matrix recurrence. The proof is
therefore not case-free, and it still has a substantial AR/Iyama baseline.

The count is reproducible by reading `COMPLETE-PROOF.md` and
`paper/multiplicative-bases-away-from-two/body.tex` as UTF-8, splitting the
latter at the literal `\subsection{Arbitrary algebras}`, and applying
`len(text.split())` and `len(text)`. This text measurement is not an
algebra computation. No data/ outputs, searches, QPA runs, or computational
certificates were produced for the mathematical result.

Internal part links and display-fence balance were checked. The assembled
proof was compared against every proof-bearing section of its contributing
notes, including the corrected E6 product identity, the all-length E7/E8
induction, the E7 return inequality, and the new scalar-descent proof.
This does not replace an independent mathematical review. Further work can
concentrate on that review or on exposition and additional compression;
none of it is silently included in the status proved/agent.

## Canonical implications

The program's full normed-basis goal is proved/agent, including the scalar
and compatibility steps and an assembled proof. The thread can now state
this theorem instead of an open final passage. The program remains within
its owner-authorized territory; publication, manuscript integration, and
proved/owner-checked are not authorized or claimed by this checkpoint.
