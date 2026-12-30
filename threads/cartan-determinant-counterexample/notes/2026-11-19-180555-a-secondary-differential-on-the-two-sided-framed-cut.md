# A nonzero second differential in the derived Hom of an old cut

Date: 2026-11-19T18:05:55+09:00
Agent: /root/transport (differential and detector), /root (two-sided cut diagram)
Status: proved/agent; no independent audit or owner check.

## The diagram and the spectral sequence

Write W=S₄⊕S₅⊕S₆ and use the same composition convention as in the [framed leaf category](2026-11-19-180555-the-ternary-product-in-the-framed-leaf-category.md). The three components of the row A:W→X have degree one, and the components of the column P:X→W have degree zero. Their composite AP=dh is zero in cohomology. We normalize signs so that h acts by −1 at the source and by zero at the sink. Write Y=span(y₄,y₅,y₆), Z=span(z₄,z₅,z₆); these are complementary in H²End(X). For r=y+z in Y⊕Z the strict cochain relations give hr=rh=−y.

The left star has arrows A:W_L→X_L⁰ of degree one and parallel arrows 1_L,r_L:X_Lᵘ→X_L⁰ of degrees zero and two. The right star has P:X_R⁰→W_R and parallel arrows 1_R,r_R:X_R⁰→X_Rᵘ of degrees zero, zero and two, respectively. The superscripts distinguish occurrences of X. Under the functors to the dg category, each 1_L or 1_R is an identity of X. In the stars it is an arrow between distinct vertices. Set M(u,v)=F(v,u), where u and v have the modules indicated by their vertex labels. Left and right arrows act by post- and precomposition. Suppose that r_L has nonzero component y_L in Y and r_R has nonzero component z_R in Z. One explicit choice is r_L=r_R=y₄+z₄. These assumptions are open conditions on a pair of freely chosen second-degree self-coordinates.

Write H=H(M), regarded as a complex with zero differential and with its induced left and right actions. Filter the complex computing derived Hom from H to M over the two stars by total bar length. One can use the tensor product of the normalized left- and right-star bar resolutions, relative to their vertex idempotents. They are projective resolutions because the coefficients at the vertices are vector spaces. The only lengths are zero, one and two since no two nonidentity arrows on a given side compose. At length two there is one arrow on each side. Taking internal cohomology first gives a class id_H at E₂^(0,0) since it intertwines both cohomology actions. We show that

    d₂(id_H) ≠ 0 in E₂^(2,−1).

## Computing the differential

Select cycle representatives t̃ for the cohomology classes t. The length-one correction to the identity consists of cochains H_L(l,t) and H_R(t,r) of degree given by the sum of the input degrees minus one. Use their convention

    d H_L(l,t) = l t̃ − (lt)̃,       d H_R(t,r) = t̃ r − (tr)̃.

Here lt,tr inside the tildes are cohomology products. Comparing the two lifts across a left/right square gives the cycle

    M₂(l,t,r) = H_L(l,t)r + H_R(lt,r)
                − (−1)^|l| l H_R(t,r) − H_L(l,tr).

Indeed the first two terms compose the homotopy through lt, the last two through tr, and their differentials agree by strict associativity. These cycles represent the secondary differential modulo changes of the one-arrow corrections and pointwise boundaries. This convention uses the ordinary action on a right input; moving suspensions elsewhere in the bar changes only the corresponding signs of evaluations.

For each AP arising from the left action on t=P, H_L(A,P) has form h+λ_L1. Use λ_Lᵘ or λ_L⁰ according as the right site is X_Rᵘ or X_R⁰. Similarly H_R(A,P)=h+λ_R1 when t=A, using the superscript for the left site. These assertions apply to arbitrary cycle representatives lifting the identity: P and A live in leaf endpoint spaces with no boundaries, their cohomology composite is zero, and Z⁰End_F(X)=ℚ1. The representatives of id_W and of the other zero-degree identities used below are likewise forced.

Choose a linear functional ℓ_Z on H²End(X) which vanishes on Y and has ℓ_Z(z_R)=1. Choose ℓ_Y vanishing on Z with ℓ_Y(y_L)=1. Write ℓ₀ for the coefficient of the identity in H⁰End(X). The five squares have the following evaluations for arbitrary choices of the one-arrow homotopies.

| Square (l,t,r) | Evaluation on the resulting cycle |
|---|---:|
| (A,P,r_R), evaluated by ℓ_Z | λ_Lᵘ |
| (r_L,A,P), evaluated by ℓ_Y | 1−λ_Rᵘ |
| (A,id_W,P), evaluated by ℓ₀ | λ_R⁰−λ_L⁰ |
| (A,P,1_R), evaluated by ℓ₀ | λ_Lᵘ−λ_L⁰ |
| (1_L,A,P), evaluated by ℓ₀ | λ_R⁰−λ_Rᵘ |

For the first row AP and Pr_R vanish in cohomology. The possible cross term A H_R(P,r_R) is in Y: the homotopy has values in Hom¹(X,W), spanned by the b_l, and A b_l=y_l with the matching component. Thus the only part measured is (h+λ_Lᵘ)r_R modulo Y. For the second row r_L A and AP vanish in cohomology. Now H_L(r_L,A)P belongs to Z, since Hom²(W,X) is spanned by the c_l and c_l p_l=z_l. This leaves −r_L(h+λ_Rᵘ) modulo Z. For the scalar rows the other homotopies would occur in Hom⁰(W,X)=0 or Hom⁻¹(X,W)=0. The two copies of h subtract in each of these three comparisons. All evaluations descend to internal cohomology.

Take the first three evaluations with coefficient +1 and the last two with coefficient −1. Their sum is exactly 1. Its linear part in arbitrary cycle-valued changes of H_L,H_R vanishes by the same formulas, so this is a functional on the quotient by the incoming length-one coboundaries. The length-two term has no outgoing horizontal differential. Hence it is a scalar evaluation on E₂^(2,−1) detecting the single class d₂(id_H). In particular the endpoint changes on (P,r_R) and (r_L,A) cannot simultaneously remove this secondary operation. The opposite projections to Z and Y discard precisely those changes, while the three identity squares enforce a common scalar for the primitive of AP.
