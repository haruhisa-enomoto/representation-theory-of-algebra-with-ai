# Rank-four corner collections and exact geometric completion

Date: 2026-09-06T08:09:54+09:00
Agent: Codex
Status: proved/agent for the reductions and algorithm; verified-computationally for the stated finite censuses

Every connected convex rank-four g-fan has one of 2,017 necessary collections
of rank-three coordinate corner fans, up to `S₄ × {±1}`. For any such
collection, the construction below is a finite exhaustive geometric completion
algorithm. Algebraic realization is an additional requirement.

The first closed computation treats all 522 connected collections having at
most ten possible full-support rays after the corner inequalities. It gives
227 collections with exactly one geometric completion and 295 with none.
The remaining 1,495 connected collections have not been exhausted at this
checkpoint. The 227 completions are pairwise inequivalent because their
corner collections are inequivalent. They are not asserted to be g-fans.

## Inputs and the meaning of a corner collection

Use the arbitrary-field and projective-coordinate conventions of the
[campaign](../CAMPAIGN.md). The literature inputs are
Aoki–Higashitani–Iyama–Kase–Mizuno, *Fans and polytopes in tilting theory I:
Foundations*, arXiv:2203.15213v4, and Paper III, arXiv:2508.18678v1.
The versioned sources are under `references/items/arxiv/`.

- I, `arxiv-source.tex:1330–1341`: the two-term presilting complex is flag.
- I, `arxiv-source.tex:3128–3145`: coordinate corner sections and products.
- I, `arxiv-source.tex:3182–3186`: convex g-polytopes are reflexive.
- III, `1_Introduction.tex:83–90`: 61 convex rank-three classes.
- III, `2_Preliminaries.tex:252–273`: the nonnegative mutation coefficients
  have total at most two in the convex case.
- III, `2_Preliminaries.tex:330–343`: the coordinate subfan is the corner fan.

Let `H_j={x_j=0}`. A corner collection is an ordered tuple `F=(F₀,…,F₃)`
of convex rank-three g-fans on the four `H_j`, with identical restrictions
on every `H_i∩H_j`. The remaining coordinates of each corner are ordered
increasingly. Write `B(F)` for the union of their primitive rays, embedded
in `ℤ⁴`. The published 61 fans have 486 distinct labelled images under
coordinate permutations and simultaneous sign reversal. Their pairwise
overlaps take the 16 labelled rank-two values.

The exact compatibility join has 557,779 labelled collections and 12,419
orbits. A separate verification counts the same labelled objects by the
tensor contraction

`Σ W(a,b,d) W(a,c,e) W(b,c,f) W(d,e,f)`,

where `W` counts rank-three fans with a specified triple of rank-two
restrictions and `a,b,c,d,e,f` denote planes 01,02,03,12,13,23.
Disjoint orbit expansion reaches this count. See the
[atlas manifest](../../../results/g-fan-classification/rank-four-corner-atlases.md).

## Facet lifts exclude incompatible convex sections

Let `P` be any target convex rank-four g-polytope. Its facet inequalities
have integral normals and height one. Since `±e_i∈P`, every facet normal
belongs to `N={−1,0,1}⁴\{0}`.

Consider a facet of `P∩H_j`, with normalized supporting inequality
`b·x_hat_j≤1`. At a relative interior point of that facet, at least one
facet inequality of `P` is active. Its restriction to `H_j` contains the
whole section facet: an affine function nonpositive on a polytope and zero
at a relative interior point of a face is zero on that face. The restricted
normal is nonzero because its height is one and `0∈H_j`. Two normalized
supporting equations of the same section facet agree. Thus `b` extends to
a normal in `N` by inserting one of `−1,0,1` in coordinate `j`.

Every such lift must support all rays in `B(F)`. If all three lifts violate
some boundary ray, the collection cannot occur. This excludes 10,314
orbits and leaves 2,105. The verifier stores a violating boundary ray for
each of the three lifts in every excluded case, and checks all required
lifts in every passing case.

Join two coordinate indices when they occur together in a boundary ray.
For a target algebra, the resulting components are exactly its blocks:
a nonzero off-diagonal Peirce bimodule gives a nontrivial mixed ray in its
rank-two corner, while a product algebra has rays supported in individual
factors. The rank-two classification supplies the first assertion.
Exactly 88 passing collections have more than one component; their
collections agree with all 88 already classified product fans. The other
2,017 have connected support. This is a necessary list, not a realization
claim for the simultaneous corner data.

## A finite ray set for each collection

Use the 3,786-vector necessary universe `U` from the
[ray-bound proof](2026-09-06-070438-finite-rank-four-candidate-bounds.md).
All non-full-support rays are fixed by `B(F)`.

If `v` is a full-support ray of `P`, the segment from `v` to
`−sign(v_j)e_j` meets `H_j` at the point with coordinates
`v_hat_j/(1+|v_j|)`. Applying each normalized facet inequality `b` of
the corner gives

`b·v_hat_j ≤ 1+|v_j|`.

Define `R(F)` to be `B(F)` together with all full-support `v∈U` satisfying
these inequalities for every corner facet. Every target ray lies in
`R(F)`. This gives a proved finite set for each full search; its cardinality
is not a search cutoff. The completion strata use the number of
full-support vectors in `R(F)` to select whole corner collections.

## Exhaustive completion construction

The maintained implementation is
[`lib/g_fan_completion.py`](../../../lib/g_fan_completion.py).
It accepts complete convex corner fans as premises, checks overlap agreement,
and uses the following finite formulation in dimensions three and four.

1. Enumerate all `n`-element subsets of `R(F)` lying in a common closed
   orthant and in a hyperplane `a·x=1`, where `a∈{−1,0,1}ⁿ\{0}`
   supports the fixed boundary. Retain determinant `±1` subsets whose
   intersection with every coordinate hyperplane is a face in its given
   corner. These include every possible maximal cone of a target fan.
2. Select candidate cones with Boolean variables. A selected cone's normal
   must support every ray of every selected cone. Each selected wall must
   have one selected cone on each side and at most one per side. Every
   corner maximal cone is a required boundary wall.
3. For selected adjacent cones with exchanged rays `x,y`, require
   `x+y=Σ c_i u_i` in the common wall, with integral `c_i≥0` and
   `Σc_i≤2`. Incompatible pairs cannot both be selected.
4. Require every pair of selected cones in one orthant to intersect in
   exactly the cone on their common rays, using the separation criterion
   below. Across orthants this follows from their intersections with the
   prescribed compatible corner fans.
5. In each orthant impose exact normalized cross-section volume one.
   A unimodular cone on `v₁,…,v_n` contributes
   `1/∏|v_i|₁` on the standard simplex section `Σ|x_j|=1`.
6. Require flagness. Whenever a model contains a clique of rays which is
   not a face, add the implication “all clique edges present ⇒ clique
   present” and resolve. It suffices to check clique sizes 3 through `n+1`.

Here is the exact separation test in step 4. For cones `C,D` generated
by linearly independent ray subsets, let `K` be the cone of functionals
nonnegative on `C` and nonpositive on `D`. Their intersection is the
common face precisely when some member of `K` vanishes on the common
rays and is strictly positive on each exclusive `C` ray and strictly
negative on each exclusive `D` ray. For the nontrivial direction, quotient
by the span of the common face. The two polyhedral cones have intersection
zero there and admit strict separation; an intersection of their quotient
images would lift to an intersection upstairs by adding elements of the
common face.

Because `C` is full-dimensional, `K` is pointed. Every extreme ray of `K`
annihilates `n−1` independent input rays. Precompute the signed primitive
normals obtained from all such subsets. For each exclusive ray there must
be one weak separator in this finite list which is strict on that ray.
Adding these witnesses gives the required single strict separator. This
reduces pair testing to exact sign masks; the certificate verifier instead
solves the rational linear inequalities directly.

The cone intersections give disjoint interiors. Exact volume one then
implies complete orthant coverage: a proper finite closed union would
miss a relatively open set of positive volume. The required coordinate
walls and face restrictions give precisely the prescribed corner fans.

Finally, the support inequalities make the simplex union convex. For a
point in the convex hull of all selected rays and zero, choose a selected
cone containing its direction. Its normal bounds that point by one, so
the point lies in that cone's simplex. Thus the union equals the convex
hull. This also explains why support inequalities alone would not have
replaced the coverage and intersection checks.

All constraints are necessary for the target g-fans. Conversely they
certify complete, convex, flag, unimodular sign-coherent fans satisfying
the positive mutation condition, within the supplied ray universe. They
do not certify an algebra realization. The finite Boolean search emits
each such fan and blocks that selection. A strict superset could not be
another solution, since every cone has positive volume and each orthant
already has volume one. Consequently this blocking clause loses no other
completion. Exhaustion is recorded only after the solver returns UNSAT;
an unknown result is an operational failure.

## Closed scope and verification

The [completion manifest](../../../results/g-fan-classification/rank-four-corner-completions.md)
records the two closed strata, software versions, regeneration commands,
and independent geometry checks. The first stratum has 179 collections
with zero through five possible full-support rays: 125 admit exactly one
completion and 54 admit none. The second has 343 collections with six
through ten such rays: 102 admit exactly one completion and 241 admit none.

The unit tests check a semisimple rank-four completion, inclusion of a
known QPA rank-three fan, rejection of inconsistent corners, a facet-lift
obstruction, and agreement of finite separating normals with rational
linear feasibility on a finite rank-three test configuration.

## Canonical implications

The general connected target has an explicit finite boundary list and an
exhaustive geometric completion procedure. This strengthens the earlier
722 necessary generator-data classes by retaining full corner fans and
enforcing simultaneous convex section geometry. Determination by all
four corner fans holds in the closed 522-collection scope, but remains
open in general. Algebraic realization and exclusion remain separate
tasks even for the 227 unique geometric completions.
