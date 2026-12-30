# The next cyclic comparison has a middle excess of 2442

Date: 2026-11-19T19:45:54+09:00
Agent: /root/dg
Status: proved/agent; not independently audited or owner-checked.

**Euler correction.** The 20-exit profile here has determinant +95,222,457. The [corrected sixth-leaf row and physical unit](2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) gives −1 with 21 exits and preserves the cyclic comparisons and Tor bounds.

Use the [165-site profile](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) with the 38 private brick exits and the twenty private sink exits of [the Euler profile](2026-11-19-200653-a-negative-euler-unit-for-the-crossed-leaf-source.md). The latter have no scalar or first cut and do not enter the census. The [integer census](../../../results/cartan-determinant-counterexample/2026-11-19-crossed-165-dimensions.md) replays the counts below.

The three ordinary-cut page dimensions in weight nine, in order C₀(8), C₁(7), C₂(6), are

    18,510       26,462       5,510.

The ordinary first differential consequently leaves at least 26,462−18,510−5,510=2442 dimensions in the middle. No later differential can enter one upper; a later outgoing face would require at least three uppers in degree six, whereas three uppers have minimum degree eight. Thus the lower bound holds for actual HC₇(R relative to B), for every choice of the operation coefficients on this geometry. In particular every operation choice has infinite total simple Tor, despite generic exactness in the preceding three comparisons. The same profile has Euler determinant −1.

## Conventions and bottom words

A cyclic word with b lowers, t uppers and ordinary cut degree g has total degree 2b+3t−1+g. Write E(x)=1+2x+6x²+3x³ for the old self-Ext polynomial, O(x)=1+x for an ordinary Kronecker site and D(x)=1+2x+x² for a private site. All old-ordinary mathematical comparisons in the preceding degree concern the same sites, with 110 ordinary and 50 private satellites.

At length two the ten reciprocal old lower pairs give 10·[x⁵]E²=360. At length three the twenty old triangles give 20·[x³]E³=1780. The 110 ordinary and fifty private triangles give 110·[x³]E²O+50·[x³]E²D=8360. Four lowers require a single first mark. On old-only paths the unique mark roots the cyclic word, yielding 260 based walks times two first choices, including the even repeated walks. A single satellite has three possible third old sites, giving 330·7+150·8=3510 first marks across these words. Two opposite satellites have scalar count 600. Over each unordered old pair the increasing side has seven ordinary and three private sites, and the decreasing side four ordinary and two private sites. Summing the two old and two satellite first-mark dimensions gives 10·(4·60+6·13+10·8)=3980. These summands total 18,510.

## One upper

A single upper alone would need an ordinary group of degree five, impossible since all diagonal bimodule factors are inflated old objects over the old algebra of global dimension three. The old source and sink additions preserve all Ext groups between inflated old modules. For one upper and one reciprocal lower take the coefficient of x³ in the product of the two exterior cut polynomials. From a leaf L to X this polynomial is x+x², and from X to L it is 1+x. Thus the 70 old P, 40 old right leaves, 70 uncrossed left leaves, and 100 crossed leaves give respectively 70·30, 40·9, 70·8 and 100·1, totaling 3120. A connector requires at least two degrees at each cut. Each of the 110 ordinary reverse bricks contributes 9, and each of the 210 reverse leaves contributes 1, totaling 1200. On the fifty private triangles the two reverse Q factors contribute 8 each and the two reverse L⊗DK factors contribute 3 each. Indeed the former satellite cut is x+x² and the latter is 2x+x², and the old cuts are respectively E and x+x². The private subtotal is 1100. There are no other reciprocal lowers.

For one upper with two lowers precisely one first mark is required. For an upper U_i⊗D V_j held fixed with reverse path j→k→i, put a_r=dim Extʳ(U_i,X_i), b_r=dim Extʳ(X_j,V_j), and e_k=dim Ext¹(X_k,X_k), with X_k denoting the local brick. This path contributes

    a₁ b₀ + a₀ b₁ + a₀ b₀ e_k.

This rule gives the following complete table.

| Distinguished triangle upper | Contribution |
|---|---:|
| Old off-diagonal | 7910 |
| Old diagonal P | 240 |
| Ordinary satellite initial | 1200 |
| Ordinary satellite terminal | 1800 |
| Private satellite initial | 750 |
| Unchanged upper between third old site and satellite | 4038 |
| Positive replacement on third-old pair | 78 |
| Unchanged upper between opposite satellites | 4918 |
| Positive replacement on opposite satellites | 108 |
| Sum of three-letter words | **21,042** |

For each old off-diagonal the reverse middles consist of the three other old sites and all satellites on the reverse directed arc. The respective totals for P, ordinary right leaf, uncrossed left and crossed leaf are 4130,1810,790,1180. The latter two give exactly one per upper and reverse middle. Only P diagonal has the needed ordinary cut, and each of its two copies sees four old middle choices at each old site, with six possible first marks. A non-P diagonal packet or connector has both exterior ordinary cuts zero on this triangle.

Each of the 300 ordinary initial factors has one first cut at its supported old module Ī, one self first at the satellite, and two first marks at the opposite old middle. At ordinary terminals there are 300 unchanged right-leaf copies with four possible marks, 30 sink-modified right leaves with just the first head cut, and 190 pure-source copies with three marks. For each private initial block, the two unchanged Ī each give 1+2+2=5, the extended Ī' gives one, and the common quotient gives 2+0+2=4. The last uses the injective double-source quotient, and the preceding one uses Hom(Ī',X)=0, Ext¹(Ī',X)=k.

Before the positive replacements each ordinary nonincident upper contributes five marks, and each private nonincident upper six. There are 660 directed ordinary uppers and 150+38 directed private uppers on these third-old pairs. The 39 ordinary replacements remove two five-mark triangles apiece and leave one triangle with just its two destination first marks, since the proper kernel W of X→S_o receives no Hom from X and Ext¹(X,W) maps isomorphically to Ext¹(X,X). Thus the unchanged subtotal is (660−78)·5+188·6=4038 and the replacement subtotal is 78.

An unchanged directed opposite-satellite upper contributes 2+e_v+e_w. There are two directions for each of the 600 pairs. The 34 ordinary/ordinary replacements remove two four-mark triangles each, and the 37 ordinary/private replacements remove two five-mark triangles each. The remaining total is 4918. Each replacement has one directed upper in the orientation of the construction, with no scalar cut at its head and with first cut of dimension one at an ordinary destination, two at a private one. Hence the 71 replacements contribute 34+2·37=108. Nonopposite satellite uppers have no reverse lower path of length two. Adding the reciprocal-lower subtotal 5420 to the triangle subtotal 21,042 gives C₁(7)=26,462.

## Two uppers

Two uppers in degree six must form a reciprocal pair with one first cut. For U⊗D V and its opposite U'⊗D V' use the coefficient of x in the product of the Ext polynomials from U to V' and from U' to V. Old X→X has first coefficients (1,2), X→L has (1,1), L→X has (0,1), and L_l→L_m has (δ_lm,0). Neither cut of a connector can be scalar against the indicated old types. Applying the formula to all 100 specified crossings gives this breakdown of the 1834 off-diagonal old coordinates.

| Unordered upper types | First-mark dimension |
|---|---:|
| P/P | 480 |
| P/right | 390 |
| P/uncrossed left | 250 |
| P/crossed | 370 |
| right/right | 60 |
| right/uncrossed left | 104 |
| right/crossed | 78 |
| uncrossed left/crossed | 102 |

The other old off-diagonal leaf pairings give zero. A nonzero marked old diagonal pair necessarily uses two P copies, since an ordinary old diagonal cut requires X on both sides and only P contains X on either side. The mark distinguishes the two positions, giving another 5·2²·2=40. Each matched ordinary initial/reverse pair has two first choices (the old Ī→X and the ordinary satellite), yielding 600. Each of the 210 terminal/reverse label matches gives the ordinary satellite first cut; the sink-modified unmatched leaf has zero derived Hom from its reverse leaves. Ordinary source terminals have no such mate.

At each private initial pair Q_h and common B₀ give two marks at the old X, with Hom(Q_h,B₀)=k and no positive group. For each of the two unchanged initial Ī opposite each Q_h there is also a first satellite mark with scalar old inclusion since Ext¹(Q_h,Y)=k. The changed Ī' has no scalar old cut and Hom(Q_h,Y)=0, so contributes zero. Thus private initials give 50·(2·2+2·2)=400. No private terminal is present.

The third-old unchanged pairs give (330−39)·3+38·4=1025. The opposite-satellite pairs before changes have total first dimension 10·(6·13+10·8)=1580, and the removals subtract 34·2+37·3=179. Thus 1401 remain. None of the 110 single positive replacements has a reciprocal upper mate. The two-upper total is 1834+40+600+210+400+1025+1401=5510.

## Dependence on the optional arrows and positive replacements

Hold the remaining profile fixed. Let D be the number of retained optional outgoing private-to-third-old uppers ending in DX, r the number of ordinary/ordinary opposite pairs changed, s the number of ordinary/private opposite pairs changed with the private site as destination, and u the number of ordinary-satellite/third-old pairs changed with the old site as destination. The tails of the replacement uppers are ordinary regular E and their right factors are respectively the ordinary sink simple, the double-source kernel K, or the old-source kernel W. The earlier counts give

    C₁(7) = 26462 + 6(D−38) − 7(r−34) − 8(s−37) − 8(u−39),
    C₂(6) =  5510 + 4(D−38) − 2(r−34) − 3(s−37) − 3(u−39).

Indeed each optional outgoing arrow has its reverse lower path via an old site, giving six first marks, and its incoming unchanged upper mate has four marked choices. Changing a reciprocal pair deletes both marked triangular terms and the corresponding marked upper pair, while restoring the first-destination triangle of dimension one, two or two. The lower count is independent of these four parameters. The resulting middle excess is 2442+2(D−38)−5(r+s+u−110). Interchanging the source and destination of a mixed pair can change the restored triangle dimension, so the formula uses the indicated orientations. If both arrows are simply omitted, the changes restore no one-upper triangle.
