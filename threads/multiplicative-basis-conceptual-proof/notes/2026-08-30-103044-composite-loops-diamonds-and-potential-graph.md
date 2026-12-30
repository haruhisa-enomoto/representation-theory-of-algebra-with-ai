Date: 2026-08-30T10:30:44+09:00
Agent: Claude
Type: theory

# Composite loops: Prop. 4.3, diamonds, and the potential graph

## Scope

Continues the
[composite-loop structure note](2026-08-30-101010-composite-loops-structure.md).
`P` mild, `2∈k^×`, degree `i`, unknowns `c_α` for arrows with `α⟨i⟩≠0`,
types `F`, `L`, `B` as in the
[crowns note](2026-08-30-091954-critical-pairs-and-degree-i-crowns.md).
A *rotation structure* `S` is a connected set of composite-loop objects of
one degree `d` together with the arrows of their loop paths (all of type
`B` when both ends are loop objects).  This note reduces the degree-`i`
system at `S` to one linear-independence statement about diamonds.  It
corrects the diamond equation written in the structure note.

## Result

1. **Critical paths have length two (parent Prop. 4.3).**  An `i`-critical
   path `α_1⋯α_n` (`n≥3`, all cuts live, insertion `μ≠0`) is a critical
   singular path in the parent's sense in every algebra with ray category
   `P`: replacing the representative `a_1` by `a_1+εa_1g_{x_1}` makes the
   value `ε·(representative of μ)+(old value)`, nonzero for generic `ε`,
   and both end deletions are stable.  Parent Prop. 4.3 (sources T03, a
   hereditary tree, and T04, an orbit-dimension count in the text) gives
   `n=2`.  So the only critical equations are critical pairs `c_α+c_β=−M`
   at one object; there are no critical paths with bridge or rotation
   interior.  (To verify in the write-up: the proof of Prop. 4.3 uses only
   the ray structure, controls, and finite type of `A`.)
2. **Valued contours at composite-loop objects are diamonds.**  By the
   live-end lemma and parent Prop. 6.2(3), 6.4, 7.1(1)--(2), a valued
   essential contour at a composite-loop object is
   `(ab,gd)` with `t⇄y` (`a,κ`), `y⇄x` (`b,λ`), `bλ=κa`, `λκ=0`,
   `g:t→z`, `d:z→x`, and no other arrow on `{t,y,z,x}`.  Consequences:
   `γ_t^2=aκaκ=abλκ=0`, `γ_y^2=bλbλ=bλκa=0`, `γ_x^2=λbλb=λκab=0`.
   So at a diamond `i=d` (`a=1`), no full-turn insertion is nonzero, and
   all four positions of the contour are live (`g_t·ab=ab·g_x`).  The
   equation is

   `c_a+c_b−c_g−c_d=M(gd)−M(ab)`,

   with `a,b` of type `B`, `g` of type `L` (or `B` if `z` is a loop object
   of degree `d`), `d` of type `F` (or `B`).  The structure note omitted
   `c_g`; the corrected form is gauge invariant.
3. **Loop contours.**  If a composite loop `γ_y` has two paths `p,p'`
   (`bλ=κa` above), the contour `(p,p')` is valued iff `γ_y^2≠0`, with the
   pure-`B` equation `Σ_{p}c−Σ_{p'}c=M(p')−M(p)`.  Several paths of one
   loop give equations that are consistent by construction (they are
   differences of the path totals `T(p)`).  In a diamond structure
   `γ^2=0`, so loop contours are unvalued there.
4. **The block at `S` and the potential graph.**  Unknowns: potentials
   (`F`/`L` arrows at objects of `S`; an object on two rotation `2`-cycles
   has at most one of each) and `B`-unknowns of the cycle arrows (inner
   derivations act by `λ_s−λ_t`; the invariants are the sums around
   oriented cycles).  Equations: critical pairs (E1, a matching by the
   matching lemma), diamonds (E3), loop contours (E5, only where
   `γ^2≠0`).  E1 and E3 are `c_F+c_L=(B-form)+const`, so the potential
   graph (vertices the potentials, edges E1 and E3) is bipartite with
   sum-type edges.  A linear dependency among the equations is an element
   of the cycle space of the potential graph, plus pure-`B` equations, whose
   total `B`-form vanishes.  Since the E1 edges form a matching, a cycle
   space element is determined by its diamond coefficients.  Hence:

   **the block is solvable for every right-hand side iff the `B`-forms of
   the diamonds and loop contours are linearly independent**
   ("diamond independence").

   Sufficient: every diamond has a private `B`-arrow (parent Prop. 7.1(3)
   proves this with the finite certificate F01).  The linear approach needs
   less: an odd ring of diamonds `v_j=e_j+e_{j+1}` (cyclic, `n` odd) has
   determinant `2`, hence is independent when `2∈k^×`; only even rings and
   other exact cancellations must be excluded by finite type.
5. **Remaining strata for composite loops.**
   (a) Diamond independence without F01: classify how two diamonds share a
   `B`-arrow (`a` or `b` as first or second arc arrow of the other; `g` or
   `d` shared) and exclude even rings and other cancellations.
   (b) Rotation structures with `γ^2≠0`: no diamonds (item 2), so only E1
   (matching, independent) and E5 (loop contours); need: the adjacency
   graph of oriented cycles through loop contours has no cycle with a
   non-identity consistency condition.
   (c) Subordinate loops `qp=ε_z^m`, `m≥2`.
   (d) Diamonds with `g` or `d` of type `B` (pure-`B` diamond equations).
6. **Exclusion means representation-infiniteness of the configuration.**
   A dependency whose consistency condition is not a cocycle identity is
   realized by a single-socle deformation of `kP` (change one product
   `b_rb_s` to a multiple of the socle `b_μ`; this is associative because
   `b_μ` is killed by every nonidentity ray on the relevant side).  So the
   configuration must be excluded by an occurrence into `mod A` for every
   algebra `A` with ray category `P`, possibly using the deformed product
   as in parent T02.

## Evidence

**1.**  In `A` with `ray(A)=P` pick representatives `a_j∈α_j`.  The path
value `a_1⋯a_n` lies in the span of the rays below `[α_1⋯α_n]=0`, i.e. in
the socle terms; the perturbed value is `a_1⋯a_n+ε·a_1g a_2⋯a_n`, and
`a_1ga_2⋯a_n` represents the nonzero ray `μ`.  Criticality: the end
deletions are the stable paths `α_2⋯α_n`, `α_1⋯α_{n−1}` (live cuts need
nonzero prefix and suffix rays).

**2.**  Live-end lemma: a valued contour is of source or target type, so its
ray `G` is full with `g_t G≠0` or `G g_x≠0`.  Parent Lemma 6.1 and Prop.
6.2 Step 7 put an essential valued contour with nonsimple side into fold
or bridge form, both excluded for composite parameters (Prop. 6.2 Step 6,
Prop. 6.3(2)); the simple case is Prop. 6.2(3), then Prop. 6.4 and 7.1.
Liveness of the `gd` positions: `g⟨i⟩d=g_tgd=g_tG≠0` and
`gd⟨i⟩=Gg_x≠0`; `g_tG=abλb·(…)`: `g_t ab = aκab = a(κa)b = abλb = Gg_x`.
Gauge check: `(λ_t−λ_y)+(λ_y−λ_x)−λ_t+λ_x=0`.

**3.**  Both sides of a loop contour are closed paths at `y`; the
insertion is `γ_y^{a+1}`.

**4.**  Coefficients: E1 is `c_d+c_β`, E3 is `c_g+c_d−(c_a+c_b)`; a
combination `Σλ_eL_e` cancels the potentials iff `λ` is in the cycle
space of the bipartite graph with the alternating signs; the residual is
`Σ±λ_D(c_{a_D}+c_{b_D})`.  Two diamonds with the same pair of terminal
arrows have the same ray (meet, parent Lemma 8.1--8.2) and lie in one
interlacing class, so each pair `(g,d)` gives at most one E3 edge.
Odd ring determinant: the circulant `I+S` on `k^n` has determinant
`1−(−1)^n`.

**5(b).**  Prop. 6.4 needs only a valued simple contour `G=ab=gd` with
full sides, so a diamond at any object forces `λκ=0` and `γ^2=0` at its
three loop objects.

**6.**  For `A'=kP` with `b_rb_s:=b_{rs}+m·b_μ` (one zero pair `(r,s)`,
`μ=rγs`): associativity of `(ub_r)b_s=u(b_rb_s)` holds because `ub_μ=0`
whenever `[ur]s`'s insertion is zero, and otherwise `([ur],s)` is another
pair of the same `K`-cocycle; the cocycle condition is exactly this.

## Canonical implications

Ledger item 2 is replaced by the four strata of item 5.  Prop. 4.3 (T03,
T04) joins the kept exclusions.  The diamond equation in the structure note
is superseded by item 2.
