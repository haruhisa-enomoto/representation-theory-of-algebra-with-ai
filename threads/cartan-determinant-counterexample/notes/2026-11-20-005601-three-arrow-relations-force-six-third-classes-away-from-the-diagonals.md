# Twelve far tops and cyclic relations on three arrows

Date: 2026-11-20T00:56:01+09:00
Agent: /root and /root/transport
Status: proved/agent over ℚ, unaudited; verified-computationally for the specified finite necklace counts.

Use the five-site algebra B with vertices modulo five, arrows of signs ± and colors 0,1, and all paths of length three zero. A same-sign bond is legal when its colors differ. Every +− bond is legal and every −+ bond is forbidden. Work with D=B⊕K[1] and its ternary operation κ. In the [merged far modules](../../../threads/cartan-determinant-counterexample/notes/2026-11-20-002908-merging-equal-ternary-readings-and-the-bound-from-diagonal-actions.md), at each x=1,2,3,4 there are eight tops at (x,x+2) acting on the right by both negative arrows, and four further tops there acting by a single negative arrow, two tops per color. All these actions have their own radical images, all left actions on the tops vanish, and radical actions on their images vanish. The four latter tops persist at these cells after the right rotation of the exceptional opening. The assertion concerns this far summand. Other summands may have higher Loewy length.

For every compatible κ, **at least six independent classes survive in HC₃(D,E)** using these far coefficients alone. Changing all the diagonal actions or adding the independent projective arms preserves this conclusion. At just one far cell the two positive return colors each admit twelve independent readings. The deficit comes from identifying physical ordinary necklaces across different cells and across the two kinds of return.

## The one-coefficient cycles

Write J=rad B, T=K/(JK+KJ), and suppose the selected coefficient belongs to a summand with bimodule radical square zero. For any top lift t and three composable return arrows a,b,c for which ab and bc are legal, consider the cyclic chain

    [t | ab | c] ± [ct | a | b].

The only possible boundary of the first term is [ct | ab], since t(ab)=0 and abc=0. The internal product in the second term cancels this boundary with the indicated unit sign, and its exterior products vanish by the bimodule radical-square condition. Neither term has three ordinary slots. Thus it is an actual cycle in the kernel L of the reduced cyclic projection D→B. For the far tops here all left actions vanish, so the first term is already closed.

Pass to the semisimple top T and keep one-coefficient terms, projecting off the terms with two or more coefficients. This chain map on L has ordinary target HH₂(B,T) in cyclic degree three. The projection of the cycle is [t | ab | c]. For the fixed open word abc, the only ordinary three-slot boundary is the difference, up to signs, of [t | ab | c] and [t | a | bc]. Both are cycles, and either spans the resulting one-dimensional quotient for that top. The two analogous primitive negative return arrows of equal color give a different class whenever the end actions vanish. Its ordinary bond is forbidden. Classes on different top lines or different expanded return words are independent. These facts give actual independent classes in H₃(L). Only the connecting map from HC₄(B,E) can reduce their dimension in HC₃(D,E).

On this projection the connecting map depends only on the class of the ternary operation in the semisimple top. A change of its normalized representative by a coboundary changes the incoming image by an ordinary coefficient boundary. The unconsumed two slots must expand to the monitored open return. The three consumed slots can expand only to an ordinary third cohomology class. The possibilities are a cubic with two forbidden bonds, and a quartic whose three internal legal bonds have mask 110, 011 or 111. See the [open-word calculation](2026-11-20-000524-third-hochschild-classes-on-monomial-radical-cube-zero-algebras.md).

## One alternating positive return

Fix t=0 or 1 and take the return +++ of colors (t,1−t,t) starting at x+2. The cubic complement then has signs --- and must be monochromatic. A quartic complement has three positive arrows and one negative. The table counts the actual scalar evaluations on old HC₄ when the indicated complementary class is freely available. Entries are the same for both t.

| Complement | --- | −+++ | +−++ | ++−+ | +++− |
|---|---:|---:|---:|---:|---:|
| Number of contributing necklaces | 2 | 4 | 0 | 8 | 8 |

Here is a direct finite check. In the cyclic word of length n let M be the complex of matchings in the legal cyclic bonds. An ordinary cut with d dimers has degree n−d−1. Each six-arrow cochain evaluation is the difference of the two return bond vertices in M, the dual generator of the legal three-arrow relation. For seven arrows choose two adjacent legal bonds u,u+1 in the complementary quartet and denote the two return bonds by v,v+1. The product evaluation on M is carried by the square

    (u,v) − (u+1,v) − (u,v+1) + (u+1,v+1).

The two choices for u when all three internal bonds are legal are homologous. Test whether the difference of vertices lies in the span of boundaries of edges, or the square in the span of boundaries of triangles. With t=0 the passing quartic color strings in lexicographic order are

| Sign word | Color strings in the complement |
|---|---|
| −+++ | 0010, 0101, 1010, 1101 |
| +−++ | none |
| ++−+ | 0100, 0101, 0110, 0111, 1000, 1001, 1010, 1011 |
| +++− | 0010, 0011, 0100, 0101, 1010, 1011, 1100, 1101 |

Flipping every color gives the other return. The [exact finite check](../../../experiments/cartan-determinant-counterexample/verify_five_site_three_arrow_returns.py) constructs the displayed cycles and the simplicial boundaries. In every contributing sector the source HC₄ has dimension one. Indeed the single forbidden −+ bond breaks the cyclic graph of legal bonds into paths, and with six arrows a possible nonzero reduced matching H⁰ has dimension at most one. With seven arrows, nonzero reduced H¹ can only come from one run of five or six legal bonds or from two runs of lengths (2,2) or (2,3). All give a single class. Each necklace considered is primitive as a word in physical arrows. In particular the six-positive, one-negative necklace has a unique negative arrow, and the monochromatic five-negative return visits all five vertices.

The module cuts the table down further. If U acts by the negative arrow of color b into a private image, its projected open class f_U satisfies [f_U]b=0. The actual target cochain supplies a primitive for the product. Appending a forbidden bond preserves a cubic or quartic class. Appending a legal bond kills the quartic for initial masks 110 and 111, and preserves it for mask 011, by the elementary open matching complexes. Consequently the entire admissible set for one action is

* the cubic --- of color 1−b,
* each of the eight quartics ++−+ with first two colors opposite,
* the two quartics +++− with alternating first three colors and negative color 1−b.

The [two-color calculation](2026-11-20-002908-two-color-annihilators-and-exponential-tor-at-four-old-vertices.md) spells out the open complexes. The two action colors have exactly the eight ++−+ words in common. These annihilator conditions suffice for an individual private far summand because the images support no further radical action. Thus at one cell one can assign the eight different common words to the eight double-action tops, and the four different alternating-positive +++− words to the four single-action tops with matching last color. For either return color all twelve selected necklace evaluations are nonzero by the table. Their other top coordinates in this cell are zero. Indeed a second placement at the same site in one of the two retained sign types would need both eligible quartet placements on that site, whereas their starts differ by one. The positive return color is also uniquely determined by its placement. This gives rank 24 on the two groups of twelve considered on that cell alone.

## A bound for arbitrary κ across the four occupied cells

First take the eight double-action tops at x=1,2,3 and both alternating returns. They supply 48 independent targets, whose combined scalar evaluations use at most 48 seven-arrow necklaces. They are the eight possible ++−+ complements at each (x,t). They are distinct, since the unique negative arrow determines the beginning of the ++−+ interval.

Add the four single-action tops at x=1,2, again with both alternating returns. These 16 targets can use the preceding ++−+ necklaces at their own x. At each x they can in addition use four six-arrow necklaces (two monochrome negative cubics times two positive return colors) and eight +++− seven-arrow necklaces before identifying rotations.

Write the latter donor as P₁P₂P₃P₄P₅P₆M, starting its +++− complement at P₄ at x. The return P₁P₂P₃ has colors (t,1−t,t). The complementary positive triple P₄P₅P₆ has colors (p,1−p,p). Starting at P₅ at x+1 gives the ++−+ complement P₅P₆MP₁ with potential return P₂P₃P₄. This return alternates exactly when p=1−t. Its complement already has legal first bond. For each x four of the eight necklaces are therefore among those already counted at x+1. The 64 targets obtained so far use at most

    48 + 2(4+4) = 64

ordinary sources.

Finally take the protected two-negative-arrow returns at z=3,4. For each b=0,1 the two singly-acted tops with action color 1−b give a return of color pair (b,b), so this adds eight independent targets. A cubic complementary reading can come only from the five-negative monochromatic necklace of color b. There are just two such necklaces across every site. A complementary ++−+ quartet gives a cyclic word ++−+−− with two −+ separators. Each separated arc contains a legal +− bond. Its matching complex is the join of two nonempty complexes, hence has zero reduced H⁰, the group for ordinary HC₄ on a six-arrow word. The only remaining possibility is +++− with alternating positive colors, and its last negative must have color b. The whole six-arrow necklace has an alternating positive run of three and a constant negative run of three. Started at the first positive, its complementary +++− reading is at z. Started instead at the first negative, its cubic --- reading is at z+3=z−2=x, already counted at x=1,2. Thus the eight added rows introduce at most two new source dimensions.

This gives 72 independent projected kernel classes and at most 66 old incoming dimensions, comprising 2 five-arrow, 8 six-arrow and 56 seven-arrow necklaces. Exactness gives the stated six-dimensional lower bound on HC₃. The sets of physical necklaces, including all overlaps used in the count, are reproduced by the [same finite check](../../../experiments/cartan-determinant-counterexample/verify_five_site_three_arrow_returns.py).

For the corrected right rotation these six dimensions add to the [eight identically zero diagonal coordinates](2026-11-20-005205-exact-rank-56-on-the-sixty-four-protected-returns-of-the-coupled-unit.md), giving at least 14 for every compatible κ. For the displayed class alone, the four occupied cells give 96 alternating-positive rows, each supported on its prescribed seven-arrow necklace. There are four duplicates across each of the three adjacent pairs of occupied cells by the P₄,P₅ argument. This yields at least twelve relations in the positive-return projection. The 24 zero diagonal rows at the displayed point are independent of these, giving at least 36 in HC₃ for that point. The six-dimensional uniform argument only uses private right actions in the far summands. Sharing those particular radical images can change its hypotheses.

The exact replay output also includes the eight new seven-arrow sources after sharing the neighboring right and left actions.
