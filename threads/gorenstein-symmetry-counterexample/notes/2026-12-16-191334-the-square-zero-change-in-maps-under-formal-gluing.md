# Replacing an ambient category by formal gluing

Date: 2026-12-16T19:13:34+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let 𝓒 be an idempotent-complete proper k-linear category over a
field, with a dg enhancement, containing a thick subcategory 𝓤.
We assume every finite-valued right or left module on 𝓒 is
perfect. This holds for smooth proper 𝓒 and also for per Γ
with Γ finite-dimensional of finite global dimension over any
field. It gives a Serre equivalence Σ by representing the duals
of representables on the two sides. Write Λ=Σ⁻¹. Set

    𝓕 = Funᵉˣ(𝓤ᵒᵖ,per k),         ∂𝓤 = (𝓕/𝓤)^idem,
    𝓧 = (𝓒/𝓤)^idem,               𝓓 = 𝓧 ×_{∂𝓤} 𝓕.

Use the induced functor from 𝓧, via the restriction of Yoneda
r:𝓒→𝓕. See [formal gluing](2026-12-16-190554-formal-gluing-in-one-direction-and-inverse-serre.md) for the geometry.
Use homotopy pullbacks and derived operations throughout.

**Replacement theorem.** There is a comparison F:𝓒→𝓓 over 𝓧,
identifying 𝓤 with the kernel of 𝓓→𝓧. The image of F thickly
generates. The quotient by 𝓤 still gives 𝓧 up to summands.
In particular F preserves every localizing invariant. The
following conditions are equivalent.

1. For each X,Y in 𝓒 the tensor in (1) below has finite total
   cohomology.
2. The new ambient category 𝓓 is proper.

If these hold, all finite-valued modules on 𝓓 on either side
are perfect. Its **ambient** inverse Serre functor preserves
𝓤. In particular 𝓤 has an intrinsic left Serre functor.
If 𝓒 is smooth the two conditions are also equivalent to
smoothness of 𝓓.

For 𝓤=per left R and r essentially surjective onto Dᵇ(R-mod),
condition 1 has the following form. Write u for the image of R.
One needs id(_R R)<∞ and

    cofib[𝓒(X,u) → RHom_R(rX,R)] ∈ per right R     for every X.

The first requirement cannot replace the second, even for
two-sided Gorenstein algebras (§5). On any thick generating
set of 𝓒 it suffices to check its members. The point of the
criterion is that the cofibres need only be perfect, whereas
the old ambient inverse Serre preserves 𝓤 exactly when they
are zero, by [the original comparison](2026-12-16-190554-formal-gluing-in-one-direction-and-inverse-serre.md).

## 1. The open category is unchanged

Write p:𝓓→𝓧, s:𝓓→𝓕. The kernel of p consists precisely of
the representables coming from 𝓤 in 𝓕, with zero other component.
For U∈𝓤 and Z∈𝓓 the maps in both directions between FU and Z
are just the maps in 𝓕 between U and sZ. For any Z,Z′ the
fibre of the map

    𝓓(Z,Z′) → 𝓧(pZ,pZ′)

is the fibre on maps in the other leg 𝓕→∂𝓤. This is the
derived composition through 𝓤, using the [coend calculation](2026-12-16-190554-formal-gluing-in-one-direction-and-inverse-serre.md#2-maps-and-objects-in-the-pullback).
By the observation for FU this is also the derived composition
through 𝓤 in 𝓓. Hence the induced quotient is fully faithful.
Its image generates by pF=q, the original quotient. The same
argument shows F(𝓒) thickly generates 𝓓. Indeed a further
quotient killing F(𝓒) kills 𝓤 and then all of 𝓧. Applying
localization to the two rows for 𝓤 gives the statement about
localizing invariants.

## 2. Finiteness of the replacement

Write Δ for the diagonal bimodule, with Δ(X,Y)=𝓒(X,Y).
On the old category set

    E(X,Y)=𝓓(FX,FY),                   J=cofib(Δ→E).

Comparing the two fibres on passing to 𝓧 gives

    J(X,Y) ≃ 𝓒(−,Y)|𝓤 ⊗_𝓤 cofib[𝓒(X,−)|𝓤 → 𝓕(rX,−)|𝓤].              (1)

In fact the first factor in the new fibre agrees with the old
one by Yoneda. In particular J(U,Y)=0 and

    J ⊗_𝓒 J = 0.                                                       (2)

For (2) compose J(X,Z) and J(Z,Y) by a derived coend in Z.
The first has only representable factors 𝓒(U,Z) there, forcing
evaluation of the second at U. No splitting of Δ→E is asserted.

By generation and properness of 𝓒, properness of 𝓓 is exactly
finiteness of (1) on all pairs. Suppose this holds. The
projection s:𝓓→𝓕 is restriction of Yoneda to 𝓤, by the
description of maps out of FU. As 𝓓 has the same quotient and
the same restriction on 𝓤, formal gluing for this new ambient
category is an equivalence. Indeed the induced equivalence on
open categories intertwines the maps to ∂𝓤, by their defining
descent. Once we prove the duality assertion in §3, the
[formal gluing criterion](2026-12-16-190554-formal-gluing-in-one-direction-and-inverse-serre.md) then gives invariance
under inverse Serre.

Here is also a direct proof of the necessity of an intrinsic
left Serre functor. The right module X↦𝓕(rX,U) is finite-valued
for each U in 𝓤 by properness of 𝓓. It is represented by some
V in 𝓒. On arbitrary 𝓒-modules this represents the right adjoint
to restriction evaluated at U, since mapping into V and mapping
the restriction into U turn colimits into limits. Hence
ΛV is in 𝓤, by testing on the modules vanishing on 𝓤 and
using extended Serre duality, as in the formal gluing criterion.
On 𝓤 this gives 𝓤(ΛV,−)≃D 𝓤(−,U), as required.

When 𝓤=per R, the intrinsic condition says exactly that
DR is perfect on the right. Indeed left Serre sends U to
the inverse Nakayama image of U included among bounded injectives,
and conversely the Serre test at R forces such an injective
resolution by usual duality. Explicitly if L is the left Serre
functor, DLᵛ≃R on the object R, where Lᵛ=RHom_R(LR,R)
is right-perfect, by testing the pairing on the regular
object with its actions. This gives Lᵛ≃DR. With finite
left dimension the cofibres in the statement are bounded
finite right complexes. Formula (1) tensors such a cofiber
over R with rY. Perfection suffices, and is necessary by
taking rY the sum of the simples and using minimal resolutions.

## 3. Why the comparison controls all modules

In the rest of the proof products of bimodules are derived
compositions. The old objects suffice for module calculations
by generation. Thus we may use the category with the same
objects as 𝓒 and maps E for 𝓓, i.e. the algebra E under Δ
for composition over 𝓒. In bimodules over E there is a triangle

    E J E → E E → E → .                                               (3)

The middle map is multiplication. One way to see it is the
relative two-sided bar resolution, with terms E^{m+2} over
𝓒 and multiplication of neighbors. Its realization is E
by the extra unit degeneracy on restriction. In the skeletal
filtration the length m graded term is E J^m E[m]. Indeed
the degenerate terms are obtained by inserting the unit in
at least one of the m middle slots. Their total cofiber is
the tensor of the m unit cofibres, by exactness in each factor.
Equivalently take a relatively cofibrant dg model and normalize
the two-sided bar. Equation (2) kills all terms with m≥2,
giving (3).

Assume 𝓓 proper. Every finite-valued module M over E restricts
to a perfect one over 𝓒. Applying (3) to M expresses it by the
inductions of this restriction and of its product with J. The
latter product is finite-valued since J is and the restriction
is perfect. Thus both inductions are perfect over E. The same
proof applies on both sides. This proves the assertion about
duality used in §2.

## 4. Detection of smoothness

Assume 𝓒 smooth. The middle term of (3) is the induction of
its diagonal on both sides and so is perfect. If 𝓓 is proper
then J is perfect over the enveloping category of 𝓒, since it
is finite-valued and that enveloping category is smooth.
For this last fact tensor the two finite constructions of the
diagonals, and apply the result to a finite-valued module.
Thus the first term of (3) is perfect and 𝓓 is smooth.

Conversely if 𝓓 is smooth, (3) makes E J E perfect over the
enveloping category of E. This detects perfection of J over the
old enveloping category. Here is the argument for any bimodule
P with E P E perfect. The functor RHom(P,−) commutes with
filtered colimits on restrictions of bimodules over E by
adjunction. Every old bimodule M fits functorially into

    M → E M → J M → .

The second term is induced on the left and the third is
canonically isomorphic to E J M by (2). Now apply the analogous
triangle on the right to both of these terms, keeping their
left E-actions. This expresses M by finitely many fibres of
restrictions of bimodules over E, functorially in M, using
only functors commuting with colimits. Since filtered colimits
are exact, RHom(P,−) commutes with them on all bimodules, as
claimed. Apply this to P=J. Properness of 𝓒 makes perfect old
bimodules finite-valued. Thus (1) is finite and 𝓓 proper.

## 5. Why the extra condition matters

Let A=k[ε]/(ε²), H=k(1→2), R=A⊗ₖH, using left modules with
representations in the arrow direction. Both regular dimensions
of R are finite, since A is symmetric and H hereditary. Let
M=⊕_{j=1}^{ℓ} R/(rad R)^j for the Loewy length ℓ. Use
Γ=End_R(M)ᵒᵖ, 𝓒=per Γ and 𝓤 the summand category generated
by the projective for R. This is Auslander's finite global
dimension construction, as stated in
[Tsukamoto](https://arxiv.org/abs/1805.08085v2), local
arxiv-source.tex lines 169–171, with sides exchanged if needed.
The quotient Γ/rad Γ is split, by the directed path basis and
the simple tops of the truncated indecomposable projectives.
Thus 𝓒 is smooth proper. In detail, the split simple bimodules
have finite projective resolutions by exterior products, so
the same holds for the diagonal. The functor r is ordinary
idempotent restriction and is onto the bounded category by
lifting bounded complexes termwise as in
[the corner comparison](2026-12-16-140631-gluing-along-the-singularity-category-recovers-an-ordinary-endomorphism-algebra.md#3-when-is-the-resolution-of-finite-global-dimension).

Take X the projective for k⊗S₁, a summand at j=1, where k is the
simple of A and S₁ the source simple of H. The map of §2 is
inclusion of the ordinary Hom in the derived Hom, by the
endomorphism algebra description. Its cofiber has only the group

    Ext¹_R(k⊗S₁,R) ≃ k⊗Ext¹_H(S₁,H)

in degree one. The second factor is nonzero, by applying Hom
to the projective resolution at the source, and the first
factor is Hom_A(k,A). This uses symmetry of A and the exterior
product calculation. Restriction to A detects infinite projective
dimension, since R is free over A and k has the periodic resolution
by ε. Thus the replacement is neither proper nor smooth. This
example distinguishes the finiteness of each term in the
coefficient from finiteness after the derived tensor in (1).
