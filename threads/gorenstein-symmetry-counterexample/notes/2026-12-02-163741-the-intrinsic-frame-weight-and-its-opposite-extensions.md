# The intrinsic frame weight after omitting the scalar equation

Date: 2026-12-02T16:37:41+09:00
Agent: point_sets
Status: proved/agent. Independent audit deferred.

Use [the two-arrow coefficient](2026-12-02-163118-additive-weyl-kronecker-boundary.md) but impose only ba=u and Dg=Ha. The third equation q=(H−z)p=0 is omitted. The same reflection formulas preserve both remaining relations and shift the independent central parameter z to z+u. Its width-two finite algebra includes each defining equation and the central commutations. This record determines exactly what the intrinsic frame operator detects, including groups of ordinary Ext that it fails to separate.

## Compression and the Jordan lengths

At u=1 split V=L⊕W by a,b, with W=coker a. Write g=(T,s)ᵗ and h=(P,t), where T,P are endomorphisms of L, s:L→W and t:W→L. Then Dg=Ha becomes

    [P,T]=1−ts,                   sP=0.

Conversely these formulas reconstruct the entire affine representation, along with the commuting external z. The operator H descends to 1+st on the frame W. Under the reflection W′ identifies with W by sending the class of (v₁,v₂) to the class of v₁ in V/aL. The first coordinate of H′ on such a pair is (u+H)v₁−D v₂, with Dv₂∈aL. Thus at u=1 the intrinsic frame operator increases by one.

For all j>0, taking the trace of [P,T]P^j gives tr(P^j)=0 because sP=0. Hence P is nilpotent in characteristic zero. The identity

    P^jT−T P^j=jP^(j−1)−P^(j−1)ts

shows that ts acts by j on (ker(P^j)+PL)/(ker(P^(j−1))+PL). Indeed for x∈ker(P^j), P^(j−1)(ts−j)x belongs to P^jL, which is equivalent to (ts−j)x∈ker(P^(j−1))+PL. The indicated filtration pieces count the Jordan blocks of length j. The induced ts on L/PL is semisimple, since its scalar eigenvalues on the successive nonzero pieces are distinct. In particular it is invertible there. Write s̄:L/PL→W and t̄:W→L/PL. Since t̄s̄ is this invertible operator, W=im s̄⊕ker t̄; st has the positive Jordan lengths on the first summand and is zero on the second. The intrinsic frame operator 1+st is therefore semisimple with positive integral eigenvalues on every finite affine module, irrespective of the choice of external z.

## Hom separates the bottom, while both Ext orders survive

The bottom X₁ is S_W, the simple supported at W. Suppose Y is any positive reflection iterate of an affine module. Its st is invertible on W, since the intrinsic weight has increased by at least one. Thus t is injective and s is onto. Maps S_W→Y have their image in ker t, and maps Y→S_W vanish on im s. Both Hom spaces are zero.

Over the compressed affine algebra A without the external z, the two simple resolutions give more information. Choose the reductions TP→PT−1+ts and sP→0. They have disjoint leading words with neither a mutual nor a self overlap, so form a PBW basis (choose T>P in a length-lex order). The projective presentation of the left simple S_W has kernel A e_L→A e_W by right multiplication by t; the map is monic, since appending t cannot create a forbidden word. Its cokernel is S_W, since every path of positive length starting at W ends in t in composition notation. Dually a right projective resolution is

    0 → e_L A  --P→  e_L A  --s→  e_W A  → S_W^right →0.

Indeed s annihilates precisely the normal words beginning with P, and prefixing P is injective. The tensor/Hom calculations yield

    Ext¹_A(S_W,Y)=L_Y/tW_Y,
    Ext¹_A(Y,S_W)=D(ker s_Y/im P_Y)=0,
    Ext²_A(Y,S_W)=D ker P_Y.

The second equality uses injectivity of s̄. If desired Ext^i over A⊗k[z] for two modules over one common scalar z is the direct sum of the indicated A-Ext groups in cohomological degrees i and i−1, by the one-variable Koszul resolution.

These examples also give actual higher Ext in the finite coefficient of width two. For scalar external c, the algebra R′=R/(z−cu) has the two nonoverlapping relations ba=u and gha=ahg−ua, with degrees one. Over k[u] its relative diagonal resolution uses vertices, arrows, and these two relations. Exactness follows by the same fixed-word cut proof as in the one-arrow record, with no overlap term. After tensoring with the homogenized scalar affine source, the projective generators have internal degree ≤1; lifting over z−cu increases the bound to 2. Thus Ext on the window 0,1,2 into another affine module agrees with the localized affine computation. Take a positive root of size n with external scalar z=1−m, possible because z is unconstrained. Its mth successor Y has size N=n+m at external scalar 1. For N≥3 the two Hom vanishings coexist with Ext¹_B(X₁,Y) of dimension N−2 and Ext²_B(Y,X₁) of dimension one: the underlying P is a single Jordan block of size N−1. This refutes full affine Ext orthogonality even though the intrinsic frame operator separates all putative predecessors on ordinary maps.

## Keeping the external scalar on the frame without killing its off-diagonal

One may instead adjoin an arrow w:V→L of degree two, subject to aw=(H−z)p and wa=0. The old scalar equation q=0 is still omitted. The reflection extends by w′π=−g w p₁, naturally in the modules; this annihilates (a,g)ᵗ because wa=0, and w′a′=0. Without using q=0 one computes (H′−z′)p′π=π((H−z)p,0)ᵗp₁, the other term being −zπ(a,g)ᵗb p₁. Since π(aw,0)ᵗ=−a′gw, the new factorization is respected.

In grade two the q-free block is (21 27;10 16). The new w contributes four independent residual directions, one at each source and target. Among the new w-words, wa=0 kills wa and g w a, while aw is replaced by q and a w g by qg. The common overlap awa is redundant since qa=0. Representatives are w, gw, wg, gwg. Thus the new block differs by (1 1;1 1), a matrix invariant under the transfer in the Cartan test. Prefixing a is still injective at degree two: it sends the only new terms ending at L, w and wg, to q and qg, respectively, each having a non-a-leading term in the old PBW basis. The new row therefore gives an ordinary depth-two reflection with the same cone evaluation. Its restriction to the constant root plane remains numerically isometric, since the q-free root form at this depth is zero and the added imaginary-root block is invariant. The one-step off-diagonal layer obstruction from G₁ persists.

The affine representation now satisfies st=z−1 on W, and w uniquely identifies the remaining off-diagonal Tt. The space tW generates L under P since t̄ is onto L/PL and P is nilpotent. Hence z is semisimple on the whole representation, since it is semisimple on W and commutes with P,t. At z=n=m+1 with m≥1 all Jordan blocks of P have length m, dim W equals their number, and the maps P^j t identify L with ⊕_(0≤j<m) W. To see independence, a combination with coefficients in W evaluated on successively lower powers of P has zero leading coefficient by the isomorphism of P^(m−1)t onto the last nonzero filtration step. Equivalently the top vectors tW form a set of Jordan generators for blocks all of length m. The map s is fixed by st=m and sP=0. Finally Tt is arbitrary, say Tt=Σ(P^j t)B_j. Then

    T P^j t=P^j Tt+(m−j)P^(j−1)t     (1≤j≤m−1)

defines T, and the same formula at j=m reduces to zero. Conversely the displayed operator satisfies the Weyl relation and the whole affine record is recovered. The morphisms are exactly the maps of W commuting with all B_j. At n=1 one has L=0 and W is arbitrary. Therefore the affine category is the direct sum over n≥1 of the categories of finite representations of the free algebra on n−1 letters. In the root orbit the frame has dimension one; its self-Ext¹ in this category has dimension n−1, since the scalar commutators giving the change of splitting are zero. No non-affine extension appears in degree one on the width-two window, as all the defining relations occur there and the u-invertible subcategory is extension-closed. Thus the free affine parameters give an actual missed degree-one comparison at every step, despite the repaired self-Euler pairing.
