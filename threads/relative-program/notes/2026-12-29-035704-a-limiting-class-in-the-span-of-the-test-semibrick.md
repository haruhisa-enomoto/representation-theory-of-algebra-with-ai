# A limiting class in the span of the test semibrick

Date: 2026-12-29T03:57:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Assume the [minimal failure on a common cone](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md).
Thus over a finite-dimensional algebra A we have a sincere sum S
of pairwise Hom-orthogonal bricks Sᵢ with independent classes. The
cone D of their common semistability has dimension d≥3. It is
pointed and rational polyhedral. Write

    V = {}^⊥S,     P = span{[Sᵢ]},       span D = P^⊥.

Here the first perpendicular uses Hom, the second evaluation
of weights. We use ordinary composition vectors and length ℓ.
At y in D write T_y for the weak positive-quotient class,
F_y for the weak negative-submodule class, and t_y,f_y for their
strict versions. Thus J(y)=T_y ∩ F_y is the semistable category.
Put M(y)=V ∩ T_y. By the
[maximality result](2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md)
there are maximal M(x) among nonzero weights in D.

We show that at each such x there are modules in M(x), orthogonal
to S in both directions, whose normalized classes approach P.
Their submodule polytopes detect a closed cone containing x which
meets neither the boundary nor the silting support away from zero.
In particular, although an [exact class in P is impossible](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#3-the-minimal-face-version-and-tilted-deletion)
for a nonzero member of M(x), a uniform exclusion fails.

## 1. Two torsion pairs from the extreme rays

For each extreme ray p of D use the weight of its presilting
representative. Write M_p for its degree-zero cohomology and N_p
for the degree-minus-one cohomology after Nakayama. Define

    G = ⋂ F_p,         U = {}^⊥G = Filt Fac(⊕ M_p),
    B = ⋂ T_p,         R = B^⊥   = Filt Sub(⊕ N_p).

These formulas follow from F_p=M_p^⊥ and T_p={}^⊥N_p.
In particular U ⊆ V and R ⊆ S^⊥. We have

    M(y) ⊆ U         for all nonzero y in D.                        (1)

In fact take X in V ∩ G. If p[X]=0 then X belongs to J(p).
Inside J(p) the perpendicular to S is functorially finite by
the minimal failure result. There is an internal weight w killing
S, nonpositive on subobjects of S and strictly positive on that
perpendicular outside zero. Use the size in the tilted heart zero
on the Sᵢ[1] and one on all other simples, as in
[the face argument](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md#4-compactness-excludes-a-solution-in-the-relative-interior).
The Sᵢ[1] are simple by the same argument, since the test is S.
The internal simple classes are independent in the ambient space,
so w extends to an ordinary weight. Add a large multiple of p to
that extension to get a point of D. Indeed the p-tight submodules
of S are subobjects in J(p) and the remaining finitely many class
inequalities have slack. Membership in G now contradicts positivity
on X unless X=0. Hence every nonzero member of V ∩ G has strictly
negative weight at every nonzero y in D. Apply this to the G
quotient in the U,G decomposition of a member of M(y) to obtain (1).

It follows that U is the join of all the M(y), since t_p=Fac M_p
is contained in M(p). There is no nonzero y in D nonnegative on U.
Otherwise M(y)=U would be maximal. By
[strict separation for finite tests](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#3-the-minimal-face-version-and-tilted-deletion)
applied to the sum of the M_p, some rational z in the relative
interior of D would be positive on nonzero U. Thus U=t_z=M(z).
Every simple in J(z) outside the Sᵢ would be in M(z), which is
impossible. Hence J(z)=Filt S, z is covered by
[the prescribed-weight criterion](../../brick-semibrick-bicompact/CLAIMS.md#23-stability-at-the-prescribed-rational-weight),
and the strict torsion class is functorially finite with Sᵢ[1]
simple in the tilt. This contradicts maximality by §1 of the
maximality result.

The class U itself is not functorially finite. To see this, the
Sᵢ[1] are simple even in its tilt. A nonzero quotient there
comes from a nonzero ordinary map Sᵢ→Y with Y in G and cokernel
in U. Its image cannot be a proper quotient of Sᵢ since such a
quotient is strictly positive in the relative interior of D.
Every map from M_p to the cokernel lifts to Y since Ext¹(M_p,Sᵢ)=0
by p-semistability and the presilting evaluation. All such lifts
are zero by Y in G, so the cokernel belongs to G as well as U.
This proves simplicity. Functorial finiteness would now give a
size zero on these shifts and positive on the remaining simples
in the finite tilt, as above. This weight belongs to D since S
belongs to G, and is positive on nonzero U. This was just excluded.
All assertions have duals by the opposite minimal failure.

## 2. A uniform obstruction at a fixed weight

For a nonzero module Y put

    h_Y(y) = max{y[L] : L ⊆ Y} / ℓ(Y).

Suppose a sequence Yⱼ satisfies

    dist([Yⱼ]/ℓ(Yⱼ),P) → 0,          dim Hom(Yⱼ,S) / ℓ(Yⱼ) → 0.     (2)

For every nonzero covered rational y in D we have

    lim inf h_{Yⱼ}(y) > 0.                                          (3)

Indeed otherwise take a subsequence with limit zero. Use units of
length ℓ(Yⱼ) in all little-o estimates. After scaling, take a
presilting representative of y with modules M_y,N_y as in §1.
Remove the t_y-radical. This has length o(ℓ(Yⱼ)) since it is
generated by M_y and its y-weight is at most ℓ(Yⱼ) h_{Yⱼ}(y).
On Fac M_y weight is dimension of Hom from M_y by presilting,
so length is at most ℓ(M_y) times weight. The remainder belongs
to F_y and has weight o(ℓ(Yⱼ)) by (2). Its quotient by its
largest tight submodule has the same weight and belongs to
f_y=Sub N_y. Dually its length is o(ℓ(Yⱼ)).

We are left with Zⱼ in J(y) of asymptotically full length, still
satisfying (2). Indeed taking a quotient cannot increase the Hom
dimension and passing to a submodule costs at most the dimension of
Ext¹ from the removed quotient to S, bounded by a constant times
its length. The internal perpendicular to S is functorially finite
by the minimal failure result. In the internal torsion decomposition
the torsion-free quotient Qⱼ has length o(ℓ(Yⱼ)). In fact that class
is both Sub J for a finite J and Filt Sub S internally, so

    ℓ(Qⱼ) ≤ ℓ(J) dim Hom(Qⱼ,J) ≤ C dim Hom(Zⱼ,S)

by evaluation and a fixed filtration of J. The internal torsion part
thus has asymptotically full length and normalized class approaching
P. This contradicts the internal weight w used in §1, now at y.
Its positivity is uniform after normalization because the internal
torsion class is generated by a finite module under quotients and
extensions, and only finitely many ordinary quotient classes of that
generator occur. This proves (3).

The assertion also holds at every nonzero **real** y on the relative
boundary of D. Let B₀ be the sum of the stable types in S there.
By [the upper bound on a proper face](2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md#2-all-proper-faces-have-finite-upper-and-lower-bounds)
there is a covered rational q in the same relative open face,
with J(q)=Filt B₀ and t_q={}^⊥B₀. If h_{Yⱼ}(y) tends to zero,
take the t_q-radical Lⱼ of Yⱼ. The quotient Qⱼ belongs to
Filt Sub B₀, and y[Qⱼ] is nonpositive and o(ℓ(Yⱼ)) by (2)
and the bound on y[Lⱼ]. On submodules Z of single summands of
B₀ we have

    0 ≤ −q[Z] ≤ C (−y[Z])

by stability and finiteness of the class list. The bound passes
to Qⱼ by filtrations. Thus q[Lⱼ]=o(ℓ(Yⱼ)) by (2). This is the
maximum q-weight of a submodule since Lⱼ is the strict radical,
contradicting (3) at q.

## 3. Existence and location of the limit

Fix a maximal M(x). The closed convex hull of the projected classes

    [Y]/ℓ(Y) modulo P,             0 ≠ Y in M(x),

contains zero. Otherwise strict separation gives a weight killing
P uniformly positive on these classes. All nonzero proper quotients
of the Sᵢ belong to M(x) since x is in the relative interior of D.
Consequently this separating weight is in the relative interior
too, and can be taken rational by the uniform margin. At this weight
z maximality gives M(x)=t_z=M(z), excluded just as in §1.

Approximate convex combinations by normalized direct sums, giving
a sequence Yⱼ in M(x) satisfying (2). Thus h_{Yⱼ}(x) tends to zero
since its numerator is x[Yⱼ] by the quotient inequalities. We can
ensure in addition

    Yⱼ in U ∩ R ⊆ {}^⊥S ∩ S^⊥.                                      (4)

Indeed U already works by (1). For R take the B-radical Lⱼ of Yⱼ.
Each p[Lⱼ] is nonnegative and x[Lⱼ] ≤ x[Yⱼ]=o(ℓ(Yⱼ)), so each
p[Lⱼ]=o(ℓ(Yⱼ)) by relative interior. Thus [Lⱼ]/ℓ(Yⱼ) approaches
P. If along a subsequence the remaining quotient had length
o(ℓ(Yⱼ)), the Lⱼ would satisfy (2) by the Ext¹ bound in §2. But
h_{Lⱼ}(p)=p[Lⱼ]/ℓ(Lⱼ) since Lⱼ belongs to T_p, violating (3).
Thus the quotients have length bounded below by a positive fraction
of the original length. Replace Yⱼ by them, discarding finitely
many terms. They stay in M(x), satisfy (2) and give (4).
Their lengths tend to infinity since any bounded length subsequence
would give an actual nonzero class in P in M(x).

The functions h_{Yⱼ} are uniformly Lipschitz since all normalized
submodule vectors are bounded. Pass to a subsequence converging
locally uniformly to h, nonnegative, positively homogeneous and
convex. Its zero set in D is a closed convex cone containing x.
By §2 it avoids the relative boundary except at zero. It also
meets the entire real silting support only at zero. Indeed if a
point y lies in the relative interior of a presilting cone, the
submodule maximum is additive in the generating rays there.
In detail, for each module take its t_y-radical. The strict
torsion class and its right perpendicular are constant on that
relative interior by the presilting torsion pairs, so this same
submodule maximizes every weight there and by continuity each ray.
The rays lie in D if y does, by the same maximum formula on Sᵢ
and the equality y[Sᵢ]=0. Additivity passes to the limit, so
h(y)=0 would give zero on a covered rational ray, contrary to (3).

## Canonical implications

In a minimal failure the interior obstruction is necessarily a
limit of classes orthogonal to S on both sides. Its instability
function is strictly positive on the silting support and on the
boundary in a compact section of D. The argument does not imply
that any rational weight lies in the zero set or that an actual
module of nonzero class in P is semistable there.
