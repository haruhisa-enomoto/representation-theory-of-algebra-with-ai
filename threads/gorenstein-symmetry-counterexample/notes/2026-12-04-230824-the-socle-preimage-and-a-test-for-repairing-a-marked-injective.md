# An infinite-injective-dimension mark preserving the projective coresolution

Date: 2026-12-04T23:08:24+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Work over the rational 17,834-dimensional algebra H=End_S(S⊕M) and with the ordinary right Hom convention of the [single missing injective construction](2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md). That proof also applies over an arbitrary field to a split symmetric S and a nonprojective indecomposable M with zero positive self-Ext. Put G=S⊕M, F(X)=Hom_S(G,X), I=D Hom_S(M,G), and N_t=Ω_H^t I. Let e be the sum of the old S-projective labels and f the label of M. Restriction of a right H-module to e is viewed as a left S-module, since eHe=Sᵒᵖ. Write L for the omitted left f-simple, K=DL for the right f-simple, and W=Tr_H L for the indecomposable right module of projective dimension one whose minimal projective coresolution is fixed.

There is a nonsplit sequence 0→N₁→Y→K→0 with indecomposable Y, infinite right injective dimension and ordinary dual Y* of left projective dimension one. The algebra End_H(H⊕I⊕Y) retains the full coherent projective coresolution of the actual indecomposable image of W. All nine original primitive right injectives become projective. Nevertheless the primitive right injective at the added I has infinite projective dimension, even though the mixed marks have Ext¹_H(I,Y)≅k² in one direction and zero positive Ext in the reverse direction.

## A test valid for any additional modules

For arbitrary finite right H-modules U₁,…,U_h, fix t≥0 and suppose N_t occurs among the marks. Write U=H⊕⊕U_i, B=End_H(U), JX=Hom_H(U,X). If the primitive B-injective D Hom_H(N_t,U) has finite projective dimension, then the S-module Ω_S^(t+2)M has a finite exact resolution by add(S⊕M⊕⊕U_i e). In particular there must be an i and an integer a≥t+2 with

    Ext_S^a(M,U_i e) ≠ 0.                                       (1)

No assumption is required on the injective dimension, projective dimension, or regular dual of any of these modules.

Indeed the first two H-projectives Q_(t+1)→Q_t in a minimal H-projective presentation of N_t come from the old S-projectives and are fixed, naturally on their maps, by ν_H. Applying D Hom_H(−,U) to that presentation gives

    0 → JN_(t+2) → JQ_(t+1) → JQ_t → D Hom_H(N_t,U) → 0.

Thus finiteness for the last module makes JN_(t+2) of finite projective dimension. Restrict a finite B-projective resolution first to the old H-idempotent and then to e. These restrictions are exact. The module at the end becomes N_(t+2)e=Ω_S^(t+2)M, and every projective term becomes a summand of copies of G and the U_i e. In the stable category of S the resolution puts this target in the extension-and-retract closure of M[b] and (U_i e)[b] for b≥0. The functor stable Hom_S(M,−[t+2]) vanishes on all M[b] by self-orthogonality. It takes a nonzero value on the target, since its translate is M. The condition (1) follows.

There is a useful direct map test as well. For every m≥2, N_m=F(Ω_S^m M), and coinduction from e gives

    Hom_H(U_i,N_m)=Hom_S(U_i e,Ω_S^m M).

Coinduction here is simply Hom_S(G,−): a morphism on the e-component determines the morphism into F by evaluation on the old S-summand. If Ext_S^(m−1)(M,U_i e)=0, symmetric stable Serre duality shows that all the maps on the right factor through an S-projective. By the same adjunction they factor on the H-side through an old projective-injective. If this vanishing holds for all the marks and every m≥t+2, their relative projective covers of the N_m are consequently the original old projective covers. The successive syzygies of D Hom_H(N_t,U) starting in degree two are then the actual modules JN_(t+2), JN_(t+3), …. This last assertion gives an explicit infinite row. Condition (1) can exclude finite projective dimension even if the first relative cover does change.

## The socle preimage

Take the minimal projective cover Q₀→I over H and let Y⊂Q₀ be the inverse image of the simple socle K of I. This gives 0→N₁→Y→K→0. The extension is nonsplit since Q₀ is a sum of old projective-injectives with socles outside f. The opposite of the symmetric donor construction is the same construction from Sᵒᵖ and DM, so K is also a right omitted simple:

    Hom_H(K,H)=0,    Ext_H^{>0}(K,H)=0.

Moreover K has infinite right injective dimension because the left simple L has infinite projective dimension, as follows from its zero total regular Ext and minimality. Since id_H N₁=1, the new mark Y has infinite right injective dimension. The same sequence gives Ext_H^{>0}(Y,H)=0 and Y*=N₁*. Its left projective dimension is exactly one. Indeed the dual of N₁→Q₀→I gives a projective resolution beginning with the left projective I* at f, followed by a sum of old projectives Q₀*. The first map is nonzero and radical because its source has a different primitive label.

Restriction gives Ye=Ω_S M: the kernel N₁ has that restriction, and K has zero restriction. This is an indecomposable nonprojective S-module since syzygy is an equivalence over selfinjective S and a minimal syzygy contains no projective summands there. If Y were decomposable, one nonzero summand would vanish on e, and hence contain an f-simple submodule, impossible inside Q₀. Thus Y is indecomposable.

For U containing H, I, and Y but otherwise no further marks, J preserves the entire bounded-below exact projective complex dual to the minimal left resolution of L. Indeed both Y and I have zero positive regular Ext, so their positive Ext into every finite-pd right module vanishes. Apply this to each cycle of the projective complex. All terms become B-projective, all differentials stay radical, and all cycles are their actual J-images. The generator H⊂U makes J fully faithful on H-modules. Thus JW itself is indecomposable of projective dimension one and retains its infinite minimal projective coresolution. In particular B has infinite right regular injective dimension. This example goes beyond the preservation of the original omitted simple under dualizing: Y surjects onto K, so Tor₀^H(Y,L)≠0.

All original B-injectives are J of an H-injective and are projective since I is now a mark. Nevertheless both Ie=M and Ye=Ω_S M have zero Ext from M in degrees at least two. Indeed Ext_S^a(M,Ω_S M)=Ext_S^(a−1)(M,M) for a≥2. Applying (1) with t=0 proves that the I-mark B-injective has infinite projective dimension.

For the mixed extension, applying Hom_H(I,−) to the sequence defining Y shows that Ext¹_H(I,Y)=Ext¹_H(I,N₁): even Hom_H(I,K) and all higher Ext_H(I,K) vanish since the entire projective resolution of I uses only old S-labels. The sequence N₁→Q₀→I then identifies this first Ext with stable End_H(I); its boundaries are exactly the maps through projectives since any projective map to I lifts along its projective cover. The opposite positive Ext into I vanishes by injectivity. The dimension of this stable endomorphism ring is two on the rational input as shown below.

## The next mixed pair

The same Y and N₂ have Ext¹_H(Y,N₂) of dimension one and Ext_H^{>0}(N₂,Y)=0. For the first identification use

    Ext¹_H(Y,N₂) ≅ stable Hom_H(Y,N₁)
                  ≅ ker(stable End_H(N₁) → Ext¹_H(K,N₁)).

The first isomorphism uses the projective-injective cover Q₁→N₁. For the second apply Hom_H(−,N₁) to the defining extension of Y, noting Hom_H(K,N₁)=0. A first factor N₁→P of any map through a projective P extends to Y because Ext¹(K,P)=0. This proves the same kernel formula after factoring out projectives. The target is k by the injective coresolution N₁→Q₀→I. The boundary maps the identity to the nonzero extension class. Finally Ext_H^{>0}(N₂,N₁)=0 by shifting in the source and id N₁=1, and Ext_H^{≥0}(N₂,K)=0 from its old projective resolution. These give the claimed opposite vanishing.

Here stable End_H(I)=stable End_H(N₁)=stable End_S(M). Syzygy is fully faithful on stable maps between the positive-regular-Ext-orthogonal right H-modules I and its syzygies. Also N₂=F(Ω_S² M), where F is fully faithful. On Ω_S²M, maps factoring through an H-projective correspond to S-maps factoring through add(S⊕M); passage through M already factors through S-projectives because stable Hom_S(Ω_S²M,M)=Ext_S²(M,M)=0. This gives the claimed stable ring identification.

For the actual symmetric trivial extension S=Λ⋉DΛ and M=S⊗_Λ Z, the [rational donor](../../auslander-reiten-counterexample/notes/2026-10-10-085618-exact-algebra-and-module-dimensions.md) has complete self-Ext of Z of dimension one in degrees 0 and −1. Let C_• be its complete Λ-projective resolution with Z=coker(C₁→C₀). The induced complex is complete over symmetric S, since its two Λ-layers are the original exact complex and the dual of its exact regular dual. Computing stable End_S(M) by adjunction gives the degree-zero cohomology of Hom_Λ(C_•,Z)⊕Hom_Λ(C_•,DΛ⊗Z). In the second summand each term is naturally D Hom_Λ(Z,C_i), by finite projectivity of C_i. Its degree-zero cohomology is dual to stable Hom_Λ(Z,ΩZ), the degree −1 complete self-Ext. This proves the asserted stable dimension two and hence the dimension one of the mixed Ext.

For B'=End_H(H⊕N₂⊕Y) the right injective at N₂ still has an explicit infinite resolution, now with syzygies JN₄, JN₅, … starting in degree two. Indeed all maps Y→N_m factor through old projectives for m≥3 by Ye=Ω M and the direct map test. The required maps from N₂ do so for m≥4. As above all cycles of the original pd-one ray are preserved, with no projective correction.

## Simultaneous preservation of the old omitted simple

For comparison, for an arbitrary finite right H-module V the condition that every Tor_i^H(V,L), including degree zero, vanish is equivalent to the absence of P_M throughout its minimal H-projective resolution. This is seen by tensoring that minimal resolution with the split left simple L, where all differentials become zero. Thus all its terms are the old Q=F(S-projectives). Restricting to e gives a minimal S-projective resolution of X=Ve. The natural identity F(P)=D Hom_S(P,G) on the old projectives then says precisely

    V=D Hom_S(X,G),       Ext_S^{>0}(X,M)=0.

Conversely these two conditions give the required right H-projective resolution and all the Tor vanishings. They also give Ext_H^{>0}(V,H)=0 by dualizing the same resolution; hence the primal coherent ray is preserved as above. If every mark satisfies this Tor test then the old omitted simple is preserved on the dual of the ray as well, because its new components are V⊗_H T_• for the left projective resolution of L.

Such a family could have finite left regular dimension only if for at least one of its corresponding X the groups Ext_S^i(M,X) are nonzero in arbitrarily high degrees. To prove this, suppose the contrary. For each such V, Ω_H^a V=F(Ω_S^a X) for a≥2. Consequently Hom in the singularity category of H from V to I[−m] vanishes for m sufficiently large, by the syzygy colimit and symmetric stable Serre duality applied to X,Ω^m M. All the projectives in the first two steps for V are fixed naturally by ν_H. If every B-injective had finite projective dimension, the same two-term argument as in (1) would put Ω_H²V in the extension-and-summand closure of nonnegative shifts of the marks in the singularity category; the old row also puts I there. This subcategory is then closed under [−1], yet every generator and its nonnegative shifts has zero Hom into I[−m] for large m. The identity of I[−m] gives a contradiction exactly as in the [finite-id argument](2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md). In particular maintaining the same omitted simple requires genuine directional asymmetry in Ext over the symmetric donor: one needs Ext_S^{>0}(X,M)=0 and unbounded support of Ext_S^i(M,X) for some mark.

All calculations use the original rational donor and natural maps of the exact sequences. No finite-depth QPA tests or data/ outputs were used.
