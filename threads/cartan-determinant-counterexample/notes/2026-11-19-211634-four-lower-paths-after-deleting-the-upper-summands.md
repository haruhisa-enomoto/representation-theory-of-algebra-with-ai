# A four-lower period on the reverse-deletion source

Date: 2026-11-19T21:16:34+09:00
Agent: /root/endomorphism
Status: proved/agent for the path and rank reduction. The finite ranks and incidences are verified-computationally. Unaudited.

Use the corrected 165-site source. Remove all 300 ordinary initial Ī uppers, the 210 matched terminal leaves, the 291 ordinary→third-old brick uppers on the retained reciprocal pairs, and the 529 increasing→decreasing satellite uppers on the retained opposite pairs. For each of the 38 reciprocal private/third-old pairs keep its physical exit Y_v⊗DX_k with nonzero multiplication and delete its old→private opposite. All other canonical slots remain. In particular the opposite n→m upper survives on each previously unreleased pair with m on an increasing and n on a decreasing detour. Keep the marked degree-three operations in the increasing→decreasing direction through their old middle. Work over ℚ.

## The three preceding comparisons and the bare next dimensions

All 1368 physical deletions involve uppers with no reciprocal lower. The first two maps have exactly their preceding domains and targets. Apply the assignment of the fully switched 165-site sequence to the 1330 deleted slots, all of which had zero incoming extension or product in that assignment. For the remaining 38 pairs exchange the ordinary scalar pivot. On each nonincident private/third-old position the scalar triangle on either oriented upper has exactly one source column, the same four-lower necklace: there is a unique lower path of length two in each direction, and neither upper has a parallel lower. Set the product into the old→private upper to zero and the product into the private→old exit to a nonzero scalar. The new row is a nonzero multiple of the old pivot on that one column, with the cyclic sign included. Then remove the former row. This preserves the rank on all 5680 columns, including arbitrary sums. There is no overlap between these 38 pivot rows.

The bare strand is 5680→6240→560. Each deleted upper lost one scalar one-upper triangle and one scalar reciprocal upper pair. The 560 remaining upper pairs are 460 old pairs and 100 private common-quotient/reverse-Q pairs. Their fillings in the 19:45:54 outgoing proof use the old operations and the unchanged pure satellite-second component at the private common quotient. None requires a deleted satellite slot. Thus the strand is generically exact. The adjacent program replays the first maps with residuals 220 and 1210 and rigid old diagonal pivots 120 and 60. Its exact normalized characteristic-two ranks are 340,1270,5680 and all 6240 degree-six target rows are generated. The nonzero pivot minors give the corresponding rational open.

The bare weight-nine count changes as follows. Each deletion removes only its one-upper triangles with a first mark and its reciprocal upper pairs with a first mark; there was no reciprocal lower for these deleted uppers. The two final columns are losses per copy.

| deleted type | number | one upper in degree seven | two uppers in degree six |
|---|---:|---:|---:|
| ordinary initial | 300 | 4 | 2 |
| matched terminal | 210 | 4 | 1 |
| third old / ordinary | 291 | 5 | 3 |
| third old / private | 38 | 6 | 4 |
| opposite ordinary / ordinary | 246 | 4 | 2 |
| opposite ordinary / private | 121 | 5 | 3 |
| opposite private / ordinary | 102 | 5 | 3 |
| opposite private / private | 60 | 6 | 4 |

For example, the upper on a reciprocal old/private pair has one scalar at every cut and first dimensions two at each end and at the returning old middle. Its one-upper triangle therefore has six first-mark coordinates, and the corresponding two-upper pair four. Reversing which direction is deleted does not change either count, since the two exterior modules are bricks. The left-right entries 121 and 102 use the increasing side first. The total subtractions are 6182 and 3236. Thus the bare weight-nine dimensions are

    C₀(8)=18510,    C₁(7)=20280,    C₂(6)=2274.

These are the underlying lower/upper dimensions before including letters in degree three. The old determinant remains −1: the 38 different deletions remove neutral old entries into a private site ending in DY, whereas its charged optional DX exits have been retained. For the other deletions the usual ordinary peeling order makes all changed ordinary slots neutral, including the deleted initial and terminal slots. The old degree-three terms also have neutral outgoing interaction at their regular right factor.

## Actual Tor with the interior marked-middle operations

Fix i=0. In each period choose a j>0, an ordinary satellite m on i→j and one of the three **full** decreasing ordinary satellites n on j→i (original local indices 1,2,3). Require {m,n} not to be one of the 110 earlier released pairs. The m→n upper was then deleted, and n→m remains. Repeat

    i→m→j→n→i

with four lower letters. Put a Kronecker first self-cut at both m and n, the old F₄₅ first cut at every i, and a scalar evaluation at old leaf 7 at j. The endpoint modules are DX_i and X_i; both end cuts are F₄₅. A Kronecker first cut can be represented by evaluation on the second arrow of the normalized (1,0) regular brick. The old class F₄₅ is the difference of transverse evaluations on the old leaf-to-center arrows α₄ and α₅.

Three of the four potentially successive lower products meet positive internal cuts at m,n or i. At the scalar j the pair m→j→n has no remaining ordinary upper. The increasing→decreasing degree-three operation through j requires a first mark there and vanishes as well. The pair n→i→m' across the period boundary runs in the reverse direction even when j changes between periods. All other two-lower intervals have old endpoints, outside these marked degree-three operations.

There are no ordinary forward initial uppers at m or n after deletion. At m→j the cut degrees are one and zero. At n→i both neighbors carry first marks. The two matched terminal leaves 4 and 5 were deleted at this full decreasing site. Its only remaining mixed terminal term is the old leaf-6 term. The middle right first cocycle is a₆ on the leaf-6 target; when evaluated after any vertexwise degree-zero map X_i→L₆, it is zero on the two α₄,α₅ inputs of F₄₅. This is strict on normalized cochains. The remaining source terminal and all pure leaf terms require a second-degree input. All positive faces therefore vanish on the indicated tensor representatives.

The class also survives arbitrary old leaf-4/5 socle cochains of input suspended degrees eight and nine that vanish on the ordinary base. Every return from one old site to itself uses at least four lower suspensions and has at least two intervening first marks, one at each satellite. Its suspended degree is at least ten. No assumption on the values of those socle cochains is needed. Operations on three consecutive lowers or exterior-marked two-lower intervals added independently of the interior-marked system require a separate check.

The numbers of admissible ordered pairs at old i=0 are 17,19,18,19 as j runs from 1 to 4. They are obtained by taking the seven increasing ordinary sites and three full decreasing ones and excluding the listed physical releases. Every one of the 73 options in a period may follow every other, including with different j, because the return at i stays marked. Projection to the square-zero lower quotient detects every ordered tensor independently. This is a strict projection also after adjoining the given marked degree-three terms or old socles. There are 4N suspended lowers of total degree 8N, 2N satellite firsts and N+1 old firsts. Hence

    dim Tor_(11N+1)(DX₀,X₀) ≥ 73ᴺ      for every N≥1.

No extra old coefficient specialization is used. The bare reverse-deletion model with only the 612 interior-marked operations has infinite total simple Tor. See the separate exterior-operation note for a repair of this particular four-lower subspace.


Replay the ranks and counts with `uv run python experiments/cartan-determinant-counterexample/verify_balanced_165.py --reduced-comparison`.
