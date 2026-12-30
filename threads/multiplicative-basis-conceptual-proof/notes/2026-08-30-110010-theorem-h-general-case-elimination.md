Date: 2026-08-30T11:00:10+09:00
Agent: Claude
Type: theory

# Theorem H for all mild `P`: star lemma, private arcs, three-stage elimination

## Scope

`A` basic representation-finite over algebraically closed `k`, `2∈k^×`,
`P=ray(A)`, all proper ray quotients standard (outer induction on
`dim A`).  Inputs from the parent: Lemmas 3.2--3.4 and the transfer
corollary; Lemmas 4.1--4.2; Prop. 4.3; Lemma 6.1; Prop. 6.2; Prop.
6.3(1)--(3); Prop. 6.4; Prop. 7.1(1)--(2); Lemmas 8.1--8.2.  Own inputs:
the notes of this thread.  This note completes the composite-loop case and
assembles the whole degree-`i` system.  It supersedes the independence
argument of the
[arrow-loop note](2026-08-30-100637-theorem-h-when-all-loops-are-arrows.md)
by a simpler triangular elimination.

## Result

1. **Star lemma.**  Let `y` be an object with distinct arrows `a,a'`
   into `y` and `b,b'` out of `y` such that the four rays `ab,ab',a'b,a'b'`
   are nonzero.  Then `A` is representation-infinite.  (Hereditary `D̃_4`
   source with two sources and two sinks; the only factorization tests are
   between distinct arrows, which never factor through each other; the
   coefficient conditions of Lemma 3.3 hold in `A` with ray-transversal
   bases because a product with a nonidentity radical factor lies in
   strictly deeper rays.)
2. **H-tree lemma.**  If `t` has three distinct out-arrows `a,g,g'` and
   `y=t(a)` has three distinct in-arrows `a,λ,λ'`, then `A` is
   representation-infinite (hereditary `D̃_5` tree; no factorization tests
   beyond irreducibility of arrows).  Dually for three in-arrows at `x`
   including `b` and three out-arrows at `s(b)`.
3. **No valued loop contours.**  If a composite loop `γ_y` has two paths
   forming an essential contour, then `γ_y^2=0`.  (If `γ_y^2≠0`, the
   terminal arrows `a≠a'` and initial arrows `b≠b'` of the two paths have
   all four composites nonzero as subpaths of `γ_y^2`, and item 1 applies.)
   So loop contours carry no degree-`i` equation.
4. **`B`-arrows are never in critical pairs.**  If `g_sα=αg_t` then
   `αg_tβ=g_s(αβ)=0` for every zero pair `(α,β)`.  With Prop. 4.3 (all
   minimal zero paths with a live cut have length two), the zero-path
   equations are exactly the critical pairs `(F,L)`, and by the matching
   lemma they form a matching on the potentials.
5. **Private arcs.**  Distinct diamonds `(ab,gd)`, `(a'b',g'd')` (parent
   Prop. 6.4, 7.1(1)--(2)) share no arc arrow, and no arc arrow of a
   diamond is the `g` or `d` of another:
   - same `a`, `x≠x'`: if `z≠z'`, item 2 at `t` (out `a,g,g'`) and `y`
     (in `a,λ,λ'`, the reverse arrows of Prop. 6.4(1)); if `z=z'`, the
     corner on `{y,z,x,x'}` has the separated 4-cycle `y^+x^-z^+x'^-`
     (arrows `b,d,b',d'`), so its radical-square quotient is
     representation-infinite (parent Lemma "infinite families");
   - same `b`, `t≠t'`: dual;
   - same arc `ab`, `z≠z'`: Prop. 6.4(1) applied to `(gd,g'd')` needs
     rays `x→z`, `z→t`, which are additional arrows on `{t,y,z,x}`,
     contrary to Prop. 7.1(1);
   - `a=g'` or `a=d'` or `b=g'` or `b=d'`: the reverse arrow `κ` or `λ`
     of the first diamond is an additional arrow on the four objects of
     the second, contrary to Prop. 7.1(1).
   Also a subordinate loop (`qp=ε_z^m`, `m≥2`) never sits at a diamond
   object, and a diamond's `g` or `d` is never a fold factor.
6. **Diamond-graph criterion.**  Let the diamond graph have the arc arrows
   as vertices and one edge `{a_D,b_D}` per diamond.  The `B`-forms
   `c_{a_D}+c_{b_D}` are linearly independent iff every component is a
   tree or has exactly one cycle and that cycle is odd (`2∈k^×`).  Item 5
   makes every component a single edge, so independence holds.  (Recorded
   because it is the exact requirement if the structure theorem is later
   weakened: a 4-cycle of diamonds at one hub is excluded by item 1.)
7. **Theorem H (all mild `P`, `2∈k^×`).**  `H^2(C_i(P))=0` for all
   `i≥1`.  Unknowns: potentials (`F`/`L` arrows, each attached to one
   object), arc arrows, loop arrows `c_σ`, and free `B`-arrows (bridge
   arrows, `B`-type `g`, `d`, subordinate `q`).  Valued equations:
   critical pairs `c_d+c_β=m` (potentials only, a matching); diamonds
   `c_a+c_b−c_g−c_d=m` (private `a`); elementary bridges `c_σ−c_γ=m`
   (loop arrows only); folds `2c_σ+c_δ+c_β(+c_e)=m` or `c_q−2c_ε=m`
   (loop arrow of the fold object, potentials or a private `B`-factor).
   Elimination in three stages: (i) solve the critical pairs for
   potentials (matching); (ii) solve each diamond for its private arc
   arrow; (iii) on each bridge chain `σ_1−⋯−σ_n` (a path with at most one
   fold, Prop. 6.3(3)) the `n−1` bridge forms and the fold form `2c_{σ_f}`
   have rank `n` in the loop unknowns because the bridge forms vanish
   exactly on constants and `2≠0`; a fold with a `B`-factor `q` is solved
   by `c_q`.  Every stage uses only unknowns absent from later stages.
   Hence every right-hand side is attained.
8. **Consequence.**  With the reformulation note (grading lemma, ray
   ideals, additivity, Roiter in degree zero), every basic
   representation-finite `A` over algebraically closed `k` with `2∈k^×` is
   standard.

## Evidence

**1.**  Source `S=kQ`, `Q` the star with sources `ℓ_1,ℓ_2`, sinks
`ℓ_3,ℓ_4`, center `y`; it is tame hereditary.  `F` sends the legs to
representatives of `a,a',b,b'` and the four length-two paths to the
products, nonzero in `A`.  Lemma 3.3: bad triples `(p,θ,q)` have `θ` a
basis element other than `F(b_{uv})` or `S(u,v)=0`; then `F(p)θF(q)` lies
in `rad^2` when the target basis element is an arrow, and in rays strictly
below `F(b_{ij})` otherwise (Prop. 2.2 chain structure; if a ray product
vanishes, `D(f,g)` is spanned by deeper rays).  Coefficient projection is
therefore natural and Lemma 3.2 applies.  Distinct arrows with a common
source or target are not unit multiples (no parallel arrows in a
representation-finite algebra), so `F` is injective on Hom-spaces.

**2.**  The tree `z←t→y←x`, `t→z'`, `x'→y` is Euclidean `D̃_5`; its
paths are single arrows; Lemma 3.4(3)--(4) ask that an arrow not factor
through another arrow, impossible for irreducible rays.

**3.**  Essential contour: distinct first and last arrows.  Subpaths of
`γ_y^2=pp=pp'=p'p=p'p'` (all equal rays) are nonzero.

**5.**  Separated 4-cycle: `y→x` (`b`), `z→x` (`d`), `y→x'` (`b'`),
`z→x'` (`d'`) give edges `y^+x^-`, `z^+x^-`, `y^+x'^-`, `z^+x'^-`.
Corners and radical-square quotients of representation-finite algebras are
representation-finite.  For the last bullet: if `a=g'` then `z'=y` and
`κ:y→t=t'` is an arrow `z'→t'` on the objects of the second diamond;
the other three cases are the same with `λ` or `κ`.  Subordinate loop at a
diamond object `t`: the smaller loop `ε_t` would be a relative loop on
the four objects.  Fold factor `δ:z→y` with `y` an arrow-loop object
cannot be a diamond's `g` (`g` is `L` at its source, `δ` is `F` at its
target, and both conditions at the common object `z=y` contradict).

**6.**  The unsigned incidence matrix of a graph over a field of
characteristic not two has rank `n−(number of bipartite components)`.

**7.**  Shapes: fold positions are the two `σ`'s of `σ^2` and the live
positions of `u`, which are its end arrows and any interior `B`-arrow
`e` (private to the fold, since bridge equations cancel `c_e`); bridge
positions are `σ,e` and `e,γ`; diamond positions are all four (both ends
live since `G` is bitransit, Prop. 6.4 Step 1).  Potentials appear in
critical pairs (at most one each), diamonds (as `g`, `d`) and folds (as
factors); arc arrows appear in one diamond and possibly in folds (an arc
arrow on a fold cycle); loop arrows appear only in bridges and folds.
Stage (iii) rank: with all other unknowns fixed, the chain system in
`c_{σ_1},…,c_{σ_n}` has the bridge forms `c_{σ_j}−c_{σ_{j+1}}` and the
fold form `2c_{σ_f}`, whose common kernel is zero.

## Canonical implications

Claim 2 in the ledger.  The dependency map and page estimate follow in a
separate note.  What is still imported from the parent's local
classification: Prop. 4.3 (T03 tree, T04 orbit count), Lemma 6.1 and
Prop. 6.2 (T06--T18 trees), Prop. 6.3(1)--(3) (T21--T23), Prop. 6.4 (T24--T26
and the F01 orbit count written in the text), Prop. 7.1(1)--(2) (D01, D02
path-class and separated-graph checks; long-path sources 28--29).  Dropped:
Prop. 4.4, Section 4.3, the simultaneous normalization proposition of
Section 6.3, Prop. 7.1(3) (D05, D06), Section 7.3, Section 9, and the
certificate as a load-bearing step.
