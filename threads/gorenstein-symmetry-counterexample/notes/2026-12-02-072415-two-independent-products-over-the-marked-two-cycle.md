# Two marked vertices over their entire corner

Date: 2026-12-02T07:24:15+09:00
Agent: receiver
Status: proved/agent.

Let R be the 154,160-dimensional rational Frobenius algebra of the two-sheet construction, G=R⊕N₀⊕N₁, and X=N₀⊕N₁. Write L=End_R(G), so h(Y)=Hom_R(G,Y) is a right L-module. The opposite convention uses Rᵒᵖ and the dual generator DG and gives the same computation. The two-dimensional space of scalar parameters described below occurs in both conventions. Write e for the sum of the two marked idempotents, E=eLe=End_R(X). The ordinary Hom in each direction between N₀ and N₁ is one-dimensional, the two crossing composites are zero, and νNᵢ=N_{1−i}. Thus E is the radical-square-zero two-cycle algebra. Write Q=Le, T=DₖQ, and P=eL. These are an L–E bimodule and two E–L bimodules respectively.

## E-linear maps on the old corner

The space Hom_{E–L}(T,P) is two-dimensional. Every member annihilates both marked coordinates on the right. The radical of E annihilates its image on the left.

To see this, for each N in add X one has a natural right L-map

    ψ_N : Dₖ Hom_R(N,G) → Hom_R(G,νN).

For any projective presentation P₁→P₀→N→0 its source is the cokernel of h(νP₁)→h(νP₀), by dualizing the exact sequence obtained from Hom_R(−,G). The map ψ_N is induced by h(νP₀)→h(νN). It is natural: a morphism N→N' lifts to a map of these presentations, giving the induced source and target maps independently of the chosen lift. Ordinary fullness of h shows that every map from its source to h(Y) is uniquely h(m)ψ_N for a map m:νN→Y, since Hom(h(νPᵢ),h(Y))=Hom_R(νPᵢ,Y) and ν is exact. In particular a right L-map for N=Y=X commutes with E precisely when

    n m = m ν(n)      for every n∈End_R(X).

The two idempotents make m diagonal with components mᵢ:νNᵢ=N_{1−i}→Nᵢ. For either radical arrow n in E both sides of the equation compose opposite crossings, hence both vanish. The two independent crossing scalars are therefore unrestricted. This also proves rad(E) im h(m)=0. The value of ψ_X on either marked coordinate consists of maps Nᵢ→νX factoring through an R-projective: that is precisely the image from h(νP₀); arbitrary projective factorizations lift through νP₀→νX. Every marked-to-marked ordinary Hom is one-dimensional and survives stably, so these two coordinates are zero. At R-projective coordinates ψ_X is surjective, so neither crossing parameter is lost. If h=h(m)ψ_X then h(T)Q=h(T)Le=h(T e)=0. In the opposite convention apply the argument to the swapped markings DₖNᵢ, using ν_{Rᵒᵖ}DₖNᵢ≅Dₖν_R⁻¹Nᵢ.

## Matched products

Take B=[[L,Q],[Tʳ,E]] with zero mixed products; let b denote the whole new E corner, and let p=e+b. The second diagonal Δ=pBp has entries [[E,E],[ (DₖE)ʳ,E ]], with both products between its off-diagonal entries zero. Denote its copies of e,b by f,g. Set J=Dₖ(pB), K=Dₖ(Bb) and V=Δg⊗_E K. For any tuple hₗ in Hom_{E–L}(T,P), define a B-bimodule map J⊗_Δ V=Jg⊗_E K→B by the formula

    μ((qₗ),t)=Σqₗhₗ(t),     qₗ∈Q, t∈T,

with all other old corners zero. The identity hₗ(T)Q=0 makes this B-bilinear, including at the zero b corners. The old reverse module Tʳ also annihilates im μ, since T=DₖQ and im μ·Q=0. Define ν:V⊗_B J→Δ by extending Δ-linearly from g and assigning only its old T⊗DₖP component a value in (DₖE)ʳ:

    ν(t,η)ₗ(x)=η(x hₗ(t)),     x∈E.

Left E-linearity uses hₗ(xt)=x hₗ(t); right E-linearity uses (ηx)(p')=η(xp'). The map is balanced over L by right linearity of hₗ. For the crossed B-actions, the only potentially nonzero value on the side supported at L occurs when q∈Q acts on the b-part of Jf. Its value has the form ω(x hₗ(t) q)=0 for ω∈DₖE. All remaining b components of the formula vanish on both sides. Right multiplication Jg by ξ=(ξₗ)∈(DₖE)ʳ sends (qₗ) to the functional p'↦Σξₗ(p'qₗ). Therefore the possibly nonzero Morita identity μ(y,v)y'=yν(v,y') evaluates at p'∈P to

    Ση((p'qₗ)hₗ(t)).

On Jg the left side vanishes since im μ kills Q, and both sides vanish at b. Likewise ν(v,y)v'=vμ(y,v') vanishes on both sides because (DₖE)ʳ kills Δg and im μ kills T. This gives associative products with no claim that other pairings outside this family have been classified.

Take r=2 and use the two independent idempotent-supported crossing maps h₁,h₂. Since rad E kills both images, all values of ν vanish on rad E. The image in (DₖE)² has dimension exactly two: in its first component it is the dual of the marked diagonal at vertex 0, in its second the dual of the marked diagonal at vertex 1. Each is attained by choosing t on which its hₗ is nonzero and η detecting that value. There is a nonzero triple product at each marked vertex. Indeed choose t at that domain idempotent, normalize η(hₗ(t))=1, and take y with qₗ=eᵢ (its marked idempotent), other coordinates zero. Then μ(y,t)=hₗ(t), and μ(y,t)η=yν(t,η) is nonzero upon evaluation at p'=eᵢ. This distinguishes genuine coupled products on this nonsemisimple base from products surviving only on two disjoint trivial blocks. The image of μ still has square zero.

The underlying blocks have dimensions 158,948 (L), 166,140 (B), 7,196 (J), 4,800 (V), and 20 (Δ), giving 178,156 for the final algebra. For J, the old marked block summed over the two rows has dimension 2·1,198 plus the 4 entries of E, and the b block has dimension 2·2·1,198+4. For V use that Δg is free of rank two on the right over E.

Both regular dimensions are infinite by the [two corner restrictions](2026-12-02-072415-two-corner-restrictions-over-a-frobenius-marked-algebra.md), for all the indicated multiplications.
