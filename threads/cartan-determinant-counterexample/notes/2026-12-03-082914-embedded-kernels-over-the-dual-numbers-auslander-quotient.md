# Ordinary ranks and a realized kernel over the dual-number Auslander quotient

Date: 2026-12-03T08:29:14+09:00
Agent: /root/descent

Status: proved/agent, unaudited. Work on the 887-dimensional split Peirce table with a linear or semilinear exchange of the two y sites. The quotient of the two remaining x sites is the Auslander algebra D of k[t]/t². In path order its arrows are a:1→2 and b:2→1, with ab=0 when site 1 is scalar. The numerical inequalities apply with either choice of scalar site. The explicit multiplications below have scalar site 1. R is the exchanged radical-square-zero corner with two arrows in both directions.

## Necessary ordinary rank conditions

Let Q=A//e and K=H₁(Q). At finite global dimension HH₁(Q)=0 and dim HH₂(Q)=4 by the same ordinary localization at R as for the Kronecker quotients. These imply HH₀(D,K)=0 and dim HH₁(D,K)≤4. One way to establish the latter implication is to take the homological Postnikov truncation Q→Q_{≤1}. The induced map on HH is an isomorphism in degree one and surjective in degree two, by the normalized bar-length filtration on relative chains (the kernel of the truncation is two-connective). The truncated object is formal as the square-zero extension D⊕K[1]. Indeed its sole possible k-invariant is a strictly unital ternary multiplication on D with values in K, a Hochschild 3-cocycle; the small bimodule resolution below makes it a coboundary. For a split square-zero extension the part of the Hochschild chains containing one positive letter is the cyclic placement of the ordinary Hochschild chains on D with coefficients in K. These coefficient chains inject on homology by taking the degree-one letter as coefficient: the signed sum of cyclic rotations to put the marked letter first is the chain retraction, sending the rotation with the marked coefficient itself to the original chain. Equivalently this is the copy of the coefficient homology in the one-letter Hochschild summand. The positive-letter internal degree shifts by one. The degree-one component is thus HH₀(D,K). D itself has no positive Hochschild homology.

For clarity the bimodule resolution of D consists of the projectives on its two vertices in degree zero, the two arrows in degree one, and the single relation ab in degree two. The binary differentials are the arrow commutator and the two cuts of ab. There is no self-overlap of ab. Exactness also follows directly on each path-word summand before its relation is imposed, the sole forbidden adjacent pair having no common endpoint with another occurrence of itself in a linear word. Tensoring with K gives dimensions
```
degree zero: K₁₁+K₂₂
degree one:  K₁₂+K₂₁
degree two:  K_ss,
```
where s is the scalar site and the displayed entries denote dimensions. Thus necessarily

    0≤q:=K₁₂+K₂₁−K₁₁−K₂₂≤K_ss+4.

Per exchanged branch the right arm dimensions are (10,18), the left ones (8,10). Use sᵢ,tⱼ for their R-radical ranks, aᵢ=uᵢ−sᵢ, bⱼ=wⱼ−tⱼ and hᵢⱼ for their balanced middle tensor dimensions. The multiplication image has table I=C_ff−C_D, and Fᵢⱼ/2=aᵢbⱼ+hᵢⱼ with 0≤hᵢⱼ≤sᵢtⱼ and Fᵢⱼ/2≤min(aᵢwⱼ,uᵢbⱼ). Since I₁₂=182, s₁=0 from 2a₁w₂≥182 and then t₂=0 from 2u₁b₂≥182. Also s₂≤1 and t₁≤3 by the diagonal bounds. Consequently K₁₂=18 in all cases. These are necessary dimension bounds; the constructions below use actual embedded kernels. The [scalar-diagonal exclusion](2026-12-03-082237-scalar-complementary-diagonals-on-the-887-dimensional-table.md) and the [strict linear obstruction](2026-12-03-082641-two-simple-nakayama-quotients-and-the-quadratic-relation-map.md) give the distinction between this quotient and the preceding hereditary cases.

## A kernel that occurs in the actual arm tensor

Here the scalar site is 1. Choose (s₁,s₂;t₁,t₂)=(0,1;2,0) with h₂₁=0. Then
```
K = (20,18;25,17),    F = (120,200;204,340),    I = (100,182;179,323).
```
One can realize K as a D-bimodule inside the actual F, with both HH₀(D,K) and HH₁(D,K) zero. In particular the first commutator rank and the rank of the Auslander relation differential are simultaneously attainable: the first has rank 37 and the second rank six.

Write L_i[d], P_i[d] for the uniserial *left* and *right* D-modules with top S_i and length d, using d≤2 at site 1 and d≤3 at site 2. The two y sites have corresponding R-simple arm summands on which D acts as follows:
```
U⁰ = 4 L₂[3] ⊕ 2 L₂[2] ⊕ L₁[2] ⊕ 3 L₁[1] ⊕ 5 L₂[1],    dimensions (10,16);
W⁰ = 2 P₁[1] ⊕ 8 P₂[1] ⊕ P₂[2] ⊕ P₁[2],                dimensions (4,10).
```
Complete U by a short regular R-block at x₂ top plus radical at opposite y sites in each orientation. Complete W by two short regulars at x₁ in each orientation, neither on the line of U. Give these remaining blocks respectively the simple left D-action at 2 and the simple right D-action at 1. The balanced middle tensor vanishes for nonmatching lines by the two scalar arrow equations, so the resulting U and W have the announced dimensions and radical ranks.

Inside the two copies of U⁰⊗W⁰ in F select a D-bimodule K which is the direct sum of the following external tensor blocks. Componentwise independent copies of the indicated types exist at the stated multiplicities:
```
 6 times L₂[3]⊗P₁[1],  dimension vector per copy (1,0;2,0)
 8 times L₂[2]⊗P₁[1],                            (1,0;1,0)
 6 times L₁[1]⊗P₂[2],                            (1,1;0,0)
 5 times L₂[1]⊗P₁[2],                            (0,0;1,1)
12 times L₁[2]⊗P₂[1],                            (0,1;0,1).
```
For each type choose the multiplicity space stable under sheet exchange, for instance in independent exchanged pairs with an additional diagonal line when necessary. For an external tensor U′⊗W′ its coefficient Hochschild homology is Tor^D(W′,U′), by the ordinary bar complex. For the five types the tensor in degree zero vanishes, since their tops are at opposite vertices and one factor is simple. The degree-one Tor vanishes as well. For the first, fourth and fifth types one factor is projective. For the second type ΩP₁[1]=P₂[1], which tensors with L₂[2] to the one-dimensional top; its map into e₁L₂[2] is an isomorphism given by the nonzero arrow action. For the third type ΩP₂[2]=P₂[1], whose tensor with L₁[1] is zero. These checks give the required two coefficient vanishings.

The embedding can even be made the multiplication kernel of an associative algebra on the table. Set fAf=D⋉I, I=F/K. Choose D-balanced pairings W⊗_D U→rad R between opposite sheet components which vanish on the regular summands and take values only on W⁰ and U⁰. They may span both crossing colors: the multiple copies of the common simple at site 1 in W⁰ and U⁰ give independent pairings, and one takes translates on the other sheet. Give the same-sheet return zero, as its target is scalar. These pairings are R-bilinear because they annihilate radical parts on both sides. Use F→I for the other multiplication. On U and W let [u⊗w] act by u(wu′) and (w′u)w respectively. Relations in K act by zero since their two arms are R-semisimple. The I² product is zero: the expression u(wu′)w′ factors through a balanced middle tensor, and all such tensors vanish for the selected arms. The bimodule identities and the two displayed formulas give the Morita-context associativity, including the two alternated triples of arms. This gives an actual basic algebra with the prescribed quotient, arms, trace-free kernel, and both exchanged crossing colors factored. It is singular: give D degree zero, arm tops one, their R-radicals three, and rad R and I degree two. All stated products respect these degrees; on the y difference the graded Cartan factor 1−2t² precludes finite global dimension. In particular this construction does not show that the full second Hochschild homology or its homology-product obstruction can be attained at the smooth values.

The low ranks alone leave nontrivial actual multiplication laws. Determining whether different choices of arms, their quotient action and the products in H₁(Q) can satisfy the full second Hochschild constraint is a further problem.

## The product test and what the capacities establish

For the preceding split construction the components of M=H₂(Q)=Tor₁^R(U,W) decompose, as D-bimodules, as four copies of U⁰⊗W⁰, four of U⁰⊗P₁[1], and two of L₂[1]⊗W⁰. Tensoring the semisimple R-summands gives two colors in each of two orientations. A semisimple against a short regular yields the one-dimensional first syzygy of the regular in that orientation; regulars on distinct lines have zero first Tor by the balanced tensor formula and their projective cover. Thus HH₀(D,M) has dimension 4·118+4·4+2·9=506. Here dim(P_j[l]⊗_D L_i[d]) is the number of 0≤r<min(l,d) with i+r≡j modulo 2, and 118 is its bilinear sum on W⁰,U⁰.

Write the five kernel summand types as U_i′⊗W_i′ with multiplicities b_i, and put h_ij=dim(W_i′⊗_D U_j′). The two-letter cyclic input for products consists of the spaces of dimension b_i b_j h_ij h_ji, identified for the two cyclic orders. All h_ii vanish; the nonzero unordered pair contributions in the order of the five types as originally listed are 36,72,48,96,30,60. Their sum is 342. Consequently even before using the numerical values of the return pairings, the image of graded commutators [K,K] in HH₀(D,M) has dimension at most 342. This follows by balancing the two middle corners over D and rotating the two end factors in the coefficient cocenter. Under the auxiliary grading presented above these groups have grade four, while K itself has grade two. So no higher operation involving a single K and any number of D letters can hit this grade. In this actual multiplication at least 506−342=164 linearly independent classes therefore survive in HH₂(Q), contradicting the smooth value four. Without invoking the grading, the only further possible incoming map here has source a one-K coefficient group in total degree three; since HH₁(D,K)=0 this is HH₂(D,K), of dimension 14, still leaving at least 150 classes. The stronger graded bound suffices for this example.

The opposite outcome for the raw dimensional product test is possible with an actual arm tensor and an embedded kernel. Make all four R-arms semisimple and take D-module multiplicities at each y site
```
                   (1,1) (1,2) (2,1) (2,2) (2,3)     (top, length)
left  U               3     1     8     3     3
right W               5     2     7     1     0.
```
Use the same five trace-free external types as above with multiplicities respectively 30,24,6,25,12. They embed in the two copies of U⊗W by the componentwise multiplicity inequalities. Their vector sum is K=(60,18;109,37) as required. The same degree-zero and degree-one coefficient vanishings apply. The ordinary HH₀(D,M) now has dimension 4·153=612, while the two-letter cyclic product space has dimension 1422 by the same unordered-pair formula. Thus the potential product rank exceeds the entire target even though the kernel is embedded in the correctly dimensioned F. A Morita-context algebra realizing the embedding and the entire quotient table is constructed as above. Neither the dimension 1422 nor its comparison with 612 proves a surjectivity statement for its actual product.

In fact there is a separate support obstruction in this external-tensor construction. Let U_i′ and W_j′ be two nonsimple indecomposable summands of the semisimple-over-R arms with *opposite* D tops. Their contraction W_j′⊗_D U_i′ is nonzero because both lengths are at least two. A product that could hit the corresponding HH₀(D,M) component must use a K block with left factor U_i′ and another with right factor W_j′. Their other factors must be simples of the opposite tops, respectively, since each block separately has tensor zero. The intervening scalar evaluation therefore factors through the tensor of two distinct simples, and vanishes. In the displayed example one can take the three L₂[3] and two P₁[2] in the arms: this alone leaves at least 4·3·2=24 dimensions outside the product. For the split multiplication its auxiliary grading again prevents a one-K correction from killing them, giving the contradiction to ordinary HH₂=4 even without using the graded Cartan determinant. This support argument uses the tensor-separated inclusion of K and the split D action; a general kernel or nonsplit deformation is outside it.
