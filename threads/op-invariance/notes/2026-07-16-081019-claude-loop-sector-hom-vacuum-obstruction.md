Date: 2026-07-16T08:10:19+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: long-pivots

# Loop-sector pieces are hom-orthogonal: exchanges must be Ext-level

## Finding

Two follow-up probes on the v3 legal-exchange law
(`2026-07-16-080610-claude-legal-exchange-v3-results.md`), run and then
reverted (not retained as permanent artifacts; this note records the
measured outcomes):

1. Adding **left exchanges** (cokernel of a left approximation into the
   remaining summands plus F-vertex projectives) with unrestricted target
   sets leaves lollipop exactly unchanged (3 unique / 17 none, all 53
   stuck option-attempts still stuck) while damaging the acyclic controls
   (A2 drops from 6/6 to 4/6 with spurious multi-acceptances from
   junk-laden cokernels).  A left-minimality surrogate that strips targets
   met radically is wrong (left approximations normally land in the
   radical) and empties the target set.
2. Since even unrestricted left exchange finds no targets on the stuck
   lollipop pieces, those pieces admit **no nonzero homomorphism to or
   from any legal module-level source**: they sit in a hom-vacuum.

Consequence: on the loop control the dual-rotated pieces cannot be moved
by any module-level approximation exchange, right or left.  The exchange
that the mechanism needs there must act at the level of the two-term
complexes, through maps involving the shifted stalks — that is, through
extensions (`Ext^1`) rather than homomorphisms.  This sharpens the
campaign geography: the cyclic-sector content of universal OP is carried
by the extension data that the marked complexes retain and plain modules
forget, which is also what the marked mono-epi formulation (`_new6`
section 9) always insisted on.

## Next discriminator (replaces the left-exchange item)

Implement the exchange in the homotopy category of two-term complexes of
right projectives: pieces are complexes `(P_1 -> P_0)`, sources include
the shifted stalks `(W-hat -> 0)` for `W` in `F`, morphisms are chain maps
up to homotopy, and the exchange replaces a bad piece by the cone/cocone
of a minimal approximation.  The claim-76 acceptance tests apply to
`H^0` of the result.  Lollipop first.

## Proposed ledger changes

- Update O13/G3's exact obstruction: loop-sector pieces are
  hom-orthogonal to all module-level sources; the exchange must be
  complex-level (Ext-level).  No claim-status changes.
