Date: 2026-08-15T12:40:24+09:00
Agent: Codex
Type: proof simplification and audit
Strand: representation-directed graded OP
Campaign: representation-directed proof simplification

# Fixed-offset interleaving and a direct first-cancellation discrepancy

## Outcome

The second proof-simplification pass propagated terminal rotation through the
AR word dictionary, segment splitting, first cancellation, and the final
quotient classification.  It removes the remaining reference to the deleted
height order and replaces the operator telescope by a direct inductive error
identity.

The theorem, hypotheses, dependencies, and evidence status are unchanged.
Claim 14 remains `proved/agent; independently reproved by agent`.

## 1. The word dictionary is now immediate

For adjacent translation orbits, terminal rotation gives one fixed-offset
family

```text
U_i -> V_(i+c) -> U_(i+1).
```

The Hom-compatible order therefore has the local form

```text
... < U_i < V_(i+c) < U_(i+1) < V_(i+c+1) < ...
```

through the common range.  This one picture gives all three parts of the AR
word dictionary.

1. The directed paths inside an orbit list it from its projective end to its
   injective end, so the same-label predecessor of a nonprojective module is
   its translate.
2. The last neighboring-orbit occurrence in the predecessor window is
   exactly the source of the arrow into the endpoint.  At a projective
   endpoint the same statement uses the last earlier occurrence and the
   radical.  Squarefreeness supplies multiplicity one.
3. Adjacent labels alternate through their common range; only the initial
   and terminal constant blocks may be longer.

The live manuscript now proves this lemma in the body immediately after its
statement.  The separate dictionary subsection in the technical appendix has
been removed.  The standalone proof's stale references to the former “height
argument” and “total h-order” have been replaced by the fixed-offset family.

## 2. Separation replaces interval arithmetic for segment labels

The segment-label proof still needs its genuine folding mechanism: distinct
selected runs of one old orbit must be different Coxeter labels.  The
terminal-rotation picture nevertheless shortens one step.

For two adjacent original orbits, consecutive vertices of different labels
in their common Hom order are joined by an AR arrow.  Hence two selected
segments whose occurrences are not separated would contain such a
consecutive pair and would be joined by an arrow.  Contrapositively, if the
two segment labels are adjacent in the auxiliary full graph but not in the
actual segment graph, every occurrence of one precedes every occurrence of
the other.  The separated-edge lemma can then delete that auxiliary edge.

This replaces the two explicit interval-intersection tests and their endpoint
inequalities.  The rest of segment splitting remains load-bearing: without
it, gaps in an original translation orbit are incorrectly folded to one
generator.

## 3. Direct discrepancy induction at first cancellation

Fix the initial position `a` and let `beta_y` be the honest Coxeter root
after position `y`, reflecting at selected positions and doing nothing at
unselected ones.  Let `z_y` be the pruned coordinate state governed by the
mixed-coordinate recurrence.  At an unselected position `e`, the pruned
update deletes the `i_e`-coordinate

```text
c_e=(beta_e)_(i_e).
```

For such an `e`, let `z_y^(e)` be the pruned state obtained by injecting
`alpha_(i_e)` immediately after `e` and applying the same later updates.
The coordinate recurrence gives

```text
(z_x^(e))_(i_x)=mu_D(e,x).
```

Before the first negative root, every selected pruned update agrees with the
honest reflection on the honest root.  Indeed, a neighboring label omitted
from the local middle has zero coordinate.  If it never occurred, this is
immediate.  Otherwise the two-label condition makes the repeated block at
the selected position terminal, so the neighbor coordinate is frozen until
the first cancellation and is zero there.  The output position is included:
immediately before it, the honest root is the corresponding simple root.

Linearity now gives the following identity by induction on `y`:

```text
z_y = beta_y - sum_(a<e<=y, e unselected) c_e z_y^(e).     (1)
```

At a selected position, apply the common update to (1).  At an unselected
position `e`, the new difference is precisely
`c_e alpha_(i_e)=c_e z_e^(e)`.  This proves (1) without a product-difference
formula.  At the first cancellation `x`, one has
`beta_x=-alpha_(i_x)`.  Taking the `i_x`-coordinate gives

```text
mu_D(a,x) = -1 - sum_e c_e mu_D(e,x),       c_e>0,
```

which is the required contradiction under mixed nonnegativity.

This reformulation retains the two points that earlier incomplete
simplifications lost: the omitted-row contributions and the selected output
update.  It changes only the proof organization, not the identity.

## 4. Final assembly audit

The quotient-classification proof contained a redundant detour.  For the
all-omitted set `D=[N]`, the zero subcategory is quotient-closed, so the main
sorting theorem directly says that the full position set is sorted and hence
that the AR word is reduced.  There is no need to pass separately through
the closure-effectivity proposition and repeat one implication of the
sorting theorem.

The classification step now explicitly uses the sorting theorem together
with the Bruhat Subword Property.  The former identifies quotient-closed
subcategories with sorted supports; the latter says exactly which elements
have reduced supports in the full word.  This repairs the former imprecise
sentence attributing the classification to the Armstrong suffix equation
alone.

The remaining closure proof was also audited.  Its Hom-rigidity lemma,
positivity of the boundary function, factor-translation anomaly exclusion,
and Iyama strictness input are all load-bearing.  The common mesh-basis lemma
from the previous checkpoint has already removed the only duplicated part.

## Verification

- The live manuscript changes have 48 fewer TeX source lines than the
  preceding checkpoint.
- Two `pdflatex` passes compile the live manuscript to 58 pages with no
  unresolved references or citations; only the inherited underfull keyword
  line remains.
- Two `pdflatex` passes compile the standalone proof to 26 pages with no
  unresolved references or citations.  The pre-existing small overfull boxes
  remain in the same locations.
- Searches find no surviving `operator-telescope`, `operator-telescoping`,
  `total h-order`, `height argument`, or removed dictionary-section label in
  the active proof sources.
- `git diff --check` passes.

## Canonical implications

- Add this note to the evidence for `op-invariance:14`.
- Keep Claim 14 and its dependencies unchanged in status and scope.
- Use the direct discrepancy induction as the preferred proof of the
  first-cancellation identity.
- Retain segment splitting and the separated-edge lemma; terminal rotation
  simplifies their local geometry but does not remove the split-label
  folding problem.
