Date: 2026-07-17T11:52:41+09:00
Agent: claude
Type: theory
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# G1 results: slide taxonomy, the delta-walk leftmost criterion, and the Nakayama dictionary

Results of the G1 session of the subword-sliding program
(`2026-07-17-084935-claude-subword-sliding-mechanism-identification.md`).
Full statements, proofs, and evidence:
`.research-scratch/op-invariance/claude-rr-20260717/g1-deliverable.md`
(sections 0--7) with scripts `g1_slides.py`, `g1_exchange.py`,
`g1_certlaw.py` and paired results JSONs in the same directory (exact
rational arithmetic; exhaustive on the eight named specimens; pending
promotion to `experiments/` — see Disposition). Statuses below are
literal. The delegated proofs of Section "G1b-prime" are recorded as
proved-in-delegated-session pending this session's line-by-line
verification; the computational items are exhaustively verified on the
named specimens only.

## 1. Slide moves exist and are sound (G1a)

Two mesh-local moves on a deleted set `D`, defined purely in
translation-quiver terms: the commutation slide (`x` nonprojective,
`tau x notin D`, no mesh-middle predecessor of `x` in `D`; replace `x`
by `tau x`) and the braid slide (`tau x in D`, a unique interfering
middle `y in D` with `tau y notin D` and the reciprocal middle
condition; replace `x` by `tau y`). Both preserve the spelled Weyl
element and reducedness and strictly decrease the position vector
(window lemma via the Riedtmann embedding). Delegated proof; to verify.

## 2. Bounded-window locality is FALSE; the corrected criterion (G1b')

The conjecture "leftmost iff no commutation/braid slide" is FALSE.
Minimal counterexample (self-contained, hand-checkable): equioriented
`A4`, interval modules `[a,b]`, deleted set

    D = {[1,3], [2,3], [3,3], [2,4], [3,4]} :

`D` spells a reduced word and is not leftmost — the Weyl-element-
preserving exchange removes `[1,3]` and inserts `[4,4]` — yet no single
commutation or braid slide applies; the entering letter must braid down
a length-3 ladder. Equioriented `A4` has exactly two such
configurations; subspace `D4` has 78, some needing 4- and 6-step star
patterns at the branch vertex (the doubled-middle risk of the mechanism
note is real). Ladder moves `L_m` (with `L_1` = commutation, `L_2` =
braid) close `A4` but not `D4`. Consequence: no bounded-window move set
characterizes leftmostness from rank 4 on.

Corrected theorem (G1b'): for a reduced embedding `D`, the following
are equivalent: (i) `D` is leftmost; (ii) no unused position carries a
left descent of the `D`-tail; (iii) no delta-walk from an unused
position cancels (the delta-walk: state = a positive root of the orbit
diagram, one transition per mesh step — W-free and mesh-computable,
with unbounded window); (iv) no leftward one-letter element-preserving
exchange exists. Delegated proof modulo two flagged standard imports
(Bjorner--Brenti exchange property and Bruhat subword property — exact
source pins required before any proved/literature use); exhaustively
verified on `A2`, all three `A3` orientations, equioriented `A4`,
subspace `D4`.

## 3. Certificate-slide correspondence (G1c): two laws, one exact D-level fact

With `N_D = K_(D^c,D) G_D` (the Q-influence certificate):

- Law 1 (zero exceptions across all specimens including both Nakayama
  meshes; 2,253 slide instances): every applicable slide of vertex `x`
  with target position `u` forces `N_D[u,x] > 0` — the certificate sees
  each slide at the predicted entry.
- Law 2 (all hereditary specimens plus linear Nakayama; ~4,000 positive
  entries): every positive entry `(u,v)` of `N_D` yields a canceling
  delta-walk from `u`, with `v` in the downstream cone of the
  cancellation vertex — every certificate violation points at a valid
  leftward exchange.
- The entry-level biconditional is FALSE both ways (column-spread and
  telescoping witnesses in deliverable section 5.2). At the level of
  the deleted set the correspondence is exact on reduced `D` in `F`:
  positive entry exists iff a leftward exchange exists iff `D` is not
  leftmost iff `D` is not Q-good.
- Correction to the launch picture: `F = {G_D >= 0}` strictly contains
  the reduced embeddings from equioriented `A3` on (witness
  `{[1,1],[3,3]}`); "killed-Green nonnegativity = reducedness" is dead.

## 4. Nakayama dictionary (G1d): the model extends beyond hereditary

- Linear Nakayama `A3` rad-square-zero: Q-good iff (`D in F` and no
  slide), 18/18; moreover the full formal-Weyl dictionary holds on this
  non-hereditary mesh — its five vertices spell the word `A B A C A` in
  `W(A3)` on the tau-orbit diagram and Q-good sets are exactly the
  leftmost reduced subwords. First direct evidence that the subword
  model is a mesh phenomenon, not a hereditary accident.
- Cyclic Nakayama rad-square-zero (3 vertices, 6 objects): Q-good iff
  (`D in F` and no slide), 27/27, rotation-invariant. The feared
  boundary-less breakdown does not occur: the slide-blocked circular
  configurations are exactly those the `F`-gate excludes (negative or
  singular killed-Green around the tau-circle). The `F`-gate replaces
  the projective boundary on cylinders.

## 5. Route consequences

The duality mechanism survives in corrected form: greedy-ness is
characterized by an unbounded-window but mesh-computable walk criterion
(not by bounded local moves), the certificate and the walk point at
each other through Laws 1--2, and the subword dictionary itself extends
to at least one genuinely non-hereditary mesh with the orbit diagram as
Coxeter datum. Next targets, in order: (i) line-by-line verification of
the delegated G1a/G1b' proofs plus exact source pins for the two
Bjorner--Brenti imports; (ii) promote `g1_*.py` and the counterexample
certificate to `experiments/`+`data/` per the counterexample rule;
(iii) G2: formulate the general directed-mesh word (orbit-diagram
Coxeter datum with occurrence bookkeeping at branch vertices — the `D4`
star taxonomy is the test) and prove leftmost/rightmost normal-form
existence-uniqueness, aiming at the sliding bijection and OP via claim
93; (iv) prove Laws 1--2 in general — Law 1 is the natural first
theorem since it already holds on every specimen including cyclic
meshes.

## Proposed ledger changes

At the next safe synchronization: record the `A4` bounded-window
counterexample (self-contained above), the G1b' criterion (with its
verification scope and flagged imports), Laws 1--2 at their exact
scopes, and the Nakayama dictionary discoveries, as scoped claims of
this campaign; cross-link the `F != reduced` correction to the launch
mandate. No OP-status change.
