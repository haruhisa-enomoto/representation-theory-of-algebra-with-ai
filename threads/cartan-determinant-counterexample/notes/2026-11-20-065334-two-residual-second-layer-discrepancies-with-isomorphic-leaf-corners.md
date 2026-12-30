# Ten fewer dimensions of second-layer asymmetry on the smooth ordered profile

Date: 2026-11-20T06:53:34+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Status: proved/agent, with exact finite normal-word checks. The field is arbitrary. Path rows are sources. The comparison is with the twelve-rule smooth fiber of 2026-11-20 06:10:17. Write H_d(i,j)=dim e_i(J^d/J^{d+1})e_j. The involution exchanges 0 and 1 and fixes 2 and 3.

There is a smooth PBW law with the same 2,503-dimensional Peirce space, the same primitive quiver and the two original full leaf tables, on which the entire leaf-to-leaf second-layer matrix has the exchange. The degree-two entries from either leaf to vertex 3 also agree. The residual differences are two dimensions each at the pairs (0,2)/(1,2) and (2,0)/(2,1). The former difference is unavoidable throughout this ordered PBW chart with the specified primitive dimensions.

## Construction

Use the old 39 labels in the ordered word

    30² 31² 21² 02 10² 21² 02 13² 31 01² 03² 30² 20⁴ 23⁴ 31 03² 32 12² 13² 03 13.

Here ij denotes an arrow i→j and each exponent counts distinct labels. In the 35 physical labels the replacements for 7,8,15,16 are (38,0),(38,1),(37,2),(37,3). The full list of nonzero descending old products is below. Entries on the same line are matched in order.

| Left label | Right labels | Normal outputs |
|---|---|---|
| 15 | 7, 8, 12, 13 | (17,20), (6,21), (11,27), (11,28) |
| 16 | 7, 8, 12, 13 | (18,20), (6,24), (6,28), (6,27) |
| 17 | 0, 1, 2, 3 | (6,21), (11,21), (6,9), (6,10) |
| 18 | 0, 1 | (6,24), (11,24) |
| 21 | 15, 17, 18 | (27,29), (25), (26) |
| 24 | 16 | (28,29) |
| 25 | 19 | (22) |
| 26 | 19 | (23) |
| 27 | 2, 3 | (4), (5) |
| 37 | 2, 3 | (15), (16) |
| 38 | 0, 1 | (7), (8) |

The last four products are precisely the four primitive substitutions. Expand the other twenty-two rules on the physical arrows and set every other minimal forbidden word of the ordered normal language to zero. All tails strictly decrease the auxiliary weight giving 17 and 18 weight two and each other physical arrow weight one. All 604 overlap pairs join in these terminating reductions, as verified in ordered_twenty_two_rule_point.py. This gives the ordered normal basis. The replay separately evaluates every descending old pair to check the 39-label dictionary.

For a flat family, multiply each nonzero physical tail by t to the difference between the weight of its relation and the weight of its tail. Every nonzero reduction of a word retains exactly t to the total weight decrease. The diamond identities hold over the entire polynomial ring. The special fiber is the original smooth monomial algebra, and the nonzero fibers are all rescalings of the point at one. On the unweighted point, each positive generator word gives zero or one normal word. Following all single-arrow append operations on the positive normal words gives an acyclic graph with longest represented word length ten. Thus the augmentation ideal is nilpotent, and it is the radical over every field. The associated graded algebra of its auxiliary filtration is the original monomial point with its auxiliary weights. For each pair of vertex simples, the bounded-in-each-degree filtered normalized bar complex therefore has zero homology above degree nine by the same bound at the monomial point. Every fiber has global dimension at most nine. This proves ordinary smoothness independently of the numerical orbit sign. The split and fixed-sector Cartan determinants are +1 and −1 respectively.

The H₁ matrix remains (0,0,2,5), (0,0,2,5), (2,2,0,2), (4,4,1,0). The old and new H₂ matrices are

    8 4 4  2           4 6 4  0
    6 4 2  0           6 4 2  0
    0 4 6 18           0 2 6 18
    0 0 12 32          0 0 12 32.

The four old double-crossing words 15·7, 15·8, 16·7, 16·8 become four independent old second-layer classes at (0,0). Their physical lengths are four. The cubic lifts 21·15 and 24·16 promote (27,29),(28,29) at (2,1). The two remaining nonzero cubics 16·12 and 16·13 promote (6,28),(6,27) at (0,3). Transferring the two outputs of 27·2,27·3 from 9,10 to 4,5 frees (6,9),(6,10) to survive in H₂(0,1); the two products 17·2 and 17·3 then factor them through 3. Of these changes, the transfer of outputs revises two old coefficients. The two points are fibers of flat families through the original monomial algebra. No direct specialization from the specific twelve-rule point to the new one is required.

The replay verifies all 400 ordered products of positive loops at each leaf. Exactly the eight products displayed in the twelve-rule construction survive, with identical values at parameter one. For each i,j∈{0,1}, all positive maps i→j factor through vertex 3. For t∈{2,3} put X=e_tAe_i, Y=e_iAe_t, C=e_iJe_i, and let ρ(x)(y)=yx. The triples (dim X/XC,rank ρ,rank ρ|XC) are

| i | t | dim X/XC | rank ρ | rank ρ on XC |
|---|---|---|---|---|
| 0 | 2 | 22 | 12 | 2 |
| 0 | 3 | 16 | 22 | 6 |
| 1 | 2 | 8 | 4 | 0 |
| 1 | 3 | 20 | 22 | 6 |

The two t=2 restriction ranks remain below the necessary generic exchange-component bound four. The rank calculation uses integer elimination with unit pivots, and there is no characteristic restriction.

## Exact quadratic lifting criterion

Let E be the split vertex algebra and V the physical arrow span. In a radical presentation T_E(V)/(r_j), read each defining relation modulo the free arrow cube. If R is the E-bimodule with one formal basis vector per relation, let L:R→V and Q:R→V⊗_E V be the linear and quadratic parts of these truncations. Set D=im L and W=V/D. Then

    J²/J³ ≅ (W⊗_E W) / im[(Q modulo D⊗_E V+V⊗_E D) on ker L].

Indeed in the path algebra modulo its arrow cube the defining ideal is spanned by the relations and by their products with one arrow on either side. Pure quadratics among linear combinations of relations are indexed by ker L. The other two contributions are exactly D⊗_E V and V⊗_E D. This gives an exact test for whether any proposed quadratic direction is promoted into the third power. In particular H₂(i,j)≥(H₁²)(i,j)−dim ker L(i,j). Independently H₂(i,j) is at most the number of physical nonempty normal words of length ≤2 in that cell minus H₁(i,j), because all longer normal words already belong to J³.

Apply both bounds to any PBW law on the same 35 physical generators and the same minimal forbidden words, with arbitrary normal tails and a nilpotent augmented radical. Assume only that H₁ is invariant under exchange. Put

    a=H₁(0,2)=H₁(1,2),  b=H₁(0,3)=H₁(1,3),
    e=H₁(2,3),           f=H₁(3,2).

There are two physical generators 6,11 at (0,2), and the only defining relation at those endpoints is (37,32). Consequently rank L(0,2)=2−a, dim ker L(0,2)=a−1, and a≥1. The only two-step primitive path from 0 to 2 goes through 3. Exactly four nonempty normal words of length ≤2 go from 1 to 2, namely 33,34,(12,32),(13,32). Therefore

    H₂(0,2) ≥ bf+1−a,      H₂(1,2) ≤4−a.

An exchange-symmetric H₂ requires bf≤3. In the displayed point a=2,b=5,f=1. At (0,2) the six normal words of length ≤2 give the opposite bound four, so H₂(0,2)=4 for every law with this H₁. If 32 remains primitive, at least two primitive directions out of each leaf into 3 must disappear before the degree-two layers can agree in this chart.

The same argument applies to (0,3)/(1,3). There are five physical generators at (0,3) and four defining relations there, all physical cubics. The only two-step paths 0→3 pass through 2. At (1,3) the five physical generators are the entire nonempty normal basis in lengths one and two. Thus H₂(0,3)≥ae+1−b and H₂(1,3)≤5−b, forcing ae≤4 for symmetry. These obstructions allow arbitrary deformations of the twelve nonzero coefficients, including simultaneous changes to all zero rules. They leave open charts with smaller primitive dimensions or different leading words.

The [exact calculations](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-radical-layers-and-bar-resolutions.md) contain the normal words, endpoint inventory and block ranks.
