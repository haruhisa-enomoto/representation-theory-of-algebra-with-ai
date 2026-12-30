# Invertible comparisons in degrees five and six for a negative source

Date: 2026-11-19T15:41:11+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

Work over ℚ with five copies of the framed seven-leaf algebra B. Use X,L,Z,S,T, the types P,W,J and the diagonal packets from [the four-component construction](2026-11-19-154111-diagonal-traces-in-every-degree-and-mixed-reciprocal-words.md). Write S̄_l for the old leaf simple extended by zero at the source and sink. There is one bottom P_ij at each i≠j. At the top put two P_ii, two packets and two diagonal J-types per component, and three P_ij per ordered pair i≠j. Diagonal W multiplicities form the matrix H=diag(3,2,1,1,1). With I the 5-by-5 identity the full J-type multiplicity matrix J is specified by

    M = I+J = [[3,0,0,1,0],[0,3,0,0,1],[0,1,3,0,0],
                [0,0,1,3,1],[1,0,0,1,3]].

Finally at i≠j put six tops S̄_l,i⊗DX_j, indexed by an intermediate vertex k different from i,j and a choice l=4,5. Each such top can receive the corresponding two-step product, using the quotient X_i→S̄_l,i and the identity on the other outside factor. We call these the leaf outputs. Their reverse cuts have dimensions (0,1,1,0) at i and (1,2,6,3) at j. Indeed for Ext_B(S̄_l,X) the source vertex of S̄_l is zero. At the sink the degree-one map from old Ext¹(S_l,X_old) to Ext¹(S_l,Z_old) is zero: the entire center map X_old→Z_old has image in the l-th leaf line of Z_old. Both old groups have dimension one and both ordinary Hom groups vanish. The sink evaluation sequence gives the asserted dimensions. Under pullback along X→S̄_l the degree-one classes for l=4,5 are independent in Ext¹_B(X,X). They are the two first-trace classes from the packet, since the map from the old submodule Ī to X identifies Ext¹_D(S_l,I) with Ext¹_D(S_l,X_old), by its map on the transverse center coordinates.

## The integral sign

Here are the local contractions for reproducing the computation. Before adding the two packets take the aggregated packet columns q=S̄₄+S̄₅, S, v=S̄₄+S̄₅+S̄₆ against rows DĪ,DŪ,DT, where Ū is the two-leaf submodule used at the source output. After these three columns list X,S,L and one S̄_l. After the three rows list DX,DT,DZ. The matrix of Euler pairings in this order is

    [−2, 2,−3, 0, 2,0,−1]
    [−2, 3,−3, 0, 3,0,−1]
    [ 2,−3, 3, 1,−3,0, 1]
    [ 0, 1, 0, 2, 1,1, 0]
    [ 2,−3, 3, 1,−3,0, 1]
    [ 0, 0, 0, 1, 0,0, 0].

For instance, for modules with source, old and sink dimension vectors (a,x,b) and (c,y,d), their Euler pairing is ac+χ_D(x,y)+bd−aχ_D(L_old,y)−dχ_D(x,Z_old)+adχ_D(L_old,Z_old). This follows from the triangular extension and coextension formulas, using Hom_D(L_old,Z_old)=0; the old Euler form is the dot product minus the sum over arrows. It gives every displayed entry with the seven-leaf vectors in the preceding construction.

Write K₀ for the upper left 3-by-3 block. Adding two of each packet gives det(I+2K₀)=1. The Schur complement subtracts twice the product of the lower-left block, (I+2K₀)⁻¹ and the upper-right block from the lower-right block. The resulting small matrix, duplicating the DX row for the leaf outputs, is

    K = [[−10,3,1,2],[−5,1,0,1],[1,0,0,0],[−10,3,1,2]].

Let U be the 5-by-5 all-ones matrix. The remaining updates have component multiplicity matrices 2U, J, H, and 6(U−I), respectively. This uses the *net* P multiplicity three minus one off the diagonal. In particular the full Euler determinant is the determinant of I₂₀+(K⊗I)diag(2U,J,H,6(U−I)). For a smaller calculation, first eliminate the W blocks, then the J blocks. With F=6(U−I), the two effective contractions with DX are 5I−H−15M⁻¹ for X and −I+3M⁻¹ for a leaf. The remaining determinant is therefore

    det [M +(3I−M)F +(5M−MH−15I)2U]
      = det [7M−18I +(4M−2MH−12I)U]
      = det [[−13,−16,−16,−9,−16],[−10,−7,−10,−10,−3],
             [−6,1,−3,−6,−6],[−2,−2,5,1,5],[1,−6,−6,1,−3]] = −1.

## The two comparison maps

Filter the relative cyclic complex by the number of top letters. Compute the ordinary bar homology at the cuts first. In characteristic zero the cyclic word model computes relative cyclic homology here. All operations specified below are actual coordinates in the two-extension η or in the product β of two bottoms. Independent choices on different bimodule summands give a simultaneous proper strictly augmented dg algebra as in [the construction of the base](2026-11-19-150947-projective-and-injective-factors-on-the-same-return.md).

Orient the complete graph as a regular tournament, so two edges enter each vertex. Send the two incoming reciprocal products to the two independent P_ii directions. The two outgoing reciprocal products use the two packets and their respective diagonal J-types. As in the four-component construction this gives an invertible scalar incidence and isomorphisms on the single-letter positive diagonal traces in every degree. The degrees 1,2,3 use the packet first traces, the complementary source/sink second traces and the single source-to-sink third traces, respectively. Additional diagonal W coordinates may be chosen independently, since each H_ii≤4.

From degree five with no top to degree four with one top, source and target have dimension 180. The diagonal second traces absorb the 120 pure degree-two inputs. The remaining domain consists of four mixed first decorations on each of ten unordered pairs and twenty oriented triangles. The target has six reciprocal P lines per pair. Match each of the ten unoriented triangles to a different incident edge. Such a matching exists because the bipartite incidence graph on the triangles and edges is regular of degree three on both sides. For each of its two orientations send the matched triangle to one P line of the corresponding orientation at that edge. Each product coefficient used this way belongs to just one cyclic triangle. On the four remaining lines per pair choose the four mixed η bilinear forms as a basis. Leaf outputs have no reciprocal scalar cuts. This proves invertibility. One may also require the three product vectors at each off-diagonal P block to span its three copies: this and the established determinant condition are separately nonempty open conditions on the same affine parameter space over ℚ.

From degree six with no top to degree five with one top, both dimensions are 420. For each pair the bottom words with three internal degrees have dimensions 3+3+2·6+6·2=30. The twenty triangles with a first decoration give a further 120. The target decomposes as 60 diagonal third traces, 240 first-decorated reciprocal P lines and 120 first-decorated reciprocal leaf outputs. The pure degree-three inputs again give an isomorphism on the diagonal traces. At each pair prescribe the six pure Ext² coordinates of η on each end of its six oriented P outputs as a basis of the six-dimensional second self-Ext. The two distributions (2,1) and (1,2) then map isomorphically onto the 24 first-decorated P coordinates. The mixed form contributes zero to this block since the Yoneda product of two first self-extensions of X vanishes. These pure choices leave the preceding comparison invertible, since there they can only change the additional entries on the already pivoted pure degree-two columns.

Use zero η component at every leaf output. In β send the path through k to the two leaf outputs indexed by k. A triangle can then hit a leaf output at ij only when the first decoration is at i: the middle cut is evaluated in degree zero and the cut at i has zero ordinary Hom. For a fixed decoration vertex its two output coordinates are the independent functionals associated to leaves 4 and 5. Each oriented, vertex-marked triangle has a separate pair of such targets. Thus the 120 triangle classes map isomorphically to the 120 leaf coordinates. The two-bottom inputs have zero projection there because the leaf η components vanish. The three diagonal blocks prove the second isomorphism for the same choices. In particular all the local mixed degree-(2,1) and degree-(1,2) classes which survived on the preceding graph now have linearly independent boundaries in the next sector.

## Sixth cyclic homology

Keep the same two packets, P multiplicities and two diagonal J-types. Allow any multiplicities of the same leaf outputs, with total f over the off-diagonal ordered pairs, any off-diagonal J multiplicities and any diagonal W multiplicities with total h. For all operations on these data,

    dim HC₆(R relative to the ordinary base) ≥ 55 + 2f + 2h.

On the ordinary-cut page in degree six the no-top space has dimension 420. In the one-top space, the reciprocal P/bottom terms with two internal degrees give 60(6+4+6)=960. Each leaf output gives three more, by its cut dimensions. Also consider length-three words with one top and two bottoms and all cuts ordinary. The twenty oriented triangles give 20·3·3=180 choices of a P top slot. A diagonal P top together with a reciprocal pair gives 5·2·4=40 and a diagonal W gives 4h. Consequently the sum in top counts zero and one is at least 420+1180+3f+4h.

The only incoming spaces that can alter these two counts, after ordinary-cut homology, have no top in degree seven. Two bottoms contribute 10(6²+2·2·3)=480. Three bottoms contribute 20(3·6+3·2²)=600. Four undecorated bottoms contribute 70: there are 260 based length-four closed walks on the loopless complete five-vertex graph (the adjacency eigenvalues are 4 and −1 with multiplicity four), with twenty fixed by rotation through two positions and none by a single position. Suspended bottom letters have even degree. These source dimensions sum to 1150.

All boundaries out of the two spaces under consideration have total degree five and top count one or two. The one-top dimension is 300+f. It consists of 60 third diagonal traces, 240 reciprocal first-decorated P coordinates and f corresponding leaf coordinates. Off-diagonal J contributes zero since both ordinary reverse cuts vanish. Two tops in degree five have only ordinary cuts. At an off-diagonal pair only P/P contributes, giving 90. A leaf cannot map to X and there is no map from a source simple to X or from a leaf to the sink simple. At a diagonal the pairs of P and W contribute 2h, and the two P copies contribute one exterior-square direction per vertex, since the suspended top letter has odd degree. The remaining pairs vanish. Indeed the old leaf columns have no maps to Ī or Ū (their leaf supports are disjoint), T has no incoming maps among the listed columns, and S has no maps to the listed row modules. Ordinary P pairings with the packet vanish on at least one end. The count is therefore 95+2h. Three tops cannot occur before degree eight.

Every subsequent differential strictly increases top count. Across all pages, a given incoming or outgoing dimension can be charged only once, since its boundaries or noncycles are removed on the next page. Subtracting both degree-five targets and the degree-seven source from the two degree-six spaces proves the bound. At f=120 and h=8 it gives at least 311 classes, despite both isomorphisms. The resulting dg algebra has infinite total simple Tor. The count also rules out repairing this family by decreasing just the number of leaf outputs or changing the listed connector multiplicities.
