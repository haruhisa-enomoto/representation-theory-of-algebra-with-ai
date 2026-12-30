# Recognizing matched subcategories by a bimodule inside Hom

Date: 2026-12-29T13:39:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be essentially small, idempotent-complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Take a finite deflation-closed T and a finite inflation-closed U.
Write matched for the [direct bijection](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md), which agrees
with [the recursive bijection](2026-12-29-133909-comparing-first-terms-of-projective-presentations-with-the-stable-category-bijection.md). The next theorem gives a
criterion on T,U alone. Equal hulls and equal sizes both follow.

## 1. Two systems of conflations

**Theorem.** T and U are matched if and only if there exists a
subbifunctor K⊆C(−,−) on Uᵒᵖ×T with the following property.
For every u∈U and t∈T there are conflations

    u ─iᵤ→ aᵤ ─fᵤ→ bᵤ,        aᵤ,bᵤ∈T,
    cₜ ─gₜ→ dₜ ─pₜ→ t,        cₜ,dₜ∈U,                             (1)

satisfying

    K(u,t) = {maps extending along iᵤ}
           = {maps lifting along pₜ},                               (2)

    K(−,aᵤ) → K(−,bᵤ)   and   K(dₜ,−) → K(cₜ,−)   are onto.         (3)

These three conditions are symmetric. A useful consequence, even
without the closure assumptions, is the pair of inverse bases

    K₀ˢᵖ(U) ⇄ K₀ˢᵖ(T),       u ↦ [aᵤ]−[bᵤ],    t ↦ [dₜ]−[cₜ].         (4)

In particular, given finite lists, it suffices to exhibit the two
systems of conflations for the indecomposables and check (2)–(3)
on ordinary spaces of maps. The common images in (2) automatically
define a subbifunctor by using one description for each variable.

**Proof of (4).** The differences are well defined and additive.
Indeed the generator iᵤ of K(u,−) is unique after taking a
projective cover. Extra zero components add identity pairs to fᵤ.
Dually for pₜ. Write c=cₜ, d=dₜ. Extend i_c across gₜ to a map
h∈K(d,a_c) by (3). There is a conflation

    d ─(h,pₜ)ᵗ→ a_c ⊕ t → b_c.                                    (5)

Indeed complete the square on the two inflations to a morphism
of conflations with identity first component. Use the pullback
construction for the resulting map t→b_c. Any change of the
map d→a_c agreeing on c factors through pₜ, which just shears
the sum. See [Nakaoka–Palu, the construction for a change of
end term](https://arxiv.org/abs/1605.05607v4)
(source lines 1683–1775),
also used in the common-target argument.

The column in (5) generates K(d,−). Both entries belong to K.
Given k∈K(d,s), factor k gₜ through i_c, subtract the corresponding
map through h and use exactness to factor the remainder through pₜ.
Thus the first difference for d is that for c plus [t].
This proves one composite of (4) and the other is dual.

**Proof of the criterion.** The direct construction gives (1)–(3).
Conversely (1) puts the two inputs in the same hull B, with finite
generators under inflations and deflations. Thus the defect classes
on both sides are functorially finite. The argument in
[§5 of the direct proof](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md) uses just (1)–(4). In detail,
the opposite defects Aₜ of gₜ generate by quotients a class
preserved by taking the other defect and dualizing. This follows
from (2)–(3) and the basis (4), by the two equalities (9) there.
Thus they lie in the greatest fixed point. Every output of the
opposite rule admits a deflation factoring through T and so
belongs to T. Equality follows from (4) and the size formula.
This proves the criterion.

## 2. In an exact category the bimodule is tilting

Suppose now C is exact. Set K_u=K(u,−) and Kᵗ=K(−,t). We have

    0 → T(bᵤ,−) → T(aᵤ,−) → K_u → 0,
    0 → U(−,cₜ) → U(−,dₜ) → Kᵗ → 0,                                 (6)
    0 → T(t,−) → K_{dₜ} → K_{cₜ} → 0,
    0 → U(−,u) → K^{aᵤ} → K^{bᵤ} → 0.                               (7)

Indeed (6) uses (2) and the conflations. In (7) use (3) on the
right and ordinary exactness elsewhere. For example a map from
dₜ into T killing cₜ factors through pₜ and therefore belongs
to K. Thus each family has projective dimension at most one.
Applying Hom into the same family in (6) gives vanishing of
all positive extensions by (3). The sequences (7) resolve
the representables in the other direction. This proves classical
tilting on both sides.

The assignments u↦K_u and t↦Kᵗ are fully faithful on Uᵒᵖ and
T respectively. Indeed for the second, by (6) the maps Kᵗ→Kˢ
correspond to elements of K(dₜ,s) killing cₜ. These are precisely
the maps t→s by (7). The first calculation is dual.

In particular with basic generators t₀,u₀, the bimodule

    K(u₀,t₀) ⊆ C(u₀,t₀)

with End(t₀) acting on the left and End(u₀) on the right by
composition induces a derived equivalence of the
two endomorphism algebras, with the given identifications on
endomorphisms. This concerns the matched subcategories themselves.
The [phenomenon for the two ideal quotients](2026-12-16-125149-common-factors-of-the-two-ideal-quotients.md#4-the-two-categories-need-not-be-derived-equivalent)
is different.

For the classical tilting result see [Jasso–Krause–Schroll,
review of Rickard's derived Morita theory](https://arxiv.org/abs/2509.06369v2)
(source lines 361–375, 414–425).
Here is the argument with our conventions, also over the Artin
base. Between contravariant module categories take

    G = − ⊗ᶫ_T K : Dᵇ(mod T) → Dᵇ(mod U).

This and its derived Hom right adjoint preserve bounded finite
cohomology by (6). G sends representables to Kᵗ, so the unit
is an isomorphism on representables by full faithfulness there
and vanishing of positive extensions. It follows on all bounded
complexes by truncating projective resolutions sufficiently far
to the left to calculate any fixed cohomology of the unit,
since both functors have bounded amplitude. The right adjoint
detects zero by (7), because the Kᵗ generate all representables
by cones. The counit is therefore an isomorphism too.

## 3. An intrinsic derived characterization

For a finite additive subcategory A⊆B use the realization

    L_A : Kᵇ(A) → Dᵇ(B)

induced by inclusion. Here Kᵇ is the bounded homotopy category
and B carries its inherited exact structure. Use cohomological
degrees, identifying objects with complexes in degree zero.

**Theorem.** For T,U in a common hull B of an exact category,
the following are equivalent.

* T,U are matched.
* There exists a triangle equivalence G:Kᵇ(T)→Kᵇ(U) such that
  L_U G≅L_T and G(t) has a representative concentrated in
  degrees −1,0 for every t∈T.

Thus a single change of tilting object over a prescribed realization
recognizes the matching. One can use Dᵇ(mod P) as the common target,
where P is the projective subcategory of B.

**Proof.** First use the equivalence of §2 on perfect complexes.
By (6) its image of t is cₜ→dₜ in degrees −1,0. To see the
compatibility naturally, B has a finite projective generator
since U generates by deflations. Write P for its projectives.
We have P⊆U and K(p,t)=B(p,t) for p∈P by (2). After restricting
to P, G on complexes of representables is therefore just the
complex of restricted Yoneda functors B(P,−). This is the desired
identity with target Dᵇ(mod P). Restricted Yoneda is fully faithful
also on Dᵇ(B). Indeed projective resolutions in B are sent to
projective resolutions. They compute the same maps from one
object to any shift of another by dimension shifting, including
degree zero by a projective presentation and epicity of deflations.
For bounded complexes use the triangles of the finite filtrations
by terms. Full faithfulness gives the asserted natural identification
in Dᵇ(B).

Conversely take such an equivalence. Its inverse sends u to
a complex in degrees 0,1. To see this, take a minimal complex X
representing G⁻¹u. Its highest nonzero degree j admits a nonzero
map t→X[j] from some t∈T by the identity of its top term.
The differential is radical so this map is not null-homotopic.
Thus Hom(Gt,u[j])≠0 and j∈{0,1}. Dually the lowest degree h
gives a nonzero map X→t[−h], forcing h∈{0,1} too.

The two complexes give (1) by compatibility with realization.
Explicitly an isomorphism of [cₜ→dₜ] to t gives the triangle
cₜ→dₜ→t→cₜ[1], hence a conflation by the interpretation of
first extensions in the derived category. The other direction
is dual. Equivalently use restricted Yoneda on P. It detects
deflations by projective lifting and cancellation, so it reflects
short exact sequences on B.

Take the image of

    Hom_{Kᵇ(U)}(u,Gt) ≅ Hom_{Kᵇ(T)}(G⁻¹u,t) → B(u,t).

The two descriptions give (2) by chain maps. Finally in the
triangle cₜ→dₜ→Gt→cₜ[1] apply Hom(−,Gs). The obstruction to
extending a map cₜ→Gs lies in Hom(Gt,Gs[1])=0. Thus the second
map of (3) is surjective. Apply the dual argument to the complex
for G⁻¹u to get the first. Section 1 finishes the proof.

## 4. A numerical consequence

Over a field let C_T and C_U have entries dim B(x,y), in the
respective lists of indecomposables. Let D₀ be the matrix with
columns [dₜ]−[cₜ] in the U basis. Then

    C_T = D₀ᵗ C_U D₀,                  D₀∈GL_n(ℤ).

This is preservation of the alternating sum of graded Hom
dimensions on the bounded homotopy categories. It works with
base-ring lengths over an Artin base. In particular the Cartan
determinants coincide with sign and no nonsingularity hypothesis.
