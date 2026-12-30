# A new source gives an ordinary primitive entrance to the cyclotomic sequence

Date: 2026-12-02T13:51:00+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Constructing agent: direct_entrance. Let Γ be the three-vertex algebra with diagonal algebra B, coefficient arrow 0→1 with bimodule L, identity arrows 1→2 and 0→2, and composite (0→1→2)=0. Its modules have the form (X₀,X₁,X₂;FX₀→X₁→X₂, X₀→X₂). Use the marks K(Q)=(Q,FQ,Q;id,0,id) and J(Q)=(Q,Q,Q;0,id,id) from the separate three-vertex transfer proof. Write S_i(V) for the representation supported at vertex i. The algebra Γ has finite global dimension: successively remove the first coefficient vertex in this triangular algebra, whose diagonal blocks all have finite global dimension. Use a strictly larger finite period than the global dimension and than the finite ranges of the relevant transfer triangles in the ordinary periodic complex host.

For any chosen B-module V, in particular V=V₁ the first nontrivial cubic orbit, let D=S₁(V). Form the finite triangular algebra Γ⁺ by adjoining one source e over the field, with outgoing coefficient module D. As a matrix algebra its diagonal is k,Γ and its lower-left entry is D. It also has finite global dimension by the same triangular argument. Write j for inflation of an old Γ-module. Then the new projective fits
```
0 → jD → P_e → S_e → 0,
```
and the new injective is the simple S_e. In the ordinary periodic projective-complex host over Γ⁺ mark P_e in phase zero, the old J,K (and any old additional marks used for the transfer), and the projective disks. The old module jD is the exact specified input.

In the derived orbit the new primitive right injective has target τP_e=νP_e[−1]=S_e[−1]. For each h=1,…,N−1 all stable maps from any sheaf mark to S_e[−h] vanish, since S_e is injective and the other sheet degrees cannot be zero. Thus N−1 zero right approximations move the target to S_e. All old marks have Hom zero to S_e by their support. The phase-zero right approximation is P_e→S_e, with fibre jD. For every inflated old complex jY one has RHom(P_e,jY)=0 in all degrees (evaluation at e). The embedding j is fully faithful on derived categories: old vertex induction, identically inflation since e is a source, sends projectives to projectives. It commutes with the periodic shift. Hence every subsequent proper old right approximation remains proper with the additional mark P_e, including when Y is shifted. Under the ordinary marking criterion the corresponding actual primitive right injective has infinite projective dimension as soon as the transfer from D has infinite projective dimension. Old disks individually have finite injective/projective resolutions over the periodic host, by the global dimension of the diagonal. The ordinary high syzygies and the relative triangles agree up to projectives; finiteness of their primitive dimensions follows the usual marking criterion, not any claim that the periodic host is self-injective.

There is also a description of the new inverse primitive. The left adjoint projection to the old subcategory sends ν⁻¹P_e to ν_Γ⁻¹D, since RHom(ν⁻¹P_e,jX)=D RHom(jX,P_e)=D RHom_Γ(X,D). For any object Z its e-component gives the triangle P_e⊗Z_e→Z→j j^*Z. One obtains (ν⁻¹P_e)_e=RHom(S_e,P_e) by Serre duality and the injectivity of S_e. Apply Hom(−,P_e) to the displayed exact sequence: this component is fib(k→RHom_Γ(D,D)). If D is a brick with Ext¹_Γ(D,D)=k and higher Ext zero, this is k[−2]. Consequently there is a triangle
```
P_e[−1] → τ⁻¹P_e → jτ_Γ⁻¹D → P_e.
```
All shifts of P_e have a finite left resolution: they are orthogonal in every degree to old targets and have no self extensions, so zero left approximations reach P_e. The triangle is an explicit reduction of the inverse target; it alone does not prove that target has a finite proper resolution.

An old obstruction useful when selecting additional marks is P₁(X)=(0,X,X;B=id). It is right-orthogonal in all degrees to K(Q),J(Q). Vertex-zero adjunction proves this for K(Q). The presentation
```
0 → S₁(FQ) ⊕ S₂(Q) → K(Q) ⊕ P₁(Q) → J(Q) → 0
```
shows it for J(Q): RHom(S₁W,P₁X)=0 from the vertex-one resolution S₂(W)→P₁(W)→S₁(W), and restriction along S₂(Q)→P₁(Q) is an isomorphism on RHom(−,P₁X). Adding P₁(Q) for the three B-projectives as further stable marks resolves P₁(X) by its finite B-projective resolution; maps from J,K vanish. Their Hom to the first transfer target S₁(V) factors through J(Q)→S₁(V); they have no maps to the next object (V,0,V;C=id). Properness for further coefficient kernels must be checked in the full transfer calculation if these extra marks are included.
