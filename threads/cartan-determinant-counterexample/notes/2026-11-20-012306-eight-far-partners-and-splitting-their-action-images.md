# Far partners fill the full two-arrow primitive return space

Date: 2026-11-20T01:23:06+09:00
Agent: /root/dg

Status: proved/agent over ℚ, with the stated finite ranks verified-computationally. Unaudited. Start from the [coupled diagonal openings](2026-11-20-004951-coupling-both-endpoint-actions-on-the-same-eight-cyclic-comparisons.md) and the [four neighboring changes](2026-11-20-005656-shared-far-actions-read-eight-new-seven-arrow-cyclic-classes.md). Eight far tops and fourteen action images eliminate all eight previously unavoidable diagonal classes and fill the entire projection to one core top followed by two forbidden primitive arrows. The signed determinant requires a separate adjustment. The three-arrow and multiple-coefficient sectors are outside this comparison.

## New modules and cochains

Use arithmetic modulo five for the old sites. For each p,d∈{0,1}, put u=1−p and t=1−d. The coupled model has a top U₀ at site 0 with differential h D_t, where h=h_ABC is the closed ordinary expression y_AB C + A y_BC on the triple A_p B_u C_d of signs ++− from 0. Its positive left action has color u. Add a far top H₀ at (4,1) and an image Z₀ at (4,0). For the positive arrow φ_p from 4 to 0 define

    dH₀=φ_p h,           dZ₀=φ_p U₀+H₀ D_t.

Here D_t is the negative edge from 1 to 0. The terms in d²Z₀ cancel because the physical arrows have odd cobar degree and the tops have even degree. This attaches an additional positive left action of color p to U₀. The only action from H₀ goes right along D_t.

The corresponding U₁ at site 1 has dU₁=L_u h′, where h′=h_BCD on B_p C_d D_t of signs +−− from 2, and L_u goes from 1 to 2. Its earlier negative right action has color d. Add H₁ at (2,0), an image Z₁ at (1,0), and the negative arrow η_t from 1 to 0, with

    dH₁=h′ η_t,          dZ₁=U₁ η_t+L_u H₁.

Again d²Z₁=0. This adds a second negative right color to U₁. The only action from H₁ goes left along L_u.

Separate the positive left action of color u from U₀ from the root-4 top formerly sharing its (4,0) image. Give it a distinct image for each p,d. For p≠d also put the former negative right action of color d from U₁ in a private (1,0) image, leaving the other two terms together in the old primary image. The [original formulas](2026-11-20-004951-coupling-both-endpoint-actions-on-the-same-eight-cyclic-comparisons.md) give individual ordinary primitives for the separated U₀ and U₁ terms, so the old correction terms can be separated with them. Every action image is radical-annihilated. In row/column vertex convention, the increments in the dimension matrix of K are

| Pair | Increment |
|---|---:|
| (4,1) | 4 |
| (4,0) | 8 |
| (2,0) | 4 |
| (1,0) | 6 |

No original top ceases to be detected at a forbidden socle. Every new top ending at 1 has a distinct nonzero right action. The new images neither start at 0 nor end at 1.

No new diagonal top or image appears. Every new reciprocal primitive trace on an image at (4,0) is a boundary using U₀, the appropriate positive left arrow, and that negative reciprocal. U₀ has no right action, the reciprocal times the acting positive arrow is forbidden, and each acting positive color has its own target. For (1,0) use U₁ and its appropriate negative right color; U₁ has no left action and the negative then positive product is forbidden. The old actions into the remaining images retain the earlier reciprocal-trace eliminations. The new far tops have no one-arrow returns. Thus the 60 diagonal and 120 reciprocal lower comparisons still hold at the constructed cochain. The four neighboring seven-arrow readings take place in separate action blocks and are unchanged.

## Where the eight old obstructions go

The earlier U₀(p,d) class retained b_d⁻ a_p⁺. Its new left action gives the primitive image Z₀ b_d. A competing term with the same physical image would have to come from H₀ followed by two negatives of colors t,d. That pair is legal, whereas a cycle in the top/two-primitive projection can involve only forbidden pairs. Consequently even a sum with other top coordinates cannot keep this old coordinate. For U₁(p,d) the old retained pair was b_t⁻ a_p⁺. Its new right action gives Z₁ a_p; the competing H₁ pair has positive colors p,u and is legal. This proves the same exclusion for each of those four coordinates.

The new individually closed return on H₀ has equal negative colors d,d. Its prescribed cochain reads the ordinary +++--- word with positive colors p,p,u and negative colors d,d,d. Its legal-run lengths are (1,0). The individually closed return on H₁ has equal positive colors p,p and its cochain reads the word with positive colors p,p,p and negative colors d,t,t, of run lengths (0,1). The normalized one-dimer ordinary cycle evaluates with unit coefficient on each. These eight distinct physical columns account for all eight new far slots at the displayed point.

## Full primitive projection

The core has sixty active diagonal tops, twenty one-run far tops, forty double-run far tops, and the eight new partners. The ten five-cycle tops are at adjacent sites and admit no two-arrow return. This gives 60·4+68·2=376 primitive triples [U|b|a] with forbidden middle bond. Only such bonds survive the projection to the semisimple top bar. Flattening to precisely two arrows also means that ordinary boundaries with more old inputs do not identify any of these coordinates there. Each kernel vector of the exterior action map is represented by a strict cycle comprising the indicated triples. Projective determinant summands can be handled separately throughout by projection to this direct coefficient summand.

Record one action row for each physical image S and surviving ordinary arrow f. In the rooted cobar-dual conventions it has +1 at [U|b|a] when U b=S and a=f, and −1 when a U=S and b=f. This sign follows by cyclically moving the leading odd arrow of a left action across the even U and the remaining odd arrow. Include all eight new left actions from the four neighboring modifications and both endpoint actions even if the same variable appears in several rows. The resulting matrix has rational rank **312**, so the full primitive-cycle space has dimension **64**. Of these coordinates, 52 are individually closed and the remaining twelve are represented by linear combinations. There are 28 individually closed diagonal coordinates.

For the connecting map use the four monochromatic ordinary five-cycles and the hundred +++--- ordinary six-letter donors. The [previous signed-variable calculation](2026-11-20-005205-exact-rank-56-on-the-sixty-four-protected-returns-of-the-coupled-unit.md) specifies representatives of the ordinary open classes, products, and one-dimer cycles. In the expanded computation one physical coefficient variable is shared wherever its top and its open word coincide, including all new H and all forty double-run tops. The four modified double-run tops each have both their earlier word and the additional −+++ component. The compatibility equations on every extended word in every action image are solved before constructing the incoming matrix. The displayed cochains satisfy the equations with integer coefficients. A second integral choice of the free signed-component variables gives rank **64** modulo 65521. The action matrix has rank 312 in the same field. Its integral rank is therefore at least 312, and the composition of the action and connecting maps is zero by the Hochschild cocycle equations. These two modular lower bounds imply that both rational ranks are exact. The finite verifier also checks the zero composition directly.

The full connecting rank is attained on a nonempty rational open set. The displayed cochain gives the low and seven-arrow minors. Finite intersection of these nonempty opens in the linear space of compatible coefficient cochains preserves all their ranks. This states independent surjections onto the named projections; it makes no assertion about the rank on their simultaneous direct sum when columns overlap.

A preliminary design omits the six extra splits of existing images. On the 88 tops consisting of the sixty diagonal, twenty single-run far, and eight new partners, with no neighboring seven-arrow changes, it has primitive-cycle dimension 76 and incoming rank exactly 64. Eight cross-color kernel vectors at the shared (4,0) images and four at the shared (1,0) images have no supported donor. After the splits and before the neighboring changes the same 88-top sector has primitive-cycle and incoming ranks 64, with 56 individually closed directions. The quoted 376-coordinate certificate includes all neighboring changes. Every choice of three right rotations at site zero and one original left opening gives the same full ranks as the four-right-rotation model.

The [single-coefficient comparison](2026-11-20-012306-the-two-hundred-and-forty-single-coefficient-classes.md) gives the full return space and its replay.
