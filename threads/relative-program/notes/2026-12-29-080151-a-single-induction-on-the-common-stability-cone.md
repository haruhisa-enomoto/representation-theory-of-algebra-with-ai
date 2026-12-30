# A single induction for the missing weight

Date: 2026-12-29T08:01:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives a shorter proof of the [missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md).
It uses the common stability cone of a semibrick. On each proper
face, induction applies twice, to its stable factors in the ambient
category and to the original semibrick inside their extension closure.
The two dimensions add up to the dimension we started with.

Use finite right modules over a finite-dimensional algebra A over
any field. A weight is a real linear form on the composition lattice.
Write Tₓ, tₓ for the modules of nonnegative, respectively strictly
positive, weight on all nonzero quotients. Write Fₓ for the modules
of nonpositive weight on all submodules. Then J(x) = Tₓ ∩ Fₓ is the
abelian category of semistables. Its simple objects are called stable.
A weight is covered if it belongs to the two-term silting fan.
Perpendiculars in module categories use Hom. Write u[M] for the
value of u on the class of M.

For a pointed rational polyhedral cone D, a solution will mean a
nonzero rational x in D outside the fan such that

    v ∈ span(smallest face of D containing x),  v[J(x)] ≥ 0
                      imply  v ∈ ℝx.                               (1)

The inequality means nonnegativity on every object. For the cone

    K(W) = {x : W ∈ Fₓ}

of a sincere module W, and for any face D of it, the span condition
says exactly that v vanishes on all x-tight submodules of W, those
of weight zero. Indeed these are the active inequalities. There are
only finitely many submodule classes. Sincerity makes K(W) pointed
by considering a composition series.

## 1. Passing to a common stability cone

**Theorem.** If the left Hom-perpendicular of W is not functorially
finite, K(W) contains a solution. More generally a nonzero face
contains a solution if its perpendicular below is not functorially
finite.

Starting on the given face, we first obtain a sincere direct sum
S of pairwise Hom-orthogonal bricks Sᵢ with the following properties.

* Its common stability cone D = {x : S ∈ J(x)} is a face of the
  given face.
* The Sᵢ are stable at each relative-interior point of D.
* V = {}^⊥S is not functorially finite.

Initially use D for the given face, as in [the face theorem, §1](2026-12-29-011905-the-perpendicular-attached-to-a-face-of-the-submodule-inequalities.md#1-the-finite-module-and-the-presentations).
At an interior point relative to D let L be the largest tight
submodule of W. Let S be the sum of the distinct stable factors of
L and put R=W/L. For the full cone simply start with S=0, R=W.
We have Hom(S,R)=0 and

    D = {x : S ∈ J(x), R ∈ Fₓ},          V = {}^⊥(S ⊕ R).

Indeed the active rows are the semistable subobjects of L and stay
tight throughout D. Use a composition series there and lift subobjects
of R to W. The converse follows by filtration. By definition the
face perpendicular tests all W/L′ for tight L′ at this point.
It equals V since those W/L′ are extensions of R by modules
filtered by S, and each Sᵢ embeds into some W/L′.

Assume V is not functorially finite. Write N for this initial
S ⊕ R and V₀ for its perpendicular. We preserve only two things
as we pass to smaller faces. The new test modules will be sums
of submodules of N, and the new cone will stay inside K(N).

Shrink R to a sum of nonzero submodules Rⱼ preserving D, minimizing
the counts in each length lexicographically from largest down.
Modulo the span of the [Sᵢ], the nonzero submodule classes
of the Rⱼ and the nonzero proper submodule classes of the Sᵢ
generate a pointed cone, by strict negativity at an interior point.
The class of each Rⱼ is outside the cone of all the other rows.
Otherwise replace Rⱼ by representatives of its proper submodule
classes. Thus each cuts out a facet on which only that additional
row is tight in the relative interior. The Rⱼ are pairwise
Hom-orthogonal bricks and Hom(Rⱼ,S)=0. A contrary map would express
[Rⱼ] as kernel plus image using the other rows.

If there is an Rⱼ, pass to its facet and move it into S. Repeat
with the remaining sum as R. Each step lowers dimension. Sincerity
of the combined list persists by pointedness of D. When R is empty
we have the first two properties.

The final V={}^⊥S contains V₀ since the Sᵢ embed in N. If V
were functorially finite, the Sᵢ[1] would be simple in its tilt,
as recalled below. Give these simples size zero and the others
size one. This gives a weight w nonpositive on V^⊥ and positive on
nonzero V, since an ordinary object of V has no shifted subobject
in the tilt. Hence w belongs to the final D and thus to K(N).
Every map from V to N vanishes, as a nonzero image would have
both positive and nonpositive weight. Thus V=V₀, a contradiction.

## 2. Two elementary facts on tilts

Write H(U)=U^⊥[1] ∗ U for the tilted heart at a torsion class U.
In extension notation the subobject comes first. Use the usual
identification of Grothendieck groups by alternating cohomology.
We use the [length criterion for tilts](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
For functorially finite U this heart is equivalent to the category
of finite modules over a finite-dimensional algebra, and conversely
finite length of the heart gives functorial finiteness. We call such
a category a finite module category.
We also use the [two-term completion facts](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md).
At a covered weight, H(tₓ) is such a heart and J(x)[1] is Serre in
it, so the simple classes of J(x) are independent. A presilting
presentation on a covered rational ray evaluates invertibly on
J(x). Coverage is preserved by ordinary duality and negating the
weight, by dualizing two-term projective presentations with the
degrees reversed. Conversely a rational weight nonnegative on
H(U) for functorially finite U is covered. In the two-term silting
correspondence the evaluation classes of the silting summands are
the simple multiplicities of that heart up to positive factors.

For a semibrick sum B put

    V_B = {}^⊥B,       T_B = Filt Fac B,       A_B = T_B ∩ V_B.

Here Filt denotes extension closure, Fac denotes quotients of
finite sums and Sub denotes submodules of finite sums. If V_B is functorially finite, the Bᵢ[1] are simple
in H(V_B). Indeed a nonzero quotient comes from a map Bᵢ→Y with
Y in V_B^⊥ and cokernel in V_B. A nonzero map Y→B exists and
cannot kill the image, so the composite splits the original map.
The same simplicity holds in H(A_B) if T_B is functorially finite,
and A_B is then functorially finite by
[the smaller tilt](2026-12-29-010334-deleting-a-left-finite-part-of-the-test-semibrick.md#1-the-smaller-tilt).
Briefly, the Bᵢ are simple in H(T_B) since any nonzero map to Bᵢ
from T_B is onto with kernel in T_B, by induction on a filtration
by quotients of sums. Tilt again, with torsion-free class the
Serre subcategory Filt B. This produces H(A_B), a length heart
since this Serre class is supported on a subset of vertices.

We will use the following composition rule for either U=V_B or
U=A_B in these cases. Put J=Filt B. If R is a functorially finite
torsion class in J, then U ∗ R is a functorially finite torsion
class in mod A. A shifted simple Sᵢ[1] of the internal tilt at R
stays simple in the resulting tilt. Indeed J[1] is Serre in H(U).
The inverse tilt moving the torsion class R[1] to degree zero
has the form

    (U^⊥ ∩ R^⊥)[1] ∗ U ∗ R,

since the right perpendicular of R[1] in H(U) is the product
of the first two factors. Thus it lies in ordinary degrees −1,0
and is H(U ∗ R) by the tilt correspondence. The torsion class
R[1] in H(U) is functorially finite since it is generated under
quotients of sums by one object in the Serre category. Thus
the new heart is length.
A quotient of Sᵢ[1] in this new heart is induced by a map in H(U)
from Sᵢ[1] to an R[1]-free object with cokernel in R[1].
Its target belongs to J[1] by extension closure, so the quotient
is already internal.

## 3. Induction on the common cone

We prove that if D for S contains no solution of (1), then
**both** Filt Sub S and Filt Fac S are functorially finite.
In particular V is functorially finite. It suffices to prove this last assertion,
since the opposite algebra interchanges the two statements and
negating weights preserves the problem.

Induct on d=dim D. In dimension zero the Sᵢ are ordinary simples
and the result holds. On a ray coverage is forced by (1). In
general **every extreme ray p is covered**. The stable factors of
S at p exhaust the simples of J(p). Indeed their classes span the
hyperplane of p by the tight rows, and the simple classes are
independent. For d=1 these factors are the Sᵢ. Then V=tₚ.
To see this, the tilt H(tₚ) has a simple in tₚ since p has
both signs by sincerity and tₚ is subobject-closed in this heart.
The other simples are already accounted for by the shifts of the
n−1 simple types of J(p), where n is the rank of A. A nonzero
tₚ-free quotient of an object of V would, after shifting, have
a simple quotient, impossible by degrees and orthogonality.

Suppose d≥2. For a nonzero proper face G let B be the sum of the
distinct stable factors of S at a relative-interior point.
Its common cone is precisely G. Indeed the active submodules
of S have filtrations by these factors, and a fixed composition
series in the semistable category stays tight on all of G.
Thus induction gives both finiteness conditions on B since every
face of G is a face of D. By §2, J=Filt B is a finite module
category, with simple classes
independent in the original lattice. They span the annihilator of
G since they occur as differences of tight rows and conversely.

**Apply induction again in J.** In J the Sᵢ are sincere together
and stable at the restriction of a relative-interior point of D.
Their common cone has dimension d−dim G. Indeed their classes
cut out its span, by strictness of all proper submodule inequalities,
and restriction to J is onto with kernel span G.

Here is why a solution u in J would give one in D. A small finite
list of u-semistables suffices to test (1) internally, by compactness
of the unit sphere modulo ℝu in the indicated span. For each extreme
ray p of D restricting to a positive multiple of u, include also
a u-semistable which is not p-semistable in mod A. We justify this
choice just below. Impose semistability of this finite list on D and
require the restriction of the weight to be a nonnegative multiple
of u. The resulting cone has a ray x extreme in it with nonzero
restriction. Indeed lift u rationally and add a large multiple of a
rational relative-interior point of G. The only submodule inequalities
without slack at the latter are internal inequalities in J, since
a tight submodule of an object filtered by B belongs to J.

For v in (1) at x, its restriction to J is proportional to u by the
internal test. Tight internal submodules of S are x-tight, and the
listed modules are x-semistable. Thus v kills each listed module.
It kills their tight submodules too, by nonnegativity on submodule
and quotient. All active equations for the new cone now hold on v,
so v belongs to ℝx. A covered x satisfying (1) must be extreme
already in D. Indeed every simple of J(x) must occur in S, since an
absent simple would give a nonnegative multiplicity functional
violating (1) by independence. And their classes must span the
hyperplane of x by (1). Thus the active rows have rank n−1.
Our additional tests exclude all such rays.

For the promised choice, suppose every u-semistable were
p-semistable. Restrict a presilting presentation for p to J.
This gives a two-term projective complex f on J of class a
positive multiple of u acyclic on J(u). Indeed projective
evaluations restrict to exact functors on a finite module category,
hence are still projective evaluations by the tensor description
of such functors. This is impossible by the following short argument.

* In H(tᵤ) the shifted semistables form the Serre kernel of the
  nonnegative integral size given by a scaling of u. The quotient
  is length and has one simple, since its Grothendieck group has
  rank one by (1). That simple has representatives both in tᵤ and
  in Fᵤ[1]. Take a simple subobject after localization of a positive
  ordinary simple and a simple quotient of a shifted negative one.
  These signs exist by missingness. Subobjects and quotients lift
  under a Serre quotient, and tᵤ is closed under heart subobjects,
  Fᵤ[1] under heart quotients.
* RHom(f,−) identifies the two evaluations since it kills the Serre
  kernel. Their possible cohomological degrees intersect only in
  zero. Lifting composition series now gives concentration in degree
  zero on the entire heart. In particular for M=H⁰f one has
  Hom(M,Fᵤ)=0 and H¹ RHom(f,M)=0 since M belongs to tᵤ.
  This last group is Hom(f,f[1]) by the two-term degrees. Thus f is
  presilting, contradicting missingness.

This completes the second application of induction. It gives both
finiteness conditions on S inside J.

## 4. Maximal classes are separated from the boundary

Suppose V is not functorially finite. Normalize D on a rational
compact section P and put M(x)=V ∩ Tₓ. Each M(x) is contained in
a maximal such class. Indeed conditions of containing fixed modules
are closed by quotient inequalities, so a chain has an upper bound
by compactness. Let U range over the functorially finite torsion
classes inside V making the Sᵢ[1] simple in H(U).

**No maximal M(x) is contained in U.** Since U is strictly smaller
than V, take a nonzero member of V ∩ U^⊥ by torsion decomposition.
A simple quotient of its shift in H(U) must be C[1] outside the
Sᵢ[1], by degrees and orthogonality. Then C belongs to V by
simplicity, and every proper quotient of C belongs to U. Otherwise
passing to its U-free quotient and shifting gives a nonzero proper
heart quotient. Give size zero to C[1] and all the Sᵢ[1], and one
to the remaining simples. This is nonzero since d≥2. The resulting
weight lies in D since it is nonpositive on U^⊥ and kills S. Its
class M contains U and C, a contradiction.

For a proper nonzero face G use B,J from §3. The composition rule
gives two choices of U, with superscript J meaning internal to J,

    U⁺ = V_B ∗ V_Sᴶ,              U⁻ = A_B ∗ A_Sᴶ.

Both lie in V since S is filtered by B. On the relative interior
of G we have M(x) ⊆ U⁺. Indeed the V_B-free quotient of a member
of M(x) is filtered by submodules of the Bᵢ. Its weight is
nonnegative, so every nonzero piece is a whole Bᵢ by stability.
The quotient lies in J and still in V. Thus every x giving a
maximal class is interior relative to D.

**At such x no U is contained in tₓ.** Otherwise use the weight w
giving size zero to the Sᵢ[1] and one to every other simple of H(U).
For small ε>0 put y=x−εw in D. This weight is uniformly positive on
nonzero U after division by ordinary length, by testing the finitely
many quotient classes of a generator. It is also uniformly positive
on nonzero R in M(x) ∩ U^⊥. Indeed x[R]≥0, and R[1] has no simple
quotient among the Sᵢ[1]. Hence its heart length is bounded by a
constant times −w[R], by a projective cover in the finite module
heart. Ordinary length of R is bounded by a fixed multiple of heart
length using the finitely many simple classes. Taking U-radicals
gives the uniform bound on M(x).

Thus M(x) ⊆ tᵧ ⊆ M(y), so equality holds by maximality. Now a
small positive multiple of ordinary length subtracted from y
strictly separates tᵧ and Fᵧ, with uniform margin after division by
length. Rational approximation and scaling give a positive integral
size on H(tᵧ). This makes it length. The Sᵢ[1] are simple there
because the shifted semistables are Serre and y is interior.
Consequently M(x)=tᵧ is itself one of the U, already excluded.

## 5. One rational point

For every proper nonzero face G remove from P the open set
O_G where the weight is strictly positive on nonzero A_B.
It is given by finitely many strict rational inequalities by
functorial finiteness. It contains the relative interior of
G on the section. Indeed members of T_B have filtrations by
quotients of the Bᵢ and weight zero would force a filtration
by whole Bᵢ, impossible in A_B outside zero. Every maximal
point survives. At such a point every nonzero member of A_Sᴶ
has strictly positive weight by the same filtration argument,
now using stability of the Sᵢ. Membership in O_G would give
U⁻ ⊆ tₓ, excluded in §4.

The remainder E is a nonempty finite union of rational polytopes
in the relative interior of P. Take an extreme point x of its
convex hull. It belongs to E and is rational. Take z giving a
maximal class with M(x) ⊆ M(z). Then z is in E and

    x + ε(x−z) ∈ E   for small ε>0.

Indeed for each G, any negative test on A_B stays negative.
Otherwise A_B ⊆ M(x) by quotient closure, and a nonzero member
of A_B of value zero at x has nonnegative value at z. This keeps
the new point out of O_G. Extremality gives z=x. Consequently
x is the only point of P with M containing M(x).

For v as in (1), x+εv belongs to D for small ε>0. By
[one-sided perturbation](2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
Tₓ is contained in T at the new point. Hence normalizing it
gives x, proving (1). For convenience the estimate behind this
step takes just one filtration. Scale x to be integral and take
the tₓ-radical of an injective cogenerator. In H(tₓ) it admits a
finite filtration whose factors B have positive size x[B] and
all nonzero subobjects of B have the same size. Successively
take a subobject of least positive size and absorb the largest
size-zero subobject of the quotient. Such a largest subobject
exists by taking the largest tight submodule of the negative
cohomology and shifting. The initial object has no nonzero
size-zero subobject by degrees. Each member of tₓ embeds in
the heart into a sum of copies of this radical by ordinary
embedding and quotient closure. Intersect with the filtration.
Each nonzero factor has class [B]+[N] with N semistable since
the quotient in B has size zero. Thus its v-value is at least
v[B], giving the desired uniform choice of ε. The remaining
quotient of each member of Tₓ by its tₓ-radical is semistable,
which finishes the estimate.

Finally x cannot be covered, since (1) would force an extreme ray
of D by §3 whereas x is interior and d≥2. This contradiction
proves the induction and the missing-weight assertion of §1.
Here a perpendicular to a finite module is compact (generated by
one module under quotients of sums and extensions) exactly when
it is functorially finite, by bicompactness.

## 6. Location on a minimal face

Suppose a solution x is in the relative interior of a face with
functorially finite perpendicular V. Use S,R from the beginning of
§1 on that face. The Sᵢ[1] are simple in H(V) by the same argument
as in §2, since Hom(S,R)=0. Give them size zero and the other
simples size one. This weight w kills all tight rows. It is
nonnegative on J(x), since each stable type outside the Sᵢ belongs
to V by stability and the strict submodule inequalities on R.
Thus w is proportional to x. The class tₓ is nonzero since
nonpositive coordinate weights are covered. Also tₓ ⊆ V and w
is positive on its nonzero members, so the proportionality is
positive. Now x is covered by §2, impossible. Hence on a face
minimal with noncompact perpendicular the solution is interior
relative to that face.
