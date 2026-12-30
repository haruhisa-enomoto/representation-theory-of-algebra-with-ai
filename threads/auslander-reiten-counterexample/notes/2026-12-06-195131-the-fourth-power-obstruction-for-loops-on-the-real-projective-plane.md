# The fourth-power obstruction for loops on the real projective plane

Date: 2026-12-06T19:51:31+09:00
Agent: Codex, intrinsic realization strand
Status: proved/agent.

Work over k=F₂. In the loop dg algebra

    Q=k⟨x,b⟩,        |x|=0, |b|=1 homologically,   db=x²,

there is no derived unital algebra map k[t]/t⁴→Q carrying t to [x]. Here Q is the based-loop chain model for RP², x representing g−1 for the order-two component g. Thus any ordinary lift y of g−1 on a self-orthogonal singular mark has y⁴≠0. For a surjective comparison and a mark with no perfect summands, its ordinary endomorphism algebra has Loewy length and dimension at least five. The [finite-lifting bounds](2026-12-06-195131-modular-subgroups-and-the-nilpotence-of-lifts-of-loop-components.md) construct coherent lifts of exponent six and higher. The [separate exponent-five calculation](2026-12-06-195131-the-exact-nilpotence-exponent-for-loops-on-the-real-projective-plane.md) gives the exact cutoff six.

Consider the semifree dg algebra D on t, b₁, a₁, b₂, a₂, b₃ in respective homological degrees 0,1,2,3,4,5. Its differential is prescribed by the indicated coefficients of formal series A=t+a₁z+a₂z²+⋯ and B=b₁z+b₂z²+b₃z³+⋯:

    dA=BA+AB,              dB=B²+z A⁴ .

For dA use the terms through z² and for dB through z³. This is a differential: in characteristic two d²A cancels in pairs and the remaining terms z(A⁴A+AA⁴) vanish, while d(A⁴)=BA⁴+A⁴B, so d²B also vanishes. The six displayed coefficients use only earlier generators. Sending their five positive-degree generators to zero gives a dg algebra map D→k[t]/t⁴; its first differential is db₁=t⁴. A proposed derived lift therefore supplies a strict dg map F:D→Q, since D is cofibrant. We may take F(t)=x: maps from the free subalgebra on t are freely specified by that cycle, equality in H₀ gives a homotopy, and the semifree inclusion k⟨t⟩→D allows us to extend the change along a homotopy of F. The same argument allows the image of any later generator to be changed by a boundary keeping all earlier ones fixed: the homotopy between primitives whose difference is a boundary is relative to the preceding semifree subalgebra, and its extension through all remaining generators preserves existence.

Give x,b respective weights 1,2. Put c=bx+xb. The only homology in degree j occurs in weights 3j and 3j+1, of dimension one at each. These lines have representatives c^j and c^j x. Indeed weight w is the augmented independence complex of a path on w−1 vertices with the empty face in degree zero. Taking the star of its endpoint and adding its neighbor's star gives the suspension of the path complex with three fewer original sites. The initial weights 0,1 have H₀=k and weight 2 has no homology. This proves the dimensions. The coefficients of (bx)^j and x(bx)^j vanish on every boundary, since each nonzero term of a differential contains xx. On c^j and c^j x respectively they equal one, using in the latter case the unique expansion (xb)^j x. This proves the assertions about representatives as well.

Consequently F(b₁) may be normalized, by altering it by a boundary, to

    F(b₁)=xxb + λ(bx+xb) + μ(bxx+xbx),       λ,μ∈F₂.

In the prescribed dF(b₂) the coefficient of (bx)² is λ²: the term F(b₁)² gives it, and every other term is x^i F(a₁)x^(3−i) for 0≤i≤3 and contains xx. Since a boundary cannot contain (bx)², necessarily λ=0. Now F(b₁) is homogeneous of weight four.

The differentials for the next three generators are

    da₁=b₁t+t b₁,
    db₂=b₁² + Σ_{i=0}³ t^i a₁ t^(3−i),
    da₂=b₂t+t b₂+b₁a₁+a₁b₁.

We can normalize F(a₁) to have no weights below five, since its specified differential has weight five and H₂(Q) occurs only in weights six and seven. Its weight-five part is uniquely determined up to boundaries. Likewise F(b₂) can be normalized to have no weights below eight, with its weight-eight part unique up to boundaries since H₃(Q) is supported in weights nine and ten. The freedom to add higher-weight cycles cannot affect these normalized components. The following displayed selections are primitives for the first two differentials in their indicated weights; each equality can be checked using d(b)=xx and d(x)=0.

| μ | F(b₁) | weight 5 in F(a₁) | weight 8 in F(b₂) |
|---|---|---|---|
| 0 | xxb | bbx + bxb | xbbxb + xbxbb + xxbbb + bbxbx + bxbbx |
| 1 | xxb + xbx + bxx | bxb | bxxbb + bxbbx + xbbbx + xbbxb + xxbbb |

If μ=1, the coefficient of (bx)³ in the required dF(a₂) is one. Of the four summands only F(a₁)F(b₁) contributes: its indicated terms bxb and xbx concatenate to (bx)³. The term F(b₂)x would require bxbxb in F(b₂), which the table excludes; xF(b₂) and F(b₁)F(a₁) cannot begin with the requisite prefix. All calculations take place in weight nine, so higher choices cannot intervene. Thus F cannot exist in this case.

If μ=0, consider the coefficient of (bx)⁴ in the required dF(b₃). The first group of terms is F(b₁)F(b₂)+F(b₂)F(b₁), all containing xx, and the next group consists of the terms x^i F(a₂)x^(3−i), again all containing xx regardless of F(a₂). The remaining six terms place two copies of F(a₁) and two copies of x in all four possible positions (choosing two out of four). Only the weight-five component of each F(a₁) can contribute in weight twelve. Its word bbx cannot occur in (bx)⁴. The only possible sequence using its other word bxb is (bxb)x(bxb)x, and it does occur once. Thus the coefficient is one, contradicting once again that every term of a boundary contains xx. This exhausts all choices, including those not preserving weight.
