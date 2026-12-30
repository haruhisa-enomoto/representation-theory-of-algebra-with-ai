# A separation test and a uniform bound for the submodule cone

Date: 2026-12-29T00:19:52+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use ordinary composition coordinates over any finite-dimensional
algebra over a field. Let W be sincere. Let C be the cone generated
by classes of submodules of W and K its negative polar. Write

    V = {}^⊥W,        F = FiltSub W,
    G = {X : [L] ∈ C for every L ⊆ X}.

Perpendiculars use Hom. By the [cone criterion](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone),
V is noncompact exactly when V ∩ G contains a nonzero module.
The desired weight is a rational x in K, outside the two-term
silting fan, passing the following test.

    v[L]=0 on x-tight L ⊆ W and v[Y]≥0 for all x-semistable Y
                 imply v ∈ ℝx.                                      (1)

Tight means of weight zero, and semistability means weight zero with
nonpositive weights on submodules. Write J(p) for the semistable
category and W_p for the largest p-tight submodule of W.

## 1. The support of a semistable submodule suffices

Let p be any nonzero rational point of K covered by the silting fan.
Let J₀ be the Serre subcategory of J(p) on the simple types occurring
in W_p. Both are finite module categories. If J₀ with W_p has a
missing weight u satisfying its own (1), then so does A with W.

Here are the changes to [the lifting argument](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).
The classes of the simples of J₀ are independent, so restriction of
weights to J₀ is onto. The list of candidate covered rays q in K
satisfying (1) is finite by that argument. For each candidate
restricting to the ray of u, choose a u-semistable in J₀ which is
not q-semistable in the whole category. The determinant obstruction
in the lifting argument applies unchanged, since the inclusion of
J₀ is full and exact and restriction of a projective evaluation
to it is still exact.

Take these modules and a finite list of u-semistables witnessing
the internal test. In the affine space of all lifts of u impose
membership in K and semistability of the listed modules. The
resulting rational polyhedron is nonempty. Indeed start with any
lift and add a sufficiently large multiple of p. The rows with
zero p-value already work, as tight submodules of W are J₀-subobjects
of W_p and J(p)-subobjects of the listed modules are in J₀. The
other rows have strictly negative p-value. Only finitely many
different rows occur. There are no lines since K is pointed.

Take any vertex x. If v passes the antecedent of (1), its restriction
to J₀ is a multiple of u by the internal tests. Subtract that multiple
of x. The difference is zero on J₀, on all the tight W rows and on
all the tight rows of the listed modules. For the last assertion
each tight submodule and its quotient are x-semistable, so v is
nonnegative on both with sum zero. These equalities determine the
lift by the vertex property, hence the difference vanishes everywhere.
This proves (1) and the choice of the listed modules excludes all
covered candidates.

In particular, if a counterexample to noncompact V implying such
a weight has least rank, the perpendicular of W_p is compact in
**all** of J(p) for every nonzero covered rational p in K. In fact
the smaller rank of J₀ and the preceding lifting give compactness
there, also when J₀ is zero. To pass to J(p) take the largest
J₀-quotient, by deleting the trace of the omitted indecomposable
projectives. Membership in the perpendicular is tested on this
quotient. The old generator together with those projectives
generates the full perpendicular, by the same filtration argument
as in [deletion of vertices](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md#2-compactness-after-deletion).

## 2. Uniform separation from the boundary

For the rest of the note assume V noncompact, every extreme ray p
of K covered, and the perpendicular of W_p compact in J(p) for
each such p. These are necessary conditions in least rank by
[claim 122](../CLAIMS.md#122-lifting-a-missing-weight-from-a-semistable-category).
In fact the next conclusions need no assumption of minimality.

Take for p the actual class of the corresponding indecomposable
presilting complex P_p, and put

    M_p = H⁰(P_p),       N_p = H⁻¹(νP_p),       M = ⊕_p M_p,

where ν is Nakayama on projectives. We have G = M^⊥. Indeed absence
of maps from M_p says exactly that all submodule classes have
nonpositive p-weight, using the argument of
[the hereditary test, §1](2026-12-28-224404-crossing-the-submodule-cone-with-the-euler-form.md#1-the-hereditary-case),
which uses presilting alone for this fact. Recall also the formula

    p[Y] = dim Hom(M_p,Y) − dim Hom(Y,N_p),

by projective evaluation and duality. The class with strictly
negative weight on all nonzero submodules is Sub N_p by the
[two completions of P_p](../../brick-semibrick-bicompact/notes/2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md).
For a negative coordinate ray this is the elementary socle test
with an indecomposable injective.

Every Y in G with class on the boundary of C belongs to F. Indeed
take a p tight on Y. In J(p) its subobject classes lie in the cone
of classes of subobjects of W_p, by the face argument of
[claim 122](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md#canonical-implications).
The internal cone criterion thus gives a filtration there by
subobjects of sums of W_p. This uses sincerity of W_p in J(p),
which follows from extremality.

More precisely there is a constant c>0 such that for every
X in V ∩ G and every x in K,

    −x[X] ≥ c ‖x‖ dim X.                                             (2)

Fix any norm. It suffices to bound dim X by a constant times
−p[X] for each of the finitely many rays, by the triangle inequality.
Take the largest p-tight submodule T of X. The same face argument
puts T in the internal FiltSub of W_p. This latter class is Sub J
internally for some finite J, by [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
The inclusion of J(p) is full and exact. Thus

    dim T ≤ dim J · dim Hom(T,J) ≤ c₁ dim Hom(T,W)

for a constant c₁, using the evaluation embedding into copies of J
and a fixed filtration of J by submodules of sums of W_p.
Put R=X/T. Since Hom(X,W)=0, Hom(T,W) embeds into Ext¹(R,W),
of dimension at most a constant times dim R by a composition series.
Every nonzero submodule of R has strictly negative p-weight by
maximality of T. Hence R embeds into copies of N_p, and

    dim R ≤ dim N_p · dim Hom(R,N_p) = dim N_p · (−p[X]).

These inequalities give (2).

## 3. No weak separator

Under the hypotheses of §2 we have

    {x ∈ K : x[Q] ≥ 0 for every quotient Q of M} = {0}.              (3)

First G cannot be generated by a finite module under submodules and
extensions. Otherwise the torsion pair (U,G), with U generated as
a torsion class by M, would be functorially finite by bicompactness.
Its tilted heart G[1]∗U would be length. Each shifted simple Y[1]
of this heart has [Y] on the boundary of C. Indeed the corresponding
silting complex has one summand per heart simple. Every summand
weight belongs to K since W belongs to G. All but the one
corresponding to Y[1] vanish on Y by the heart equivalence.
The rank is at least two, since in rank one all torsion classes
are compact. Thus §2 gives Y in F. But for nonzero X in V ∩ G the
object X[1] has a simple quotient. It admits no maps to ordinary
modules, nor to these shifted simples since Hom(X,F)=0. This is
impossible.

It follows that for **any** finite N in G there exists nonzero
X in V ∩ G with Hom(X,N)=0. Indeed choose a member of G outside
FiltSub(W ⊕ N) and take its nonzero torsion radical for the
perpendicular of W ⊕ N. It stays in G by submodule closure.

If (3) fails there is a nonzero rational x in its left side since
the inequalities come from finitely many integral vectors. By
[simultaneous projective evaluation](../../asai-bicompact/notes/2026-11-18-170516-bounded-projective-maps-for-dimension-separators-give-uniform-finite-detection.md#integral-separating-weights-and-their-maps)
there is a map f of projectives with class d x, d>0, such that
Hom(f,W) is injective and Hom(f,M) surjective. Thus N = ker νf
belongs to G. Take X as above for this N. Now

    d x[X] = dim Hom(coker f,X) − dim Hom(X,N) ≥ 0,

contradicting (2). This proves (3).

## Canonical implications

The search in [claim 118](../CLAIMS.md#118-a-missing-stability-weight-forces-splitting-on-all-powers)
admits the following additional check. If no extreme ray is already
missing and the reduced perpendiculars there are compact, a single
nonzero weight separating the indicated two finite lists forces V
compact. For a noncompact V with no missing weight satisfying (1),
one can descend by §1 to a smaller counterexample whenever any
nonzero covered rational point has a noncompact reduced perpendicular.
These reductions leave the case of (3) open.
