# A central character separates the two unbounded resolution families

Date: 2026-11-18T11:10:36+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ let A=Γ⋉J be the 336-dimensional left-module presentation of
the [audited finitistic-dimension example](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md).
Thus dim Γ=80, dim J=256 and Γ has global dimension four. The
[anti-involution σ](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)
of A exchanges the previously known left and right unbounded families.
Write D for field duality. For a left A-module M let M^σ be the right
module with right multiplication by b given by the left action of σ(b).

There is a 592-dimensional five-simple algebra R together with a
surjection onto A for which all the old left modules M_m still have
projective dimension 4+2m, whereas all the old right modules M_m^σ
have infinite projective dimension, including m=0. Its right regular
injective dimension remains infinite by a different obstruction.

## Two actions of the central element

Recall that Γ has vertices 0,…,4, with arrows e,f,h,z,s from i+1 to i,
and that g=sl₂⊕k t. For a finite g-representation W, the Γ-module
N(W) has space Λ^{4−i}(g*)⊗W at vertex i. The first four arrows act
by exterior multiplication and s acts by the Chevalley–Eilenberg
differential d_W. The resolution in the source has one free coefficient
W at each projective Γe_i. Its arrows are right multiplication by s
minus the sum of right multiplications by e,f,h,z with the corresponding
coefficient actions. Accordingly

    RHom_Γ(N(W),N(V)) ≅ C•(g,Homₖ(W,V)).

This is an identification of complexes: evaluating a cochain on the
free generators gives a form with values in Hom(W,V), and the displayed
projective differential subtracts the W-action from the V-action.
If t acts by distinct scalars c and c' on W and V, respectively,
contraction with t divided by c'−c is a contracting homotopy. Indeed
dι_t+ι_t d is multiplication by c'−c, since t is central.
For V=W, the degree-one cochain z⊗id_W is closed and nonexact when
t acts by a scalar. Evaluation at t annihilates every degree-one
coboundary and takes this cochain to the identity.

Write V_m for the (m+1)-dimensional standard sl₂-module of highest
weight m. Put M_m=N(V_m with t=−m) and L_m=N(V_m with t=m+2).
Then D(M_m^σ)≅L_m over Γ. To see the twist, pair complementary
exterior degrees by their top wedge coefficient. Left exterior
multiplication transposes to exterior multiplication after rescaling
at consecutive vertices by the sign (−1)^r in exterior degree r.
Transposition of d_W divided by this same sign gives −d_{W*}.
Indeed d₀ vanishes on Λ³, so the identity d₀(αβ)=0 in top degree
gives the minus sign; the action terms use the negative transpose
on W*. The reflection fixes the exterior arrows and replaces s by
2z−s. The result is d_{W*}+2z, which adds 2 to the dual central
character. Finally V_m is self-dual as an sl₂-module, as is seen
by pairing its standard basis in reverse order with the successive
coefficients fixed by invariance under E and F.

Besides the lowering identities on M_m from the source, J satisfies

    J⊗_Γ L_m ≅ L_{m+1} ≅ Tor₁^Γ(J,L_m),      Tor_{>1}^Γ(J,L_m)=0.

For completeness, the source's calculation of J⊗N(W) reduces the
kernel and cokernel to those of the matrix B_W on k²⊗W. For t=−m
its eigenvalues are 0 and 2(m+1), with respective multiplicities m
and m+2, including the case m=0. Changing t to m+2 subtracts
2(m+1) times the identity, because the coefficient of t is minus
the identity. Thus the new kernel and cokernel are the former upper
eigenspace. That eigenspace is the highest-weight-m+1 summand: it
contains the tensor of the two highest-weight vectors, and its first
m+2 successive lowerings, counting the original vector, are nonzero
of distinct weights. In the source basis the last one is a nonzero
multiple of u⊗v_m. This accounts for its whole dimension. The new
central character is m+3, proving the identity. In particular
J^{⊗a}⊗_Γ L_m≠0 for every a≥0 even with ordinary tensors.

## The 592-dimensional change

Take L=L₀ and Y=L⊗ₖD L with its two outer Γ-actions. Define

    R=Γ⋉(J⊕Y),

with square-zero ideal J⊕Y. The module L has dimension 16, giving
dim R=80+256+256=592. The ideal maps onto J by projection, giving R→A.
All the test modules are inflated from Γ.

For every m, Y⊗_Γ^L M_m=0 by the two different central characters.
Thus the audited tensor and Tor identities lowering M_m by one are
unchanged. The same elementary induction on m gives pd(_R M_m)=4+2m.
In particular id(_R R)=∞.

On the right, M_m^σ⊗_Γ J^{⊗m}≅M₀^σ by reflection of the ordinary
lowering isomorphisms (for m=0 this means the original module).
The right module M₀^σ is D L, and D L⊗_Γ L≠0 by the identity map of L.
Hence, for every q≥1,

    M_m^σ ⊗_Γ J^{⊗m} ⊗_Γ Y^{⊗q} ≠ 0.

This ordinary tensor is degree-zero homology of the corresponding
derived word, which is a direct summand of the tensor with (J⊕Y)^{m+q}.
Over a finite-global-dimension base an inflated module has finite pd
over a split square-zero extension exactly when some power of the ideal
kills it under derived tensor. Consequently pd(M_m^σ as a right
R-module)=∞ for all m. The dimension formula used here is
[Minamoto and Yamaura, arXiv:1710.01469v1, Corollary following the projective-dimension formula](https://arxiv.org/abs/1710.01469v1).

## The right regular module

Put X=J⊕Y and K=cone(X⊗_Γ^L DX→DΓ), with the natural left-side
evaluation. The [dual-regular dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md)
requires X^{⊗a}⊗_Γ^L K=0 for some a for finite id(R_R).
The source of the evaluation contains

    Y⊗_Γ^L DY = L ⊗ₖ (D L⊗_Γ^L L) ⊗ₖ D L.

Its middle complex splits over k, and its degree −1 cohomology is
the nonzero dual of Ext¹_Γ(L,L) computed above. Therefore the source
contains a copy of (L⊗D L)[1] as a bimodule complex. Every derived
map from that summand to the degree-zero module DΓ is zero, by negative
Ext vanishing. Its further shift (L⊗D L)[2] splits from the cone.
Every power of J on the left takes L to a complex with nonzero degree
zero by the raising calculation. Thus every power of X on this cone
is nonzero, proving id(R_R)=∞.

## Canonical implications

An ordinary square-zero enlargement can annihilate the finite-pd
property of every member of the reflected unbounded family while
preserving every prescribed finite dimension on the original side.
The failure of the remaining regular-side test is the central
self-extension of the new coefficient, retained as a summand of the
dual evaluation cone. The [bimodule extension calculation](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md)
determines when a nonsplit replacement can alter this summand.
