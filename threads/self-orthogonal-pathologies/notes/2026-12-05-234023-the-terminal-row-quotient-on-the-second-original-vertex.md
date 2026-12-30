# The quotient of the horizontal row on the second original vertex

Date: 2026-12-05T23:40:23+09:00
Agent: Codex (plain_quotient_tor)
Status: proved/agent, without independent audit or owner check

In the collapsed disk of numeric weight four, write B for the corner omitting the terminal colored sites (y,0),(y,1), where y is the second colored horizontal site of numeric weight four. Let O be the right B-module of horizontal words into (y,1) modulo the output vertical, as in the [terminal reflection calculation](2026-12-05-232339-reflecting-the-terminal-arrow-and-its-two-positive-extension-groups.md). Let J consist of all entries on sites of the first original vertex, and put O₂=O/J. Thus the plain-to-colored base word at (second plain 4,1) survives in O₂. Write Yᵢ for the restriction of the i-th disk mark to B. Then

    pd J = 2,
    Tor⁽ᴮ⁾₀(O₂,Yᵢ) = Tor⁽ᴮ⁾₃(O₂,Yᵢ) = 0,
    dim Tor⁽ᴮ⁾₁(O₂,Yᵢ) = 235i,     dim Tor⁽ᴮ⁾₂(O₂,Yᵢ) = 74i.

Higher groups vanish. These values rule out the proposed quotient in the three-site comparison.

## The marked disk tensor

Use the projective disk resolution of Yᵢ. After division by the output vertical, a term in resolution degree p is the space of horizontal words of degree 1−p applied to free marked generators, evaluated at y. Their boundary is the horizontal module differential. To compute the tensor with O₂, keep precisely the free generators starting on the second original vertex and omit the summand at the deleted terminal vertex in the disk resolution. The subspace discarded on the first original vertex is preserved by the differential because words can cross only from the first vertex to the second. In the full horizontal tensor the omitted terminal summand consists of the c₀ one-form generator in degree three. The terminal row has zero value at (y,0). This is the disk-tensor identification in the terminal reflection note.

Let V be the i-dimensional coefficient representation, and let E be the three-dimensional span of the x letters. Write Aₘ for the span of all x words of length at most m, including the empty word. Terminal base padding is unique. The second-vertex tails consist of such words or a single relation letter r of weight four and horizontal degree −1. Denote by e_g the free one-form generator of a letter g (the ordinary degree of e_g is |g|−1). Denote by e the initial second-vertex generator. The multiplicity spaces in degrees 1,2,3 of the tensor are the following, tensored throughout with V. A letter on the left of a displayed generator is a second-vertex tail.

| Resolution degree | Summands | Dimension with coefficients |
|---|---|---|
| 1 | A₄e and A₄e_{cᵣ} for the three cᵣ letters | 484i |
| 2 | the three r e, A₃eₓ for the three x, A₃e_{p₀} for the two branches, A₃e_{cₓ} for the three cₓ, and the nine r e_{cᵣ} | 332i |
| 3 | the three eᵣ and the six e_{pₓ} | 9i |

There is no summand in degree zero, because every second-to-second horizontal word has degree at most zero and every generator starts in degree at most zero. In particular, the first two term dimensions alone already force dim Tor₁ ≥ 152i.

Split the degree-one target as the initial-generator component and the three cᵣ-generator components. The boundary into the initial component is surjective. Indeed the eₓ columns give the maps wxₐ⊗v−w⊗xₐv for |w|≤3. Reducing words from the right identifies the quotient by these maps with V. Either p₀ column contains w⊗v at the initial generator because p₀ acts by the identity and its other coefficient starts on the discarded first vertex. This kills the quotient. The rank into the first target component is 121i. Its columns have zero cᵣ component.

Only the A₃e_{cₓ} and r e_{cᵣ} columns contribute to the second target component. They have zero initial component since the c branch acts by zero in the degree-zero mark. The terms of greatest x-length in the boundary on the cₓ generators identify their three labels with Λ²E inside E⊗E, where the last E records the cᵣ label. In fact the differential of the dual one-form for x is the transpose of the derivative of the relations [x_b,x_c]−x_a. On the surviving second-vertex side its length-one symbol in cyclic coordinates is x_b⊗c_{r,c}−x_c⊗c_{r,b}, up to basis signs. Terms involving the first-vertex x action and the linear relation term have length zero. Therefore the entire cₓ map is injective by greatest word length, and has rank 120i.

The leading terms of the nine additional r e_{cᵣ} columns span Λ²E⊗E inside E⊗E⊗E, since d r_a=[x_b,x_c]−x_a. The length-two leading terms of the previous cₓ columns span E⊗Λ²E. Injectivity of their leading symbols at every length ensures that no other leading terms can occur at length two by cancellations from longer words. The intersection of the two displayed subspaces is Λ³E. A tensor antisymmetric under the first adjacent transposition and under the second is totally alternating. Consequently these nine columns add at least 8i to the rank.

They add exactly 8i. In the horizontal complex before omitting e_{c₀}, the differential of e_{c₀}⊗v contains the sum of r_a e_{c_{r,a}}⊗v with unit coefficients up to signs. This follows by dualizing the terms r_a e−e r_a of the diagonal bimodule resolution. All other terms contributing to the c branch are in the cₓ columns. The projection to the nine displayed columns is injective on V, and the full boundary squares to zero. Thus the c-component map on these two summands has at least i-dimensional kernel. Its rank is exactly 128i, and the entire degree-two to degree-one boundary has rank 249i.

Finally, in the degree-three boundary the three eᵣ have independent r e entries. The e_{pₓ} terms give x_a e_{p₀} with identity coefficient on their respective branches, by the derivative of x_a p₀−p₀ x_a. The twisted branch fixes x. No other branch supplies these length-one terms, so all six columns are independent modulo the diagonal three. The rank is 9i. Subtracting the two ranks gives the asserted Tor dimensions.

## The first-vertex kernel

The right row J is supported on the first original block, which is a lower ideal of B. Every right representable based there is already supported on that block. The horizontal sites on it have numeric levels 0,1,4 and initial heights 0,−1,−2 respectively. The rank of an uncolored site is its height minus this initial height. A surviving horizontal word into (y,1) from numeric 0 has degree at least −1. From numeric 1 every negative letter exceeds the remaining budget, so the degree is at least zero. From numeric 4 the only possible crossing is a single cᵣ of degree one. Thus every vertex supporting J has rank at most two. All nonidentity arrows strictly increase the rank from their source to their target, and the least rank is zero. The normalized right bar resolution on the first block gives pd J≤2.

Take the simple of the first block at numeric four and height −2. Its successors in that block are confined to the same vertical column. The two following heights −1,0 are retained and consecutive verticals have zero composite. The tensor with J of this column's simple resolution has dimension three in degree two, spanned by the three bare cᵣ at height zero, and zero in both adjacent terms. Its second Tor therefore has dimension three. Right projective resolutions on the first block remain right projective resolutions on B, so extension of this simple by zero also detects pd J≥2 over B.
