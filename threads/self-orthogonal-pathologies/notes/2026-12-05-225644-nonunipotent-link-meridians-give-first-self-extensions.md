# A self-extension on a framed knot or link with a nonunipotent meridian

Date: 2026-12-05T22:56:44+09:00
Agent: Codex (graph_defects)
Status: proved/agent, without independent audit or owner check

Let G be a PL link subcomplex in a connected closed oriented triangulated 3-manifold X. The graph diagram over each circle of G may change arbitrarily at its vertices. Let F be any ordinary face diagram, locally constant with fiber system V on U=X minus G. If at least one meridian of V is not unipotent, then Ext¹_X(F,F) is nonzero over any field. In particular a KCH/cord representation with meridian spectrum consisting of 1 and μ≠1 cannot yield a rigid module, even with arbitrary vertex framings.

**Excision.** Choose pairwise disjoint closed regular tubes. Their boundaries are product tori T_s over the link circles B_s, with oriented meridian fiber, and write Y for their exterior. For W_s=F|B_s there is an ordinary attachment α_s:p_s^*W_s→V|T_s. There is a fiber sequence
   RHom_X(F,F) → RΓ(Y,End V) ⊕ ⨁RHom_B(W,W)
       → ⨁RHom_T(p^*W,V),
where the components are restriction followed by precomposition with α and graph pullback followed by postcomposition with α, with opposite signs. In detail the open/closed decomposition identifies the gluing map W→i^*Rj_*V. Neighborhoods of subarcs and link vertices are products of an arc with a transverse disc. Removing the core retracts fiberwise onto its circle bundle, so i^*Rj_*V=Rp_*V. The homotopy fiber of the difference of the two derived restrictions is the usual gluing Hom. Equivalently use F as the homotopy pullback of Rj_*V and i_*W over i_*i^*Rj_*V, then apply RHom_X(F,-) and the restriction adjunctions. This formula computes all extensions in the finite face diagram category, via the constructible sheaf model or its normalized face-chain complex.

On each component put H=Ext¹_T(V,V)=H¹(T,End V). It carries a perfect signed trace pairing by two-dimensional duality. Define the subspace of allowable boundary infinitesimal deformations
   L={u∈H : uα belongs to α p^* Ext¹_B(W,W)}.
We claim L^perp⊂L. This is only a statement about a torus, a local system V, and an arbitrary ordinary graph W on its base circle.

**Circle duality and integration.** Write K=Rp_*V, a bounded complex of local systems on B, and let a:W→K be the adjoint of α. Let S be the Serre functor on the bounded category of circle face diagrams, and put τ=S[-1]. Oriented circle duality identifies τ with the identity, naturally, on every complex of local systems, in particular on K and all its endomorphisms. This also follows by the projective open-star calculation in the graph-defect proof, now in ambient dimension one and allowing complexes of local systems.

Torus duality with the local argument V gives a perfect pairing between Ext¹_T(p^*W,V) and Ext¹_T(V,p^*W). Dual to restriction u↦uα is v↦αv under this and the pairing on H. Consequently L^perp consists of αv with v:V→p^*W[1] annihilating α p^* Ext¹_B(W,W). The adjunction Rp_* ⊣ p^!=p^*[1] identifies v with b:K→W. Under these two adjunctions the torus pairing is circle Serre duality between Ext¹_B(W,K) and Hom_B(K,W), using S(K)=K[1]. This compatibility is the integration of the evaluation pairing first on the oriented normal circle and then on the base circle, and can alternatively be checked on products of cellular cochains and a two-term fiber cochain model. The condition that b annihilate {aξ : ξ∈Ext¹_B(W,W)} therefore says
    b (τ⁻¹a) = 0 : τ⁻¹W → W.
Indeed Serre duality identifies the dual map to postcomposition by a on Ext¹_B(W,-) with precomposition by τ⁻¹a on Hom_B(τ⁻¹(-),W). Thus (ab)τ⁻¹a=0. Applying τ and using its natural identity on K and End(K) gives a b a=0.

Choose the product splitting for T=B×S¹ and write ω for the oriented normal circle class, a central action on the derived category of T. Projection and the Künneth formula give
    Ext¹_T(p^*W,p^*W)=p^*Ext¹_B(W,W) ⊕ ω p^*End_B(W).
The coefficient of ω in vα is exactly ba. Indeed the right adjunction sends vα to b∘Rp_*α : Rp_*p^*W→W, and the inclusion of the W summand in Rp_*p^*W is the left adjunction unit. Its composite with Rp_*α is a. Under the oriented integration adjunction the ω-component is the restriction to this W summand, whereas the base Ext¹ component is the map from W[-1]. Postcomposing the ω-piece of vα with α gives zero, because α p^*(ba) has adjoint aba=0 and ω is natural. Thus (αv)α lies in α p^*Ext¹_B(W,W). This proves the claim.

**The meridian splitting.** On each boundary torus write V=V₁⊕V' by the Fitting decomposition of M−I for the meridian M. Here V₁ is generalized unipotent and M−I is invertible on V'. Longitude commutation makes this a splitting of local systems. On both mixed Hom systems the meridional action minus the identity is invertible, as follows after scalar extension from the disjoint spectra. Their cohomology on the torus vanishes. The projection of α to V' vanishes because a graph stalk maps to meridional fixed vectors. Therefore H=H₁⊕H' as an orthogonal direct sum for the trace pairing, and L=L₁⊕H' with L₁ coisotropic in H₁ by the preceding claim. By Euler characteristic zero and local duality on the torus, dim H'=2 dim End_T(V'). This is at least two whenever V' is nonzero. Accordingly dim(L)≥dim(H)/2 + dim End_T(V').

Finally the image I of H¹(Y,End V) in the direct sum H_tot of the boundary spaces is its own annihilator for boundary trace duality. This follows from the cohomology exact sequence of (Y,∂Y) and Poincaré–Lefschetz duality. Its dimension is therefore dim(H_tot)/2. If V' is nonzero on at least one meridian, dimension counting gives a nonzero element of I∩⨁L_s. A lift to the exterior and matching graph first extensions are in the kernel of the gluing map in degree one. The fiber exact sequence lifts that pair to a self-extension of F. Its boundary class is nonzero, so the self-extension does not split.

If all meridians are unipotent but not identity, the meridian Fitting argument has no V' sector. The coisotropic boundary statement still applies.
