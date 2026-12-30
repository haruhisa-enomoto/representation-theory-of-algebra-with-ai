# Sixty active diagonal tops with two missing one-sided socles

Date: 2026-11-20T00:38:56+09:00
Agent: /root/transport and /root
Status: proved/agent over ℚ, unaudited.

Keep the physical six-arrow and five-arrow tests of the [localized pentagon](2026-11-20-002624-two-missing-one-sided-socles-and-full-low-cyclic-detection-on-a-negative-unit.md), allowing the merged tops for pairs of identical upper differentials. Replace its twelve diagonal openings per root as specified here. None of the resulting sixty diagonal tops is a direct simple bimodule summand. The sixty independent singleton readings, the 120 independent reciprocal readings and both missing socles are preserved.

Use the original notation: arrows A,B,C,D have signs ++−−, consecutive vertices x,x+1,x+2,x+1,x, and at least one of AB and CD is legal. An arrow of sign + followed by − is always legal, whereas a − followed by + is always forbidden. For a legal pair d y_ab=ab, and h_abc=y_ab c+a y_bc is closed when ab,bc are legal. Symbols for coefficient generators have cobar degree two. Each action image S and each top U is private to its displayed block. Different colors of arrow attached to one top use distinct S images throughout.

## Two single-top constructions

If dU=t h, where t is one arrow and h a closed degree-two two-arrow expression, a left action along φ is given by

    dS_φ=φ U+y_(φt)h,        provided φt is legal.

If dU=h t, use a right action

    dS_β=U β−h y_(tβ),        provided tβ is legal.

Each squares to zero. In the first construction take a positive φ. Its reciprocal primitive arrow f is negative and fφ is forbidden. Thus [S_φ|f] is the boundary of [U|f|φ], since U has no right action. The latter argument remains valid when two different φ act on U on the left. A negative β in the second construction gives the analogous boundary since βf is forbidden and U has no left action. Such images add no HH₁(B,K); being off diagonal, they add no HH₀(B,K). For the raw degree-three chains [U|b⁻|a⁺], two independent positive left actions detect both closing colors of a, and two independent negative right actions detect both colors of b.

## Full list for roots 2,3,4

With x the initial vertex of A, use the following, placing U where its indicated word starts.

| Roots | Color condition | dU | Actions |
|---|---|---|---|
| 2,3,4 | AB legal, including when CD is also legal | D h_ABC at x+1 | Both positive φ from x to x+1 on the left |
| 2,3 | AB illegal, CD legal | h_BCD A at x+1 | Both negative β from x+1 to x on the right |
| 4 | AB illegal, CD legal | A h_BCD at x | The positive φ from x−1 to x of color opposite A, on the left |

The first two rows use the always legal +− bond; the third uses a legal equal-sign unequal-color bond. There are eight words per root in the first row and four per applicable root in each other row. Only the final four tops leave raw [U|b⁻|a⁺] cycles, with positive color a equal to A. All S images in the table avoid source 0 and terminal 1.

## Root 1

For every p,d∈{0,1} pair the words with colors

    ABCD=(p,p,d,1−d),         A′B′C′D′=(p,1−p,d,d).

Put h=h_BCD, h′=h_(A′B′C′). Use U₁ at 1, U₂ at 2, and one common S at (1,2), with

    dU₁=A h,        dU₂=h A+D′h′,
    dS=U₁ A+A U₂+y_(A D′)h′.

The A h A terms cancel in d²S and the two A D′h′ terms also cancel. The first top maps into S by a right positive action and the second by a left positive action. The two diagonal readings on these two old four-arrow classes have an invertible triangular matrix. The left action shows that every negative reciprocal trace [S|f] is a boundary using U₂, which has no right action. For the four remaining words, AB and CD are both legal. Put dU₂=D h_ABC at 2 and use both positive left colors as in the preceding table.

## Root 0

For every p,d∈{0,1} take the pair in the reverse order:

    ABCD=(p,1−p,d,d),         A′B′C′D′=(p,p,d,1−d).

Put h=h_ABC and h′=h_(B′C′D′). Take U₀ at 0, U₁ at 1 and S at (1,0), with

    dU₀=hD,         dU₁=D h+h′ A′,
    dS=D U₀+U₁ D−h′ y_(A′D).

The two readings are again triangular. Each reciprocal positive trace of S is a boundary using the negative right action of D on U₁, which has no left action.

For the two pairs with p=d, write D̄ for the closing negative arrow of color opposite D. Use the both-legal old word ABC D̄ to add a top U′ at 0 with dU′=hD̄. Give these generators a second common S′ at (1,0) with

    dS′=D U′+U₁ D̄−h′ y_(A′D̄).

This equips U₁ with both negative right colors without changing its original diagonal readings. Equip U′ also with the positive left arrow φ of color 1−p from 4 to 0, using a private S_φ at (4,0). For this extra action take

    dS_φ = φ U′ + y_(φA) h_(BC D̄) + φ y_AB y_(C D̄).

Indeed hD̄=A h_(BC D̄)−d(y_AB y_(C D̄)). Thus all terms of d²S_φ cancel, while the forbidden negative-then-positive product kills the reciprocal traces through the left action on U′. The S′ traces are killed using the right D̄ action on U₁. The two both-legal words used here retain their individual diagonal pivots at U′. For the other two both-legal words at root zero put dU₁=h_BCD A at 1 and give it both negative right colors via the single-top construction.

## Counts, raw return chains and the signed matrix

Each diagonal top now has a nonzero radical action. At a fixed diagonal site, different tops have independent full sets of action coordinates because the images are separately labelled and no common image in a two-top block uses two tops at the same site. There is consequently no nonzero common action kernel in the diagonal top quotient. No diagonal generator is an action image. This excludes any diagonal simple direct summand. The left action is injective on the tops at 0 and the right action is injective on the tops at 1. No image has source 0 or terminal 1; all actions vanish on prior images. Thus the two missing one-sided socles and the radical-square bimodule condition persist.

The action images add no degree-two reciprocal target, as proved for each block. All sixty diagonal readings remain independently attained on the same old four-arrow sector. Since all new generators are distinct from the previous 120 tests, the established low comparisons persist.

Fix the colors of b⁻ and a⁺ in the raw chains [U|b⁻|a⁺]. The dimensions of the kernel of the ordinary boundary on this restricted diagonal-top chain space at sites 0 through 4 are, for **each** of the four color pairs,

    (5,5,2,0,2).

At root 0 the four U₀ with only a negative left action contribute four at site 0. The two moved U′ have opposite values of p, adding one survivor per returning positive color there. At site 1 the two U₁ with p≠d leave one survivor per negative color (the other two paired U₁ have both right colors). Root 1 adds four further survivors at site 1 from the positive right actions, and two at site 2 per positive color from the single positive left action in the paired block. The last row of the roots 2,3,4 table gives two survivors per positive color at site 4. All other tops detect both colors. There are no further cancellations in this restricted chain space: distinct nonzero contractions are distinguished by S and the residual arrow, and in either paired block only one side has the appropriate sign to produce a contraction. These 56 dimensions are raw cycles in the indicated coordinate space. They do not compute HH₂(B,K) or HC₃ of the two-stage algebra.

For the original merged six-arrow openings, before /root's optional rotation at x=0 and before signed tuning, this construction gives K with rows

    [[14, 0, 0, 0, 0],
     [32,10,34,12, 0],
     [12, 0, 8,37,12],
     [12, 0, 9,12,41],
     [39,12, 0,10,16]].

The new diagonal multiplicities, in order, are (14,10,8,12,16). These equalities incorporate replacement of two of the root-0 both-legal tops. The preceding physical lists determine each action, including the two colors of every double action. The six-arrow rotation of /root and the donor comparison of /root/dg concern the far coefficient cells and leave all these diagonal counts and readings intact. /root/endomorphism obtained a separate signed tuning using trace-free projective coefficients. The sign of an integrated model depends on the chosen six-arrow rotation and the added physical cells.
