Date: 2026-08-15T12:46:47+09:00
Agent: Codex
Type: campaign resolution and proof audit
Strand: representation-directed graded OP
Campaign: representation-directed proof simplification

# Resolution of the representation-directed proof-simplification campaign

## Verdict

The owner-authorized campaign has reached its stated resolution standard.
Every proof-essential component of the representation-directed graded OP
theorem has been mapped and audited.  All credible current simplifications
have either been integrated and checked or rejected for a precise
load-bearing reason.  The live manuscript and the standalone canonical proof
record compile, their dependency chains agree, and no stale argument from the
former height or operator calculations remains.

The theorem is unchanged: for a basic representation-directed algebra over
an algebraically closed field, quotient-closed and submodule-closed
subcategories are parametrized by the left- and right-sorted supports in one
reduced AR word, and both rank polynomials are the reverse-rank polynomial of
the corresponding Bruhat interval.  Claim 14 remains
`proved/agent; independently reproved by agent`.

## Integrated simplifications

### Two-orbit geometry

Terminal left rotation replaces the former height function and endpoint
case analysis.  Directed-cycle exclusions give one orientation and one
terminal arrow; right rotation gives the fixed-offset ladder.  This proof is
recorded in
`2026-08-15-121258-terminal-rotation-proof-of-two-orbit-geometry.md` and is
present in both the live manuscript and the standalone proof.

### Common mesh-basis formula

One K₀ lemma now handles both strict-category calculations:

```text
[M]_sp = sum_X dim_k B(X,M) kappa_X,
f(M)   = sum_X dim_k B(X,M) f(kappa_X).
```

It replaces the repeated factor Cartan comparison and the repeated word-mesh
Cartan comparison.  The exact statement, hypotheses, and applications are
recorded in
`2026-08-15-122827-mesh-basis-reuse-and-first-simplification-audit.md`.

### AR word dictionary and segment geometry

The fixed-offset interleaving simultaneously identifies translation
predecessors, almost-split or radical middles, and two-label alternation.  Its
proof now appears directly in the body, and the former dictionary appendix
subsection is gone.

For selected segments, the same picture shows that two nonseparated segments
from adjacent old orbits are joined by an arrow.  Thus a missing segment edge
means that the two labels are separated in the word; the explicit interval
intersection calculation is unnecessary.

### Reduced word-mesh positivity

The former separate translation-pairing lemma and mesh-exactness proposition
were proof-internal stages used only once.  They are now one continuous proof:

```text
two-label alternation
  -> finite acyclic word translation quiver
  -> inversion-root heights are positive right additive
  -> Iyama strictness gives exact meshes
  -> the mesh-basis formula gives nonnegative Hom coefficients.
```

All source locators remain explicit: the mesh category is a τ-category by
Iyama's Proposition 8.4, and positive right additivity gives strictness by
Iyama's Theorem 2.1, `(4)=>(3)`.

### First cancellation and final classification

The product-of-operators telescope has been replaced by the direct
discrepancy induction

```text
z_y = beta_y - sum_e c_e z_y^(e).
```

Taking the output coordinate at the first negative root gives the same
identity

```text
mu_D(a,x)=-1-sum_e c_e mu_D(e,x).
```

The proof retains the omitted-row terms, old-label folding, and selected
output update.  The quotient-classification proof now obtains full-word
reducedness directly by applying the sorting theorem to the zero subcategory,
and it explicitly combines that theorem with the Bruhat Subword Property.
These changes are recorded in
`2026-08-15-124024-fixed-offset-dictionary-and-direct-discrepancy-proof.md`.

## Complete proof-unit audit

The following table records the disposition of every load-bearing unit.

| Proof unit | Disposition |
|---|---|
| Hom-compatible order and `End(X)=k` | Already the direct directedness argument; retained. |
| Functor bases, Cartan isomorphism, and AR resolutions | Short cited inputs plus coefficient extraction; retained. |
| Quotient closure implies mixed nonnegativity | The trace exact sequence is direct and already minimal; retained. |
| Hom-rigidity lemma | The inverse Cartan mesh identity supplies the necessary reverse Hom dominance; deleting its left almost-split calculation loses the cycle contradiction. Retained. |
| Positivity of the boundary function `lambda` | Hom-rigidity is exactly what forces a positive omitted projective coordinate. Retained. |
| Factor τ-category and zero-middle anomaly | Needed to transfer the ambient mesh defect to the factor. Positivity excludes the only exceptional factor-projective case. Retained. |
| Strictness and identification of `lambda` | Simplified by the common mesh-basis formula. |
| Two-orbit arrow geometry | Replaced by terminal rotation. |
| AR word dictionary | Moved to the body and reduced to the fixed-offset picture. |
| Mixed-coordinate recurrence | It is direct coefficient extraction from the AR mesh class; retained. |
| Row transport | One initial condition and induction in the recurrence; retained. |
| Segment windows | Fixed-offset interleaving is now the only geometric input; the predecessor and middle restrictions remain necessary. |
| Deleting an edge between separated labels | Its inversion-root argument is short and is required because the map from split labels to old labels ceases to be a Coxeter homomorphism after edge deletion. Retained. |
| Reducedness of the segment word | The auxiliary full graph and separated-edge deletions encode genuine old-label folding. Its interval arithmetic was removed, but the mechanism remains necessary. |
| Word translation and mesh exactness | Folded into reduced word-mesh positivity. |
| Inversion-root right additivity | The repeated and first-occurrence telescopes are the input to Iyama strictness; retained. |
| Principal positivity | The segment mesh is identified with the selected principal recurrence and Hom dimensions; retained. |
| Armstrong recognition and Coxeter root sign | Short standard cited inputs; retained. |
| First cancellation | Replaced by direct discrepancy induction, but not deleted. The `{3,8}` example shows that principal selected coordinates alone miss the negative omitted row. |
| Sorted/effective/quotient-closed equivalence | Each implication now cites its exact input; no duplicated argument remains. |
| Full-word reducedness and quotient classification | Simplified to sorting of the all-omitted set plus Bruhat subwords. |
| Opposite algebra and right supports | Formal duality, reversal, and colex support; retained. |
| Final Bruhat and rank-polynomial assembly | One direct enumeration by `u<=w_A`; retained. |

The independent restricted-lifting proof in the standalone record is also
retained.  It is not duplicated in the live manuscript, which uses the
factor-τ proof chosen by the owner, but it remains independent evidence for
Claim 14.  Its load-bearing AR-duality cycle and dimension wall were audited
previously and remain unchanged by this campaign.

## Why no larger collapse is presently justified

Three tempting deletions remain invalid.

1. Removing segment labels identifies selected runs separated by an omitted
   old-orbit occurrence.  The resulting principal word can lose the mesh
   information needed for positivity.
2. Root-height positivity alone does not identify inverse mesh coefficients
   with nonnegative integers.  Iyama strictness is the step which turns the
   mesh complexes into exact resolutions and hence Hom dimensions.
3. Principal positivity does not imply sortedness.  The unselected occurrence
   in the `{3,8}` example carries a negative row which the selected principal
   inverse cannot see; first cancellation is precisely the required folding
   correction.

These are exact structural obstructions, not merely a failure to find a
shorter wording.

## Verification

- The live representation-directed sources now contain 1,772 lines
  (`922` in the body and `850` in the technical appendix), compared with
  1,853 lines (`907+946`) at campaign start.  The movement of the dictionary
  proof into the body accounts for the body's small increase.
- The live manuscript compiles in two `pdflatex` passes to 57 pages, down
  from 58, with no unresolved references, citations, or duplicate labels.
  The only layout warning is the inherited underfull keyword line.
- The standalone proof compiles to 26 pages, down from 28 at the beginning
  of the terminal-rotation revision, with no unresolved references or
  citations.  Its pre-existing small overfull boxes remain unchanged in
  location.
- Searches of the active sources find no stale references to the deleted
  height order, operator telescope, or dictionary appendix label.
- The strict claim-catalog audit and `git diff --check` pass.

## Canonical implications

- Mark the representation-directed proof-simplification campaign resolved.
- Keep `op-invariance:14` and its dependencies unchanged in statement and
  status, and add this resolution note as evidence.
- Use the live manuscript's 57-page build and the standalone 26-page proof as
  the current checked artifacts.
- Return the thread's active focus to the separately approved conceptual
  cosize-three/four proof campaign; universal OP and all owner-parked routes
  remain parked.
