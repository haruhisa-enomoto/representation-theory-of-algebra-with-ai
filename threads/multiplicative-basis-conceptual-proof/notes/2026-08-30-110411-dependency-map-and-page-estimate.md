Date: 2026-08-30T11:04:11+09:00
Agent: Claude
Type: audit

# Dependency map and page estimate for the graded-deformation proof

## Scope

Compares the proof assembled in this thread (Claims 1--2 and the
reformulation note) with the parent manuscript (`body.tex` 5532 lines,
`mesh-standardness.tex` 568 lines, 69 pages; about 88 lines per page).
Line counts are taken from the parent's section boundaries.

## Result

1. **Architecture of the new proof.**  Outer induction on `dim A`.
   (a) Ray ideals lift unconditionally, so every proper ray quotient is
   standard and `P` is mild.  (b) AR-degree additivity (parent Section
   11.2, valid for every representation-finite `A`) gives
   `gr_J(A)≅kP` twisted by a scalar 2-cocycle.  (c) The grading lemma
   makes the homogeneous presentation of `gr_J(A)` zero-detecting with
   scalar contours; Roiter exactness (parent Theorem 8.5, degree zero,
   with the Lemma 8.3(1) correction) removes the scalars, so
   `gr_J(A)≅kP`.  (d) `A` is a filtered deformation of `kP` by
   ray-preserving positive-degree cocycles; Theorem H (Claim 2) makes each
   one a coboundary, degree by degree.  No zero-detecting presentation of
   `A`, no simultaneous normalization, no overlap check, no finite
   certificate as a load-bearing step.

2. **Imported from the parent (kept), with line counts.**
   - Section 2 (ray calculus, controls, cancellation, endpoint
     valuation): 500.
   - Section 3.1--3.2 (infinite families, tree criterion, transfer): 350
     of 420; the certificate proposition and catalogue are dropped.
   - Section 4.1 (Lemmas 4.1--4.2, rigidity): 285.
   - Section 4.2 (Prop. 4.3, critical paths have length two): 275.
   - Section 5.1 (interlacing) 50; Section 5.3 (extendable zigzags,
     crowns) 155.
   - Section 6.1 (Lemma 6.1) 424; Section 6.2 (Prop. 6.2, three forms)
     620; Section 6.3 (Prop. 6.3(1)--(3)) 260; Section 6.4 (Prop. 6.4)
     517.
   - Section 7.1(1)--(2) (diamond on four objects, one internal object per
     side): about 200 of 276.
   - Section 8 (Roiter exactness, degree zero): 640, plus the dualized
     Steps 3--5 of Lemma 8.4 for the second terminal form.
   - Section 10 (transport to nonbasic algebras): 82.
   - Section 11 (mesh standardness), secondary target: 568, with the
     additivity proposition rewritten for arbitrary `A`.
   Kept total: about 4360 lines of the main body (49 pages), 568 of the
   mesh section.

3. **Dropped from the parent.**  Section 4.3 (87), Prop. 4.4 (100),
   Section 5.2 (140, replaced by 30 lines), the simultaneous
   fold--bridge normalization (58), Prop. 7.1(3) (76, certificate cases
   D05, D06), Section 7.3 (70), Section 9 (105, replaced by 40 lines of
   deformation induction), the certificate appendix (400).  About 1040
   lines (12 pages).

4. **New material.**  Reformulation (grading lemma, ray-ideal lifting,
   additivity for arbitrary `A`, deformation induction): about 150
   lines.  Combinatorial form of Theorem H, cut formula, live-end lemma,
   arrow types, matching lemma, loop-arrow bound: about 250.  Star lemma,
   H-tree lemma, private arcs, three-stage elimination: about 200.  Total
   about 600 lines (7 pages).

5. **Estimate.**  New main body about 4900 lines (56 pages) against 5532
   (63 pages); with the mesh section, about 62 pages against 69.  The
   saving in pages is modest (about 10 percent); the saving is in
   structure: Sections 4.3, 6.3 (normalization part), 7.1(3), 7.3, 9 and
   the certificate framework disappear, and the remaining local
   classification (Sections 4.2, 6, 7.1(1)--(2), about 2300 lines, 26
   pages) enters only through four combinatorial facts: valued contours
   are folds, elementary bridges or diamonds; fold order two and one fold
   per bridge chain; diamonds have private arc arrows; critical pairs
   have length two.

6. **Certificate cases inside the kept inputs.**  Hereditary trees
   T01--T03, T05--T18, T21--T26; orbit-dimension counts written in the text
   T04 (Prop. 4.3), F01 (Prop. 6.4 Step 4); path-class and separated-graph
   checks D01, D02 and the long-path sources 28--29 (Prop. 7.1(1)--(2)).
   The tree cases need no computer (Lemma 3.4 and irreducibility); the
   orbit counts are short calculations; D01, D02 and sources 28--29 are
   finite hand checks of a 21-path presentation.  None is needed for
   Claim 2's own lemmas (star, H-tree, separated 4-cycle, elimination).

7. **Assessment against the resolution standard.**  Targets 1--2 are
   proved at `proved/agent` (pending independent audit) with a
   dependency map.  The proof still uses the parent's local
   classification (Sections 4.2, 6, 7.1(1)--(2)), so by the mandate this
   is progress, not completion.  The exact remaining task is to prove the
   four combinatorial facts of item 5 more directly, or to show that they
   cannot be obtained without a local classification of the parent's
   size.

## Evidence

Section boundaries: `body.tex` lines 1, 502, 922, 1215, 1591, 1678,
1740, 1880, 2035, 2054, 2478, 3100, 3377 (simultaneous normalization),
3435, 3952, 3959, 4235, 4305, 4944, 5049, 5131, 5532.  The certificate
uses were located by `grep certcase` and the manifest table (lines
5270--5300).

## Canonical implications

Ledger: campaign assessment recorded; Claim 2 carries the import list;
follow-up stratum is the local classification.
