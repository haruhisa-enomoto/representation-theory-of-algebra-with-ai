# The mod-three condition with no diagonal projective/injective outputs

Date: 2026-11-19T17:30:17+09:00
Agent: /root/endomorphism (integral witnesses and mod-three classification), /root (five-dimensional determinant identity)
Status: proved/agent for the reduction; verified-computationally for the specified integral determinants. No independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Use the six-type matrix and the order-fifteen reduction of the [five-site core](2026-11-19-164041-three-negative-units-on-an-ordered-five-site-core.md). Here H counts diagonal projective–injective outputs, J the source-to-sink outputs, and N the source-simple left outputs. The right- and left-leaf matrices at labels l are R_l and L_l. Write F for the strict upper triangular all-ones matrix, E=F+Fᵀ, R=3F+Fᵀ and L=6F+11Fᵀ. Put Z=I−4R, D=ΣR_lL_l, B=Z(I−L)+5(2I+R−D), and C=Z⁻¹B. The full determinant when H=0 is

    det Z · det((J−2I)C+3(I+N)).

The identity follows by subtracting three times the second row from the first row in the order-15 block expression. The new first row is ((I−L),−3I,5I). Subtracting three times R times the second from the third, and then R times the new first, gives (D−2I−R,0,Z). Eliminating the last variable and combining the first two equations gives the stated pencil, including the scalar determinant factor. Here det Z=−180959 is prime to 3. Consequently a necessary condition at H=0 independently of N is

    det(J−2I) det B ≡ −1  (mod 3).

Consider arbitrary permutations of the left multiplicities (4,4,3) on each decreasing arc, retaining the increasing counts (2,2,2). Since R₅=R₆=F, D=FL+FᵀL₄. Choices on the four entries in the bottom row of L₄ are invisible. The six remaining binary choices a,b,c,d,e,f record whether the old left-label-4 multiplicity decreases from 4 to 3 on arcs 21,31,32,41,42,43, respectively. The others are all immaterial for this determinant. For the default B, the rows are

    319 228 193 158 123
    221 256 165 130  95
    168 158 193 102  67
    115 105  95 130  39
     62  52  42  32  67.

Add 5FᵀA to this matrix, where A has the six indicators in their listed positions and all other entries zero. Reducing its determinant modulo 3 and expanding gives

    det B ≡ −1−a−b+c+cd−e−ae−be−acf  (mod 3).

Direct enumeration on the six Boolean arguments yields 21 zeros, 22 residues one and 21 residues two. All 21 zeros exclude a negative unit for every J,N, and any remaining mask requires J−2I invertible mod 3. At the default, its determinant must be 1 modulo 3.

## Two negative units with H=0

The direct order-30 determinant and the order-15 elimination both give −1 for each of the following inputs, with no diagonal W and with N=F. Outside the specified decreasing arcs the ordered multiplicities are (4,4,3) on decreasing arcs, (2,2,2) on increasing arcs. Each listed arc instead has (3,4,4), a swap of labels 4 and 6.

* Change only arc 4→2. Take the five rows of J to be (2,1,1,0,1), (2,2,1,1,0), (2,0,2,0,0), (4,4,5,2,3), (3,6,4,2,2). The fifteen leading minors of the order-15 reduction are 1, −329, 11221, −296009, 7061341, 1750329, −1570940, −724759, 472444, −2230216, −17693116, −84811868, −1419446014, −6921927452, −1.
* Change arcs 4→2 and 4→3. Take the rows (2,1,1,1,0), (0,2,0,2,1), (1,1,2,0,0), (0,0,1,2,0), (5,4,7,1,2). The leading minors are 1, −329, 11221, −296009, 7061341, 1001217, 605052, 172872, −753326, −641206, −10245106, −39946328, −144742264, −3837298397, −1.

In both cases J₁₂=1. On every off-diagonal arc, the number of J copies is within the number of middle vertices, which is four on increasing edges and seven on decreasing edges. Each may therefore receive its own scalar product coordinate. The [integral certificate](../../../results/cartan-determinant-counterexample/2026-11-19-zero-diagonal-and-satellite-sign.md) evaluates both matrices and the five-dimensional formula for each of these witnesses.

On a swapped edge, the six former old-middle leaf pivots still take two of each label. For the five extra product pivots assign the two pairs q₅,q₆ at the two middle vertices and q₄ to the single pivot at the third. In the mixed-input proof, the extra pure-extension rows use q₅ and q₆ against each of y₅ and y₆ and use q₄ against y₄. The decreasing right leaf supplies the existing u against y₄. Choose u independent of q₄ on a swapped edge. This is a nonempty open condition on the freely chosen u and hence can coexist with the open scalar-first and other comparison tests. Labels 5 and 6 give independent first directions since each distinct pair among q₄,q₅,q₆ is independent in the two-dimensional space. The exceptional satellite's unique head in ker(q₄) is on its other exterior site and the existing P pivot detecting it is unchanged.

For the single-swap witness before adding the two terminal source copies on weak sites, the [ordinary-cut degree-six census](2026-11-19-173017-sixth-and-seventh-cyclic-classes-at-diagonal-outputs.md) is C₀(6)=C₁(5)=670, C₀(7)=2340, C₁(6)=2970, C₂(5)=675. This gives −45 after subtraction. A poor left multiplicity permutation does not change the reciprocal one-top dimensions, since each left copy has the same dimensions. On two ordinary tops all eleven poor left copies still pair with the rich reverse leaves. The two matching rich left-label-4 copies are unchanged. Larger off-diagonal J multiplicities make no degree-six contribution because both reverse cuts need at least two ordinary-bar degrees and these tops have no scalar mates in the other old outputs. The retained initial projective and terminal source-simple triplets give the same triangle and top-mate counts as in that census. The old degree-six diagonal W projection and the later U projection studied there are absent at H=0. The [model with the two additional terminal copies](2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md) adds forty one-top coordinates.

The [strict product-row bound and three-swap witness](2026-11-19-174008-splitting-off-unused-injective-outputs-on-an-old-edge.md) exclude these two profiles as finite-Tor sources and give a third exact unit satisfying the bound.
