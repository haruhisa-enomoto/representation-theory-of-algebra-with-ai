# Final proof minimization and direct lifting

Date: 2026-07-20T14:48:56+09:00
Agent: codex
Type: proof simplification and audit

## Result

The preferred proof of claim 124 in
`representation-directed-graded-op-categorical-proof.tex` has been shortened
from 30 to 28 pages, and from 3175 to 2911 source lines, without changing its
scope or status.  Claim 124 remains `proved/agent` and has not been
owner-checked.

The final load-bearing chain is now:

```text
reduced principal subword
  -> split-segment word-mesh positivity (forward half of claim 122)
  -> four-sentence row transport (claim 129)
  -> effective mixed coordinates
  -> direct restricted lifting and the dimension wall (residue of claim 126)
  -> quotient closure;

failure of sorting
  -> one first-cancellation identity (residue of claim 123)
  -> a negative mixed coordinate.
```

Duality and the Bruhat Subword Property then give the submodule side and the
rank formula as before.

## 1. Only the forward word-mesh implication is used

The manuscript previously stated and proved the stronger equivalence

```text
Q reduced  <=>  K_Q^{-1} entrywise nonnegative,
```

together with a first-bad-column refinement.  The proof of claim 124 uses
only the forward implication.  The TeX now states only reduced word-mesh
positivity and folds the two inversion-root telescoping identities into that
proof.  The converse and its first-bad-column calculation remain valid parts
of claim 122 and its cited proof records, but are no longer repeated in the
paper.

This deletion is noncircular.  The main equivalence is proved without first
knowing that the full Auslander--Reiten word is reduced.  Afterward, take
`D=[N]`: the zero subcategory is quotient-closed, so the main equivalence
makes the full support sorted, and a sorted support is reduced.  Thus full-word
reducedness is obtained exactly where it is first needed for the Bruhat
assembly.

The positive right-additive root-height function is explicitly extended
additively to the objects of the word-mesh category before Iyama strictness is
invoked.

## 2. The right adjoint is stronger than the proof needs

For `U=add X_(D^c)`, restriction of the mixed expansion gives directly

```text
[Hom(-,M)|_U]
  = sum_(a notin D) mu_D(a,M)[Hom(-,X_a)|_U].
```

The retained representable classes are independent because their Hom matrix
in a Hom-compatible order is upper unitriangular.  The manuscript therefore
uses the coefficients `mu_D(a,M)` directly and deletes the generic Cartan-map
lemma, the auxiliary restricted class `rho_D(M)`, and the global
right-adjoint/counit assembly.

The effective restricted lifting lemma now says only what the main theorem
uses: if the displayed coefficients are nonnegative for every module, then
for each `M` there is a map

```text
R_M -> M,   R_M in U,
```

with the prescribed Krull--Schmidt multiplicities, inducing an isomorphism on
Hom from `U`.  Its induction no longer asserts or proves right minimality.
The indispensable core remains explicit: if a kernel summand `Z` receives a
map from the newly adjoined Hom-minimal object `X_i`, pass to `V=T/Z`; compare
Hom dimensions using positivity for `V`; obtain nonzero `Ext^1(X_i,Z)`; and
use AR duality and representation-directedness to obtain the forbidden cycle.

For an omitted quotient `Y`, apply this lemma only to `Y`.  An epimorphism
from `U` factors through `R_Y -> Y`, so that lifting map is epic.  The ambient
mixed expansion, evaluated at the regular module, gives
`dim R_Y <= dim Y`; hence the lifting map is an isomorphism, a contradiction.
No functorial assembly of all lifting maps is required.  The converse trace
argument is defined inline where it is used.

This is the load-bearing residue of claim 126 in the preferred proof.  Claim
126's stronger abstract right-rejective/right-adjoint theorem remains valid
and unchanged.

## 3. Further safe cuts and retained residue

The row-transport proof is reduced to unitriangular initial conditions plus
induction in the coordinate recurrence.  A duplicated introductory discussion
of the hypotheses, an unused trace macro, and a redundant disconnected-case
paragraph were removed.  The final hypotheses section remains.

The following pieces were deliberately retained because deleting them would
hide genuine arguments:

- splitting maximal selected segments, since gaps in an old translation orbit
  create distinct mesh labels;
- the separated-edge and length arguments proving that segment-label
  replacement preserves reducedness;
- Iyama strictness, since positive root heights alone do not identify
  `K_Q^{-1}` with a nonnegative Hom matrix;
- the `V=T/Z` dimension comparison and AR-duality cycle in restricted lifting;
- the occurrence-sensitive first-cancellation telescope.  The manuscript's
  `D={3,8}` example shows why selected principal coordinates alone can miss
  the negative omitted row.

Independent focused audits of the word-mesh dependency, the categorical
lifting proof, and the global dependency graph found no gap or stale
dependency after these cuts.

## Verification

- `pdflatex -interaction=nonstopmode -halt-on-error` was run to convergence
  both in a temporary output directory and in the thread directory.
- The final log has no undefined reference, undefined citation, or multiply
  defined-label warning.
- The tracked PDF has 28 pages and size 538978 bytes.
- The reduced word-mesh, lifting, first-cancellation, and main-equivalence
  pages were inspected after rendering; no clipping or structural layout
  failure was found.
- `git diff --check` passes.

## Canonical implications

- Keep claim 124 at `proved/agent`; add this note and the revised 28-page
  TeX/PDF as preferred evidence.
- Keep claim 122 in its stronger proved form, but record that only its forward
  reduced-word positivity implication is load-bearing in claim 124.
- Keep claim 126 in its stronger proved form, but record that the preferred
  claim-124 proof uses only its direct restricted-lifting residue and trace
  converse, not an assembled right adjoint.
- Keep claims 123, 127, and 129 unchanged in status.  Claim 123's
  first-cancellation identity remains essential; claim 127 remains optional;
  claim 129 now has a shorter recurrence proof in the paper.
