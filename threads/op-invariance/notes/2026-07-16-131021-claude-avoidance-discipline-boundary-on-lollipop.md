Date: 2026-07-16T13:10:21+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The avoidance discipline's boundary: lollipop's kept-defect vertices

## Full structure of lollipop's chirality (measured)

QPA indices (dims `[2,3,1,4,1,2,3]`): `0=[1,1], 1=P2=[0,3], 2=S1=[1,0],
3=[1,3], 4=S2=[0,1], 5=[0,2], 6=[1,2]`; projectives `{0,1}`, injectives
`{2,3}`; `tau: 4->0, 2->1, 6->4, 3->5, 5->6`.  The nine members of
`Q - S` and of `S - Q` with violations and defect supports are recorded
in the session probes; levels match `1,1,3,2,2`.

Key findings against the swap-avoid law of
`2026-07-16-130731-...md`:

1. Every LEVEL-FORCED pairing on lollipop is a mutual violation swap
   (e.g. `{2,4,6} -> {0,4,5}` with `X = {2,6}` and `V = {0,5}` exactly
   reciprocal) — the swap SHAPE is correct even on the loop control; the
   earlier "none" verdicts were caused by the avoidance filter.
2. The STRONG avoidance (partner disjoint from the full defect support)
   wrongly rejects true lollipop partners exactly when a KEPT element
   (in `E cap F`) lies in the defect support (the vertex `4 = S2`, the
   loop socle, in both failing cases), while the same strong discipline
   is REQUIRED on inward A3 (it alone resolves the two 3-by-3 ambiguity
   blocks, and there the true partner must EXCLUDE the kept defect vertex
   `S1`).
3. Weakening avoidance to the swapped parts only (`V cap covdef(E) =
   empty`, `X cap contradef(F) = empty`) fixes lollipop's forced cases
   but reopens A3's ambiguity blocks: the correct selection is therefore
   NOT a support-disjointness rule at all — it depends on finer data at
   the kept-defect vertices (multiplicity or ladder position), exactly
   where the invertible-pair layer bookkeeping ([I3] section 6)
   distinguishes the cases that support-level data cannot.

## Consequence

The single-stage law's exchange datum (mutual violation swap) is now
validated on both tree and loop controls; the selection datum must be
derived from the transport's layer structure, not from support
disjointness.  Next construction: compute the radical-layer positions of
the defect tops (which `J`-layer of `Omega^2` carries each defect vertex)
and test selection by LAYER compatibility on both A3 (must reproduce the
3-by-3 resolution) and lollipop (must accept the kept-defect partners).

## Proposed ledger changes

- Amend the O14 record: swap-avoid is complete on inward A3 but its
  avoidance half is not the general selection rule (lollipop boundary as
  above); the layer-position selection is the open refinement.
