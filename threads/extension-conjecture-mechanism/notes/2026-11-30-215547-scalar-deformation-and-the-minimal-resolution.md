# How the loop loses its higher self-extensions

Date: 2026-11-30T21:55:47+09:00

Agent: Codex
Status: proved/agent, using the audited characteristic-zero construction of Tang.

## Two algebras to compare

Let S be a vertex simple of an elementary algebra. In its minimal projective resolution, the multiplicity of the projective at vertex j in degree n is dim Extⁿ(S,S_j). Strong no-loop forces the resolution to continue. The Extension Conjecture asked whether a loop forces *the original projective* to continue appearing. To understand the difference, we can vary one parameter and follow that multiplicity.

All modules below are right modules. Fix a field k of characteristic zero. Tang constructs a finite-dimensional algebra A free of rank 129 over its central subalgebra B=k[t]/(t³). Its fibre R=A/tA is a Koszul algebra of finite global dimension. The simpler algebra B⊗R already has these properties. For a vertex simple, its self-Ext over B⊗R has a copy of Ext*_B(k,k) in every degree, by tensoring the two resolutions and applying Hom. What changes on passing from B⊗R to A? [Tang, TeX lines 275–333, 572–715, 781–808](https://hexagonmath.org/2611.01451v1) · [Proof audit](../../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md)

There is a flat family realizing this comparison. Over the parameter line with coordinate s, form

    B′ = k[s,t]/(t³),          φ: B → B′,   t ↦ st,
    𝒜 = A ⊗_(B,φ) B′.

Base change of a free B-basis gives a free B′-basis, hence every fibre has dimension 387. At s=0 we obtain B⊗R. At a nonzero scalar s we obtain A up to rescaling t. In the presentation of 𝒜 the linear correction to the arrow relations carries the factor st and the constant correction carries (st)². All vertices give simples in each fibre by killing t and the arrows. In particular the simple at 11 has a loop and infinite projective dimension in every fibre. For projective dimension this also follows directly by restricting to B, where the residue k has infinite projective dimension.

## Why cancellation is possible in a central nilpotent extension

There is a test that applies before choosing a Koszul algebra. Let A be any finite-dimensional algebra free over a central copy of B=k[t]/(tᵐ), m≥2, over any field. Put R=A/tA, and let U,V be right R-modules inflated to A. The change-of-rings spectral sequence is

    E₂^(a,b) = Ext_R^a(U,V)   for every b≥0   ⇒   Ext_A^(a+b)(U,V).

Indeed R has the free A-resolution alternating t and tᵐ⁻¹. Applying Hom_A(−,V) gives zero differentials and a copy of V in each degree. This identification respects the right R-action: lift left multiplication by an element of R to left multiplication by a representative in A throughout the periodic resolution and evaluate at 1. The usual composition of Hom functors under inflation gives the spectral sequence with these coefficients; it is first quadrant.

Thus the same finite-fibre calculation repeats in every scalar degree on the second page. A higher differential can remove classes in one column using classes lying further to the right. In particular, if Ext_R^a(U,V)=0 for a≥2, only columns 0 and 1 occur and all higher differentials vanish for degree reasons. Then, for n≥1,

    dim Ext_Aⁿ(U,V) = dim Hom_R(U,V) + dim Ext¹_R(U,V)

for finite modules. Taking U=V simple shows that no counterexample of this central-extension form can occur at a vertex having no self-Ext over R in degrees ≥2. Even a quotient of finite global dimension can have precisely the higher self-Ext needed for cancellation. In Tang's example the degree-three class in the marked R-corner does this. Below its action is obtained directly from the filtered resolution, without a choice of representatives in the abstract spectral sequence.

## One differential accounts for the difference

Tang's auxiliary graded Koszul algebra F supplies both the finite resolution over R and the extra maps that extend it to A. Write x for the diagonal curvature element of degree two in F, δ for its graded derivation, and z=δx for the diagonal element of degree three. Here δ²=[x,−] and z²=0. At vertex 11 the corner of F is the twelve-dimensional algebra G. The letters x,z refer to F and G, while the ordinary loop of A is t e₁₁.

The reason z occurs can be seen before computing Ext. In the deformed Koszul resolution write D for the operator lifting the ordinary Koszul differential and X,Z for the contractions by x,z. Tang's identities at parameter s are D²=s²t²X and DX−XD=−stZ. Adjoin the scalar resolution over B, with one free generator in each degree and differentials alternating t and t². Write μ_e and μ_u for Tang's exterior and divided-power multiplication operators on this resolution. The correction −s²t μ_e⊗X cancels D² but its commutator with D leaves −s³t² μ_e⊗Z. The correction +s³ μ_u⊗Z cancels this term. The identities Z²=0, XZ=ZX and DZ+ZD=0 finish the square-zero check. These statements follow either by substitution in Tang's four-term differential, or by transposing (sδ)²=[s²x,−] and (sδ)(s²x)=s³z. Filtering by the bounded F-degree gives first the scalar homology and then the exact Koszul resolution over R in every fibre. [Tang, TeX lines 717–895](https://hexagonmath.org/2611.01451v1)

Apply Hom from the resolution of S_i to S_j. Set W=e_iFe_j and let L be left multiplication by the i-th component of z on W. All arrows and all terms divisible by t vanish. The cochains are copies W h_b, b≥0, with total degree |w|+b. The only possible differential is

    w h_b ↦ (−1)^b s³ floor(b/2) L(w) h_(b−2).

The terms with b=0,1 have zero outgoing differential. Writing b=2r+ε, the coefficient r is precisely differentiation of uʳ. Thus each parity gives a copy of the polynomial differential s³ L·d/du, up to sign, with |u|=2. This identifies cochain vector spaces and differentials. It makes no assumption about the Yoneda product.

For s≠0, write H(W,L)=ker L / im L with its F-grading. The homology contributed in columns b=0,1 is W/LW. In every column b≥2 it is H(W,L). Indeed the incoming differential has image LW for every b, and every outgoing scalar in the latter columns is invertible. In particular the Hilbert series for Ext*(S_i,S_j) is

    (1+q) Hilb(W/LW) + q²/(1−q) Hilb(H(W,L)).

The coefficient spaces are finite, so the eventual multiplicity is dim H(W,L). It vanishes precisely when W is free as a graded module over the exterior algebra on one degree-three generator acting by L. To see this, split ker L off in W. Each vector in the complement and its image form one free pair. The residual summands have L=0 and form a copy of H(W,L). At s=0 the entire cochain differential is zero and the Hilbert series is Hilb(W)/(1−q). These two formulas isolate the effect of the deformation.

At the marked simple, W=G and G=V⊕zV with V spanned by 1,x,x²,y,xy,x²y. For a free pair v,zv and either parity, the computation is just the polynomial de Rham calculation: differentiation maps u·k[u] bijectively onto k[u] in characteristic zero. Only the constant v in each parity survives. Their degrees reach 7 and 8 respectively. The same calculation explains the field restriction. In characteristic p, uᵖ has derivative zero. No claim about an ordinary algebra in positive characteristic is needed for this comparison.

One can even locate the scalar periodicity class that disappears. Restriction of Ext to B at vertex 11 picks the F-degree-zero coefficient: a comparison from the scalar resolution sends q to q⊗e₁₁ in coalgebra degree zero of the restricted resolution. This is a B-chain map lifting the identity of k, since every positive coalgebra contraction kills that degree. At s=0 the scalar classes all lift. At s≠0 the bottom generators h₀ and h₁ are cocycles, whereas h_b for b≥2 has nonzero differential proportional to z h_(b−2). No other bidegree can cancel that component. Consequently the image of restriction has dimension one in degrees 0 and 1 and zero thereafter. In particular the degree-two class implementing the periodic scalar resolution has no lift, although the degree-one nonsplit extension does lift.

Why use the generators and coefficients in G? A naive truncation x³=0 conflicts with dx=z and a nonzero x²z, since d(x³)=3x²z. Tang instead writes x³=zy. Choosing dy=−3x² makes the differentiated relation hold. The curvature equation on y now gives [x,y]=d²y=−6xz, explaining the coefficient in yx=xy+6xz. Consequently d(y²)=3[y,x²]=36x²z, which is also d(12zy). Thus the relation y²=12zy is compatible as well. This explains the choices in one finite realization. The existence of an ordinary finite algebra carrying the prescribed complex uses the additional Koszul algebra F and its checked linear resolutions. [Tang, TeX lines 335–570](https://hexagonmath.org/2611.01451v1)

## Where the minimal resolution goes

Fix i=11 and order vertices as 1,3,5,6,8,9,11. The space W_j=e₁₁Fe_j consists of maps from the j-th truncation to G. Evaluation at 1 identifies it with the corresponding subspace of G in Tang's Hom table. Its F-degree on a monomial of G-degree d is d+s_j−6, where s_j runs from 0 through 6. Multiplication by z pairs the monomials xʳ→xʳz and xʳy→xʳzy for r=0,1,2. The following table restricts exactly those pairs to each W_j. The middle column names each source monomial whose image is nonzero.

| j | dim W_j | Sources of pairs | dim W_j − 2 rank L |
|---|---:|---|---:|
| 1 | 1 | none | 1 |
| 3 | 2 | none | 2 |
| 5 | 5 | x²y | 3 |
| 6 | 7 | xy, x²y | 3 |
| 8 | 10 | y, x², xy, x²y | 2 |
| 9 | 11 | x, y, x², xy, x²y | 1 |
| 11 | 12 | 1, x, x², y, xy, x²y | 0 |

For j≠11 every shifted degree is ≤9. For j=11 the homology of L vanishes. In all rows the source of a nonzero pair has shifted degree at most 7. Hence for total n≥9 every surviving H(W_j,L) class occurs once, while the unpaired bottom-column contributions from pair sources have already ended. This proves that the multiplicities in *every* minimal projective term from degree 9 onward are (1,2,3,3,2,1,0). The threshold is sharp because the marked multiplicity in degree 8 is one. At vertex 1 the formula is particularly transparent: W₁ is spanned by x²zy in shifted degree four and z kills it. Thus Extⁿ(S₁₁,S₁) has dimension one for every n≥4 and is zero below four. [Hom-space and product tables, TeX lines 1078–1234](https://hexagonmath.org/2611.01451v1)

## Canonical implications

The same degree-three operator determines which projectives persist in the minimal resolution and which disappear. The split and deformed fibres have the same dimension, scalar subalgebra and quotient R. The deformation couples the scalar resolution to the finite resolution in a way detectable separately at each vertex. This explains the counterexample without assuming periodicity of its syzygies or enumerating infinitely many minimal differentials.
