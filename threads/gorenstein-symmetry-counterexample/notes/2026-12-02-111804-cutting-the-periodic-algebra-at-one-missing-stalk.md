# A finite-global-dimension cut of the point marking in projective three-space

Date: 2026-12-02T11:18:04+09:00
Agent: Codex, receiver
Status: proved/agent; independent audit deferred.

Let B be the algebra of the four Beilinson projectives on projective three-space over Q. Use the target-row convention e_Y A e_X=Hom(X,Y) for each of the endomorphism algebras below. Write P for the four indecomposable projectives considered as a category, with one morphism space Hom(P,P')=e_(P') B e_P. We work with the period-four algebra having a projective return φ which preserves each of their isomorphism classes.

Take the point k=k(p) and K=fib(W⊗k→k[2]) for W=Ext²(k,k), with all three components of the universal second extension. Mark the stalks O(−3), O(−2), O(−1) and optionally I_p in the Beilinson window O(−3),…,O. Finite and infinite proper dimensions are as in the thread's primitive Gorenstein-projective marking criterion; the ambient disk injectives are all finite on both sides. In this window k and I_p are ordinary B-modules, since all the twists used to test their higher cohomology have nonnegative degree. We permit the fourth stalk O as well.

The same argument applies when both I_p(−1) and I_p are adjoined to the three ambient stalks, after using the window O(−4),…,O(−1). Both ideals are ordinary B-modules in that window, as is k. A change of window need not preserve the entire ordinary endomorphism algebra. It preserves the triangulated approximation test, with the marked geometric objects fixed: the two Beilinson tiltings identify the stable categories on folded lifts with the same geometric category and commute with the return. Both sets of old primitives have finite resolutions.

## The actual two-term grading

Choose minimal bounded projective resolutions for the B-modules above in degrees −3 to zero. Use the cone description of K in degrees −4 to zero. Its first differential is monic as a B-module map: it starts on the degree −3 term of the shifted k resolution, with the corresponding injective Koszul map. For the sixteen old projectives choose the contractible disks D_t(P) starting in t=−4,−3,−2,−1, each with identity differential to degree t+1. Thus every chosen lift X has support in [−4,0] and is acyclic in degrees strictly below −1. The representatives are componentwise B-projective.

A homomorphism of folded complexes decomposes by return degree n into ordinary chain maps X→φⁿY[4n]. This holds for ordinary chain maps before passing to homotopy. A term with n=−1 could overlap only in degree zero, where the target's first differential is monic, so it vanishes. Absolute degree ≥2 gives disjoint support. In the degree +1 overlap at −4 the source starts and the target ends, so every B-linear map between the two terms is a chain map. Consequently the actual ordinary algebra is A=A₀⋉J with
```
A₀(Y,X)=Hom_Ch(B)(X,Y),             J(Y,X)=Hom_B(X^(−4),φ(Y^0)).
```
The actions are induced by the chain components, and the product of two elements of J is zero.

## Why A₀ has finite global dimension

Remove the disk layers in increasing order of their starting degree, first t=−4,−3,−2. After removing all earlier layers the relevant complexes begin in degree t with coker d^(t−1) and are unaltered thereafter. In fact, since every complex is acyclic below t, the original portion ending in degree t is a projective resolution of this cokernel. Comparison of projective resolutions lifts every map of truncated complexes to a map of the originals. A map inducing zero after truncation is nullhomotopic on those resolutions, with its homotopy supported only on the discarded layers, equivalently it factors through a sum of their disks. This also identifies the quotient after each step with the indicated actual endomorphism algebra.

For the disk group e at t, eA₀e=B. A map X→D_t(P) is specified by X^(t+1)→P; a map D_t(P)→Y by P→Y^t. Here Y^t denotes the *truncated* term, while X^(t+1) is still projective over B. The derived tensor of these two contributions over B is concentrated in degree zero, with value Hom_B(X^(t+1),Y^t). Its map to Hom(X,Y) is injective because its degree-(t+1) component is obtained by applying the monomorphism d_Y^t. This monicity uses H^t(Y)=0 for t≤−2. Thus multiplication through e is a stratifying ideal at every one of these three steps. Finiteness for the quotient implies finite global dimension before deletion. Indeed B has finite global dimension and the stratifying triangle makes the quotient perfect as a right module over the larger algebra. Its simples are therefore perfect over the larger algebra if the quotient has finite global dimension. For any remaining right simple N the map Ne⊗ᴸ_B eA₀→N is from a perfect complex, with bounded cone whose cohomology is supported on the quotient. This proves the implication.

After truncation at −1 write each remaining complex as d_X:C_X→P_X in degrees −1 and zero, with P_X projective. Let Γ be its ordinary endomorphism algebra, and let e be the last disk group, consisting of the identity maps P→P. Form the derived quotient D by e, using the triangle Γe⊗ᴸ_B eΓ→Γ→D of bimodules. Here every X→disk factor is again specified by a map out of the projective P_X, so the tensor has no higher Tor over B. At a pair X,Y the tensor map sends h:P_X→C_Y to the chain map (h d_X, d_Y h). Its kernel identifies naturally with Hom_B(coker d_X,ker d_Y). Therefore
```
H^0(D)=H,            H^(−1)(D)(Y,X)=Hom_B(H^0X,H^(−1)Y),
```
and all lower cohomology vanishes. The algebra H is the endomorphism algebra of the proper lifts modulo all nullhomotopies, i.e. their original degree-zero derived Hom algebra on the single sheet. Indeed all nullhomotopies in the bounded projectives factor through the four groups of disks.

In H the proper torsion-free sheaves give a directed block. Order them by twist, then put I_p(i) before O(i) at an equal twist. This works because a map of the rank-one torsion-free sheaves extends over the point to their double duals, and H⁰(I_p)=0. There are no maps from k,K to this block by purity, the triangle for K and negative Ext vanishing. The k,K block has End(k)=Q, Hom(K,k)=W*, Hom(k,K)=Ext¹(k,k), and End(K)=Q⊕(W*⊗Ext¹(k,k)). The latter tensor is its square-zero radical. The composites via k give exactly this tensor, and the reverse composites are zero, by the defining triangle and weight-zero truncation of K. Thus the ideal generated by k in this two-label block is a heredity ideal with scalar quotient. This proves finite global dimension of H, including with either or both ideals in the stated windows.

Only K has a nonzero H^(−1), namely k. Furthermore H(X,k)=Hom_B(H⁰X,k) naturally for all X because X is nonpositive with other cohomology only in degree −1. Thus as a *right* H-module H^(−1)D is the representable e_kH. As a left module it is supported only at K, and the radical of End(K) kills its bottom k. In particular e_kD→e_kH is a quasi-isomorphism. The truncation triangle for D→H as right D-modules has kernel quasi-isomorphic to e_kH[1]. Here D is nonpositive and a module with cohomology in one degree identifies with that single module inflated from H⁰(D). It follows that H is perfect as a right D-module. Since D is perfect as a right Γ-module by the derived-idempotent triangle and the finite global dimension of B, H is perfect over Γ as well. Its simples are perfect since H has finite global dimension. For any right simple N of Γ use Ne⊗ᴸ_B eΓ→N as before: its bounded cone has cohomology on Γ/ΓeΓ=H. This proves finite global dimension of Γ, and hence of A₀.

## Factorization through one missing vertex

Define bimodules by their matrix entries
```
U(Y,P)=Hom_B(P,φ(Y^0)),               V(P,X)=Hom_B(X^(−4),P).
```
They are respectively (A₀,B) and (B,A₀). Composition identifies J with U⊗ᴸ_B V since X^(−4) is B-projective. Put T=V⊗ᴸ_A₀U. If the degree-zero stalk P is marked, U e_P is the representable left projective A₀e_(stalk φ⁻¹P), by evaluation at degree zero. Hence T e_P=0 in the derived category, because V vanishes on that stalk.

If all four stalks are marked, T=0. In particular J⊗ᴸ_A₀J=0. The normalized relative bar resolution of an inflated A₀-module then has only its first two possibly nonzero tensor layers; alternatively use the derived induction triangle i(J⊗ᴸ M)→A⊗ᴸ M→iM twice. Since A₀ has finite global dimension, all simples of A are perfect. Thus the four-stalk construction with the point, its universal second-extension fibre and its untwisted ideal has finite global dimension.

With three marked stalks let j be the omitted vertex of B. Its right residue simple is denoted S_j. A model for the derived B-bimodule T admits the ordinary right-vertex filtration coming from the directed Beilinson quiver. Its four subquotients are (T e_P)⊠S_P. The other three are acyclic, so T≅(T e_j)⊠S_j as a B-bimodule. This proves the following isomorphism as an A₀-bimodule in the derived category:
```
J⊗ᴸ_A₀J ≅ P⊠Q,   P=U⊗ᴸ_B(T e_j),   Q=S_j⊗ᴸ_B V .
```
For the tensor functor F=J⊗ᴸ_A₀−, its even powers F^(2m) are given by the kernel P⊗(Q⊗ᴸ_A₀P)^(⊗(m−1))⊗Q, with the intervening powers over the field. If the scalar complex vanishes, F⁴=0. Otherwise the thick images of all positive even powers are thick(P) if P⊠Q is nonzero, since a finite complex of vector spaces splits into shifts of the field. The odd images lie between the even ones. The same alternatives hold on the opposite side, using Q. Thus the thick images stabilize on both sides. The regular comparison and counit criterion (thread note 2026-12-01-231905) says that one finite regular side together with stabilization in that orientation implies the other side finite. These one-omitted-stalk constructions therefore all satisfy Gorenstein symmetry. In the presence of I_p alone, the already established infinite opposite point primitive at a free orbit gives actual infinity of both regular dimensions. This last inference need not identify the individual infinite preferred primitive.

The ensuing direct calculation for the two-ideal example is in two-ideal-coresolution.md. The reduction in this section by itself establishes neither regular dimension for that example. Acyclicity of the scalar transfer gives finite global dimension, while the finite-side endomorphism comparison excludes a scalar transfer of total cohomology dimension greater than one. A one-dimensional total scalar cohomology requires the actual comparison unless a further obstruction is available.

## Independence of the return in the nilpotence test

Write W=T e_j and c=S_j⊗ᴸ_BW. As a left A₀-module U e_j is Hom_B(φ⁻¹P_j,(-)^0), independently of any other values of this coefficient functor. Since φ⁻¹P_j≅P_j, the left B-complex W=V⊗ᴸ_A₀(U e_j) is isomorphic to the one calculated at φ=Id. Hence the vector-space complex c is independent of the projective return. In the even-power formula Q⊗ᴸ_A₀P≅S_j⊗ᴸ_B(T⊗ᴸ_BW)≅c⊗c. If c=0 then J⁴=0 and the relative bar argument gives finite global dimension. If c≠0, both outer factors are nonzero (their product in the opposite order is c⊗c), and all powers of J are nonzero. The ordinary algebra then has infinite global dimension: for the augmented module A₀, the derived relative bar complex A₀⊗ᴸ_A A₀ has its weight n part J^(⊗ᴸ_A₀ n)[n]. Each power has nonpositive cohomology degrees because J is an ordinary bimodule, so its surviving groups after shifting occur in unbounded negative degrees. This proves equivalence of finite global dimension with c=0. Conjugating the whole coefficient system identifies all split rational points under the projective group.

In the shifted window O(−4),…,O(−1) one may also adjoin the *geometric* bundle O to the three shared stalks and both ideals. The extra O is an ordinary B-module with a bounded projective resolution, its degree-zero maps to and from the other proper torsion-free sheaves are still directed by twist, and all earlier arguments apply. There is still just one omitted literal stalk (O(−4)), so this gives symmetry for all four geometric ambient bundles and both ideals as well. The explicit coresolution in two-ideal-coresolution.md further proves c=0 in this last example.
