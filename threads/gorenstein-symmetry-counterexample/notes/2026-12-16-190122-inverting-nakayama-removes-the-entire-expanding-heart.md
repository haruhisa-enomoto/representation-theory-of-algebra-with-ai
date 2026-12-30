# Inverting Nakayama recovers the quotient by the entire expanding heart

Date: 2026-12-16T19:01:22+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use left modules over a nonzero finite-dimensional k-algebra R.
Suppose the semisimple quotient is separable and a=id(_R R)<∞.
Write 𝓑=Dᵇ(R-mod), 𝓟=per R, N=DR⊗ᴸ_R−, λ the left Serre
functor on 𝓟, S the sum of the simples, T=REnd_R(S). Write
D for k-duality and Θ for inverse dualizing bimodules.
Use dg enhancements, allowing idempotent completion of colimits.
There are two intrinsic categories

    𝓨 = colim (𝓑 ─N→ 𝓑 ─N→ ⋯),
    𝓟_* = {X∈𝓟 | N^m X∈𝓟 for all m≥0}.

**Theorem.** There is a homological epimorphism T→B to a nonzero
smooth dg algebra, canonical up to the choice of generator and
enhanced models. It satisfies

    per B ≃ 𝓨ᵒᵖ,              D_fd(B) ≃ 𝓟_*ᵒᵖ.                       (1)

On per B the inverse dualizing functor is translation by Nᵒᵖ,
an autoequivalence. The inverse acts on the finite-total objects
by λᵒᵖ and gives right Serre duality there. In particular 𝓟_* is
the largest thick subcategory of 𝓟 on which λ is an equivalence.

For every integer d there is a smooth exact bimodule
(d+1)-Calabi–Yau dg algebra 𝓛_d associated to this translation.
Its finite-total modules are exactly the pairs

    X∈𝓟_*ᵒᵖ,                 X ≃ (λᵒᵖ X)[−d],                       (2)

with homotopy coherent maps. They vanish unless 0≤d≤a.

For the [large-shift examples](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md) write 𝓒 for the final
smooth proper category with Serre functor Σ, 𝓤=𝓟 for the perfect
subcategory in it, and set

    𝓦 = 𝓤^⊥,                  𝓥 = ⋃_{m≥0} Σ^{−m} 𝓦.

Then

    𝓨 ≃ (𝓒/𝓥)^idem,         𝓟_* ≃ ⊥𝓥 = 𝓥^⊥,                       (3)

where ⊥𝓥 denotes the left orthogonal in all degrees. Here 𝓥 is
exactly the [category with coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#4-a-bounded-heart-with-serre-duality)
obtained by inverting the input embedding. Thus one can recover
its **ambient quotient** purely from R. We do not assert that
the ambient presentation or the heart in it is unique. In (3)
the action of Σ on the quotient is N. The two smooth dg algebras
T and B in (1) must be distinguished from the connective tensor
algebra used in building the examples and its
[algebra of infinite predecessors](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md).

## 1. A formula for the reflection

More generally take an exact adjunction h ⊣ v on a compactly
generated stable category of dg modules, with v fully faithful
and preserving sums. The intersection of im v^m for m≥0 is
reflective. With q the reflector and j the inclusion, one has

    j q X = colim_{m≥0} v^m h^m X.                                    (4)

Between terms m and m+1 insert the unit after v^m. Each term
reflects into im v^m and transitions respect the units. Each
of these full subcategories is closed under colimits, hence
the tail from m onward has colimit in im v^m. Mapping (4) into
an object in the intersection gives the maps out of X by
adjunction. This proves the formula. The restrictions of h,v
to the intersection are reciprocal equivalences. In particular
qh and (qhj)q agree, by adjunction to v on local objects.

Now q preserves compact objects since j preserves sums. On
compacts C,C′ we get

    RHom(qC,qC′) ≃ colim_m RHom(h^m C,h^m C′),                        (5)

with h as transition. This follows directly from (4).
Consequently the compact category of the target is the colimit
of the compact category along h, up to summands. Use q in the
first stage and compose with the m-th power of the inverse
translation in stage m. This is fully faithful by (5) at
common stages, and q of the generators already generates
the compacts. No compact generation of ker h is required.

## 2. The translation for a finite algebra

Take h=Θ_T⊗ᴸ_T− with right adjoint v. By
[diagonal duality](2026-12-16-185839-recovering-the-inverse-dualizing-bimodule-from-the-ordinary-dual.md), the hypotheses hold on D(T),
with per T=𝓑ᵒᵖ and h acting there by Nᵒᵖ. Let B be the opposite
derived endomorphisms of qT. It is a compact generator's algebra,
and q is extension under the map T→B by its value on the free
module. Then j is restriction, so B⊗ᴸ_T B≃B. The intersection
is nonzero. If the identity of Rᵒᵖ in (5) disappeared, some
N^m would kill the regular left module R, hence its entire
tensor bimodule would be acyclic. This contradicts N^m λ^m R≃R.

Extension along the map in the two variables preserves perfect
bimodules, carries the diagonal to the diagonal and commutes with
perfect duals, first on the free bimodule and then by thick closure.
Thus B is smooth and Θ_B≃B⊗ᴸ_T Θ_T⊗ᴸ_T B. Its functor qhj is
the stated translation. It has an inverse bimodule given by
the inverse equivalence on all modules. Both equivalences
preserve the compacts, hence preserve also the finite-total
objects by testing maps from compacts.

A local object is finite-total over B exactly when its restriction
to T is finite-total. By diagonal duality the latter objects
before localization are 𝓟ᵒᵖ. If such an object is local,
every forward h-iterate is again local and finite-total.
Hence it comes from 𝓟_*ᵒᵖ. Conversely, for X∈𝓟_* the objects
N^m X are perfect. Since N takes 𝓟 equivalently to the bounded
injectives and λ is its inverse on 𝓟 within the latter,

    λ N^{m+1} X ≃ N^m X        (m≥0).

So Xᵒᵖ is in every im v^m, and (1) follows. This argument
also gives 𝓟_*=⋂_{m≥0} λ^m 𝓟. The Serre pairing restricts.

## 3. The return

Use the ordinary undeformed Calabi–Yau completion

    Π=T_T(Θ_T[d])

on a cofibrant model. Localize by the cone of the single
multiplication Π⊗ᴸ_T Θ_T[d]→Π. Both terms are perfect on
the left since h preserves perfects. Take 𝓛_d to be the
opposite derived endomorphisms of the localized generator Π.
The [tensor resolution and base change](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#2-a-single-map-in-the-calabiyau-completion)
apply word for word. The exact structure is the image of that of
[Keller's completion](https://arxiv.org/abs/1809.01126v1),
local source arxiv-source.tex lines 263–304, with n=d+1.

Explicitly an object is a T-module X with an isomorphism
α:X→vX[−d]. Such X lies in the intersection. Maps to (Y,β)
are the fibre of f↦βf−(vf)[−d]α from RHom_T(X,Y) to
RHom_T(X,vY[−d]). Finite total cohomology is tested on Π
by adjunction, hence on X. This proves (2). Passing to the
unopposed category gives X≃(λ X)[d] and NX≃X[d]. For a
nonzero bounded X with cohomology extrema b,c the cohomology
of NX is supported in [b−a,c]. This forces 0≤d≤a.

For clarity the return algebra is nonzero even if (2) is empty.
Writing H for the translation on D(B), the free return object
on qT has underlying object ⊕_{l∈ℤ}(H[d])^l qT. It represents
evaluation by the difference calculation in
[the graded formula](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#3-the-two-gradings). In particular

    (Hⁱ𝓛_d)_k ≃ colim_{m−n=k} Hom_{𝓑ᵒᵖ}((N^m S)ᵒᵖ,
                                        (N^n S)ᵒᵖ[i+(n−m)d]).

Use nonnegative m,n, increasing simultaneously, and the shifts
of the opposite category. The weight-zero term is HⁱB.

## 4. What the construction removes

In the example 𝓒/𝓦≃𝓑 via r with rΣ≃Nr, by
[descent from the ambient category](2026-12-16-115823-two-complementary-quotients-and-nakayama-on-the-bounded-category.md#3-serre-duality-descends-to-a-quotient-onto-the-same-category).
Here Σ⁻¹𝓤⊂𝓤, hence Σ𝓦⊂𝓦. The sequence along N is thus
the sequence of quotients by Σ^{−m}𝓦, with the indicated
translation of coordinates. Quotient by their union has the
colimit universal property. This proves the first formula
in (3). The union agrees with the one from the projective
description since its initial stage there is Σ⁻¹𝓦 and
overall shifts leave a thick subcategory unchanged.

As in the [two orthogonality tests](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#5-a-second-increasing-union-in-the-same-ambient-category),
the left orthogonal of 𝓦 in 𝓒 is exactly 𝓤. Indeed a nonzero
object in the quotient by 𝓤 has a nonzero map to a shift of
a simple of the connective dg model. Thus the left orthogonal
of 𝓥 is ⋂_{m≥0} Σ^{−m}𝓤. On 𝓤 the operation Σ⁻¹ is λ,
so this is precisely 𝓟_*. Since 𝓥 is Serre invariant, the
two orthogonals are equal. This proves (3).
