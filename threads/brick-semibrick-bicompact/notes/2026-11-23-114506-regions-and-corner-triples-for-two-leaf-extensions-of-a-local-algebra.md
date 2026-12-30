# Regions and corner triples for two-leaf extensions of a local algebra

Date: 2026-11-23T11:45:06+09:00
Agent: Claude Fable 5.2
Status: proved/agent, without independent audit or owner check, for Propositions 1–3 and Theorems 4–5. The statements in the last two sections are computational observations with the scope recorded in the [result record](../../../results/brick-semibrick-bicompact/rank-three-open-orbit-probe.md).

Work over an algebraically closed field k of any characteristic. Let S=k⊕N be a split local finite-dimensional algebra with radical N, and let H₁,H₂ be finite-dimensional S-modules of dimensions h₁,h₂≥1. Let B=B(S;H₁,H₂) be the basic algebra on three labels i,j,e given by its indecomposable projectives:

    End(P_e)=S,  End(P_i)=End(P_j)=k,  Hom(P_e,P_i)=H₁,  Hom(P_e,P_j)=H₂,

with all other Hom spaces between distinct projectives zero. Equivalently B is obtained from S by two one-point extensions or coextensions. The spoke pairs treated in the [rank-three table](../LEDGER.md) with scalar leaves and no maps between leaves are orthants of this form.

Write a weight as g=(x,m₁,m₂) for the class m₁[P_i]+m₂[P_j]−x[P_e], and O for the orthant x,m₁,m₂≥0. A presentation of weight g is the same as a pair of linear maps F_r:k^{m_r}→H_r⊗V, V=kˣ, and for two such presentations

    Hom(f,f′[1]) = coker( S⊗Hom(V′,V) ⊕ ⊕_r Hom(k^{m′_r},k^{m_r}) → ⊕_r Hom(k^{m′_r},H_r⊗V) ),   (γ,a) ↦ (γF′_r − F_r a_r)_r.

Write e(f,f′) for its dimension, and e(g,g′) for the value at general presentations.

## The single nontrivial orthant

**Proposition 1.** B is E-finite exactly when every integral point of O is the class of a rigid presentation, and B is brick-finite exactly when O contains finitely many indecomposable two-term presilting complexes.

*Proof.* If the coefficient of [P_e] is nonnegative, the two terms of a presentation admit no nonzero map, and that half-space consists of four silting cones. If the coefficient of [P_e] is negative and those of [P_i],[P_j] are nonpositive, the positive term is zero. If exactly one of them is positive, say that of [P_j], a presentation is the sum of a map P_eˣ→P_j^b and copies of P_i[1]; since Hom(P_i,P_j)=Hom(P_i,P_e)=0 these are compatible, so this orthant is the join of the ray −[P_i] with the face m₁=0 of O. ∎

## Objects with one copy of the source

For subspaces U=(U₁,U₂), U_r⊆H_r of dimensions m_r, let f_U be the presentation with V=k and F_r an isomorphism onto U_r. The second summand of the map above has image ⊕_r Hom(k^{m′_r},U_r). Hence

    e(f_U,f_{U′}) = dim coker( ev: S → ⊕_r Hom(U′_r, H_r/U_r) ),   ev(γ)=(u ↦ γu+U_r)_r.        (1)

Suppose from now on that every weight (1,m₁,m₂) is covered. By the [one-leaf Grassmannian test](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md) each H_r is uniserial. Fix bases e₁,…,e_{h_r} of H_r with N^cH_r=span(e_{c+1},…,e_{h_r}); N then acts by strictly lower triangular matrices. Put T_m=span(e₁,…,e_m). A *cell* is a position (ρ,c) with ρ>c in one of the two blocks. For a set X of cells let rel(X) be the dimension of the space of linear relations satisfied on N by the matrix entries at the cells of X. It is monotone in X. Put B_m={(ρ,c): c≤m<ρ} in a block of size h; it is empty for m=0 and m=h.

**Proposition 2.** Let Ω_m be the set of pairs U with U_r⊕N^{m_r}H_r=H_r. Then 1+N acts transitively on Ω_m for every m, and for U∈Ω_m, U′∈Ω_{m′}

    e(f_U,f_{U′}) = Σ_r m′_r(h_r−m_r) − rank( S → ⊕_r Hom(T_{m′_r}, H_r/T_{m_r}) ).        (2)

In particular (1,m₁,m₂) is covered if and only if rel(B_{m₁}⊔B_{m₂})=0.

*Proof.* The unit group of S has an open orbit on Gr(m₁,H₁)×Gr(m₂,H₂), and scalars act trivially. Ω_m is an open affine cell stable under 1+N. An orbit of a unipotent group on an affine variety is closed, so the open orbit, which meets Ω_m, is all of Ω_m. Write U=gT_m, U′=g′T_{m′} with g,g′∈1+N. Conjugating by g and g′ identifies Hom(U′_r,H_r/U_r) with Hom(T_{m′_r},H_r/T_{m_r}) and carries ev_{U,U′}(γ) to ev_{T_m,T_{m′}}(g⁻¹γg′). Since γ↦g⁻¹γg′ is bijective on S the ranks agree, and (1) gives (2). In matrix terms Hom(T_{m′},H/T_m) has the entries (ρ,c) with ρ>m, c≤m′. An element λ+ν of S contributes ν at the cells and λ at the diagonal entries, which occur only when m′>m. For m′=m the target is exactly B_{m₁}⊔B_{m₂}, giving the last assertion in one direction; conversely rel=0 makes e(f_{T_m},f_{T_m})=0. ∎

Fix a=(a₁,a₂) with 0≤a_r<h_r. The four *corner objects* C_{ε₁ε₂}, ε_r∈{0,1}, are the general presentations of weights c_{ε}=(1,a₁+ε₁,a₂+ε₂). Put

    R_r = B_{a_r}∪B_{a_r+1},   D_r = B_{a_r}∩B_{a_r+1}.

**Proposition 3.** Write e(ε,ε′)=dim Hom(C_ε,C_{ε′}[1]). Then

    e(00,11) = 1 + rel(R₁⊔R₂),
    e(00,10) = rel(R₁⊔B_{a₂}),      e(00,01) = rel(B_{a₁}⊔R₂),
    e(10,11) = rel(B_{a₁+1}⊔R₂),    e(01,11) = rel(R₁⊔B_{a₂+1}),
    e(10,01) = rel(D₁⊔R₂),          e(01,10) = rel(R₁⊔D₂),
    e(10,00) = e(01,00) = e(11,10) = e(11,01) = e(11,00) = 0.

Moreover e(00,10), e(01,11) and e(01,10) are at most min(a₁,h₁−1−a₁), and e(00,01), e(10,11) and e(10,01) are at most min(a₂,h₂−1−a₂).

*Proof.* Apply (2). The rectangle for a block is B_{a_r}, B_{a_r+1}, D_r, or R_r together with one diagonal entry, according as (ε_r,ε′_r) is (0,0), (1,1), (1,0) or (0,1). A diagonal entry adds one to the target, and the scalars add one to the rank as soon as one diagonal entry is present. The five vanishing values have rectangles inside some B_{m₁}⊔B_{m₂}. For the bound on e(00,10): a relation on R₁⊔B_{a₂} vanishing at the a₁ cells (a₁+1,c), c≤a₁, is supported in B_{a₁+1}⊔B_{a₂} and is therefore zero; one vanishing at the h₁−1−a₁ cells (ρ,a₁+1), ρ≥a₁+2, is supported in B_{a₁}⊔B_{a₂}. The other bounds are identical. ∎

Thus Ext between corner objects points only from C₀₀ toward C₁₁, and counts the linear relations which tie the entries of N just above and just below the layer a_r+1.

## Regions

**Theorem 4.** Suppose every weight (1,m₁,m₂) is covered. Every indecomposable two-term presilting complex in O other than P_i and P_j has class n₁c₁₀+n₂c₀₁+n₃c₀₀ or n₁c₁₀+n₂c₀₁+n₃c₁₁ with nonnegative integers n₁,n₂,n₃, for some a. Both triples of corner classes are bases of ℤ³.

*Proof.* Let the class be (x,m₁,m₂). If x=0 the complex is P_i or P_j. If m_r>h_rx then F_r has a kernel and P_i or P_j splits off. Otherwise (m₁/x,m₂/x) lies in a unit square [a₁,a₁+1]×[a₂,a₂+1], which is the union of the triangles with vertices (a₁+1,a₂),(a₁,a₂+1) and either a or a+(1,1). The two determinants are ±1. ∎

The total dimension of Ext among each corner triple is at most 2 min(a₁,h₁−1−a₁)+2 min(a₂,h₂−1−a₂)≤h₁+h₂−2, strictly less than the total spoke dimension h₁+h₂ of the original triple (P_i,P_j,P_e[1]).

For three objects call (u,v,w) the dimensions of Ext between the three pairs, each summed over both directions.

**Theorem 5.** Let B be E-finite. Suppose that for every a and for each of the two corner triples the Ext dimensions (u,v,w) are, up to order, at most (1,1,1), or equal to (2,0,0), or equal to (2,1,0) with Ext in only one direction between the two objects of the double pair. Then B is brick-finite. If rel(R₁⊔R₂)=0 for every a, each region consists of the two silting cones spanned by the corner triples.

*Proof.* The corner objects are two-term presilting complexes with classes in O. By the [quiver root theorem](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md), an indecomposable presilting class Σn_kc_k in the cone of a triple has n a positive root of the quiver Q with these Ext dimensions as arrows, and every accumulation direction of such classes satisfies q_Q≤0. In the first case Q is Dynkin or a triangle of single edges; in the second it is a Kronecker quiver and a point. A Dynkin quiver has finitely many roots. In the two affine cases q_Q≤0 holds on the nonnegative cone only along the null root, whose image is a rational ray. That ray lies in the fan by E-finiteness, and the fan is locally finite at nonzero covered rays in rank three by [Claim 3](../CLAIMS.md#3-tau-tilting-finite-jasso-reductions-give-closed-interval-coverage-and-open-nonzero-fan-support). So each such cone contains finitely many indecomposable presilting complexes.

In the third case let X,Y be the double pair with Hom(X,Y[1])=0 and W the third object. By [Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite) there is a rigid extension Z of Y by X with at most one-dimensional Ext to X and from Y, and none in the opposite directions. The triangle X→Z→Y gives dim Hom(Z,W[1])≤dim Hom(X,W[1])+dim Hom(Y,W[1]) and the same for Hom(W,Z[1]), so Ext between Z and W has total dimension at most one. The cone of (X,Y,W) is the union of the cones of (X,Z,W) and (Z,Y,W), both unimodular and both of the first kind. Theorem 4 and Proposition 1 finish the proof. If rel(R₁⊔R₂)=0 all corner Ext groups vanish except Hom(C₀₀,C₁₁[1]), so each triple is silting. ∎

The hypothesis of Theorem 5 is a finite linear-algebra condition on N computed from Proposition 3.

## What the computations show

For 1,160 E-finite members sampled at the six spoke pairs (3,3), (4,2), (4,3), (5,2), (4,4), (5,3), every region has one of eleven shapes. The list does not grow with the spokes: all eleven occur at (3,3), (4,4) and (5,3). In all of them e(00,11)≤3, every other corner Ext dimension is at most one, Ext between C₁₀ and C₀₁ occurs in at most one direction, and a region contains at most nine interior rays, with source multiplicity at most four. Every one of these members satisfies the hypothesis of Theorem 5. Formula (2) agreed with the direct rank computation on 9,387 pairs.

At (5,5), 12 of 1,251 sampled members with all (1,m₁,m₂) covered are fully covered with a closed fan, yet have a corner triple outside the hypothesis of Theorem 5. The seven whose data were printed have Ext dimensions (2,2,0), two compatible objects each with two-dimensional Ext from C₀₀, and a fan of 197 cones. Theorem 5 does not apply to them. So the corner triples are not always tame, but in every sampled case their total Ext dimension is far below h₁+h₂.

In the four sampled members with Ext in both directions between C₁₀ and C₀₁, the weight c₁₀+c₀₁ was not covered.

## A proposed induction

Call an ordered triple of rigid two-term complexes with unimodular classes in one closed sign orthant *one-sided* if Hom(Y_a,Y_b[1])=0 for a<b. The orthant O is the cone of the one-sided triple (P_i,P_j,P_e[1]) of total Ext dimension h₁+h₂. Theorem 4 replaces it by finitely many one-sided triples of total Ext dimension at most h₁+h₂−2, and Theorem 5 treats those of total at most three. The corner triples have nonscalar endomorphism rings and nonzero maps between their members, so they are no longer of the form B(S;H₁,H₂).

The open step is the analogue of Proposition 2 and Theorem 4 for an arbitrary one-sided triple: objects with one copy of the last member, the regions between them, and a strict drop of total Ext dimension on the corner triples. With that step, induction on total Ext dimension would give brick-finiteness of every E-finite algebra of rank three. On 348 covered two-spoke orthants of random triangular algebras with nonscalar leaves and maps between the leaves, of total spoke dimension six to eight, every unit square whose four corners are rays had corner triples of total Ext dimension at most five, always below the spoke total, and no Ext toward C₀₀. Near the boundary of the set of such rays the regions are not unit squares, and that case has no formulation yet.
