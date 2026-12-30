# Extensions of the simple corner in the common quotient

Date: 2026-12-22T09:54:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [localized category Q](2026-12-22-094116-a-module-category-generated-by-one-simple-after-removing-the-finite-types.md) of a maximal interval
I=[u,s] avoiding functorially finite points for A finite-dimensional
E-finite over any field k. Write W=s∩u^⊥ and let q:H_u→Q be
the lower localization with kernel (Ind W)[1]. Use A→F,
K=FeF, R=eFe and r:R-Mod→Q as there.

Write ℬ_m for objects of Q with a filtration of length at
most m by objects of ℬ₁=r(R-Mod), allowing zero factors.
Each ℬ_m is closed under subobjects, quotients, sums and
products. We describe these categories by **ordinary rings**.
No lifting criterion for individual extension classes is
required.

## The rings of the finite filtrations

There is an inverse sequence of k-algebras with surjections

    ⋯ → R₃ → R₂ → R₁=R

such that R_m-Mod is ℬ_m exactly and fully faithfully,
and the maps give the inclusions by restriction. All
the algebras are locally finite-dimensional of countably
infinite k-dimension. For 1≤i≤m,

    R_i = R_m / (rad R_m)^i,              (rad R_m)^m=0.         (1)

In particular the new extension classes at the first step
are controlled by a single R-bimodule M=rad R₂. We have

    Ext¹_Q(rR,rY) ≅ Hom_R(M,Y),
    0 → Ext¹_R(X,Y) → Ext¹_Q(rX,rY) → Hom_R(M⊗_R X,Y)          (2)

for all X,Y∈R-Mod. If M=0, ℬ₁ is already extension closed
in Q. More generally if any two successive rings agree,
no later step changes the answer. These statements do not
assert that the sequence must stabilize.

There is also an inverse sequence L_m of ring epimorphic
images of A. For every m, restriction and shift give

    L_m-Mod = q⁻¹(ℬ_m)      inside H_u.                          (3)

Choose compatible idempotents p_m over e, as below. Then

    R_m = p_m L_m p_m,              L_m / L_m p_m L_m = D_W,    (4)

where restriction along A→D_W gives exactly Ind W. In
particular D_W is finite-dimensional. For m=1 the module
p₁L₁ is the finite presentation T of the [intermediate
extension theorem](2026-12-22-094334-intermediate-extensions-at-every-torsion-class-and-a-uniform-obstruction.md). We have a commuting diagram
of surjections

    L₁  →  F
    ↓      ↓
    D_W →  F/K.

Its map to the fiber product is onto. The kernel of that
map has cube zero. Thus L₁ includes **all** finite types
in W regardless of their multiplicity at u.

For i≤m define N_m=ker(L_m→L₁). In addition to (1),

    N_m^i = L_m (rad R_m)^i L_m,            L_i=L_m/N_m^i.      (5)

In particular

    M = p₁ Tor₁ᴬ(L₁,L₁) p₁.

For every m the opposite construction at the opposite
interval gives the opposite Aᵒᵖ→L_mᵒᵖ, and one may take
the opposite rings in (1) as well.

## Lifting through the finite wide category

Write 𝒲=(Ind W)[1] and 𝒡=F-Mod shifted. We have

    q⁻¹(ℬ₁) = 𝒲 ∗ 𝒡 ∗ 𝒲,                                      (6)

with the first term a subobject. Indeed any lift in H_u
of rX, after dividing by its largest subobject in 𝒲,
embeds in the right section of rX with quotient in 𝒲.
This is the universal extension of J(X) by Ind W, shifted,
with J the intermediate extension at e. The subobject
contains J(X)[1] since the latter has no quotient in the
kernel. This proves one direction and the other is immediate.
In particular **all** these objects are shifts. The
preimage of ℬ_m is the m-fold extension product of (6)
because subobject filtrations lift through Serre quotients.

Each category on the right in (6) is closed under sums,
products and subquotients in H_u, by the [lower operator
theorem](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md) and the properties of Ind W. For
the latter, products of shifted free-side objects are
ordinary products shifted. The category Ind W is closed
under ordinary products by the test (Gen s)∩u^⊥ and a
finite generator of W. Apply the [filtration theorem](2026-12-22-095251-finite-filtrations-of-a-subcategory-of-shifts-and-powers-of-an-ideal.md)
to (6) for L_m and its maps. This proves (3) and the
second equality in (5).

The same construction for Ind W gives D_W, finite since
the evaluation of A defining its representing quotient
already has the same kernel on finitely many copies of
a finite injective cogenerator of W. Equivalently the
representative in W of the underlying space functor is
finite projective in the finite algebra model, by exactness
and finite presentation of that functor. This yields the
quotient L₁→D_W. Likewise 𝒡 gives L₁→F. In both cases
the comparison is a surjection by the representing module
argument of the filtration theorem. The intersection of
the two module categories is (F/K)-Mod by the quotient
theorem. Thus the quotient by the sum of the two kernels
is F/K. This proves the fiber product assertion by the
ordinary two-ideal calculation. Its kernel kills each
of the three terms in (6), so its cube kills L₁.

The argument applies on the right. More explicitly, on
ordinary modules the filtration (6) and each of its powers
are interchanged by k-duality with the corresponding ones
on the opposite side. Here the terms are interchanged in
reverse order by exactness of duality, the [opposite
operator theorem](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md) and the identification of
Ind W on both sides. For Ind W use its finite algebra
model, or dualize a union of finite submodules and use
products and kernels in the opposite wide category.
Dualizing back gives membership of the bidual. The image
of restriction from a ring epimorphism is closed under
pure submodules. Indeed, in a module M in the image, b∈L_m and y in a
pure A-submodule Y, the equation

    1⊗z = b⊗y       in L_m⊗_A M

has a unique solution z=by by ring epimorphy. The solution
can be witnessed using a finite number of relations in a
free presentation of the right module L_m. This gives a
finite system of ordinary A-module equations with constant
y, so has a solution already in Y. Uniqueness in M gives
by∈Y. Thus membership follows from membership of the
bidual by purity of the evaluation map. The right restriction image is determined
by the left one, proving the opposite assertion.

## Taking the corners

The kernel of L₁→D_W maps onto K in F. Lift e inside
this kernel to an idempotent p₁. Indeed a lift x lies
in a finite-dimensional subalgebra. Use an idempotent
polynomial in x equal to zero on the generalized zero
part and to one on the remaining part, with zero constant
term. This still maps to e. Lift compatibly along the L_m
in the same way. Each p_m kills Ind W and acts as e on
F-modules. By (6), on every L₁-module the p₁-part is
obtained on the middle factor. In particular p₁ ker(L₁→F) p₁
acts as zero on every module, so

    p₁ L₁ p₁ ≅ R.

An L_m-module is killed by p_m precisely when it restricts
into Ind W. Indeed test a filtration by (6), using the fact
that F-modules killed by e lie in Ind W. The ordinary
filtrations used here are exactly the lifted filtrations of
shifts by (3). This proves (4).

As (3) is closed under all subquotients, the Serre quotient
of L_m-Mod by D_W-Mod is fully faithful in Q by fractions,
with image ℬ_m by construction. The quotient is R_m-Mod via
p_m(−), as for the simple corner. Thus we can identify the
rings compatibly with all inclusions. For m=1 the resulting
embedding agrees with r since every object can be represented
by J(X)[1]. The right section of q on ℬ_m belongs to (3).
By uniqueness it is the right corner adjoint

    X ↦ Hom_{R_m}(p_m L_m, X)[1].

In particular the description of T follows by representability.
The bimodule p_m L_m is finitely presented over R_m
on the left. Indeed this Hom commutes with filtered colimits
by the section theorem in the quotient proof and closure of
(3) under such colimits. The assertion for L_m p_m on the
right follows by the opposite construction.

## Layers and first extensions

In R_m-Mod the objects in ℬ_i are exactly those with
a filtration by at most i terms killed by J_m=ker(R_m→R).
Indeed the filtration lifts by subquotient closure in Q.
Thus R_i=R_m/J_m^i by the same argument as for L_i.
Since J_m is nilpotent and R is simple, J_m=rad R_m.
The equality in (5) follows also by testing modules.
An L_m-module lies in (3) for i iff its p_m-part is
annihilated by J_m^i, equivalently it is annihilated by
L_m J_m^i L_m.

For (2), every extension between objects of ℬ₁ lies in ℬ₂.
Apply the square-zero argument of the filtration theorem
to R₂→R and identify its kernel by (5) or the surjection
on corners. Finally the rings R_m have the stated dimension
and local finiteness by the same properties of L_m and the
surjection onto R. The stabilization assertion follows by
splicing.
