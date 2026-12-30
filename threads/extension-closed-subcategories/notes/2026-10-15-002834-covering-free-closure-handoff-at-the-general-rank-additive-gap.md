# Covering-free local closure: handoff at the general rank-additive gap

Date: 2026-10-15T00:28:34+09:00
Agent: OpenAI coding agent
Status: unresolved proof-replacement goal; the linked partial theorems are proved/agent

## Target and outcome

The confirmed target is a covering-free proof, for every representation-finite
string algebra over every field, that an additive summand-closed string support
is extension-closed exactly when it is closed under admissible arrow joins and
both middles of admissible overlaps. Original monomial relations, repeated
arrows, all overlap occurrences, both extension orientations, and nonzero
trivial-string pieces must all be retained. Iteration must compute extension-
and-summand closure.

This attempt has **not completed that target**. The existing theorem and its
covering-based proof retain their previous status. The missing covering-free
implication has recurred through the successive general-endpoint attacks below.
The current attack returns with that precise obstruction; this does not park
the thread, change owner direction, or prohibit a later different approach.

## Established partial package

1. [Rank-additive reduction](2026-10-14-231005-covering-free-reduction-to-rank-additive-extensions.md):
   C is extension-closed if and only if it is closed under arrow-rank-additive
   extensions and its strings are arrow-join closed. The proof inserts each
   arrow image as an intermediate vector space, yielding another finite-type
   string algebra B. This is not a cover and does not unwind cycles. The image
   functor identifies rank-additive sequences with ordinary exact sequences in
   an extension-closed subcategory of mod B. Separating weights there, followed
   by cut minimization, give the result without assuming C was already closed.

2. [Rank-additive simple-endpoint theorem](2026-10-14-233440-rank-additive-simple-endpoints-by-two-overlaps.md):
   if one indecomposable endpoint is an ordinary vertex simple, at most two
   overlaps produce the middle. The proof identifies the extension parameters
   with the dual of the intersection of the two incoming-arrow images. Finite
   type allows at most two relevant valleys. A mixed two-parameter class is an
   explicit amalgamation, normalized by pointed graph-map shears.

3. [Full simple-endpoint theorem](2026-10-14-235013-all-simple-endpoint-extensions-by-two-local-moves.md):
   every binary extension with an ordinary vertex-simple endpoint uses at most
   two local moves. For a rank-increasing extension, either the desired middle
   is an arrow join, or one overlap supplies a literal cut and one arrow join
   recovers it. No restriction on total arrow multiplicity is imposed.

4. Section 6 of the rank-additive simple-endpoint note transfers ordinary binary
   detection through the image-insertion functor. Consequently the remaining
   rank-additive closure test needs only indecomposable endpoints. Its middle
   has exactly two string summands, by c(X)=dim X-sum_a rank X(a).

These are constructing-agent proofs, not owner-checked or independently audited.
They use no computational evidence and do not settle the full target.

## Exact remaining implication

Let S be closed under all admissible arrow joins and overlap middles. Given

    0 → M(x) → M(e)⊕M(f) → M(y) → 0

which is arrow-rank-additive, with arbitrary indecomposable strings x,y,e,f,
prove that x,y in S implies e,f in S.

The unresolved cases have two general string endpoints. It is not legitimate
to reduce them by ordinary composition-factor induction: ordinary vertex-simple
factors of a selected string need not be selected.

A sufficient but stronger route would find an admissible overlap of x,y whose
crossed pair still realizes M(e)⊕M(f) as a rank-additive extension middle, and
then prove a strictly decreasing measure. Neither the existence nor the
termination argument has been established generally. This stronger pivot
statement is not an additional completion requirement.

Alternatively, it suffices to construct a nonnegative function b on strings,
zero exactly on S and positive outside S, satisfying every overlap inequality.
Cut minimization then gives full exact subadditivity with the same zero set.
The necessary general separating-weight theorem cannot simply be invoked for
S: it assumes the very extension closure at issue. Without a construction of b,
this is a sufficient reformulation, not a resolution.

## What was attempted and what was not proved

- The pointed amalgamation/shear argument was extended successfully from the
  rank-additive vertex-simple case to all vertex-simple-endpoint extensions.
  No compatible extension of that argument to arbitrary longer endpoints was
  obtained. In particular, attaching a removed endpoint segment along a chain
  of overlaps requires control of the lifted extension, not just its quotient.
- A direct cochain description was developed: arrow-rank additivity restricts
  off-diagonal entries; matching coefficient paths organize the splitting
  changes; gauging internal entries leaves boundary parameters. Monomial
  relations should identify boundary parameters within individual matching
  components. The complete boundary argument has not been promoted as a proof.
  Even an overlap basis obtained this way would not settle linear combinations.
- Explicit canonical overlap sequences were constructed in QPA as diagnostics
  of possible pivots. These were used to distinguish choices, not as proof of
  a universal pivot theorem. Arbitrary coordinate order has not been justified.
  No finite test is promoted here as a certified census or counterexample.
- AR rectangles and closed sectional paths were considered as an alternative.
  The recorded Zwara extension-order theorem has an extra no-sectional-cycle
  hypothesis, which finite string type alone does not supply. Cancellation of
  auxiliary terms in a degeneration argument does not by itself preserve a
  locally closed selected support. No replacement for that step was found.

The repeated gap is thus an actual local-to-global proof step, not a missing
finite computation or an unperformed repository check. Further routine probes
on the same configurations have diminishing value without a new structural
argument for this step.

## Dependency guard

Crawley-Boevey's *Maps between Representations of Zero-Relation Algebras*,
J. Algebra 126 (1989), 259–263, explicitly uses coverings in its proof of the
Hom basis. That proof is not a covering-free input. The pointed graph maps in
the established partial notes are constructed directly, so their arguments do
not depend on it. A general string Hom basis, if needed later, can instead be
proved directly from the equality/zero coefficient equations of partial-
permutation arrow matrices; that does not supply the missing extension pivot.

The older local closure theorem, its covering proof, the elementary K0 result,
and input-simple-family recognition are not admitted as circular shortcuts.
No claim that degeneration order equals extension order is made.

## Working records and continuation

The disposable route notes and diagnostics are under
`.research-scratch/extension-closed-subcategories/2026-10-14-covering-free-closure/`:
`HANDOFF.md`, `INGREDIENTS.md`, `RANKZERO-COCHAINS.md`, `rankzero_probe.py`,
`canonical_pivot_probe.py`, and their JSONL outputs. The handoff records exact
probe commands/scopes and the distinction between QPA coordinates and canonical
overlap classes. These are not permanent proof evidence.

No `data/` files were produced. All established durable results are committed.
A resumed attack should target the general rank-additive implication above,
not re-prove the simple-endpoint cases or silently strengthen the required goal
to a fixed-endpoint chain or a monoid presentation.
