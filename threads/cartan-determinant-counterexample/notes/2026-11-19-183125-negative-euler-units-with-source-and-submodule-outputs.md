# The Euler determinant after adjoining source-to-submodule outputs

Date: 2026-11-19T18:31:25+09:00
Agent: /root/transport (row and reductions), /root/endomorphism (integral units), /root (source construction)
Status: proved/agent; no independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Work over ℚ on the [five-site construction](2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md). Put Ī equal to the old three-leaf submodule of X with center line ℚe₁, extended by zero at both framings. At every increasing edge add m copies of S⊗DĪ with the source simple S at the tail. All satellite blocks factor through a hereditary Kronecker brick of self Euler characteristic zero. The reductions apply to any number of satellites of this type.

## The additional row

Use the old packet columns q=S̄₄+S̄₅, S, v=S̄₄+S̄₅+S̄₆ and the packet rows D I_old, D U_old, DT of the 15:41:11 packet calculation. Write K₀ for their three-by-three matrix and B₀ for their raw pairings against the six ordinary columns X,S,P_o,S̄₄,S̄₅,S̄₆. They are

    K₀ = [−2, 2,−3]       B₀ = [0, 2,0,−1,−1,−1]
         [−2, 3,−3]            [0, 3,0,−1,−1,−1]
         [ 2,−3, 3]            [1,−3,0, 1, 1, 1].

In particular the proposed new row is exactly the first packet row before elimination. Since two packets occur at each diagonal, the rows after eliminating packets are (1+2K₀)⁻¹B₀. This identity follows directly from subtracting 2K₀(1+2K₀)⁻¹B₀ in the Schur complement. The first row of (1+2K₀)⁻¹ is (13,8,18), giving

    k_I = (18,−4,0,−3,−3,−3).

Against the packet columns themselves the raw row is (−2,2,−3) and the eliminated row is (−6,−4,−9), by the first row of (1+2K₀)⁻¹K₀. In the old six-type matrix K, with row order DX,DT,DZ,D S̄₄,D S̄₅,D S̄₆, one has the integral row identity

    2k_I = k_DT − k_DZ − k_D S̄₄ − k_D S̄₅ − k_D S̄₆.

Write F for the strictly increasing adjacency matrix and M=mF. In the direct order-30 Euler determinant det(1+V(K⊗1₅)), add the six block entries (18M,−4M,0,−3M,−3M,−3M) to the block row for S. Equivalently, for m=2 the signed multiplicity row of S in V becomes (N,J+F,−F,−F,−F,−F), with N the multiplicity of S⊗DX. These signed multiplicities are an equality among contractions. The actual added upper modules all have positive multiplicity. The satellite eliminations are unchanged because their exterior factors still have χ(Y,Y)=0.

## The reductions

Use L=Σ_l L_l, R=Σ_l R_l and D=Σ_l R_l L_l from the old five-site pencil. Below 1 means the identity of order five. Set

    Z=1−4R,   E=2·1+R−D,   G=Z⁻¹E,
    C=1−L+5G,               C_I=L−4·1−14G.

For the given R, det Z=−180959. The updated integral order-15 formula is the determinant of

    [ Z,              0,            E             ]
    [ −5J+18M,        1+J−4M,       N−JL+3ML      ]
    [ 10·1,           −3·1,         1+2L          ].

To see this from the order-30 expression, write its six variable blocks as x,y,z,u₄,u₅,u₆. Adjoin w=−10x+3y+z+2Σ_l u_l by an identity pivot. The projective row gives z=0 since H=0. The leaf rows give u_l=−L_l w. In the first block row, each old right-leaf contraction is w−4x+u_l. The resulting first equation is Zx+Ew=0. The S row receives Nw from the ordinary source-simple upper, J(−5x+y−Lw) from the source-to-sink uppers, and M(18x−4y+3Lw) from the new ones. The w-defining relation supplies the last block row of the displayed matrix. All eliminated diagonal pivots have determinant one.

Eliminating x gives x=−Gw. The last row now gives 3y=(3·1−2C)w. In the S equation three times the DT contraction becomes Cw, and three times the D I_old contraction becomes C_I w. The final formula is therefore

    det Z · det [ (J−2·1) C + 3(1+N) + M C_I ].

There is no extra scalar factor. After eliminating x the remaining two-by-two matrix is [B,D′;−3·1,A], whose determinant equals det(BA+3D′) by the scalar pivot. No matrix factors were commuted. Since C+C_I=−3(1+3G), the second determinant can also be written as

    det [ (J−2·1−M) C + 3(1+N−M−3MG) ].

Modulo 3 the negative-unit test becomes det(J−2·1−M) det(ZC) ≡ −1. The denominator of G is prime to 3.

For a finite arithmetic check, retain the J, leaf permutations and N=F of the original strict three-swap unit. Direct exact arithmetic in the 30-, 15- and 5-dimensional formulas gives identical results: −1 for m=0, 8722804572 for m=1, 8006002025 for m=2, and −33384908434 for m=3.

## Product rows and the earlier degree-six census

For a new target S⊗D I_old, the only other upper types whose products can survive projection to it are P=X⊗DX and, when present, N=S⊗DX. They project using the inclusion I_old→X and, for P, the source quotient X→S. No old left leaf maps to S, an old right leaf receives no product, and a projection from J would require a map I_old→T. Conversely a new target cannot feed J or N by ordinary Hom since Hom(T,I_old)=Hom(X,I_old)=0. For m=2, its two rows can be independent modulo the P and N rows across the four old or satellite middles.

The new off-diagonal top has no scalar triangle with lowers. Its reciprocal cuts with a lower have Ext⁰(S,X)=Ext¹(S,X)=0 at the source, and Hom(X,I_old)=0 at the opposite site, so a total of two ordinary degrees still gives no class. For an ordinary reverse upper, its left factor would have to map to I_old, and none of X,S or the old leaf simples S̄₄,S̄₅,S̄₆ has such a map. Thus the new tops add no ordinary two-top pair or any of the preceding degree-six one-top terms. For the increasing scalar-middle transition with endpoint marks (3,1), there are exactly four possible middles, including the weak satellite. The product endpoints for P, N, and each new top induce injective maps on the full tensor of marks. Indeed on the left source quotient π all d_l=c_l b′_l π lift. On the right inclusion I_old→X both basis vectors q₄,q₅ lift to Ext¹(X,I_old) using the old transverse extensions through e₁. The degree-one self-extensions are spanned by a_l p_l for l=4,5, with each a_l represented through the submodule Ī. A nonsingular four-by-four scalar matrix for the rows P,N and the two new tops consequently detects an arbitrary marked tensor at each middle, even allowing separate entangled tensors there: at each row first invert its fixed exterior injection on its image, then invert the scalar coefficient matrix. This rank condition is attained on every increasing edge on a common nonempty open. It eliminates the specified increasing transition on the fixed-length, fixed-spacing comparison; it does not certify finite total Tor.

## Two integral choices of multiplicities

Let (a,b,m) give the multiplicities of S⊗DX on increasing and decreasing edges and of S⊗DĪ on increasing edges, respectively. Every diagonal of J is two. Old left leaves have counts (2,2,2) on increasing edges and (4,4,3) on decreasing ones, with the listed exceptions changed to (3,4,4).

For (a,b,m)=(1,0,2) exchange the counts on 2→1, 4→1 and 4→2. The rows of J are (2,1,1,0,0), (1,2,0,1,1), (0,0,2,0,1), (1,0,0,2,2), (5,1,6,1,2). The last three leading principal minors of the order-15 matrix are −21473811897, −1950466399 and −1. This model still has the two-scalar Tor family in degree 12n+3.

For (a,b,m)=(1,2,2) exchange the counts only on 2→1 and 3→2. The rows of J are (2,1,2,1,0), (0,2,1,0,0), (1,0,2,0,1), (4,2,0,2,0), (2,3,3,4,2). The last three leading principal minors are −17479053405, −2520049089 and −1. The order-30, order-15 and order-five expressions all equal −1 for each witness.

The [exact arithmetic certificate](../../../results/cartan-determinant-counterexample/2026-11-19-source-and-submodule-units.md) gives the matrices and replays the evaluations. The [two-scalar return](2026-11-19-183125-three-unbounded-families-of-tor-in-the-five-old-sites.md) excludes the first profile. The [130-component source](2026-11-19-183125-a-negative-source-on-five-old-and-125-kronecker-components.md) uses the second.
