# Mixed projective coefficients give fourth and fifth cyclic classes

Date: 2026-11-20T01:51:47+09:00
Agent: /root/transport (mixed fourth classes), /root (nonneighbor fifth classes)
Status: proved/agent over ℚ, unaudited. The finite necklace counts were verified computationally.

Let B be the ordinary algebra of the two-color pentagon, with vertex algebra E. Vertices are indexed modulo five. Every site has two outgoing arrows of each of signs ±1, with colors 0,1. A same-sign pair is legal when its colors differ, every +− pair is legal, every −+ pair is forbidden, and all length-three paths vanish. In particular C_B has diagonal 5 and off-diagonal entries 2. Use the full source D for the [higher negative unit](2026-11-20-015147-pentanary-operations-remove-the-entire-ordinary-fourth-projection.md). Its degree-one coefficient is a direct sum of the layout-6 core and its determinant arms. Its 24 degree-three diagonal outputs have only the vertex actions and the new fifth operation on old inputs. The degree-one arm products with each other are zero. All coefficients of the ternary operation on old inputs may vary subject to the Hochschild equation.

Consider just the 74 right-projective arms, and the indicated 47 left-projective arms:

    67 R₁₀ + 7 R₁₂,       2 L₄₀ + 45 L₁₂.

Here R_xy=S_x⊗e_yB and L_vw=Be_v⊗S_w, using the evident left/right versions of the vertex simples. The nine copies of L₁₃ and all other coefficients may be kept in D. There is a strict quotient D→D′ onto the ordinary algebra B and the selected degree-one arms. This retains the projected ternary class. The quotient does not require a multiplicative section.

## Individually closed words involving one arm of each orientation

Fix one physical pair R_(1,y),L_(v,w). Here y∈{0,2} and (v,w) is (4,0) or (1,2). Choose a physical path p in a basis of e_y B e_v and a primitive arrow b:w→1. Write r_p for the basis vector of R_(1,y) at p and l for the element of L_(v,w) indexed by e_v. The cyclic chain

    [ r_p | l | b ]

has degree four, since its suspended degrees are 2,2,1. It is already closed in the *full* D. The product r_p l is zero, and l b and b r_p vanish on the simple sides of the two arms. The chain has only one old input, so neither the old ternary nor the new fifth operation can act.

In D′ filter the cyclic chains by the number of arm letters; F_r is the subcomplex spanned by words with at least r. The ordinary differential preserves that number, and the ternary face increases it. In F₂/F₃ the summand with this ordered physical pair is rooted at its unique R letter, so cyclic rotation introduces no additional identifications. The two intervening ordinary cuts split the complex, up to suspension, into the tensor product of the two ordinary two-sided bars

    Bar(e_yB,B,Be_v) ⊗ Bar(S_w,B,S₁).

The unshifted degree-one homology is e_y B e_v ⊗ Tor₁^B(S_w,S₁). Indeed the first cut contracts to e_y B e_v in degree zero by projectivity, and the other degree-zero group is already zero because w≠1. The two-element basis on the first cut is represented by p⊗e_v; the two-element basis on the other is represented by the two physical arrows b from w to 1. The latter cut has a unique old slot on these representatives and no boundary can produce a primitive arrow. Thus the four displayed cycles form a basis of this summand. Different physical pairs give independent coordinates. In particular,

    74 · 47 · 2 · 2 = 13,912

actual cycles have independent images in H₄(F₂/F₃) and hence in H₄(F₂).

Inside the reduced cyclic quotient complex CC(D′,E)/F₂ there are only old and one-arm chains. Its one-arm subcomplex is acyclic. For each R_xy that subcomplex computes the ordinary two-sided bar with endpoint factors e_yB,S_x, up to the cyclic degree shift, and its homology vanishes because the first factor is projective and e_y S_x=0. For an L_vw use S_w,Be_v in the same way. Thus projection induces

    H₅(CC(D′,E)/F₂) ≅ HC₅(B,E).

The exact sequence for F₂ shows that at most dim HC₅(B,E) of the displayed independent classes can become boundaries in D′. This also bounds losses *in D*: the chains were closed in D before projection, and every boundary there projects to a boundary in D′. All their old projections are zero.

## The ordinary fifth group has dimension at most 2,090

In characteristic zero the normalized E-reduced cyclic complex is the signed necklace complex. On a physical closed word of expanded arrow length n, a state joins d pairwise disjoint legal bonds into dimers. Its cyclic degree is n−d−1. The ordinary differential adds a dimer, so after choosing basis signs the fixed-word complex is the augmented simplicial cochain complex of the matching complex of legal bonds, up to degree reversal. If a based word has a cyclic stabilizer, take its signed coinvariants. Over ℚ these coinvariants are exact and do not increase homology dimension. In cyclic degree five one needs d=n−6 and reduced matching cohomology degree d−1.

If some bond is forbidden, the consecutive runs of legal bonds have lengths r. Their matching complexes are independence complexes of paths on r vertices, and the entire matching complex is their join. A path contributes zero reduced homology if r≡1 modulo 3; for r=3k−1 or 3k its contribution has rank one in degree k−1. For r≥3, covering its independence complex by deletion and star at the penultimate vertex gives two contractible pieces. Their intersection is the independence complex on r−3 consecutive vertices, proving the suspension recurrence; r=0,1,2 give the initial values. The empty list of runs gives reduced homology in degree −1. It follows that a nonzero sector must have d equal to the sum of the integers k for its runs and then has dimension at most one. Each run uses at least 3k positions counting the next forbidden bond, so n≥3d and n≤9. There are at least six positions. With all bonds legal the signs must all coincide and the colors alternate. At the possible sizes 6≤n≤12, the only cyclically compatible closed length is ten. Its bond complex is the independence complex of the ten-cycle. Deleting a vertex leaves the nine-vertex path (reduced homology in degree two) and its link is the seven-vertex path (contractible). Mayer–Vietoris with the star gives zero in degree three, the required degree at length ten.

The following finite count includes each physical necklace once, without assuming that its stabilizer preserves its homology class.

| Expanded length | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| Closed necklaces satisfying the legal-run test | 0 | 80 | 1,530 | 480 |

The [short exact replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_mixed_arm_census.py) enumerates the sign and color sequences at each physical starting vertex, applies the preceding run test and identifies rotations by their lexicographically least physical word. Thus dim HC₅(B,E)≤2,090. The proof only needs this upper bound.

Consequently the span of the original three-slot mixed cycles has dimension at least

    13,912 − 2,090 = 11,822

in HC₄(D,E), for every choice of the arm cochains. The 24 old-reading fifth operations do not affect this bound. It excludes smoothness even at the point where the first four reduced cyclic groups vanish and no old fourth class lifts.

For the ordinary eight-simple realization, the compiler makes perf D an admissible component and the three added scalar vertices contribute three field components. Additivity of cyclic homology embeds the absolute HC₄(D) as a direct summand of ordinary HC₄. The five old scalar vertex classes split off in D by its augmentation. The ordinary absolute group therefore has dimension at least 11,822+5+3, so its E₈-relative fourth group has dimension at least 11,822. In particular the ordinary realization has infinite global dimension by reduced cyclic vanishing for split finite-global-dimension ordinary algebras. The inequalities come from closed chains in the full source and additivity in the ordinary realization, rather than a lifting assumption about arbitrary classes of a quotient.


## Nonadjacent simple endpoints

For the second tuning retain 10R₁₀ + 16R₁₂ and 71L₁₃. Now the cut from the simple S₃ to S₁ has zero Tor₀ and Tor₁. Its Tor₂ has at least four independent classes, represented by the two negative-negative same-color quadratic relations and the two positive-positive-positive alternating-color cubic relations starting at 3 and ending at 1. These cubics are minimal because both of their adjacent pairs are legal. In the ordinary two-sided bar take [a|b] for a forbidden pair, and [ab|c] for a minimal cubic. Minimal monomial relations give distinct degree-two bar classes, by the physical word decomposition. The projective cut from y to 1 still has dimension two. Therefore [(r_p)|l|a|b] and [(r_p)|l|ab|c] are independent in the two-arm quotient, and are closed already in the full source. Each has only two ordinary blocks, so no higher operation acts. This gives (10+16)·71·2·4=14,768 independent cycles before old boundaries.

In degree six the same matching count has d=n−7. If a forbidden bond occurs then n≥3d gives n≤10. The all-legal ten-cycle contributes at most one dimension in the required degree two. Closed eligible necklaces by length 7,8,9,10 number 0,100,1920,5362, including the all-legal case. Thus dim HC₆(B,E)≤7382. Filtering the quotient by number of arm letters exactly as above leaves at least 14,768−7382=7,386 fifth classes. This bound uses the absence of arrows on the simple cut to identify the relevant degree; it makes no fourth-degree vanishing assertion for the full algebra.

More generally, on the seven specified slots, when every mixed simple cut joins distinct nonneighbors there are two possible types of mixed support. For (R₁₀,R₁₂,L₁₃) the preceding count gives eight classes per physical right/left pair before subtracting the single common old budget 7382. For R₄₀ against L₁₂ use the cut 2→4 (two positive-positive same-color pairs and two negative-negative-negative alternating triples) and the two projective paths 0→1. The same count applies. These bounds are simultaneous over all allowed cochains.
