# A unital localization passing both top regular-dual windows

Date: 2026-09-10T01:34:00+09:00
Agent: /root/fresh_gsc_route and /root; independently audited by /root/fresh_arc_route
Status: proved/agent; independently audited; no Gorenstein symmetry counterexample

The actual exceptional-counit localization below tests whether the two top regular-dual windows suffice in the Gorenstein symmetry argument. Its positive top coefficient Q satisfies both regular-dual windows required by the canonical GSC localization, and the left module D(Q_right) is even projective. All four primitive diagonal corners of Q remain nonzero. Nevertheless the full regular dual of the localization is nonzero, already in degree one. Thus the top windows cannot replace the full canonical DA coupling. This is not a GSC counterexample.

The construction works over every field. The only derived ingredients are the [exceptional-counit localization](2026-09-09-234817-a-unital-localization-with-every-diagonal-nonzero.md), Section 3, and derived tensor duality; all module calculations needed for the different exceptional object are provided here. No new literature claim or computational engine is used.

## 1. An explicit Kronecker exceptional module

Let K be the two-arrow Kronecker algebra, with arrows x,y:1→2, using LEFT modules. Its projectives are P₁=(k,k²), whose arrows are the two coordinate inclusions, and P₂=(0,k). Put L=(k³,k⁴), with

    x(v₁,v₂,v₃)=(v₁,v₂,v₃,0),
    y(v₁,v₂,v₃)=(0,v₁,v₂,v₃).

It has the exact projective resolution

    0→P₂²→P₁³→L→0,

where the first map has columns y e₁−x e₂ and y e₂−x e₃. Exactness follows directly: the map at vertex one is the identity k³→k³, and at vertex two the kernel of the two inclusion blocks consists of the pairs

    (−t₁e₂−t₂e₃, t₁e₁+t₂e₂).

Commuting with the two inclusions forces an endomorphism of L to be a scalar. Applying Hom(−,L), the two terms have dimensions 9 and 8, so End_K(L)=k and Ext_K¹(L,L)=0. Higher Ext vanishes since K is hereditary.

Applying Hom(−,P₁), the differential is

    k³→(k²)²,
    (c₁,c₂,c₃)↦(c₁y−c₂x,c₂y−c₃x).

It is injective and its cokernel is one-dimensional. If the four coordinates of the target are (u₁,v₁,u₂,v₂), this cokernel is measured by u₁+v₂. Applying Hom(−,P₂) gives 0→k². Thus

    Hom_K(L,K)=0,
    Ext_K¹(L,P₁)=k,  Ext_K¹(L,P₂)=k².

The RIGHT K-action on Δ_K=Ext_K¹(L,K) is explicit. Postcomposition with x:P₂→P₁ sends (r₁,r₂) to r₁ in the displayed cokernel; postcomposition with y sends it to r₂. Therefore

    Δ_K≅D(P₁), as RIGHT K-modules,
    RHom_left-K(L,K)≅D(P₁)[−1].                  (1)

In particular D(P₁)⊗_K^L L≅k[1], by tensor duality and Ext_K¹(L,P₁)=k. Equivalently the genuine Serre functor satisfies ν_K L=P₁[1]. These identifications follow from the displayed resolution, without using Auslander–Reiten translation conventions.

## 2. Tensor square and both top windows

Set

    S=K⊗_k K,  T=L⊗_k L,  P=P₁⊗_k P₁.

Then dim S=16, gl.dim S=2, dim T=49 and dim P=9. The tensor resolution and Künneth formula give

    End_S(T)=k, Ext_S^{>0}(T,T)=0,
    U=RHom_left-S(T,S)=DP[−2],
    DP⊗_S^L T=k[2].                              (2)

Put Q=T⊗_k DP, with its genuine LEFT S-action on T and RIGHT S-action on DP. From (2),

    RHom_left-S(Q,S)=P⊗_k DP[−2].                 (3)

Consequently Hom_left-S(Q,S)=Ext_left-S¹(Q,S)=0, and the degree-two group has dimension 81. In the opposite-side k-dual,

    _S D(Q_S)=P⊗_k DT≅P^49                       (4)

is PROJECTIVE. Hence Ext_left-S^i(D(Q_S),S)=0 for every i>0. This is exactly the action convention in the GSC top-dual windows: the left action in (4) is dual to the RIGHT action of Q, not to its left action.

For the four vertices in tensor order, T has dimension vector (9,12,12,16) and P has dimension vector (1,2,2,4). Therefore

    dim e_i Q e_i=(9,24,24,64).                    (5)

All primitive diagonal corners are positive despite both windows (3)–(4).

## 3. The actual unital dg localization

The left S-module T is perfect exceptional with End(T)=k. The counit of T⊗_k^L RHom_S(T,−) at S is an actual S-bimodule map

    K_T=T⊗_k U=Q[−2]→S.

Let its cone be R. Since U⊗_S^L T=k, both counit maps K_T⊗_S^L K_T→K_T are isomorphisms. The complementary bimodule satisfies

    K_T⊗_S^L R=R⊗_S^L K_T=0,
    R⊗_S^L R=R,

with the actual unit S→R and its inverse-to-multiplication identities. As in the established exceptional-counit construction, the localized regular generator gives a dg homological epimorphism S→R realizing this bimodule. With LEFT module conventions the realizing dg algebra is the OPPOSITE of the dg endomorphism algebra of that generator. No arbitrary multiplication on a cone is assumed.

The cohomology triangle is

    Q[−2]→S→R→Q[−1].                              (6)

It gives H⁰R=S, H¹R=Q and no other cohomology. In particular its full positive-support graph, defined by the primitive diagonal and off-diagonal coefficient spaces of Q, has a loop at every vertex.

The same actual bimodule calculation gives

    Q⊗_S^L Q=Q[2],
    HH(S,Q)=DP⊗_S^L T=k[2].                       (7)

Thus Tor₀(Q,Q)=Tor₁(Q,Q)=0, Tor₂(Q,Q)=Q and all other self-Tor groups vanish. Hochschild homology with coefficients Q is one-dimensional in homological degree two and zero elsewhere. Derived cyclicity also identifies HH(S,K_T)=HH(k), so the unit-induced trace triangle gives HH(R) in nonpositive cohomological degrees. All unit, tensor-return and low Hochschild conditions under discussion hold.

## 4. The first full regular dual fails in exactly degree one

Apply RHom_left-S(−,S) to (6). Using (3), the resulting fiber description is

    RHom_left-S(R,S)→S --ρ--> P⊗_k DP.              (8)

Here ρ is exactly the representation map S→End_k(P). To check the outside actions, under

    RHom_left-S(T⊗U,S)=RHom_k(U,U),

the dual of the counit sends s to right multiplication by s on U. Dualizing U=DP[−2] identifies this map with left multiplication by s on P. Precomposition through the right S-action on U becomes left multiplication on P; the target right S-action becomes the ordinary right action on DP. Thus (8) is the action map as an S-bimodule morphism, not merely a map of vector spaces.

The module P₁ is faithful over K: the two vertex idempotents and the two arrows act linearly independently on k⊕k². Tensoring these faithful representations over k makes P faithful over S. Therefore ρ is injective. Its source has dimension 16 and its target has dimension 81. Hence

    H¹ RHom_left-S(R,S)=cokerρ has dimension 65,
    H^i RHom_left-S(R,S)=0 for i≠1.                (9)

This is an explicit full-coupling defect. It is not detected by either top window.

## 5. The dual localization also fails full regular orthogonality

Dualizing (6) gives a triangle DQ[1]→DR→DS→DQ[2]. Since DQ=P^49 and Hom_S(P,S) is the one-dimensional right projective at vertex (1,1),

    dim Hom_left-S(DQ,S)=49,
    Ext_left-S^{>0}(DQ,S)=0.                       (10)

For one Kronecker factor, the injectives I₁=(1,0) and I₂=(2,1) have the standard exact resolutions

    0→P₂²→P₁→I₁→0,
    0→P₂³→P₁²→I₂→0.

Direct Hom into P₁ and P₂ gives Hom_K(DK,K)=0 and Ext_K¹(DK,K) of dimension (3+2)+(4+3)=12. Tensoring over k gives

    Hom_S(DS,S)=Ext_S¹(DS,S)=0,
    dim Ext_S²(DS,S)=144.

The dual triangle therefore yields an exact sequence

    0→H¹ RHom_left-S(DR,S)→k^49→k^144
      →H² RHom_left-S(DR,S)→0,                    (11)

and every other cohomology group is zero. In particular

    dim H² RHom_left-S(DR,S)
      −dim H¹ RHom_left-S(DR,S)=95,

so the degree-two group is nonzero. No unverified injectivity of the middle map in (11) is asserted. Equations (9) and (11) separately exhibit failure of the two full canonical regular-dual conditions.

## 6. Exact scope of the comparison

The [earlier exceptional-injective example](2026-09-09-234817-a-unital-localization-with-every-diagonal-nonzero.md), Section 5, failed the top DQ window: its degree-two regular Ext was already nonzero. The present actual localization passes that window in the stronger form that DQ is projective, while Q has grade exactly two. It still has every primitive diagonal nonzero and the exact first self-Tor return. Therefore no argument using only the two top windows, actual unit, Tor return and low Hochschild conditions can force acyclicity of this coefficient support.

The new example does NOT satisfy RHom_left-S(R,S)=0 or RHom_left-S(DR,S)=0; their explicit failures are (9) and (11). Its exceptional T has one indecomposable type while S has four simple types. It is not a full-rank Wakamatsu object, not the canonical DA localization and not an actual regular-cosyzygy realization. It strengthens a countertest to an intermediate inference, not the full classical target.

No computation data were generated. The appropriate next comparison is the actual first whole-complex regular-dual map, rather than another consequence of the highest coefficient alone.

## Canonical implications

GSC107 now records this stronger actual localization in place of the earlier example that failed the top dual window. Both top windows hold, with the dual top module projective; the full regular-dual defect still survives in degree one. The actual canonical DA coupling remains unresolved, and no classical resolution or allocation is added.
