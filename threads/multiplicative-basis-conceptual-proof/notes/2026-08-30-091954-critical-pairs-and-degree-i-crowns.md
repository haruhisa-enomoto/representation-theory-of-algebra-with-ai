Date: 2026-08-30T09:19:54+09:00
Agent: Claude
Type: theory

# Critical pairs at a loop object and degree-`i` crowns

## Scope

Fix `i≥1`, `P=ray(A)` mild with the AR degree; notation of the
[cut formula note](2026-08-30-085653-cut-formula-coupling-graph-and-extremality-correction.md).
This note settles what the (Z) subsystem needs at one loop object, corrects
an over-claim of the live-cuts note, and states the organizing principle
that the campaign now pursues: Theorem H is Roiter's theorem for
*degree-`i` zigzags*, whose closed walks (crowns) are excluded by finite
type except for folds, where the loop arrow carries multiplicity two.

## Result

1. **Critical pairs of length two form a matching (proved).**  Let `y`
   be an `i`-loop object with `d_y=i`, `γ=γ_y` (a ray, possibly
   composite), `α:x→y` an arrow and `β,β':y→z,z'` arrows with
   `αβ=0=αβ'` and `αγβ≠0≠αγβ'`.  Then `β=β'`.  Dually for a common last
   arrow.  So at `y` every `F`-arrow lies in at most one critical pair
   `(α,β)` with `β∈L`, and every `L`-arrow in at most one.
2. **Retraction of the live-cuts note, item 4.**  For suffix *rays*
   `s,s'` of length `≥2` the tree tests `s=γh`, `s'=sh` are *not*
   excluded: `s=γh` only says `(αγ,h)` is another critical pair, and
   monotonicity of the ray product fails exactly at zero pairs
   (Prop. 2.2(3) needs `αβ≠0`).  The length-free statement is unproved and
   is not needed: a long critical path `αβ''⋯δ` has top object the last
   interior loop object, where its fresh unknowns are the interior
   `B`-arrow before it and the last arrow `δ∈L`; item 1 applied there
   (to the pair `([prefix],δ)` with the tree at that object) gives the
   matching property for the *out*-potential `c_δ`, which is what the
   local system uses.
3. **Cheap degree bound at a loop arrow (proved).**  If `γ_y` is an
   ordinary arrow then `y` has at most one further incoming arrow or at
   most one further outgoing arrow.  (Separated graph of the radical-
   square-zero quotient of the corner on `y` and four neighbours contains
   `D̃_5`.)  Hence with a loop arrow the local system at `y` has at most
   three non-loop arrows, and the four-cycle
   `α–T–α'–Z–β'–S–β–Z–α` cannot occur.  When `γ_y=ab` is composite the
   bound fails and the four-cycle is instead attacked at the middle
   object of the loop by the `D̃_4` occurrence with the four rays
   `αa,α'a,bβ,bβ'` (open: the factorization tests there).
4. **Organizing principle: degree-`i` zigzags.**  Build the graph `G_i`
   whose vertices are the arrow unknowns and whose edges are: `T` (two
   arrows of type `F∪B` ending at one loop object `z`, joined by an
   essential contour over their meet with value `(meet)g_z`), `S`
   (dually, `L∪B` at a source), `Z` (a critical pair or the two end
   arrows of a critical path), and bridge links.  A cocycle's right-hand
   sides are consistent along every closed walk that comes from a cocycle
   identity.  **Theorem H is equivalent to: every closed walk in `G_i`
   has nonzero total weight or is a cocycle identity**, where the weight
   counts a loop arrow used `n` times on a side as `n`.  In degree zero
   this is Roiter's theorem, whose only closed walks are excluded crowns.
   The fold `α–Z–β–S–γ–T–α` is a closed walk of weight `2` and is the
   unique allowed kind in characteristic zero; the campaign's remaining
   work is (a) a uniform exclusion of the other closed walks by
   Euclidean occurrences (the analogue of the parent's Prop. 5.2), and
   (b) a Roiter-type induction that reduces Theorem H to (a) and the
   fold weight, with the corrected extremality of the cut formula note.
5. **Status of the exclusion list.**  Proved cheaply: at most three
   arrows; item 3; item 1.  Available from the parent with Tits-form
   sources: no extendable crown (Prop. 5.2), fold order two and bridge
   exponent one (Prop. 6.2 Steps 1--3).  Not yet proved cheaply: the
   closed walks through several loop objects (bridge chains) and the
   composite-loop four-cycle.

## Evidence

**1.**  This is the parent's Prop. 4.4, first-arrow case, with the corner
parameter `γ` as a ray.  Occurrence: the tree `y_1←u→z_1`, `u→d`,
`d→y_2`, `d→z_2` with `u,d↦y`, `t↦γ`, `b,b'↦β`, `c,c'↦β'`; its
source is the hereditary `D̃_5` tree, representation-infinite by Lemma
3.1 (`q(1,1,2,2,1,1)=0`), and `γβ,γβ'` are nonzero because `αγβ≠0`.
Tests of Lemma 3.4 at the common source `u` (`t,b,c`) and `d` (`b',c'`):
`β=γh`, `β'=γh`, `β'=βh`, `β=β'h` are excluded by irreducibility;
`γβ=βh`, `γβ'=β'h` because multiplying by `α` gives `αγβ=αβh=0`;
`γβ=β'h`, `γβ'=βh` likewise.  No two arrows share a target.  Corollary
`occurrence-transfer` contradicts finite type unless `β=β'`.

**2.**  Direct: the ideal `(γ)` of `R_y` is not the kernel of
`r↦αrh`, and Prop. 2.2(3) is stated for nonzero `αβ`.

**3.**  The corner on `{y,x,x',z,z'}` modulo its radical square has
`γ` as an arrow (an irreducible ray is not in `rad^2`), and its separated
graph has `y^-` adjacent to `x^+,x'^+,y^+` and `y^+` to `y^-,z^-,z'^-`,
six distinct vertices forming `D̃_5`; radical-square-zero reduction
(ARS X.2) and the Tits form give infinite type.

**4.**  Cut formula and the fold computation; consistency along
cocycle-identity walks is the syzygy duality of the linear-system note.
The four-cycle identity `T(αβ)−T(α'β')=T(v)−T(v')+T(w)−T(w')` holds
when the insertions `vγw` etc. are nonzero and fails otherwise, which is
why closed walks must be excluded rather than shown consistent.

**5.**  As stated.

## Canonical implications

Ledger stratum 1 is closed in the form of item 1 (length-two matching);
the length-free claim is withdrawn.  Stratum 2 is restated as items 4(a)
and 4(b).
