# Right-exact extensions by the first approximation kernel

Date: 2026-11-20T05:20:11+09:00
Agent: /root/endomorphism
Status: verified-computationally over GF(2), with the homological deductions proved/agent, unaudited.

Take the fourteen-module independent-square generator M from the branch calculation, with its nine-dimensional first kernel K. Let L be the two-dimensional coordinate line for δ₂ and gL the line for δ₄. The relative extension group Ext¹_M(U,V) classifies short exact sequences 0→V→W→U→0 whose projection induces a surjection Hom(M,W)→Hom(M,U). If 0→X→Q→U→0 is a right add(M)-approximation sequence, pulling back an M-exact extension to Q splits it; conversely every pushout of this approximation sequence is M-exact. Consequently Ext¹_M(U,V) is the quotient of Hom(X,V) by restrictions from Hom(Q,V), with dimension

    dim Hom(X,V) − dim Hom(Q,V) + dim Hom(U,V).

For the returning eight-dimensional module Y and its half-turn gY, the absolute extension group Ext¹_Z(Y,K) has dimension 27, but Ext¹_M(Y,K)=0, and likewise for gY. Also Ext¹_M(Y,L)=Ext¹_M(gY,L)=0. Thus there is no nonsplit extension of either returning branch by K that preserves surjectivity on every old Hom space. An M-exact extension in the reverse direction ending in K splits automatically since K belongs to add(M).

For U=L the absolute group Ext¹_Z(L,K) has dimension 13 while Ext¹_M(L,K) has dimension three. Use the right approximation T₂⊕B⊕D→L given by one surjective map from each component. The replay independently verifies surjectivity on all fourteen old Hom spaces by rank-nullity, then picks a basis for Hom(X,K) modulo restrictions. For each of its seven nonzero binary vectors form the ordinary pushout, the cokernel of X→Q⊕K with components the inclusion and the chosen map X→K. Each middle W is indecomposable of dimension eleven with radical layers (4,5,2). The base transposition twists W to an extension of gL. Adjoining W alone, or both W and its translate, gives the following determinants. The mask numbers refer to the extension basis selected in the replay.

| Mask | Ordinary, W alone | Ordinary, invariant, anti with W and gW |
|---|---:|---|
| 1 | 0 | 0,0,0 |
| 2,3 | 1 | 0,−2,0 |
| 4,5 | 1 | 1,−1,−1 |
| 6,7 | 2 | 3,−3,−1 |

The ordinary pullback along the top map L→k of the fixed four-source approximation of k gives precisely the middle in mask 1. For each of masks 4 and 5, both W and gW genuinely lift to the cyclic cubic grading after deleting T₄. To find a lift, repeat the ungraded module at every sheet with its original arrows between sheets at weights (1,1,2,2). QPA decomposes the induced module into three 11-dimensional summands, permuted cyclically by translation. The verifier assembles the ungraded arrow matrices of a chosen summand and checks that the result is isomorphic to the intended W. This avoids inferring gradability merely from a dimension vector.

On both surviving pairs, the reduced ungraded Hom determinant is 1 and the norm of the primitive cubic evaluation is 169. This is the determinant of the three-sheet Hom matrix. For a block-circulant presentation with coefficient matrices H₀,H₁,H₂, the Eisenstein-integer evaluation is A+Bζ for A=H₀−H₂, B=H₁−H₂. Its determinant norm is the integer determinant of the doubled block matrix [[A,−B],[B,A−B]]. Therefore no paired right-exact extension of the escaping line by K supplies both a negative unit sector and a unit cubic-cover determinant. This calculation excludes this seven-class route and its half turn; extensions that change the old Hom-surjectivity condition remain outside its scope.
