# Equal classes at one semistable weight

Date: 2026-12-29T02:00:45+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use composition coordinates over a finite-dimensional algebra A
over a field. For a sincere module W put

    V = {}^⊥W,        F = Filt Sub W,
    K = {x : x[L] ≤ 0 for all submodules L of W}.

Write J(x) for the modules of weight zero with submodule weights
nonpositive. The desired solution in K is a nonzero rational weight
x missing from the two-term silting fan satisfying

    v[L]=0 on x-tight L ⊆ W and v[Y]≥0 on J(x) imply v ∈ ℝx.        (1)

Tight means of weight zero.

## 1. The criterion

Consider the two conditions

* There exist nonzero X in V and Y in F with [X]=[Y], both in
  J(x) for some nonzero x in K.
* For some finite M in V, a nonzero weight in K is nonnegative
  on every quotient of M, but no weight is strictly negative
  on all nonzero submodules of W and strictly positive on all
  nonzero quotients of M.

They are equivalent. In the first condition take M=X. A strict
separator would be strictly negative on all nonzero members of F
by filtrations, contradicting the common class. Conversely strict
separation fails exactly when the convex hull of the finitely many
nonzero quotient classes of M and negatives of nonzero submodule
classes of W contains zero. Clear denominators in a rational
convex relation. Both sides occur by positivity of length, so this
gives [X]=[Y] for sums of the indicated quotients and submodules.
At the given nonzero weight every summand is tight. The submodules
are semistable, and so are the quotients by the signs on their
further quotients. This proves the converse.

The same argument without requiring a nonzero weak separator gives

    V noncompact  iff  [X]=[Y] for some nonzero X in V and Y in F.

Indeed compactness gives functorial finiteness and a strict separator
by [bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
Conversely a noncompact V has a nonzero X in V with class in the
cone of submodule classes of W by [the cone criterion](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone).
Take a multiple. For comparison the
[unrestricted extraction from equal classes](../../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md)
does not impose membership of the output weight in K.

## 2. Finding a face or reducing the rank

Suppose the first condition holds. Then either there is a solution
or there is a covered extreme ray p of K for which W_p, the largest
p-tight submodule of W, has noncompact left Hom-perpendicular in
J(p). In the latter case W_p is sincere there. In particular the
criterion suffices in the smallest ambient rank of a possible
failure of the implication from noncompactness to a solution.

Indeed Y has a filtration by tight submodules of W by addition of
the weights. In the cone cut out inside K by requiring X and Y
semistable take any extreme ray p. This is possible by pointedness
and the assumed nonzero point. It is rational by finiteness of the
class inequalities. At p each term of that filtration is still
tight. Therefore v in the antecedent of (1) vanishes on Y and on
X. It vanishes on all their tight submodules by nonnegativity on
these submodules and their quotients. These equations with the
active rows of W determine the line, so (1) holds.

If p is covered, the simple classes of J(p) are independent and
(1) forces W_p sincere there and their span the whole hyperplane
of p, by [the covered-ray test](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).
In particular p is extreme already in K. Equality of classes of
X and Y persists internally by that independence. Internally X has
no maps to W_p while Y is filtered by subobjects of W_p. Apply
§1 to see noncompactness. A solution in J(p) lifts by the same
covered-ray result.

## 3. The minimal face version and tilted deletion

Take the [smallest face failure](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md)
in its common-cone form. Thus W=S is a sum of a semibrick, the
Sᵢ are stable throughout the relative interior of

    D = {x : all Sᵢ are x-semistable},

V={}^⊥S is noncompact, and D contains no solution. Moreover S has
functorially finite torsion and torsion-free closures internally
at each nonzero covered rational point of D.

There is no nonzero X in V with [X] in the span of the Sᵢ that
is semistable at any nonzero point of D. Indeed by §3 of the
common-cone result X would be semistable at some extreme ray p
of D. This ray is covered. In J(p) the perpendicular of S is
functorially finite. Thus a size on its finite tilt zero on the
Sᵢ[1] and positive on the other simples is strictly positive on
nonzero objects in the perpendicular, as in
[the face result, §4](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md).
It must vanish on X by independence of the internal simple classes
in the ambient space, a contradiction.

Consequently for any finite M in V, the cone of x in D nonnegative
on the quotients of M is either zero or has a point in the relative
interior of D strictly positive on all nonzero quotients of M.
In the linear span of D impose strict positivity also on nonzero
proper quotients of each Sᵢ. Failure gives a nonempty positive
integral combination of quotient classes from these two lists
in the span of the Sᵢ, by the same separation as in §1. Every
nonzero proper quotient of an Sᵢ belongs to V by the semibrick
condition. All the corresponding quotients are semistable at any
nonzero point of the weak cone by equality of the weights, which
has just been excluded.

Now perform [tilted deletion](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md)
at any functorially finite torsion class U ⊆ V making every Sᵢ[1]
simple in the heart H=U^⊥[1] ∗ U. Such a class exists by the face
result. Denote restriction to the corner omitting those simples
by E, let I be an ordinary injective cogenerator and put

    W′ = E(t_U I),        V′ = {}^⊥W′.

The algebra of the corner has rank dim D and W′ is sincere with
V′ noncompact. The equivalent conditions of §1 **fail** for W′.
Indeed suppose there were X′,Y′ of the same nonzero class, semistable
at z in the first condition. Put a=−z E on the original lattice.
The lifting result gives a in D and a lift R[1] of X′ with
R in V ∩ J(a). By §1 we can take Y′ to be a sum of tight submodules
of W′. Each lifts to a subobject of t_U I in H, thus to an ordinary
T in U. Its a-weight is zero, and a is nonnegative on U, so T is
a-semistable by quotient closure. Write T₀ for the sum of those
lifts. Equality of the restricted classes says

    [R] + [T₀] belongs to the span of the Sᵢ,

since restriction kills exactly the shifted Sᵢ classes in H.
The module R ⊕ T₀ is nonzero in V ∩ J(a), contrary to the preceding
assertion.

## 4. Only one possible simple quotient

One can arrange that the socle of W′ has every simple type except
one. Thus all the tops of members of V′ are supported on that one
vertex.

Indeed take an extreme ray p of D. It is covered and S is sincere
in the rank n−1 category J(p). Take

    U = t_p ∗ V_p

where t_p is the strict positive-quotient class and V_p is the
internal left perpendicular to S in J(p). This has the required
properties by [tilted deletion, §4](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md#4-obtaining-a-shifted-simple).
The class functional p is nonnegative on H since it is nonnegative
on U and nonpositive on U^⊥. The zero subcategory in H is Serre,
and its classes span the hyperplane of p. Indeed every object of
J(p) decomposes under the U torsion pair into two objects of
J(p) by the weight signs. One gives an ordinary object of H and
the other a shifted object, both of weight zero. The claim follows
since the ordinary classes of J(p) span this hyperplane. Hence
exactly one simple of H has positive weight.

There is a shifted simple of H outside the deleted list. In fact
V properly contains U since V is noncompact, so V ∩ U^⊥ contains
a nonzero module. Its shift has a simple quotient in H, necessarily
shifted, with no possibility of a quotient among the Sᵢ[1].
Every such shifted simple C[1] has Hom(C,S)=0. If p[C]=0, then
C belongs to J(p) by membership in U^⊥, so C belongs to V_p,
contradicting C in U^⊥. Therefore C[1] is the unique positive
simple. After deletion its restriction is simple in V′ by
tilted deletion, §2. Every other surviving simple is ordinary
and embeds into a sum of t_U I in H, hence its restriction embeds
into a sum of W′. This proves the assertion.

## Canonical implications

Either equivalent condition in §1 gives a direct way to detect a
solution or reduce rank. Conversely, to rule out minimal face failures
in every dimension, it suffices to show that any sincere test with
noncompact perpendicular and exactly one simple type missing from
its socle has a pair of equal classes as in §1 which are simultaneously
semistable at a nonzero weight of K. The unrestricted equality of
classes alone is equivalent to noncompactness.
