# A hereditary exact structure and two additive quotients

Date: 2026-12-14T14:22:10+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let X=mod A for a finite-dimensional complex algebra and let (C,V) be a
complete hereditary cotorsion pair with basic core T. Both classes are
functorially finite by [claim 1](../CLAIMS.md) and its dual. Brackets
denote the ideal of maps factoring through the indicated objects, with
additive closure understood. Write mod R for finitely presented
contravariant functors on an additive category R.

Declare a short exact sequence to be in E if it stays exact under both
Hom(C,−) and Hom(−,V). Put

    U = add(proj A ∪ Tr D V),          P = add(C ∪ U),
    Γ = X/[P],                         L = X/[C ∪ V].

Here Tr is the transpose from a minimal projective presentation and D
denotes vector-space duality. Then E is a hereditary exact structure with
enough projectives P and, dually, enough injectives. We prove

    gl.dim mod P ≤ 3,      gl.dim mod Γ ≤ 2,      gl.dim mod L ≤ 3,
    Dᵇ(mod Γ) ≃ Dᵇ(mod L).

Moreover K₀(X,E) has two integral bases, given by the indecomposables of P
and by the indecomposables in C or V, counting overlaps once.

## Relative projectives

Write stable Hom modulo ordinary projectives as Hom_st. One has

    Hom_st(Tr D N,M) ≅ Tor₁^A(D N,M) ≅ D Ext¹_A(M,N).

Indeed for a presentation P₁ → P₀ → D N, the ordinary Hom on the
left is the kernel of P₁⊗M → P₀⊗M, and its subgroup of maps through
projectives is the image of ker(P₁→P₀)⊗M by evaluation on A.
The second isomorphism follows by duality. Every module modulo
projectives is a transpose by biduality on projectives, since removing
redundant summands in a presentation changes the transpose at most by
projectives. Consequently

    U = {X₀ | Hom_st(X₀,C)=0},       C ∩ U = proj A.

Here use V=C^⊥¹. For an epimorphism M→N, surjectivity on Hom(U,−)
is the same as surjectivity on the stable groups since maps through
projectives always lift. This tests injectivity of Ext¹_A(N,V)→Ext¹_A(M,V).
Thus E is exactly the short exact sequences preserved by Hom(P,−).
This gives an exact structure since the lifting condition is stable under
pullbacks of epimorphisms, pushouts of monomorphisms and compositions
of deflations. For compositions of inflations, lift successively from
the two quotients using their short exact sequence.

For M take a minimal left C-approximation f:M→C⁰ and a projective
epimorphism q:P₀→C⁰. Write

    0 → U_M → M ⊕ P₀ → C⁰ → 0                                  (1)

using (f,−q). The map Ext¹_A(C⁰,C')→Ext¹_A(M,C') is injective for
C' in C. In fact if an extension splits on M, the lift of f to its middle
term factors through f since that term lies in C. Minimality gives a
section of the extension. Hence every map U_M→C' extends in (1).
The component out of M factors through f, so the restriction to U_M
factors through P₀. This proves U_M∈U.

Every map U→M with U in U lifts to U_M since its composite with f
factors through a projective. Add a special C-precover C_M→M to the
projection U_M→M. This gives an E-deflation with kernel an extension of
C_M by ker q, hence in C. This proves the projective assertion including
heredity. Duality gives the injective assertion. In particular K₀(X,E)
is free on the indecomposables of P by projective Euler characteristic.

## Weak kernels and actual kernels

The restricted Yoneda functor X→mod P gives resolutions of length
at most one by the preceding construction. Taking an ordinary kernel
of a map in P and applying this construction gives weak kernels and
the bound three on projective dimensions in mod P. Here and below
weak kernels make finitely presented functors abelian by the ordinary
presentation argument.

In Γ a map represented by f:M→N has a kernel given by the projection
to M of the kernel K of (f,p):M⊕P_N→N, for an E-deflation p:P_N→N
with P_N in P. Indeed if a composite to N factors through P it lifts
along p. For uniqueness, suppose X₀→K projects to a map factoring
through g:P'→M for P' in P. Then X₀→K factors through the kernel of
(fg,p):P'⊕P_N→N, itself in P by heredity. This proves the assertion.
Taking representables of the resulting kernels gives the bound two.

The category L has weak kernels. Add a right add(C ∪ V)-approximation
of the target to a map and project its ordinary kernel to the source.
The same lifting proof gives the weak kernel property.

## A tilting family in mod Γ

For M take minimal special sequences

    V_M → C_M → M,               M → V^M → C^M

and use the [middle core construction](2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md#minimal-approximation-of-a-module).
This gives a short exact sequence

    0 → C_M → M ⊕ T_M → V^M → 0,                                 (2)

where T_M is in add T, with maps C_M→T_M and T_M→V^M having
cokernel C^M and kernel V_M respectively. Thus (2) belongs to E.
Write p_M=Γ(−,M) and let J_M be the contravariant defect of (2),
the cokernel on ordinary Hom. It vanishes on P and the kernel
calculation in Γ gives

    0 → p_M → p_(V^M) → J_M → 0.                                 (3)

In particular J_M is finitely presented on Γ. A map M→N extends to
V^M→V^N uniquely modulo maps through C^M, hence induces a functorial
map J_M→J_N. The functor vanishes on C and V by (3).

In fact J:L→mod Γ is fully faithful. By (3), maps J_M→J_N correspond
to the kernel of J_N(V^M)→J_N(M). Thus they are represented by maps
g:V^M→V^N restricting on M to i_N f plus a map through T_N→V^N,
where i_N:N→V^N. The component to T_N extends across i_M, so this
class is induced by f:M→N. If the class vanishes, subtract a map
M→V^M→N from f. Then i_N f lifts through T_N→V^N, so f factors
through C_N by (2). This proves faithfulness. The restriction
J_N(V^M)→J_N(M) is also surjective since every map M→V^N extends,
so all positive Ext groups between the J's vanish.

For V₀ in V, inflate P₀ in (1) into some T' in add T with cokernel
in C. Then U_(V₀)→V₀⊕T' is a special V-preenvelope by (1) and
extension closure of C. Its extra summands beyond a minimal one lie
in the core, being in V and summands of the cokernel in C.
Thus (3) gives J_(U_(V₀)) ≅ p_(V₀). Consequently (3) generates
all representables by triangles from the J's. The functor on complexes

    Kᵇ(L) → Dᵇ(mod Γ)

is fully faithful by the Hom and Ext calculations on stalks and
induction on complex length. It is dense by generation and finite
global dimension, using that the additive quotients here remain
Krull–Schmidt.

## The other global dimension

Here are details to avoid assuming a derived equivalence of all bounded
module categories just from the calculation on projectives. Write R=mod Γ
and F_j(Z)=Hom_(Dᵇ(R))(J_(−),Z[j]). For a finitely presented L-module
M take a presentation by two representables. Form the cone Z of the
corresponding map J₁→J₀ in R. Only F₀(Z)=M and F_−1(Z) can be
nonzero. The latter is Hom_R(J_(−),K) for K=ker(J₁→J₀) and is
finitely presented as the kernel in mod L. Take a finite sum of J's
mapping into K and generating this functor, with image K'. Then

    Hom_R(J_(−),K') ≅ F_−1(Z),      Ext¹_R(J_(−),K') = 0.

The second assertion uses that K' is a quotient of a sum of J's and
(3) bounds their projective dimensions by one. The cone Z' of the
induced map K'[1]→Z has only F₀(Z')=M, and its R-cohomology is
still concentrated in −1,0 by injectivity of K'→K.

The inverse equivalence gives a bounded complex of projective L-modules
with cohomology M alone in degree zero. Splitting off the exact positive
tail yields a finite resolution. Thus Kᵇ(L) identifies with Dᵇ(mod L),
and every module goes to an object with R-cohomology in −1,0.
The bound three follows by truncation from gl.dim R≤2.

## The second basis

Inflate mod Γ to functors on X. Every such functor has a presentation
on X from an E-deflation, by adding p:P_N→N as in the kernel
calculation to a representative of a presentation map. Hence it has
a three-term representable resolution. Its Euler characteristic in the
split group of X is additive by the resolution lemma, and its image
as the functor varies generates exactly the E-relations. Conversely
the defect of every E-conflation is of this form since maps through P
lift along its last arrow.

By the equivalence with Kᵇ(L), the classes of J_M on indecomposables
outside C and V form a basis of G₀(mod Γ). Their Euler characteristics are

    [C_M] + [V^M] − [T_M] − [M].

Each eliminates a distinct generator outside C and V and involves no
other such generator. This proves the second basis assertion. Both
bases can be infinite, so cancelling their common part by cardinality
does not prove the desired finite count.
