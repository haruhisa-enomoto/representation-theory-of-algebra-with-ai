# Bongartz comparison and the shorter hybrid route

Date: 2026-08-27T10:31:05+09:00
Agent: codex
Status: proved/agent as an architectural and dependency audit

## Question

The active campaign had reconstructed a zero-detecting presentation and a
candidate fold/bridge/diamond selector without using the BGRS theorem as a
black box.  The question is whether the later simplification in Klaus
Bongartz, *On mild contours in ray categories*, gives a genuinely shorter
middle proof, or whether the existing reconstruction is already better.

The comparison uses the versioned arXiv source `1201.1434v2`, especially
lines 29--37, 185--231, 235--278, 318--768, and 775--1123.  The companion
survey *On representation-finite algebras and beyond*, arXiv `1301.4088v2`,
lines 315--358 and 619--707, supplies the three-step organization and the
weak-zigzag version of contour exactness.  Neither source is adopted as a
load-bearing theorem.

## 1. What was already incorporated

The old `normalization-form-theory` note
`2026-08-26-013249-simple-side-powers-collapse-to-two-affine-residues.md`
explicitly records that Bongartz's decisive-quotient `D̃₅` organization
suggested its occurrence-first proof.  It then reproved its two local
residues and Hom retractions rather than importing Bongartz's theorem.

That was the only systematic use.  The successful selector in
`normalization-form-refactor` and the current Claims 44--70 were not organized
as a reconstruction of Bongartz's complete later proof.  In particular, the
current proof still carried a stronger algebra-level closed-chain statement
and a weaker overlap analysis by fold graphs, bridge paths, and private
diamond pairs.

Thus the earlier work was not blind to Bongartz, but the later simplification
was only locally influential.

## 2. Common three-step architecture

Bongartz's survey states the same global route already fixed by this
campaign:

```text
kill all minimal zero paths;
normalize the nondeep essential contours;
remove the remaining contour scalars by an arrow coboundary.
```

The active Claim 34 proves the first step and deep scalarity.  Claims 71--74
are a candidate human proof of the third.  The comparison therefore concerns
only the ray-combinatorial middle step and the exact chain hypothesis used by
the third step.  Adopting the useful parts of Bongartz does not create a
second global normalization route.

## 3. The decisive simplification: keep crowns in the ray category

The current proof of Claim 42 tried to turn every closed ray chain directly
into a protected occurrence in the nonstandard algebra `A`.  Its proof is
incomplete.  Neighbor incomparability excludes ordinary factorizations, but
does not by itself exclude a forbidden composite followed by a radical
endomorphism at the common source or sink from endpoint-generating the
displayed algebra morphism.  Zero detection removes the singular-zero case;
it does not absorb this endpoint-power case.

Bongartz separates two statements which are both shorter and exactly suited
to the campaign.

1. If `kP` is representation-finite, a crown in `P` is impossible.  The
   crown functor from the radical-square-zero cycle is cleaving precisely
   because neighboring rays do not factor through each other.  Claim 13
   turns this into an explicit coefficient Hom retraction, and Claim 3 gives
   the one-parameter cycle family.
2. If finite `P` is mild, only **low** crowns need be excluded.  Extending one
   low crown ray to a profound ray `omega` gives a one-ray nonzero proper
   ideal.  Since no crown ray is profound, the crown survives in
   `P/<omega>`, whose linearization is representation-finite by mildness.
   This contradicts item 1.  Finiteness then excludes infinite low zigzags.

This replaces the strong algebra-level Claim 42 and its formal predecessor.
It also matches the Geiss--Bongartz weakening used in contour exactness: the
efficient tackles are low, so full zigzag-finiteness is unnecessary.

## 4. Fair comparison of the local contour proofs

### 4.1 Pieces where the active proof is better

- **Zero detection and the induction bridge.**  Bongartz's later contour
  paper begins with an abstract mild ray category.  It does not supply the
  algebra-level passage needed here.  Claims 23 and 34 prove exactly that
  passage without assuming standardness: zero detection makes ray ideals
  honest algebra ideals, so a minimal counterexample has standard
  representation-finite proper ray quotients.  These claims remain.
- **The contour factor lemma.**  Bongartz's Lemma 2.1 reduces a target-
  controlled nondeep contour to endpoint factorization or dual endpoint
  control.  Its printed proof abbreviates several affine diagrams as
  cleaving and omits the almost symmetric cross case.  Current Claims
  44--50 reconstruct the same lemma with quotient-survival guards, explicit
  source categories, and Hom retractions.  They are longer as discovery
  records but provide the better self-contained evidence.  They should be
  consolidated, not discarded.
- **Characteristic-not-two local algebra.**  Claims 5 and 53 expose the
  unique coefficient `2` in the penny-farthing square and prove the exact
  same-ray loop change.  This is already shorter and more explicit than the
  literature discussion.

### 4.2 Pieces where Bongartz is better

- **Shape organization.**  After the factor lemma, Bongartz passes directly
  to three cases and identifies the support as a dumb-bell,
  penny-farthing, or diamond.  These are exactly the bridge, fold, and clean
  diamond of the successful selector.  This is conceptually cleaner than
  developing a simple-side route through current Claims 60--70.
- **Compatibility target.**  Bongartz proves that distinct nondeep mild
  contours do not share an arrow, and under the stronger decisive hypothesis
  do not even share a point.  In the minimal-counterexample setting all the
  required decisive subcategories lie in a standard representation-finite
  proper quotient.  Even the arrow-disjoint version would let one correct
  each contour independently and would remove the bridge-propagation and
  private-diamond-pair machinery.
- **Global hypothesis.**  Weak zigzag-finiteness is exactly what the tackle
  induction uses.  The current stronger closed-chain language obscures this.

### 4.3 Pieces where neither printed route is yet optimal

Bongartz's diamond proof and pairwise disjointness proof are still lengthy
local case analyses.  Some nilpotence bounds in the dumb-bell discussion are
obtained from named finite-type lists.  These are not acceptable final inputs,
and copying the paper literally would not meet the human-readability target.

The better route is hybrid:

```text
human decisive-quotient reduction and factor lemma
  + direct recognition of the three surviving shapes
  + proof-producing finite certificates for bounded diamond and overlap tables
  + human linear-arm arguments for the unbounded parameters.
```

The existing `simple_diamond_completion.py` and
`simple_diamond_overlap_census.py` already provide candidate finite cores.
They must be re-audited against the precise Bongartz shape hypotheses before
they become load-bearing.  A new combined census is justified only if it
replaces, rather than duplicates, the current Claims 61--70 and the printed
pairwise case analysis.

## 5. Revised candidate middle spine

The shortest candidate proof now has the following middle section.

1. Claim 23 makes the minimal counterexample ray category mild.
2. Ray-level crown exclusion and profound-ray quotienting give weak
   zigzag-finiteness.
3. The uniqueness lemma for the two contour paths follows from one `D̃₄`
   decisive-quotient occurrence.
4. Consolidated Claims 44--50 give the endpoint-factor lemma.
5. The factor lemma yields the dumb-bell, penny-farthing, and diamond cases.
   Use Bongartz's short path arguments where they are genuinely shorter;
   use exact finite certificates for the residual diamond table.
6. Prove only the compatibility theorem needed by normalization: distinct
   selected correction arrows do not overlap.  Compare a direct
   arrow-disjointness proof with the bounded overlap census before choosing
   between them.  Do not prove point-disjointness merely because it is
   stronger.
7. Correct each dumb-bell on a bitransit loop, each diamond on a bitransit
   arm, and each penny-farthing on its base loop.  Claim 24 and the fact that
   singular-pair arrows are not bitransit preserve zero detection.  The
   penny-farthing square uses `2^{-1}`.
8. Apply weak-zigzag contour exactness and finish with Claim 22.

## 6. Decision

Do not continue repairing the former strong Claim 42.  Replace it by the two
ray-level statements in Section 3.  Retain the current zero-detection,
quotient-induction, factor-lemma, and coefficient-two arguments.  Reopen the
middle selector only at the shape and compatibility layers, where Bongartz's
later organization has a real chance to delete substantial proof.

This is a refactoring of the fixed three-step proof, not an imported
literature theorem and not a second global route.

## 7. Outcome of the comparison

The subsequent attachment audits resolved both branches fairly.

- For nondeep contours, the active bounded-window/private-pair theorem is
  shorter than importing Bongartz's stronger arrow-disjointness result.  It
  proves exactly the compatibility used by the selector and replaces its
  bounded cases by checked integral Tits certificates.
- For contour exactness, Bongartz's later survey supplies a genuine
  improvement: tackles must be low, and weak zigzag-finiteness suffices.  The
  active proof adopted this organization, proved weak zigzag-finiteness by a
  profound one-ray quotient, and retained the explicit Roiter residue
  correction which the survey does not repeat.
- Direct inspection of BGRS §8.6(c), including Figures 58 and 60, found that
  the printed opposite companion weights cannot vanish on the surviving
  companion contour.  The active proof uses equal weights, which is the
  correct occurrence balance over an arbitrary abelian coefficient group.

Thus neither wholesale adoption nor wholesale rejection of the later route
was justified.  The final hybrid uses Bongartz exactly where it shortens the
conceptual organization and keeps the active proof where it is shorter or
more complete.

## Canonical implications

- Retract the proof of the old algebra-level Claim 42 and replace its
  statement by ray-level crown exclusion plus weak zigzag-finiteness.
- Change the roadmap's middle target from the previously fixed private-pair
  selector to a fair comparison between direct arrow-disjoint correction and
  the existing weaker compatibility machinery.
- Audit Claims 44--50 in the decisive quotient under the new crown lemma.
- Treat Claims 51--70 as candidate source material, not automatically the
  final structure proof.
