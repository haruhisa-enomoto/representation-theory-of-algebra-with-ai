# Equal dimensions and deficient second trace maps

Date: 2026-11-19T15:16:31+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Work over Q with the same projective/injective base, seven-leaf modules and primes as in [the preceding construction](2026-11-19-150947-projective-and-injective-factors-on-the-same-return.md).

We meet the degree-five dimension condition exactly, preserving determinant −1. The source still has at least nine independent relative cyclic classes in each of degrees four and five. Here the decisive obstruction is to the rank of the comparison map after its dimensions have been matched.

## The second self-extension group

Write L=L_a and Z=L_b for reverse extensions on different lines a,b in Ext¹_D(I,V). The bimodule test uses t=dim Ext²_B(X',X'); its exact value is six. To check this, first form B' with its single source. In the source evaluation sequence used previously, the first self-Ext pullback has rank two. The pullback from Ext¹_D(X,Z) to Ext¹_D(L,Z) is zero. Indeed it factors through Ext¹_D(I,Z)=Ext¹_D(I,V)/kb, of dimension one; the nonzero image of a spans this quotient and is killed when pulled back along its own middle term L→I. Thus Ext¹_(B')(FX,FZ) has dimension four and Ext²_(B')(FX,FZ) dimension three. For the self pair both degrees have dimension two.

The map FX→FZ induces zero on those two self-Ext groups. In degree one this follows from I→X→Z being zero. In degree two it follows from the description as cokernels on old Ext¹: the map Ext¹_D(L,X)→Ext¹_D(L,Z) factors through Ext¹_D(L,V), and the latter maps to zero in Ext¹_D(L,Z). Indeed Ext¹_D(L,V)=Ext¹_D(I,V)/ka since Hom(V,V)=k and Ext¹(V,V)=0. The connecting map on Hom(L,I) for the class b spans the quotient, so pushout along V→Z vanishes. Applying the sink evaluation sequence to the self-pair GFX, GFX now gives t=4+2=6 and dim Ext³_B(X',X')=3.

## Diagonal modules with exactly the required second traces

Let S be the simple at the new source. Its projective has radical L̄, since Hom_D(L,Z)=0. Choose two different submodules U of I, both with center ke₁ and exactly two of the first three leaves. For each component add both diagonal tops S⊗DŪ. The maps X'→S and Ū→X' through Ī yield actual nonzero product components. The simple source and the old submodules satisfy

    Hom_B(S,Ū)=Ext¹_B(S,Ū)=0,       dim Ext²_B(S,Ū)=3.

The first extension is Hom_D(L,U)=0 because every map L→I is a scalar multiple of the surjective projection, and the second is Ext¹_D(L,U) of dimension three by the Euler formula. There are no higher extensions. Thus each component gains six second traces without changing either of its first two trace groups. Keep all other diagonal and bottom choices. Use the following W multiplicities instead of the previous H:

    H = [[0,1,1],[1,0,2],[2,1,1]].

There are still eight off-diagonal W. The mixed and pure extension coordinates from the preceding example can be assigned on the same principle; both orientations together at a pair have at most three W copies. For a doubled edge use u⊗v as its third coordinate in addition to u⊗(u+v), v⊗(u+2v), relabelling the order of the pair as necessary to keep the W coordinates independent on the reciprocal decorations.

For the determinant, first add the preceding pair Q₄,Q₅ at each diagonal as before. With the resulting inverse Cartan block, the contraction of the new source column with each Ū row is −1. Indeed before that update χ(S,Ū)=3 and χ(S,Ī)=−χ_D(L,I)=2. Each of the two leaf simples has Euler pairing −1 with Ū and the first determinant factor was −1. Thus the new pairing is 3−2(−2)/(−1)=−1. Adding the two new tops with the same source column multiplies the block determinant by 1−2=−1, returning it to +1. In this rank-one update the contractions of X' and L' with Ū are zero before and after the Q₄,Q₅ update: for X' this follows from χ_D(X,U)=χ_D(L,U) and χ_B(X',Ī)=0, and for L' it is projectivity at the source. Hence the four effective pairings used for the P and W matrices are still 2,1,1,0. It follows that

    det D_R = det(3I−H) = det [[3,−1,−1],[−1,3,−2],[−2,−1,2]] = −1.

## The actual rank after the numerical deficit vanishes

In relative cyclic homology filter by the number of tops as in the [preceding estimate](2026-11-19-150947-projective-and-injective-factors-on-the-same-return.md). In degrees five and four respectively, the groups on the ordinary-cut page with no top in the source and one top in the target now both have dimension 50. The source has 48 two-bottom classes with two internal degrees and two ordinary triangles. The target has 36 diagonal second traces and fourteen ordinary reciprocal cuts. No other top-count differential can kill a kernel or a cokernel of this map in these bidegrees: two tops start in degree five, while a further outgoing differential would land in degree four or three. There is no incoming higher differential from negative top count.

At each component the target of its single-letter second traces has dimension twelve: the six-dimensional ordinary brick self-Ext and the two three-dimensional spaces from S⊗DŪ, with duals understood. Only the two incident reciprocal pairs with both decorations concentrated at this component can reach that single-letter target. A single merge must have degree-zero middle cut, and a face representing η preserves the number of positive letters. The map to the P_ii component from these two copies of dual self-Ext² is given by two scalars times the identity. Keep its nonzero original reciprocal coefficients. On its kernel the contributions to the two additional top traces are dual to scalar multiples of

    Ext²_B(S,Ū) → Ext²_B(X',X').

For either U, and for either of the two products, the outside maps are scalar multiples of the same quotient X'→S and the inclusion Ū→Ī→X'. These are the entire relevant ordinary Hom spaces: the old maps U→X land in the single line ke₁, and the chosen inclusion is compatible with the sink. Both images therefore lie in a common subspace of dimension at most three, the image obtained via Ext²_B(S,Ī)=Ext¹_D(L,I), whose dimension is three. Consequently the rank at this component is at most 6+3=9, and the full single-letter rank is at most 27. Even granting all fourteen other targets, the 50-dimensional map has rank at most 41. This gives both claimed lower bounds and excludes smoothness. The rank estimate also holds if some reciprocal coefficients are zero: when both P coefficients at a component vanish, the six new trace coordinates alone have total dimension at most six.

The two added diagonal summands are active, have the correct first nonzero trace degree, are nonisomorphic and preserve the sign after the indicated adjustment. To repair this obstruction, their maps into second self-Ext would have to provide complementary directions after accounting for the P_ii trace, whereas both present maps factor through the same three-dimensional group.
