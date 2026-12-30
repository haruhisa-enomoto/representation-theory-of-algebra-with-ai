# Cotorsion pairs in categories of exact functors

Date: 2026-12-27T11:26:18+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A and R be finite-dimensional k-algebras, with R split. Use finite
left modules and write 𝓕 for the exact category of exact k-linear functors
mod R → mod A with objectwise short exact sequences. Write 𝓕(U) for
the functors with values in a full subcategory U of mod A.

**Theorem.** A complete hereditary cotorsion pair (C,V) in mod A
induces a complete hereditary cotorsion pair (𝓕(C),𝓕(V)) in 𝓕.
The two special approximation sequences of any functor can be
prescribed up to isomorphism independently on the simple R-modules.
The core is

    𝓕(C∩V) = add { X ⊗ₖ Hom_R(P,−) | X ∈ C∩V, P projective }.

This applies in particular to the identity when A is split. The proof
uses projective presentations in place of the action cocycles of the
[earlier construction](2026-12-12-065537-exact-approximation-functors-and-morita-type.md).

## Extensions of functors

A functor is tensor by its value M on R with right action by right
multiplications. The canonical comparison on free modules extends
by presentations. Exactness means that M is right projective. Natural
maps are bimodule maps. Short exact sequences of these bimodules
split on the right and so are objectwise exact. Bimodule projective
resolutions stay in this category, by right splitting at each step.
Hence bimodule Ext computes its Ext.

For X projective on the right, U a left A-module, S a left R-module
and D the k-duality, termwise adjunction gives

    Extⁿ_{A⊗Rᵒᵖ}(X,U⊗ₖDS) ≅ Extⁿ_A(X⊗_R S,U),

since tensoring the resolution with S gives a projective resolution
over A. Put J=rad R. For Y right projective, its layers YJʲ/YJʲ⁺¹
are Y ⊗_R (Jʲ/Jʲ⁺¹). As R is split, the bimodule in parentheses is
a sum of S⊗ₖDS′ for simple S,S′. Thus for X in 𝓕(C), Y in 𝓕(V)
all positive Ext vanish from X to Y and also from X to any YJʲ.

For Y in the core let Z be the sum of Y(S) ⊗ₖ Hom_R(P_S,−) over
simple types S, with P_S the projective cover. Then Z/ZJ ≅ Y/YJ
as bimodules by split semisimplicity. Lift the isomorphism to Z→Y
using Ext¹(Z,YJ)=0. The lift is an isomorphism since the underlying
right modules are projective with the same top. This proves the core
description.

## Lifting a prescribed precover

Let B′→B be a quotient of split algebras by an ideal I in rad B′
annihilated on both sides by rad B′. Write M′ for the right projective
bimodule to approximate and M for M′/M′I. Assume given over B a sequence

    0 → G → F → M → 0

of bimodules projective on the right with F in 𝓕(C), G in 𝓕(V)
for the source B. For a right B-module X put X_I=X⊗_B I.
In particular M_I identifies with M′I.

Choose a bimodule projective P over A and B′ mapping onto F, with
kernel L. Lift P→F→M to P→M′. Reduction of the presentation gives

    0 → F_I → L/LI → P/PI → F → 0.

Indeed PI/LI=F_I by right exactness and projectivity of P on the
right. The lift to M′ induces u:L/LI→M_I restricting on F_I to
the given surjection F_I→M_I. We lift u to v:L/LI→F_I restricting
to the identity on F_I.

Pull back F_I→M_I along u. The resulting extension by G_I has a
specified section over F_I, the identity lift. Quotient by this
section to obtain an extension of K=ker(P/PI→F) by G_I. It splits,
since

    Ext¹_{A⊗Bᵒᵖ}(K,G_I) ≅ Ext²_{A⊗Bᵒᵖ}(F,G_I) = 0.

Here P/PI is projective and G_I is a sum of G(S)⊗ₖDS′ as above.
Pull the retraction onto G_I back to the original extension. Its
kernel gives a section extending the specified one, hence v.

Push out L→P along L→L/LI→F_I. The resulting F′ fits into
0→F_I→F′→F→0 and maps onto M′ by construction. Multiplication by
I identifies the new kernel with F′I via the canonical map F_I→F′,
since v restricts to the identity. Thus F′ is projective on the right.
Indeed lift F as a right module to a projective over B′ by lifting
idempotents, and map that lift to F′ inducing the identity modulo I.
The map is an isomorphism on I-layers by the preceding identification,
hence an isomorphism. The kernel of F′→M′ is right projective as well
since the sequence splits on the right. Its reduction is G.

Starting with the prescribed sequences over R/J, apply this step to
R/Jⁿ⁺¹→R/Jⁿ until reaching R. Simple values in the desired classes
ensure that all values belong to them, by exactness and extension
closure. The initial sequences exist over R/J by split semisimplicity.
Duality on input and output gives the preenvelope statement from the
precover statement for (DV,DC) over the opposite algebras. Both
sequences and positive Ext vanishing give the complete hereditary
pair, by the splitting argument for the two orthogonals.

## Finite core from the diagonal

Take R=A split and write the two sequences for the identity as

    0 → G → F → Id → 0,         0 → Id → E → H → 0.

The precover splits on C and the preenvelope splits on V. Thus G
takes C to C∩V and H takes V to C∩V. By extension closure E also
takes C to C∩V and F takes V to C∩V. Consequently EF has values
in the core. On the core X is a summand of EFX, and EF carries
composition series to split filtrations by rigidity of the core.
Thus the finite sum of EF(S) over simple types generates the core
additively.
