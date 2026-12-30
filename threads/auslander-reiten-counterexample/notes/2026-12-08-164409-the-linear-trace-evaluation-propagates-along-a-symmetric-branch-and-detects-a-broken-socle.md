# Gluing a symmetric branch transfers the old trace test to every leaf

Date: 2026-12-08T16:44:09+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent. No independent or owner check.

For an augmented finite-dimensional algebra R with augmentation ε_R and a distinguished bilateral scalar socle kh_R containing the entire bilateral scalar annihilator, write V(R)⊂k for the image of θ↦λ, θ(ε_R)=λh_R, on symmetric R-bimodule maps DR→R. The unit has coefficient one in the augmentation and h_R has coefficient zero. This is the scalar linear test for splitting the symmetric deformation described in the companion note.

If R and H have these properties and

    C=(R×_k H)/k(h_R,−h_H),

the common scalar line of C is again the entire bilateral scalar annihilator. Its evaluation image is

    V(C)=V(R)∩V(H).

In particular if H is connected split basic symmetric with trace normalized by τ_H(h_H)=1, *every* scalar vertex belonging to H in the glued algebra has evaluation image V(R), after normalizing its own socle by τ_H. This includes a Brauer tree of arbitrary size, and does not require the chosen root to have a two-dimensional ordinary corner. Thus adding vertices with injective projective covers can preserve all scalar Ext vanishings without improving the trace-deformation test anywhere on the newly attached tree.

## Passing both ways through the connected sum

The augmentation ideal of C is the sum of the original augmentation ideals, which annihilate one another and meet along kh. An element killing it on both sides must have zero augmentation (since it kills h). Writing that element as an old plus a new component and testing against each branch forces both components into the common line.

There is a canonical dual presentation

    DC={ (f,g)∈DR⊕DH : f(h_R)=g(h_H) } / k(ε_R,−ε_H).

For θ_R and θ_H with the same value λ, the componentwise map lands in the fiber product since ε_R(θ_R(f))=λ f(h_R) and similarly for H. It takes the relation (ε_R,−ε_H) into the socle relation and induces a symmetric C-bimodule map with evaluation λ. In the other direction use the unital embedding R→C, r↦[(r,ε_R(r)1_H)]. Choose g₀∈DH with g₀(h_H)=1. The map

    F:DR→DC,       f↦[(f,f(h_R)g₀)]

is R-bilinear, because both actions on h_R factor through ε_R. Its dual is F*:C→R, [(r,t)]↦r+g₀(t)h_R. It sends the common h to h_R. Also F(ε_R) is the common scalar functional of C. For every θ_C, the composite F*θ_CF is therefore a symmetric R-bimodule map with the exact same evaluation. Exchanging branches proves the equality.

In a connected split basic symmetric H choose socle elements h_i at every vertex i with τ_H(h_i)=1. At the glued root use h_R=h_p. The nonroot socles of the H-projectives persist: the corresponding right ideals already belong to the augmentation ideal of H, and all old augmentation-radical factors act by zero on them. At the root the preceding annihilator calculation applies. Given a nonloop quiver arrow a:i→j of H, its class survives modulo rad² C. Indeed products from different augmentation branches are zero, new old-branch products can only contribute the common socle in the (p,p)-component, and the old-and-new idempotents remain vertexwise. Choose f∈DC supported on iCj, vanishing on rad² C and taking a to one. Then fa=ε_j and af=ε_i, with the dual actions (rfs)(u)=f(sur). A bimodule map has θ_C(f)∈jCi=jHi, so aθ_C(f) and θ_C(f)a both belong to H and have the same τ_H-trace. They are precisely λ_i h_i and λ_j h_j. The nonloop edges connect all distinct vertices in a connected basic algebra, giving λ_i=λ_j everywhere. The inverse-trace identification DH→H supplies all scalar values on H, and the preceding descent constructs θ_C with every value in V(R).

## One new leaf and the missing scalar relation

Let the old R be a normalized ordinary ARC algebra at p with signed socle h_p. Adjoin a new vertex q and arrows a:p→q, b:q→p in traversal notation. Put ba=h_q, ab=c h_p with c∈k, all products of three new arrows zero, and all products of new arrows with old radical elements zero. The only old actions on a and b are through the idempotent p and its scalar augmentation. This associative finite algebra is C_c. The primitive projective qC_c has top and socle the scalar s_q and middle factor s_p. It is injective for every c: the functional supported on h_q gives a perfect pairing qC_c×C_c q→k, with b and a pairing by ba.

Use duals a*,b* to the arrows. For symmetric bimodule maps,

    θ(a*)=λ_q b,   θ(b*)=λ_q a,   λ_p=c λ_q.

These follow by multiplying a* by a on the two sides, yielding ε_q and ε_p, respectively. The old corner at 1−q is R and carries the restriction θ_R of θ. Conversely any θ_R and λ_q satisfying λ_p=cλ_q extend by these two arrow formulas and

    θ(ε_q)=λ_q h_q,    θ(h_q*)=λ_q q+μh_q

for arbitrary μ∈k. These write all four corner maps; the only mixed identities beyond ab and ba are θ_R(f)a=cλ_q f(h_p)a or its transpose, true by symmetry. Thus for c≠0 the new map space is Θ(R)⊕k with the evaluation rescaled by c, and for c=0 the space is ker(ev_R)⊕k² with independent λ_q,μ. This proves directly that a nonzero evaluation at a projective-injective scalar vertex cannot in general be inferred just from injectivity of its cover.

For c arbitrary the first two projectives of a minimal resolution of s_q are qC_c and pC_c, and its second syzygy is L=rad(pR): left multiplication by b on pC_c has image kb⊕kh_q and kernel L. All later projectives come unchanged from the resolution of L over R and omit the old scalar p, since that scalar is self-orthogonal. In particular s_q is a nonprojective self-orthogonal scalar of infinite projective dimension. Its self-Ext positivity is independent of c. At the regular target the image of the first differential C_c q→C_c p is kb+k c h_p. The kernel of the following differential is kb+kh_p, since these are exactly the maps from the old vertex annihilating L, using Hom_R(s_p,R)=kh_p. All later cohomology agrees with the old positive regular vanishing: the old off-p projective terms and their Hom into the regular are unchanged, and the extra kb annihilates L. Hence c≠0 gives a normalized scalar at q. At c=0 one degree-one regular class survives, supported on the old left vertex p. The degree-zero regular maps at q are now two-dimensional, represented by a and h_q; for c≠0 only h_q survives.

At c=0 consider the symmetric deformation Eθ constructed with θ_R=0, λ_q=1 and μ=0. Its two idempotents over q split the new q vertex, but both resulting one-dimensional modules have a positive self-extension. Indeed the old corner is T(R), containing its p-socle element (0,ε_p). Put q₁=(0,h_q*) and q₀=(q,−h_q*). Set a₁=(0,b*), b₁=(0,a*), a₀=(a,−b*), b₀=(b,−a*). These elements give the entire new off-diagonal elements. Multiplication gives a₁b₁=(0,ε_p), a₀b₀=−(0,ε_p), b_i a_i spans the socle at q_i and cross products are zero. In particular the two branches have no interaction with old radical arrows.

The known homological map T(R)→D=k[δ]/δ², (r,f)↦ε_p(r)+f(h_p)δ, sends (0,ε_p) to zero. Its kernel is stratifying with complementary-to-p idempotent e, by the [all-field dual-number quotient](2026-12-08-111035-homological-quotients-onto-arbitrary-trivial-extensions-over-every-field.md). In Eθ the e-corner and both outside e-modules are identical to those in T(R), and the ideal they generate is unchanged, since both q-vertices attach only through arrows annihilating the old radical. The idempotent criterion shows that the quotient of Eθ by that same ideal is homological. It has just the three vertices p,q₀,q₁, the loop δ at p, arrows a_i,b_i, and the sole nonzero products of radical generators b_i a_i, one socle at each leaf. Its dimension is ten. The second syzygy of the q_i-simple is s_p⊕s_{q_j} for j≠i, by taking the kernel of p-projective→rad(q_i-projective). The radical of its p-projective is s_p⊕s_{q₀}⊕s_{q₁}. Thus its third syzygy has s_{q_i} in the top. Homologicality transfers Ext³(s_{q_i},s_{q_i})≠0 to Eθ. This calculation explains explicitly why the free λ at the broken edge does not supply a symmetric scalar counterexample.
