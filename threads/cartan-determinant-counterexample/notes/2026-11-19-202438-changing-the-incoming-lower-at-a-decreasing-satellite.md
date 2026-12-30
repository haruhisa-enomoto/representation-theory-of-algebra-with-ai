# Changing the incoming lower at an ordinary decreasing satellite

Date: 2026-11-19T20:24:38+09:00
Agent: /root (sink lower and early balance), /root/endomorphism (local comparisons and census)
Status: proved/agent; not independently audited or owner-checked.

Take [the crossed 165-site profile](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) over ℚ. On a decreasing old arc i→j choose one of its three ordinary sites v with two reverse leaf uppers on j→v. Replace the incoming lower X_i⊗DE_v by X_i⊗DS_b, where S_b is the sink simple of the ordinary Kronecker component. Keep the outgoing lower E_v⊗DX_j and the reverse upper E_v⊗DX_i. Remove both reverse uppers on j→v. Write s for the number of terminal E_v⊗DS_j source copies in addition to its three combined right leaves. In the given profile s=1.

Let r count the released pairs incident with v among its three unrelated old sites and its ten satellites on j→i. These are the 110 specified cells at which the two original uppers were replaced by a single positive upper. The altered degree-seven zero-upper, degree-six one-upper and degree-five two-upper dimensions change respectively by

    −29,       −33−s+r,       −2.

Thus the new values with s=1 are 5651, 7574+r and 1926. The difference of the middle dimension and the sum of the outside dimensions becomes r−3. At r=3 this strand is numerically balanced. The lower weight isomorphisms now have orders 339 and 1266.

## The early maps

Write O(x)=1+x for the self-cut polynomial of E_v. At a junction where the new incoming lower is followed by outgoing E_v, the replacement is O(x)→x. Indeed Hom(E_v,S_b)=0 because at least one arrow of the regular (1,1) brick is nonzero. The Euler form has value −1 on (E_v,S_b) and the Kronecker algebra is hereditary, so Ext¹(E_v,S_b) is a line. D denotes dual vector space. In particular (DS_b)⊗E_v is the dual of Hom(E_v,S_b) and vanishes. The ordinary multiplication of the two lowers through v is zero, even though their positive derived cut survives.

At the first comparison the decreasing triangle i→v→j→i loses its scalar word and the reciprocal upper v→i against the lower i→v loses its old scalar target. At the second comparison the first-cut triangle drops from dimension five to one. Its remaining column has the old cuts i,j scalar and the v-cut in D Ext¹(E_v,S_b). The marked reciprocal target with the retained upper v→i falls from dimension three to one, and each of the deleted reverse leaves contributed one dimension against the outgoing lower v→j. On the surviving marked triangle merge v→j→i at the old identity. The bimodule product takes (E_v⊗DX_j)⊗(X_j⊗DX_i) to E_v⊗DX_i by evaluation on the old brick. Both exterior maps are identities. It induces the identity times its nonzero allowed coefficient on the new v-cut. This is an actual first-face pivot independent of any multiplication through v.

For the early comparison matrices the affected rows and columns are local. A reciprocal target involving v is reachable from a bottom triangle only if the triangle contains v; the only such triangle is i→v→j→i. Bottom reciprocal words have old sites only. Thus after doing the local pivots, the block on all other sites is exactly the old complementary block. In the original graph its generic rank was full by the recorded comparisons: the original local scalar block is a nonzero scalar and the original five-dimensional block is invertible using the unchanged brick and the two distinct q labels. The block triangular form then gives full rank after replacement. All operation parameters outside the changed lower can be kept at a common generic specialization.

## Weight-eight dimensions

The degree of a cyclic word with b lowers, t uppers and g ordinary cut degrees is 2b+3t−1+g.

* For C₀(7), the triangle through v requires two ordinary degrees. Changing O(x) to x subtracts the coefficient of x² in the square of 1+2x+6x²+3x³, which is 16. The scalar four-lower words through v disappear. The fourth site is one of the three third old sites or one of the ten opposite satellites. These are thirteen distinct cyclic words. There is no reciprocal lower at v. The total loss is 29.
* For the reciprocal upper/lower words in C₁(6), two ordinary degrees are needed. For the reverse upper v→i, changing O to x loses the six old second cuts at i. For each of the two deleted j→v uppers the old cut polynomial from its left leaf to X_j is x+x². Its original product with O has degree-two coefficient two. Thus the reciprocal loss is ten.
* A one-upper triangle in C₁(6) is entirely scalar. When its lower path is i→v→j, all four old P and three old right leaf uppers on the increasing return j→i formerly contributed. An old left leaf, crossed or uncrossed, has Hom(L,X)=0; the connector has Hom(S,X)=0. All seven old-return triangles disappear.
* The other affected lower paths have the form t→i→v, with upper v→t. For t=j the three right leaf uppers and s source uppers used a scalar old cut (Hom(X,L)=Hom(X,S)=ℚ); all disappear. For the three third old sites and the ten opposite satellites, exactly 13−r scalar triangles remain in the unmodified profile. A retained usual upper contributes one. A released upper directed into v does not use the changed lower on its return. A released upper directed out of v already has a vanishing scalar cut at its destination, because that exterior is the dual of a proper submodule of the destination brick. Thus each previously unreleased position loses one. These exhaust the choices: a satellite upper v→t in the original incidence requires a two-lower path through j, and a return t→i→v requires t to end at i. The two removed j→v upper leaves themselves support no scalar triangle, since the only lower out of v ends at j, which has no lower loop. The middle loss is therefore 10+7+(3+s)+(13−r)=33+s−r.
* In C₂(5) each deleted leaf had precisely one mate, the terminal right leaf of the same label, with the satellite identity cut. Source copies have no such mate. There are no other upper changes, and the changed lower cannot enter a two-upper word. The loss equals two.

In the published zero-based 165-site indexing the r distribution on the thirty eligible full decreasing sites is

| r | number of sites | sites at or above balance |
|---:|---:|---|
| 1 | 15 | |
| 2 | 8 | |
| 3 | 5 | 83, 114, 144, 156, 160 |
| 4 | 2 | 47, 116 |

The numbers are obtained by counting the pairs containing v in the 110-entry removal list, for each ordinary decreasing site of local index 1,2,3. No orientation data are needed for this table.

The old weight-eight full-rank certificate does not directly apply. For example an unchanged upper t→v ending in DE_v can no longer receive an ordinary product through the changed lower: its old exterior map would require E_v→S_b. The local identity product proving the single new early pivot is on v→j→i and has no such factor.
