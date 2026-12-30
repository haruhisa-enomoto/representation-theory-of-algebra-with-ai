Date: 2026-07-13 09:10 JST
Agent: claude
Type: computation

# The HS reduction: one combinatorial axiom (simples exist) separates every known asymmetric quiver; Conjecture TQ-OP(HS) implies OP for all rep-finite artin algebras

Independent OP campaign phase 2 continuation (owner goal: (dis)prove OP).
Artifacts: `experiments/op-invariance/hs_axiom_battery.py`;
`h_simple_ok`/`mesh_hom_dims` in
`experiments/op-invariance/ladder_profile_translation_quivers.py`;
data `data/op-invariance/ladder_profile_translation_quivers_hs_seed606.json`,
`..._hs_seed707.json`.

## 1. The axiom

For a finite marked translation quiver Γ define the column of a vertex
`w` as the vector `(H[P][w])_P` over projectives, where `H` is computed by
Iyama's radical-layer ladder with nothing deleted
(`dim Hom(x, w) = Σ_n mult_x(θ⁺_n w)`, [I3;7.2] — the same machinery as
Theorem L, note `2026-07-12-1725`).

> **(H-simple).** For every projective `P` there is a vertex `w_P` whose
> column is `δ_P` (value 1 at `P`, zero at every other projective).
> **(H-simple-dual):** the same for the reversed quiver.

**Real AR quivers satisfy this over any field**, with no standardness
caveat: by [I3;7.2] applied to `mod A` (a τ-category for every rep-finite
artin algebra), the computed columns ARE the Hom-multiplicity vectors
`(mult of Hom(P, w))_P` — i.e. dimension vectors — and `w_P = S_P`, the
simple top of `P` (`Hom(P', S_P) = 0` for `P' ≠ P`, multiplicity 1 at
`P`). Dually with socles. This is exactly the module-theoretic layer that
the phase-2 diagnosis (`2026-07-13-0520` §1.4: meshes can "forget"
simples) identified as missing from all mesh-level axioms.

## 2. Certified separation

- **All 90 committed asymmetric specimens violate (H-simple)+dual** —
  including the certified connected middle-only bridged quiver
  (`bdbc_connected_middleonly_v1`, which defeated every bounded-boundary
  hypothesis) and the seed101[10] specimen (which defeated A5 additive
  functions and A6/A7 sectional exclusions). Battery:
  `hs_axiom_battery.py` (90 excluded, 0 survivors; all 5 real controls
  accepted).
- **1,595 random HS-satisfying quivers (A0-A4 + HS, seeds 606/707, sizes
  to n = 13): ALL symmetric.** First axiom tier in the phase with zero
  asymmetric members at scale.
- The BDB-killing attacks are disarmed by construction: disjoint unions
  and bridges of HS-quivers need asymmetric HS-pieces to tune against,
  and none exist in the corpus.

## 3. The reduction

> **Conjecture TQ-OP(HS).** Every finite translation quiver satisfying
> A0-A4 (loop/mult-freeness, P/I-coverage, CBHR, 2-cycle lemmas) and
> (H-simple)+(dual) has reversal-invariant ladder profile.

By Theorem L and §1, **TQ-OP(HS) implies Conjecture OP for every
representation-finite artin algebra over any field.** All
module-theoretic content is confined to the axioms, each a proved fact;
what remains is finite combinatorics. Status: open; target-strength
(checklist item 3 acknowledged — this is a STRONGER statement than OP);
distinguished from every previous reduction in this campaign by having
survived designed adversarial attack rather than only generative sweeps.

## 4. Toward proved slices: rank 1 from (HS+)

For real algebras the columns are dimension vectors, so the natural
sharpening (HS+) — exactly one `δ_P`-column vertex per `P` — also holds
(the simple is the unique module with dimension vector `e_P`). Sketch
recorded for the first slice, to be written rigorously next: under
(HS+) + coverage, a singleton `{w}` fails to be ladder-closed only via an
element `u` all of whose projective columns factor through `w`, forcing
`u`'s column to be supported at a single projective; uniqueness then pins
closed singletons to exactly `{w_P}`, giving the rank-1 count = #proj =
#inj on both sides — the combinatorial re-derivation of the rank-1
coefficient identity. Ranks 2-3 plausibly follow the same pattern
(columns = dim vectors makes the row-10 quiver formulas mesh-statable).

## 5. Next instruments

1. Rank-1 proposition written rigorously (both directions); then ranks
   2-3.
2. Larger and adversarial HS-sweeps (n ≥ 14; HS-preserving surgeries).
3. Brenner/Igusa-Todorov exact axioms (literature agent in flight):
   locate (H-simple) inside her hammock package and import any further
   conditions her characterization shows are independent — candidates
   for whatever eventually breaks or proves TQ-OP(HS).

## Adversarial checklist pass

Engine validated on real controls before synthetic claims ✓; the axiom's
real-algebra truth argued from audited [I3;7.2], not from mesh-category
standardness ✓; conjecture explicitly labelled stronger-than-OP ✓;
adversarial (not only generative) evidence stated with exact scopes ✓;
counterexample-discipline artifacts for all refutations remain in place ✓.

## Proposed ledger changes

If the owner records this: add row "TQ-OP(HS) reduction (phase-2
flagship): the ladder-profile form of OP restricted to translation
quivers satisfying A0-A4 + (H-simple)+(dual) — axioms that hold for the
AR quiver of every rep-finite artin algebra by [I3;7.2] (columns =
dimension vectors, w_P = simple tops) — implies OP in full. All 90
committed asymmetric quivers violate HS; 1,595 HS-quivers all symmetric;
5/5 real controls accepted. Status of TQ-OP(HS): open (target-strength)."
