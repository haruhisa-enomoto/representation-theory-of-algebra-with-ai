Date: 2026-08-30T10:06:37+09:00
Agent: Claude
Type: theory

# Theorem H when every loop of `P` is an ordinary arrow

## Scope

`A` basic representation-finite over algebraically closed `k`, `2∈k^×`,
`P=ray(A)` with the AR degree, all proper quotients standard (outer
induction), so `P` is mild.  Inputs from the parent, all with hereditary
tree or separated-graph sources: Lemmas 4.1--4.2, Lemma 6.1, Prop. 6.2
Steps 1--7, Prop. 6.3(1)--(3).  Own inputs: the notes of this thread.

## Result

**Theorem H (arrow-loop case).**  Assume every corner parameter ray
`γ_y` of `P` is an ordinary arrow.  Then for every `i≥1`,
`H^2(C_i(P))=0`.

**Proof outline.**

1. *Unknowns and where they live.*  An arrow has a degree-`i` unknown
   only if it is `F` (target a loop object), `L` (source a loop object)
   or `B` (a loop arrow, or an elementary bridge arrow by Prop. 6.2
   Step 4 and Prop. 6.3(2), the bridge identity being trivial otherwise).
   Loop objects with their bridge arrows form the bridge graph, a
   disjoint union of directed paths (Prop. 6.3(3)); every unknown is
   attached to an object of exactly one path.
2. *Equations.*  By the live-end lemma every valued contour has a live
   end cut, so it is of source or target type at a loop object `y`.  By
   Lemma 6.1 and the type analysis (local-system note, item 1), such a
   contour is a fold based at `y` or the elementary bridge contour of a
   bridge arrow at `y`; the diamond-type contours of Prop. 6.2(3) carry no
   value (their ray is the full generator `G`, and a first target layer
   `Gρ` with `ρ` a loop arrow would make a side nonsimple or force two
   bridge paths between the same objects).  Critical paths run from an
   `F`-arrow at a path object to an `L`-arrow at a later object of the
   same path, through bridge arrows and loop powers.  Hence the system is
   the direct sum over bridge paths of the *path systems*.
3. *A path system is independent.*  Gauge the bridge unknowns to zero.
   The elementary bridge contours read `c_{γ_{j-1}}−c_{γ_j}=m_j`.  The
   critical equations `c_α+Σm_jc_{γ_j}+c_β=−M` form a forest on the `F`/`L`
   arrows: a four-cycle is excluded by the `D̃_4` occurrence (live-end
   note item 2), and two edges at one vertex have different partners by
   the matching lemma.  At most one fold lies on the path (Prop. 6.3(3)),
   with equation `2c_{γ_f}−c_β−c_δ=m_F`, `δβ=0` (Prop. 6.2 Step 3), and
   the fold pair's critical path has no loop power.  A linear relation
   among all equations restricts on the `F`/`L` coordinates to a cycle
   combination, hence to a multiple of `Z(δ,β,0)+F=2c_{γ_f}`, which the
   bridge equations (coefficient sum zero on the loop coordinates)
   cannot cancel.  So the equations are independent, and the system is
   solvable for every right-hand side, in particular for every cocycle.
   ∎

**Corollary.**  With the reformulation note, such `A` is standard:
`A≅kP`.

## What remains for the general case

Composite loops `γ_y=pq` with `p,q` full generators through an internal
object `z` (Prop. 6.2 Step 6 setup).  Facts: no fold has a composite
parameter (Step 6), no essential bridge has a composite endpoint parameter
(Prop. 6.3(2)), Lemma 6.1's second alternative is impossible at `y`, so
a valued end-cut contour at `y` has the last arrow of `q` (resp. first
arrow of `p`) as terminal (initial) arrow.  If the rotation `qp` is zero
and `p,q` are arrows, the loop arrows are inert and `y` is an isolated
block with a critical forest (matching lemma with `t=pq`; four-cycles
excluded by `D̃_4` at `z`).  If `qp≠0`, the objects `y,z` carry rotated
composite loops of one degree, the cycle arrows are `B`-type with the
gauge invariant `C=Σc`, and the open point is the monodromy of a closed
coupling walk around the cycle; there is no equation with coefficient
two, so the expected answer is that such walks are excluded or trivial.

## Evidence

Items 1--3 cite: cut formula note (types, gauge), live-end note (items
1--2), local-system note (items 1--3), degree-`i` crowns note (matching,
degree bound), and the parent results named in the scope.  The
diamond-type claim in item 2 uses Prop. 6.2 Step 7 ("the common ray is
the full ray `G`") together with Lemma 6.1 applied to `ω=G`.

## Canonical implications

The campaign's target is reduced to composite loops and the write-up.
