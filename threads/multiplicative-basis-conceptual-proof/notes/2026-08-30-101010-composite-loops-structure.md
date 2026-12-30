Date: 2026-08-30T10:10:10+09:00
Agent: Claude
Type: theory

# Composite loops: rotation cycles, subordination, and the remaining check

## Scope

Continues the [arrow-loop theorem](notes/2026-08-30-100637-theorem-h-when-all-loops-are-arrows.md).
`y` has a composite corner parameter ray `γ_y=pq`, `p:y→z`, `q:z→y`
full generators (parent Prop. 6.2 Step 6 setup), `ε_z` the corner
parameter ray of `z`.

## Result

1. **Rotation (proved).**  Either `qp=0`, or `qp=ε_z^m` with `m≥1` and
   `d_y=deg p+deg q=m d_z`; `m≥2` if `ε_z` is an arrow.  Iterating
   along `p` gives a sequence of loop objects with non-increasing
   degree; it ends at a dead rotation, at an arrow-loop object
   (`m≥2`, "subordinate" composite loop), or closes into a *rotation
   cycle* of composite loops of one degree (`m=1` throughout), the
   rotated loops being `a_{j+1}⋯a_ka_1⋯a_j` for the cycle arrows `a_j`.
2. **Types at a composite loop (proved).**  `F`-arrows `α` into `y`
   have `αp≠0`; `L`-arrows `β` have `qβ≠0`.  The cycle arrows are
   `B`-arrows exactly when their deepening is nonzero (the bridge
   identity is the rotation identity, not a contour).  A `B`-arrow into
   `y` from outside the rotation structure would be an essential bridge
   with a composite endpoint parameter, excluded by Prop. 6.3(2).
3. **Dead rotation, arrow factors (proved).**  If `qp=0` and `p,q` are
   arrows, then `γ_y^2=0`, the two loop arrows carry no unknown, no
   valued contour has an end cut at `y` (Lemma 6.1(1) would need the
   terminal arrow `q` and then the value `ωpq=v'qpq=0`), so `y` is an
   isolated block whose equations are the critical pairs; these form a
   forest (matching lemma with `t=pq`; a four-cycle gives the `D̃_4`
   star at `z` with rays `αp,α'p,qβ,qβ'` and all four products nonzero).
   Hence independent.
4. **Rotation cycles (open, structure fixed).**  Gauge on the cycle
   arrows has the single invariant `C=Σ_jc_{a_j}`.  Valued end-cut
   contours at a cycle object have a cycle arrow as terminal (initial)
   arrow (Lemma 6.1(1)); example: `(α'q,α_1α_2)` over the full ray
   `G` with equation `c_{α'}+c_q−c_{α_2}=m`, coupling potentials at
   `z` and `y` through `c_q`.  Critical paths may run once around the
   cycle (`αγ_yβ=0`, `αγ_y^2β≠0`), contributing `c_α+C+c_β`.  There is
   no fold, so no equation with coefficient two; the remaining task is
   to show that closed coupling walks around a rotation cycle are
   excluded by occurrences or are cocycle identities.  The parent's Step
   6 argument (relative quiver on `y,z` with `p,q` and at most one
   additional arrow; T18) is the model for the exclusion.

## Evidence

**1.**  `qp∈P(z,z)=\{ε_z^j\}`; degrees additive.  **2.**  `αγ_y^a≠0`
forces `αp≠0`; the type definitions.  **3.**  `pqpq=0`; `ap`, `qb`
are zero-deepened; the `D̃_4` tests reduce by cancellation of `p` or
`q` to `α=hα'`, `β=β'h`.  **4.**  Direct computation with the cut
formula on the example.

## Canonical implications

The remaining open case for Theorem H is the rotation cycle of composite
loops; subordinate composite loops (`m≥2`) still need the check that
their insertions are insertions at the arrow-loop object `z` of `ε_z^{am}`.
