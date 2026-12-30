# One filtration at a face of the weight cone

Date: 2026-12-29T09:24:00+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a shorter proof of [the weight theorem](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md). Only one
tilted heart at a time is used. A filtration in the original module
category replaces both compositions of tilts and both comparisons
with functorially finite torsion classes. In particular there is no
need to identify an entire length tilt with a module category.

Use finite right modules over a finite-dimensional algebra.
For a weight x write tₓ,Tₓ for strict and weak positivity on all
nonzero quotients, Fₓ for nonpositivity on submodules, J(x) for
the weight-zero objects in Fₓ. For a torsion class U put
H(U)=U^⊥[1] ∗ U, the HRS tilt with the subobject first, and
Hₓ=H(tₓ). Perpendiculars use Hom. Abbreviate functorially finite
to f.f.

**Theorem.** If W is sincere and {}^⊥W is not f.f., there is a
primitive integral θ with W∈F_θ and H_θ of infinite length such that

    v[L]=0 for θ-tight L⊆W,   v[J(θ)]≥0   imply   v∈ℝθ.            (1)

Tight means weight zero. On the cone {x:W∈Fₓ} the first condition
says that v belongs to the span of the smallest face containing θ.
Use this form of the test on any cone D below. It is unchanged on
passing to a face containing the point.

## Finite tests in a length tilt

Use two facts from the [Asai argument](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
First, U is f.f. iff H(U) has finite length, equivalently U=Fac M
or U^⊥=Sub N for finite M,N, using quotients or submodules of sums.
Second, in this case a full subcategory of H(U) equivalent to finite
modules over a finite-dimensional algebra contains U and U^⊥[1].
Indeed both lie among the subquotients of sums of
tI ⊕ (P/tP)[1], using the U-radical t, ordinary injective cogenerator I
and projective generator P. Use precisely this subcategory by the
local lemma on subquotients. All simple classes of H(U) are in it
and form a basis of the ordinary class lattice by alternating cohomology.

Thus if B is a list of simples of H(U) in ordinary degree zero,
the torsion class U ∩ {}^⊥B is f.f. Take the sum of projectives for
the complementary simples in this subcategory. Its ordinary H⁰
generates the class under quotients of sums, since H⁰ preserves
epimorphisms and maps to B are computed on H⁰. Dually for a list
B[1] of shifted simples, U^⊥ ∩ B^⊥ is f.f. For rational x apply
this to the simples of the Serre subcategory J(x)[1] of Hₓ.
If Hₓ has finite length then Tₓ^⊥=Fₓ ∩ J(x)^⊥ is f.f. This proves
invariance of finite length under duality and sign reversal, by
applying the implication also on the opposite side.

For a finite semibrick B put

    V_B = {}^⊥B,       T_B = Filt Fac B,       A_B = T_B ∩ V_B.

Here Filt is extension closure and a semibrick is a direct sum of
pairwise Hom-orthogonal bricks. The Bᵢ[1] are simple in H(V_B).
Indeed a nonzero quotient is induced by Bᵢ→Y with Y∈V_B^⊥ and
cokernel in V_B. A nonzero map Y→B exists and cannot kill the
image, so Bᵢ→Y splits by the semibrick property and its complement
vanishes since it belongs to both halves. Dually the
Bᵢ are simple in H(T_B). If T_B is f.f. we deduce that A_B is
f.f. and J=Filt B is a finite module category, being Serre in the
subcategory above. Moreover

    T_B ∩ A_B^⊥ = J.

A nonzero member of the intersection maps nontrivially to some Bᵢ.
In H(T_B) this is an epimorphism with kernel in T_B by simplicity
and closure under heart subobjects, hence an ordinary epimorphism
with the same kernel. The kernel stays in A_B^⊥, giving the assertion
by induction. The reverse inclusion follows from the definitions.

## Reduction and induction

By [reduction to simultaneous stability](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md#reduction-to-simultaneous-stability)
pass to a face D={x:S∈J(x)} for a sincere semibrick S, stable
summand by summand throughout its relative interior, with V_S
not f.f. The reduction uses only the shifted simplicity just proved.
In brief, from W retain submodules whose inequalities define
the cone, minimizing counts lexicographically from greatest length
down. Each retained whole module cuts a facet by minimality, since
otherwise its proper submodules suffice. On such a facet move
that module to the list S of stable modules and repeat with the
remaining inequalities in the new span. When none remain,
pointedness gives sincerity. If V_S were f.f., giving size zero
to Sᵢ[1] in H(V_S) and one to other simples gives a weight in D
strictly positive on nonzero V_S, forcing V_S={}^⊥W by images.

Assume every rational ray in D passing (1) gives a length tilt.
We prove V_S and T_S f.f. by induction on d=dim D. By duality
it suffices to prove this for V_S. We recall the
[dimension argument](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md#induction) to make the inputs explicit.

* Precisely the extreme rays pass (1) among rational rays. Indeed
  at a passing θ the simple classes of J(θ) are independent by the
  length tilt. They span the hyperplane of θ by (1), and all occur
  in S. Otherwise the multiplicity of an absent simple violates
  (1). Thus tight rows span that hyperplane. For d=0 the Sᵢ are
  ordinary simples. For d=1 the shifted Sᵢ account for all but one
  simple of H_θ. The last belongs to t_θ by taking a simple subobject
  of a positive ordinary simple. Both signs occur by sincerity.
  Thus V_S=t_θ, since a nonzero t_θ-free quotient in V_S would
  shift to an object with no simple quotient.
* For d≥2 let G be any proper nonzero face and B the stable factors
  of S in its relative interior, without repetitions. Their common
  cone is G by the tight rows, so V_B and T_B are f.f. by induction.
  In J=Filt B the common cone of S has dimension d−dim G. Indeed
  restriction is onto with kernel span G by independence of the
  Bᵢ and the tight rows. In both spaces the Sᵢ cut out the span.
* Thus V_S inside J is f.f. by induction too. To recall the lifting
  step, if a rational internal u passing (1) has infinite-length tilt, take
  finitely many u-semistables testing (1) by compactness of a sphere
  modulo ℝu. For each extreme p of D restricting to a positive
  multiple of u add a u-semistable failing p-semistability. Otherwise
  the inclusion of J followed on derived categories by tilted H⁰
  at p and quotienting by J(p)[1] inverts all denominators of the
  internal heart quotient at u. It sends its unique simple to a
  nonzero object by taking a representative of positive u-weight
  from the strict torsion class. Indeed the ordinary p-torsion
  part has positive p-weight since the quotient has weight ≤0.
  Such a representative exists by the length criterion since u
  has both signs. A one-sign weight has strict class zero or
  generated by projectives.
  This contradicts its infinite-dimensional endomorphism ring by
  [the length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md). Impose semistability of the list
  on D and restriction to the ray of u. A lift exists after adding a
  large relative-interior vector of G, since tight submodules there
  are internal. Take an extreme ray with nonzero restriction.
  A v in (1) restricts to a multiple of u, hence kills every listed
  object and its tight submodules by the signs. These active equations
  force proportionality by extremality. This contradicts the first
  point since the additional tests exclude the old extreme rays.

## One filtration excludes every boundary region

Suppose V_S is not f.f. Use a compact rational section P of D,
and M(x)=V_S ∩ Tₓ. Every M(x) is contained in a maximal one by
compactness, since testing membership of a fixed module is closed.

**For maximal M(x) no weight in D is uniformly positive on M(x).**
Uniformly positive means bounded below by a positive multiple of
ordinary length. Otherwise take such a y in the relative interior
of D by small perturbation. Then M(x)⊆tᵧ⊆M(y), hence equality.
Subtracting a smaller multiple of length separates tᵧ and Fᵧ with
uniform margin. Rational approximation gives a positive integral
size in Hᵧ, making it length. The Sᵢ[1] are simple there since
J(y)[1] is Serre. As tᵧ is f.f. and properly contained in V_S,
take a nonzero object of V_S ∩ Fᵧ by torsion decomposition.
A simple quotient of its shift is C[1] outside the Sᵢ[1]. Thus
C∈V_S, and all its proper quotients belong to tᵧ by simplicity.
Giving size zero to C[1] and the Sᵢ[1] and one to other simples
gives a nonzero weight in D since d≥2. Its M contains tᵧ and C,
contradicting maximality.

For each G as above remove the open region O_G of strict positivity
on nonzero A_B. It contains the relative interior of G. Indeed a
filtration by quotients of individual Bᵢ has positive weight unless
filtered by whole Bᵢ, impossible in A_B outside zero. We claim that
**every x∈O_G admits a weight in D uniformly positive on M(x)**.

In H(T_B) give the Bᵢ size zero and the other simples size one,
obtaining a weight p. Thus p vanishes on J and is uniformly negative
on T_B^⊥. In J use the analogous
weight q giving size zero to Sᵢ[1] in the tilt at V_S internal to J.
Extend it to the original space. On V_S ∩ J it is uniformly positive
since ordinary torsion objects contain no shifted subobject. For
both bounds use the finite module subcategory above. For q the
socle avoids the killed simples, and for p the shifted objects
have top avoiding them. Length is bounded by a constant times
socle or top length using injective envelopes or projective covers.
Ordinary length is bounded in turn by a constant times heart
length using the finitely many simple classes.

For Y∈M(x) take the nested torsion radicals for A_B⊆T_B, giving
three successive factors

    D₁ in A_B,        D₂ in J,        D₃ in T_B^⊥.

Since Y/D₁ belongs to V_S, the exact sequence gives

    Hom(D₂,S) ↪ Ext¹(D₃,S).

Thus the V_S-free quotient of D₂ **inside J** has length bounded
by a constant times the length of D₃. Indeed it embeds into sums
of a fixed cogenerator N of Filt Sub_J S by internal finiteness.
A basis of Hom(D₂,N) suffices, and its dimension is bounded by a
constant times dim Hom(D₂,S) by the filtration of N. Finally Ext¹
into S is bounded by a constant times ordinary length.

Consequently q[D₂] ≥ c ℓ(D₂) − C ℓ(D₃) for fixed c>0 and C, where
ℓ denotes length. Therefore

    y = x + ε(δq − p),       0 < ε ≪ δ ≪ 1,

is uniformly positive on M(x). On D₂ and D₃ together the correction
is uniformly positive, and x is nonnegative on their sum of classes
by the quotient Y/D₁. On A_B, x already has a uniform margin by
testing quotients of its finite generator. Finally y belongs to D.
Any x-tight quotient of Sᵢ is in J, since its A_B-radical must
vanish by strict positivity and nonnegativity on the remaining
quotient. Thus p kills it and q is nonnegative on it. The other
finitely many quotient inequalities have slack.

## Taking a vertex

The remainder E=P ∖ ⋃ O_G contains every maximal point and is a
finite union of rational polytopes in the relative interior of P.
Choose a vertex x of its convex hull, and z with M(z) maximal
containing M(x). Then x+ε(x−z) stays in E for small ε>0. For
each G a negative test on A_B persists. Otherwise A_B⊆M(x) by
quotient closure, so a zero test there has nonnegative value at z.
Thus z=x by extremality, making x the unique point with M containing
M(x). For v as in (1), normalizing x+εv gives such a point by
[one-sided perturbation](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md#perturbation). Hence x passes (1),
contrary to being interior with d≥2. This proves the theorem.
