Date: 2026-08-30T09:35:44+09:00
Agent: Claude
Type: theory

# The local system at a loop-arrow object, and the bridge-chain reduction

## Scope

Fix `i≥1`, `P=ray(A)` mild with the AR degree; notation of the
[cut formula](2026-08-30-085653-cut-formula-coupling-graph-and-extremality-correction.md)
and [degree-`i` crowns](2026-08-30-091954-critical-pairs-and-degree-i-crowns.md)
notes.  Inputs taken from the parent as proved (their sources are
hereditary trees with Tits null vectors): Lemma 6.1 (endpoint factor),
Prop. 6.2 Steps 1--4 (fold order two, `δβ=0`, `r^3≠0=r^4`; bridge
exponent one, connecting arrow, `P(y,x)=0`), Prop. 6.3(1) (fold supports
disjoint), Prop. 6.3(3) (bridge graph is a disjoint union of paths with at
most one fold base each).  Own inputs: the matching lemma and the
loop-arrow degree bound.

## Result

1. **Contours whose value is inserted at an end cut at a loop-arrow
   object are folds or elementary bridges (proved from Lemma 6.1 and
   Prop. 6.2 Step 4).**  Scope: target type at `y` (value `ωg_y`) or
   source type; contours whose only live cut at `y` is internal are
   treated in item 6.
   Let `y` have an ordinary loop `γ`, and let `(v,w)` be an essential
   contour over `ω` whose value is `ωg_y` (target type at `y`).  Lemma
   6.1 gives: `γ` factors through a terminal arrow, which for an arrow
   `γ` means the terminal arrow is `γ` itself and the contour is a fold;
   or `ω` is bitransit with `σω=ωγ`, `σ` the loop at the source.  In the
   second case `(σw,wγ)` is a bridge comparison; if essential its
   connecting ray has no internal object (T17), so `w` is one arrow and
   `ω` is irreducible, contradicting a second side; if not essential it
   is interlaced through a live internal cut, and iterating shows that
   both sides are paths of bridge arrows.  Hence a target-type contour at
   `y` whose terminal arrows are not both bridge arrows is a fold.
   Dually at a source.
2. **Local system at `y` without bridges (proved independent).**
   Unknowns: `c_γ`, in-potentials of the `F`-arrows (at most two),
   out-potentials of the `L`-arrows (at most two), not both two.
   Equations: critical paths `αγ^mβ` (`c_α+mc_γ+c_β=−M`), at most one
   fold `γ^2∼βhδ` (`2c_γ−c_β−c_δ=m_F`, with `m=0` for the fold pair
   since `δγ^2β=δβhδβ=0`), and nothing else by item 1 *provided no
   diamond-type contour has a live internal cut at `y`* (item 6).  The critical
   edges form a forest on the `F`/`L` vertices (a four-cycle needs two
   `F` and two `L` arrows; the matching lemma gives distinct `m` for
   edges with a common endpoint), and a cycle through the fold edge is
   the two-cycle `Z(δ,β,0)`, `F`, whose alternating sum is `2c_γ`.  So
   the equations are linearly independent when `2∈k^×`.
3. **Bridge chains: gauge reduction (proved).**  Along a bridge path
   `x_0→x_1→⋯→x_k` (loops `γ_j`, bridge arrows `g_j`), the inner
   derivations `λ_j` act on the bridge unknowns by `c_{g_j}↦c_{g_j}+λ_{j-1}−λ_j`,
   transitively on `k^k`; so the system is solvable iff it is solvable
   with all `c_{g_j}=0`.  The elementary bridge contours give
   `c_{γ_{j-1}}−c_{γ_j}=m_j`, determining all loop unknowns from
   `c_{γ_0}`; by Prop. 6.3(3) at most one fold sits on the chain and its
   cycle avoids the chain (its cycle vertices have no loops), so the fold
   equation `2c_{γ_f}−c_β−c_δ` and the bridge equations are independent.
4. **What remains (open).**  Critical paths spanning several chain
   objects, `α g_{a+1}⋯g_b β`, give equations `c_α+c_β+Σ m_jc_{γ_j}=−M`
   with `α∈F` at `x_a`, `β∈L` at `x_b`.  Their incidence graph on the
   `F`/`L` arrows of the chain may contain a four-cycle
   `(α,β),(α',β),(α',β'),(α,β')` with `α,α',β,β'` at four different
   chain objects; the alternating sum of the four equations then has only
   loop terms, and if those cancel the right-hand sides must satisfy a
   condition that no cocycle identity supplies.  Such a configuration
   must be representation-infinite; a tree occurrence for it is not yet
   written.  The matching lemma covers only a common prefix *ray* with
   arrow suffixes, which does not apply when the suffixes run through
   further bridges.
5. **Composite loops (open).**  When `γ_y=ab` is not an arrow, the
   degree bound of the crowns note fails, Lemma 6.1's first alternative
   (`γ` through a terminal arrow) becomes possible for contours that are
   not folds, and items 1--2 need a separate analysis.

6. **Internal live cuts (open; corrects the first version of this
   note).**  A diamond-type contour `(v,w)` (Prop. 6.2(3)) may pass
   through `y` with `v=v'v''`, `v'g_yv''≠0`, while both end cuts are
   dead.  Its equation reads `c_α+[β∈L]c_β+(terms of w)=m` with `α` the
   last arrow of `v'` and `β` the first of `v''`; here `αβ≠0`, so this is
   a *stable insertion*, not a critical pair, and the matching lemma does
   not apply.  If `(α,β)` also has a critical path `αγ^mβ` then `m≥2`
   and the two equations differ in the `c_γ` coefficient.  A complete
   treatment needs: which diamond-type contours pass through a loop
   object with a live cut (the parent's Prop. 6.2(3)--(4) and Lemma
   `repeated-vertex` are the inputs), and the resulting cycle check in
   the local system.  Item 2 is proved only when no such contour exists.

## Evidence

**1.**  Lemma 6.1 as stated (alternatives (1), (2)); Prop. 6.2 Step 4
for T17 and the interlacing iteration; irreducibility of an arrow
excludes `γ=hα` with `h` nonidentity.

**2.**  Cut formula: the fold side `γγ` contributes `2c_γ` (cuts `1,2`),
the cycle side `βhδ` contributes `c_β` at cut `0` (`β∈L` since `h`'s
objects have no loop) and `c_δ` at the last cut.  The matching lemma
with prefix ray `αγ^m` and suffix ray `γ^mβ`; the degree bound from the
separated graph.  Determinant check for `(2,1)`: rows `Z(α_1,β,m_1)`,
`Z(α_2,β,m_2)`, `F(α_1,β)` have `Z_1+F=(m_1+2)e_γ` with `m_1=0`.

**3.**  Inner derivations from the cut formula note; the bridge contour
`(sg,gt)` has `T(sg)=c_s+c_g`, `T(gt)=c_g+c_t`.

**4--5.**  As stated.

## Canonical implications

Ledger: item (a) of the plan is proved for loop-arrow objects without
bridges and reduced along bridge chains to the critical four-cycle of
item 4; composite loops remain open.
