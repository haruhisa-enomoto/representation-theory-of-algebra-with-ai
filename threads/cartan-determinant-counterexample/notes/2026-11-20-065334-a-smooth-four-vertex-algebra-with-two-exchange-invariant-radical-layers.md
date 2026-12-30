# A smooth law with exchange-invariant first and second radical layers

Date: 2026-11-20T06:53:34+09:00
Agent: /root/transport and /root
Status: proved/agent, unaudited.

There are two smooth PBW laws on the original Peirce profile with symmetric matrices H₁,H₂, where H_d(i,j)=dim e_i(J^d/J^{d+1})e_j. Their full split Cartan determinant is +1 and its numerical restriction to the fixed lattice has determinant −1. Their third radical layers and leaf corner algebras still distinguish the two leaves. The second law has a four-dimensional radical square at leaf 0.

## Presentation and smoothness

Use 39 old generators labelled in order by the word

    30² 31² 21² 02 10² 21² 02 13² 31 01² 03² 30² 20⁴ 23⁴ 31 03² 32 12² 13² 03 13.

Here ij is an arrow i→j, exponents denote multiplicities, and products are read from left to right. Every composable descending pair reduces to zero except those in the table. Entries on the right are in the order of the listed second labels.

| First label | Second labels | Normal outputs |
|---|---|---|
| 12 | 0 | 7 |
| 15 | 12,13 | 17,18 |
| 16 | 7,12,13 | (11,21),(11,27),(11,28) |
| 21 | 15,17,18 | (27,29),25,26 |
| 24 | 16 | (28,29) |
| 27 | 0,2,3,19 | 21,4,5,22 |
| 28 | 2,19 | 9,23 |
| 29 | 12,13 | (0,17),(0,18) |
| 33 | 4,21,22,27 | (12,14),(12,19),(12,20),35 |
| 34 | 4,21,27 | (13,14),(13,19),36 |
| 35 | 0,2,19 | (12,19),(12,14),(12,20) |
| 36 | 0,2 | (13,19),(13,14) |
| 37 | 2,3 | 15,16 |
| 38 | 0,1,29 | 7,8,(7,15) |

The 35 rules all decrease the weight assigning three to 15,16,37,38, two to 29,33,34,35,36, and one to all remaining arrows. Every normal word is a strictly increasing composable word. The 604 possible proper overlaps are the strictly descending composable triples; the replay reduces both branches of each to the same normal answer. There are no inclusion ambiguities. The diamond lemma gives exactly 2,503 basis elements including the vertices.

For example, the lowering 15·12→17 would conflict with 21·17→25 if 21·15 were zero. Here 21·15→(27,29), 29·12→(0,17), and 27·0→21 give (21·15)·12=25. Label 16 supplies different outputs on the same 12,13, and 38·29→(7,15) closes the other end. The arrows 33,34 acquire intermediate factors through 35,36. The equalities (33·27)·2=33·(27·2)=(12,14), and the analogous equations at 34 and at the other right inputs, promote several second-layer directions with no further loss of primitive arrows.

The second law activates four additional descents. For s=19,20 prescribe

    (25,s) → (9,12,s),       (26,s) → (10,13,s).

Its presentation has four old cubic tails. A strictly decreasing auxiliary weight now assigns four to 16, three to 3,15,21,25,26,29, two to 0,2,27,33,34,35,37,38, and one to the other arrows. The same 604 diamonds join and the same normal words form a basis.

In each law the product of a nonempty normal word with a generator is zero or a normal word with coefficient one. The directed graph of all nonzero right appends is acyclic and the largest represented word length is fourteen. Thus the augmentation ideal is nilpotent and equals the radical. The weight filtration in each case has associated graded equal to the old 39-generator quadratic monomial algebra in which all descending products vanish. It has global dimension nine. Indeed the linear resolution of a vertex simple of this quadratic monomial algebra has basis the strictly descending composable chains from that vertex, and the longest such chain has length nine. For the filtered law the normalized bar complex of a pair of vertex simples is boundedly filtered in each homological degree. Its associated graded is the bar complex of the weighted monomial algebra, so all simple Tor above degree nine vanishes. This proves the claimed bound for every field. Scaling each nonzero rule by a parameter to the difference of weights gives a flat normal-basis family through the 39-generator monomial point separately for each law. This argument does not identify a smooth component containing the 35-primitive-arrow special point and its exchange.

## Radical flags and corner multiplication

Counting maximum representing word lengths gives in both cases

    H₁ = 0 0 2 3          H₂ = 2 3  2  2
         0 0 2 3               3 2  2  2
         1 1 0 2               3 3  4  6
         4 4 1 0               0 0 12 20.

The H₃ rows of the 35-rule law are (3,1,8,15), (3,2,6,11), (1,3,10,20), (10,10,12,12). In the 39-rule law only entry (2,0) changes, from one to zero. These two laws attain b=3 in the bound bf≤3 of the [twenty-two-rule calculation](2026-11-20-065334-two-residual-second-layer-discrepancies-with-isomorphic-leaf-corners.md), with f=H₁(3,2)=1.

For each leaf write C=e_iJe_i. Its powers and the ranks of its left and right regular actions on C are

| Law | Leaf | Dimensions C,C²,… | Left rank | Right rank |
|---|---:|---|---:|---:|
| 35 rules | 0 | 20,0 | 0 | 0 |
| 35 rules | 1 | 20,12,4,0 | 6 | 5 |
| 39 rules | 0 | 20,4,0 | 1 | 4 |
| 39 rules | 1 | 20,12,4,0 | 6 | 5 |

There are four nonzero products between positive normal loops at 0 in the second law. For h=17,18 and s=19,20 they are (6,21)·(h,s), with normal values respectively (6,9,12,s) and (6,10,13,s). The first factor arises because 21·17=25 and 21·18=26. All four outputs are independent. At leaf 1 the direct computation gives the dimensions shown in both cases.

Put X=e_tAe_i, Y=e_iAe_t and ρ(x)(y)=yx. The triples (dim X/XC,rank ρ,rank ρ|XC), in the order (i,t)=(0,2),(0,3),(1,2),(1,3), are

    35 rules    (24,12,0), (16,10,0), (6,5,2), (16,26,18)
    39 rules    (20,12,4), (16,14,4), (6,5,2), (16,26,18).

Thus the two middle-vertex restrictions both reach rank four at leaf 0 in the second law. At leaf 1 the restriction through 2 has rank two. For both laws the positive normal words outside the span of maps factoring through 3 at the four ordered leaf pairs (0,0),(0,1),(1,0),(1,1) are respectively {(6,24),(11,24)}, {(6,10)}, ∅, ∅. The evaluation matrices use integral unit elimination throughout.

The [exact calculations](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-radical-layers-and-bar-resolutions.md) give complete normal words, ranks and both presentations. The [integral bar calculation](2026-11-20-065334-simple-tor-and-filtration-obstructions-for-the-ordered-deformations.md) proves the global dimension assertion and supplies restrictions on filtered deformations of both laws.
