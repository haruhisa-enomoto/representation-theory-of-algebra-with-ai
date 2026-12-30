Date: 2026-08-29T22:57:53+09:00
Agent: Claude
Type: theory

# Live cuts, critical paths, and the local obstruction group

## Scope

Fix `i≥1`, `P=ray(A)` mild with the AR degree, notation of the
[combinatorial form](2026-08-29-221127-combinatorial-form-of-theorem-h.md)
and the [linear-system note](2026-08-29-221955-linear-system-and-monodromy-picture.md).
For an object `y` with `d_y | i` write `a_y=i/d_y` and `g_y=γ_y^{a_y}`
(a ray or `0`); `y` is an *`i`-loop object* if `g_y≠0`.  A *cut* `j` of a
path `p=α_1⋯α_n` is the object `y_j` between `α_j` and `α_{j+1}`
(`0≤j≤n`); it is *live* if `y_j` is an `i`-loop object and the path with
`g_{y_j}` inserted at cut `j` is nonzero.  This note records what is
proved about the shape of the degree-`i` system and where the parent's
local theory (Sections 4.2, 6, 7) is and is not needed.

## Result

1. **Live positions are exactly the positions next to a live cut.**  For
   an arrow `α_j` of `p`, the ray `α_j⟨i⟩` is `g_{y_{j-1}}α_j` or
   `α_jg_{y_j}` (degree separation), so replacing `α_j` by `α_j⟨i⟩` is the
   same path as inserting `g` at cut `j-1` or at cut `j`.  Hence the arrow
   unknown `c_α` enters `T(p)` once if cut `j-1` or cut `j` is live and
   not at all otherwise.
2. **Live cuts of a stable path are bridged.**  If cuts `j<j'` of a stable
   path are live, then with `w=α_{j+1}⋯α_{j'}` one has
   `g_{y_j}w=wg_{y_{j'}}≠0` (cancellation, parent Lemma
   `ray-cancellation`, both insertions being the ray `q⟨i⟩`).  For a
   target-type value ray `q⟨i⟩=qg_z` the last position of *every* path of
   ray `q` is live; dually for source type.
3. **`i`-critical paths.**  Call a minimal zero path with a live cut
   *`i`-critical*.  If cut `j` is live then every internal cut is live,
   every internal object `y_1,…,y_{n-1}` has `d=i` and `a=1`, every
   internal arrow is a bridge arrow `γ_{y_{j-1}}α_j=α_jγ_{y_j}`, the first
   arrow is controlled only by its target, the last only by its source, and
   the equation is `Σ_{j=1}^{n}c_{α_j}=−M(p)` with every position live.
   Two `i`-critical paths sharing an arrow use it in the same role (first,
   last, or internal).  The parent's Proposition 4.3 (`n=2`) is *not*
   needed for the linear system.
4. **Expected: `i`-critical paths with a common first arrow are
   interlaced** (analogue of parent Proposition 4.4 for arbitrary length).
   The proof is the parent's: the suffixes `s,s'` of `αs`, `αs'` and the
   corner parameter `t=γ_y` give the six-object tree occurrence
   `y_1←u→z_1, u→d, d→y_2, d→z_2` with `u,d↦y`, whose source is the
   hereditary `D̃_5` tree (representation-infinite by the Tits form,
   parent Lemma 3.1); the factorization tests are excluded by minimality
   of the zero paths and by `αγ s≠0`.  Under 4, each first arrow lies in
   one interlacing class of `i`-critical paths, so the (Z) subsystem alone
   is solvable by assigning the first arrows.  Status: proof sketched, not
   yet written out; it needs the parent's transfer lemmas 3.2--3.4.
5. **The four-star coupling is excluded cheaply when the loop is an
   arrow.**  If `γ_y` is an arrow and `y` has two further incoming and two
   further outgoing arrows, the radical-square-zero quotient of the corner
   on `y` and the four neighbours has separated graph `D̃_5`, so `A` is
   representation-infinite.  When `γ_y=ab` is composite this argument
   fails and item 4 is the replacement.
6. **Local obstruction group of one Hom-space.**  Let `G` generate
   `A(x,y)` with effective endpoint algebra `T_G=k[z]/(z^L)`,
   `s_0G=ξz^pG`, `Gt_0=ηz^qG`, `min(p,q)=1` (parent Lemma
   `endpoint-valuation`).  Reparametrizing `s_0↦s_0w(s_0)` replaces `z` by
   `zw(z)` and `ηz^q` by `ηz^qw(z)^{-q}`; the class of the unit `η` modulo
   `q`-th powers of units is the only local invariant.  Units of
   `k[z]/(z^N)` of the form `1+zk[z]` are `q`-th powers iff `q∈k^×`.
   So a bridge `s_0G=Gt_0^q` or a fold of order `n` carries a local
   obstruction exactly when `char k` divides `q` or `n`.  This is the
   conceptual reason that the theorem needs *fold order two and bridge
   exponent one* (parent Prop. 6.2(1)--(2)) even away from two: orders
   and exponents divisible by `3,5,…` would obstruct in those
   characteristics, so mildness must exclude them, and a proof of
   Theorem H must use that exclusion.  Their exclusion in the parent uses
   the tree occurrences T13, T14 and Step 3 of Prop. 6.2, whose sources
   are hereditary Euclidean trees; those three exclusions are therefore
   available without the computer certificate (Tits form plus Lemmas
   3.2--3.4).
7. **Correction to the cover picture.**  Cochains of the grading cover
   `P_Z` are products over levels, not sums.  For a free direction (an
   arrow unknown constrained by no equation) the `Z`-module is
   `k^Z`-like and its coinvariants vanish; only finite-dimensional
   recurrence components (oriented cycles of `P`) contribute to
   `H^1(Z,H^1_tw)`.  A fold of order `n` gives the recurrence polynomial
   `1+S^d+⋯+S^{(n-1)d}`, a bridge of exponent `q` gives
   `1+S^{d_t}+⋯+S^{(q-1)d_t}`; eigenvalue `1` occurs iff `char k | n`,
   resp. `char k | q`.  Consistent with item 6.
8. **Where Roiter's alignment breaks in degree `i`.**  Roiter kills the
   ray `μ_R` of a longest path through the last arrow `τ` of a maximal
   rooted segment; the classes over `μ_R` then have distinct first
   arrows at the source of `τ`.  In degree `i` the `μ_R`-equations are
   contours over the ray `q` with `q⟨i⟩=μ_R` and `i`-critical paths with
   insertion `μ_R`; `τ` need not occur on the sides of ray `q`, and when
   it does its position may be dead.  The induction measure `M_y(P)`
   drops when *any* socle ray through `τ` is killed, so the choice of
   `μ` is free among socle rays through `τ`, and only value rays give
   nontrivial steps.  The open task is the case analysis of the role of
   `τ` (first/last/bridge arrow, or the loop itself) at its source
   object with at most three arrows.  The fold shows that the loop arrow
   must carry the compensation with coefficient equal to the fold order.

## Evidence

**1.**  Degree separation (combinatorial-form note, item 1).

**2.**  The two insertions are nonzero rays parallel to `q` of degree
`deg q+i`, hence equal; cancel `α_1⋯α_j` on the left and
`α_{j'+1}⋯α_n` on the right.  For target type, `vg_z` is a path of ray
`qg_z≠0`.

**3.**  Parent Lemma 4.1 gives the controls at a live cut and Lemma 4.2
gives `i=d_{y_j}` and `rγ^2s=0`.  For `j≥2`, the argument of parent
Prop. 4.3 Claim 2: if the source did not control `α_j`, Lemma 4.2 for the
pair `(α_j,s)` would put `α_jR_{y_j}s` in the endpoint socle, making the
stable ray `α_js` equal to its own deepening; so the source controls
`α_j`, `α_jγ_{y_j}=γ_{y_{j-1}}^bα_j`, and cut `j-1` is live with `b=1`
by rigidity there.  Roles: a first arrow is controlled only by its
target, a last arrow only by its source, an internal one by both.

**4.**  Sketch only; the tests are `s=th`, `s'=th`, `s=s'h`, `s'=sh`,
`ts=s'h`, `ts'=sh`, `ts=th'`... each contradicts `αs=0=αs'`, `αγs≠0`,
minimality, or cancellation.  To be written with the exact test list
from Lemma 3.4.

**5.**  Separated graph of the radical-square-zero quotient: `y^-` is
joined to `x^+,x'^+,y^+` and `y^+` to `y^-,z^-,z'^-`; this is `D̃_5`,
so the quotient is representation-infinite (radical-square-zero
reduction and the Tits form).

**6.**  `T_G` is commutative, so changing `G` changes nothing; changing
`t_0` by a unit of `R_y` changes `η` only by units of the image
`k[z^q]`; changing `s_0` changes `η` by `q`-th powers of arbitrary
units.  `(1+n)^{1/q}` exists in `k[z]/(z^N)` for nilpotent `n` iff
`q∈k^×` (binomial series; for `q=0` in `k` the map `u↦u^q` on `1+zk[z]`
is not surjective since `(1+z)` is not a `q`-th power).

**7.**  Direct computation for the single loop `γ^3=0`, `i=d`:
`H^1_tw(P_Z)=k^Z/(1-S^d)k^Z=0`, which repairs the earlier claim.

**8.**  Reading of parent Lemma 8.4 Steps 2--3 and the Riedtmann
computation of the linear-system note.

## Canonical implications

The ledger's strata are revised: (Z) is reduced to item 4; the required
finite-type exclusions are listed (≤3 arrows, crowns, item 4's tree,
fold order two, bridge exponent one); the transfer lemmas 3.2--3.4 of
the parent are needed and are within the mandate.  The open core is
item 8.
