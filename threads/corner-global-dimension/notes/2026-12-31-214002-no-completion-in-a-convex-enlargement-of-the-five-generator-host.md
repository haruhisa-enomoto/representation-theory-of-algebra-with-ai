# No completion in a convex enlargement of the five-generator host

Date: 2026-12-31T21:40:02+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

For CGD-027(b), keep the [five-generator embedding](2026-12-31-210228-a-global-dimension-two-embedding-for-five-of-the-six-generators.md)
in its explicit host Γ̂, with r≥4. Suppose that Γ̂ is a full convex
subcategory of the projectives in a finite host B of global dimension
at most two. There is **no choice of the sixth object A_s as a
bounded complex** completing this embedding. Here convex means that
a path of nonzero morphisms between indecomposables starting and
ending in Γ̂ stays there, even if its full composite vanishes.
In particular arbitrary source and sink extensions of this host
cannot suffice. We use the linear orientation of the [Euler
obstruction](2026-12-31-211054-obstructions-to-extending-the-five-object-embedding.md).
The unrestricted embedding question remains open.

## Restricting second extensions

Let C be any full convex subcategory of the indecomposable
projectives of B. Use covariant right modules, writing h_i for
the representable at i in the indicated category. For a finite
B-module R and any j∈C restriction induces a surjection

    Ext²_B(R,h_j) → Ext²_C(R|C,h_j).

Indeed let D be the successor closure of C in B, so C is closed
under predecessors in D. The restriction R|D inflated by zero
is a submodule of R. Applying Ext²_B(−,h_j) gives a surjection
by global dimension. Modules supported on D have projective
resolutions supported there, hence D also has global dimension
at most two and the resulting group is Ext²_D(R|D,h_j).
In D there is an epimorphism h_j→(h_j|C) extended by zero.
Applying Ext²_D(R|D,−) again gives a surjection. Restriction
from D to C takes projectives to projectives or zero and is
left adjoint to this inflation, identifying the last group with
the claimed target. All maps are the natural ones.

For a bounded complex P over an algebra of global dimension at
most two and a module H there is a natural map

    Ext²(H⁰P,H) → Hom(P,H[2]).

Indeed the group on the left identifies with Hom(τ_{≥0}P,H[2])
by vanishing above degree two. Precompose with P→τ_{≥0}P.
The map is injective if Hom(H^{−1}P,H)=0. It is surjective if
Ext¹(H^{−1}P,H)=Hom(H^{−2}P,H)=0. These follow immediately
from the other truncation term τ_{≤−1}P and its two highest
cohomologies. The construction commutes with exact restriction
between the categories just considered.

## A consequence of the incoming vanishing

Suppose S represents the missing A_s, and let P be the perfect
covariant complex Homᵈᵍ(S,−) on B. Set C=Γ̂, P′=P|C and
R_i=Hⁱ(P′). Thus R_i(j)=Hom(S,j[i]) for old projectives j.
The five prescribed objects use the six vertices L,U,V,u,z,v
of Γ, with A_u and A_v represented by the cones on the lists of
arrows from L to U and V respectively, and T_s=[L→zʳ] in
degrees zero and one with entries d_j. Put E_i=R_i(L).

For i=−1,−2 the outgoing data give

    E_i ≅ R_i(z)ʳ,    R_i(U) ≅ E_i⊗Γ(L,U),
    R_i(V) ≅ E_i⊗Γ(L,V),     R_i(u)=R_i(v)=0,

via the specified arrows. These are the exact sequences of the
three complexes since all their required negative Hom vanish.
In particular R_i|Γ is generated at L. We have

    Hom_C(R_i,h_L)=Hom_C(R_i,h_z)=0,     Ext¹_C(R_i,h_z)=0.

In fact a map to h_L is zero at L by the arrows c_j:L→u,
and h_z is zero at L. Vanishing on Γ detects vanishing into
these representables. At an extra object E_Z of the host an
element of h_j(E_Z) is a Y-map Z→h_j|Y, detected by composition
on all elements of Z at the three Y vertices u,z,v.

For the Ext¹ vanishing, cover R_i by h_L copies and projectives
at extra E_Z only. The cover can be chosen so because the
h_L copies already cover the restriction to Γ. The kernel has
the full spaces of the covering module at u and v. Its v-space
is therefore spanned by the two arrow images from u. This is
clear for N=h_L|Y and holds for each nonprojective indecomposable
Z in the submodule list. Otherwise a functional on Z(v) vanishing
on both arrow images, together with its pullback along t:z→v,
would give a nonzero map to the projective P_z=Y(z,−). Its image
would be projective by hereditariness and split from Z. This
proves the spanning assertion. Consequently any map from the
kernel to h_z vanishes at v and hence at z by injectivity of t
on P_z. It vanishes everywhere, since h_z is supported at z,v.
This proves the assertion about Ext¹.

Write R=R₀. By the truncation calculation the natural maps

    Ext²_C(R,h_j) → Hom_C(P′,h_j[2])

are injective for j=L,z and bijective at z. By convexity, the
image of either map is contained in the image of restriction
from Hom_B(P,h_j[2]). But by duality on projectives this last
space is Hom(j,S[2]). In the input category there are no maps
from T_s to any shift of A_s. Consequently every map L→S[2]
is a sum of maps through the d_i:L→z, by the triangle of T_s.
The composite of the preceding facts forces a surjection

    Ext²_C(R,h_z)ʳ → Ext²_C(R,h_L)                         (*)

induced by the d_i. Explicitly, lift a second extension at L to
B and pass to its derived morphism. Factor that morphism through
the z copies and restrict the factors back to C. Use bijectivity
at z and injectivity at L.

## The outgoing data contradict the surjection

The ordinary R satisfies the degree-zero relations in the
[projective-completion obstruction](2026-12-31-212654-no-projective-completion-of-the-auxiliary-corner.md).
We give the short argument needed here for arbitrary S. Write
E=R(L). The two complexes A_j for j=u,v give

    0 → E⊗Γ(L,W′_j) → R(W′_j) → M_j → 0,

where W′_u=U, W′_v=V and M is the sum of the r regular lines on
the Kronecker pair. Indeed the possible connecting map out of M
lands in R₁(L)⊗Γ(L,W′_−) on those two vertices, a sum of
Kronecker projectives at u. The map vanishes since b−λ_l a
acts injectively there for every l. Also E→R(z)ʳ is injective
by Hom(S,T_s)=0.

Take a projective surjection G₀→R using E⊗h_L and r copies of
h_U for lifts w_l of the standard generators of M_u, plus any
necessary projectives of the pure Y part of the host. On the
subcategory X=(L,U,V) the kernel is exactly r copies of the
projective at V, with generators

    δ_l=(x_l,−B_l),      x_l=b−λ_l a,

where B_l∈E⊗Γ(L,V) is the unique lift of R(x_l)w_l. Write
φ_l(c_i a)=δ_il and φ_l(c_i b)=λ_l δ_il on C(L,v). In either
dual slot we have

    (1⊗φ_l)B_l=0.

Indeed φ_l⊗d_j in that slot gives a map V→z since φ_l kills
every d_j t. It is killed by x_l since φ_l kills C(L,u)x_l.
Composing the relation with these maps gives vanishing after
every R(d_j), proving the claim. These are the path evaluations
of the cited five-generator embedding.

Cover the first kernel by G₁=h_Vʳ⊕T₁ with the indicated lifts δ_l
and with T₁ a sum of pure Y projectives of the host. Put
Z₀=ker[G₁→G₀]. It is projective and supported off X, hence also
a sum of pure Y projectives. On such projectives the restriction
to Γ identifies maps into h_L or h_z with arbitrary Y-maps into
N or P_z, by the definition of Γ̂ as the opposite of the category
of the specified modules. The same holds for maps from them to
h_V, whose restriction is the module

    Y_v = ker[P_v ⊕ (D C(L,v))²⊗N → I_v²].

Fix l and one dual slot. For each i≠l take the map into the
l-th h_V from the pure projective of the host corresponding to
the summand N_i of N, given on Y by

    N_i → Y_v,     m ↦ (0,φ_l⊗m)

in that slot. We use linear extension to sums if necessary.
The module N_i is generated at u,z by c_i,d_i with arrows a,b
the two inclusions and t given by (−λ_i,1). The displayed map
lies in the kernel by the different indices. It is killed by
δ_l, since x_l kills φ_l and the contraction of B_l vanishes.
Thus it factors through Z₀.

Evaluate a map Z₀→h_L on these r−1 maps. Every boundary extending
over G₁ gives the same scalar times the natural inclusion
N_i→N for every i≠l. Indeed the map on the l-th h_V is an
element of Γ(L,V), evaluated by the single functional φ_l.
Every map factoring through copies of h_z gives zero on them,
since Hom_Y(N_i,P_z)=0 by the spanning argument above.

On the other hand fix i₀≠l and project the l-th copy of Y_v
to N_{i₀} in the chosen slot using the functional on D C(L,v)
given by evaluation at c_l a. More explicitly, the map takes φ⊗m
to φ(c_l a) times the N_{i₀} coordinate of m, included back in
N, and kills the P_v component. Restrict it to Z₀|Y via the
projection of G₁. This gives a genuine map Z₀→h_L by the pure
projective description. Its values on the r−1 test maps have
scalar one for i₀ and zero for every other index. Therefore its
class in Ext²_C(R,h_L) cannot belong to the image in (*).
This contradiction proves the assertion for all bounded S.
