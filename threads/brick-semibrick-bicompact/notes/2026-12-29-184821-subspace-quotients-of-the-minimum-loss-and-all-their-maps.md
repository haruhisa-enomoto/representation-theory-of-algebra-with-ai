# A minimum loss at a single elementary step

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

This specializes the coordinating agent's [coinduction construction](2026-12-29-184821-representing-extensions-at-the-stage-of-minimum-loss.md) and uses joint evaluation in the tilted heart.

Use the strict minimum model B⊂F over an algebraically closed field. Let

    A ↪ W ↠ S,       δ:W→Homₖ(U,T),     ker δ=A,

be a sufficiently late elementary step from 2026-12-12-215101. Thus A,S are stages in F, δ is a surjective universal derivation over A, U is the negative input and T the positive one. Use the A-labels and loss on passing to S, equivalently to W. All the A-labels are long as B-labels, and all finite A-modules belong on restriction to the class 𝒦 of the oriented equal-class test by their simple factors.

Suppose N is a negative label minimizing p=|θ| among A-labels of both signs lost at the step, and write r=p(N). The minimum loss theorem 2026-12-16-043341 applied over A gives a sequence of A-labels

    0→N→X→P→0,
          q

with X negative, P positive, both admitting S. Here Hom_A(X,P)=kq, Hom_W(X,P)=0, and ext¹_A(P,N)=1. Write the derivation of q in minimal tensor rank as

    q(wx)−wq(x) = Σᵢ bᵢ δ(w) vᵢ(x),            1≤i≤m.             (1)

Thus m>0, and the bᵢ:T→P and vᵢ:X→U are independent lists of W-maps. Indeed the commutator factors through δ by a W-bimodule map and one uses the usual Hom formula for external tensor products. Put v=(vᵢ):X→Uᵐ, and regard N⊂X.

## The exact sequence

There is an exact sequence over A

    0→N→Uᵐ→K→0,                                                   (2)
        v   d

where K has a W-action in t and d v is q followed by a W-embedding j:P→K. In particular

    K/P ≅ Uᵐ/vX     over W,     p(K)=r−m p(U).

Every nonzero A-submodule of K in t contains P. For every positive A-label Y admitting W, pullback gives an isomorphism

    Hom_W(Y,K)=Hom_A(Y,K) ≅ Ext¹_A(Y,N).

These statements do not require the W-action on K to factor through S.

For the construction, give D=P⊕Uᵐ the W-action

    w(p,(uᵢ)) = (wp+Σᵢ bᵢδ(w)uᵢ, (wuᵢ)).

This is an action by the derivation rule. The map (q,v):X→D is W-linear. Take K to be its cokernel, d(u) the class of (0,−u) and j(p) the class of (p,0). The exactness and embeddings follow by surjectivity of q and injectivity of v. The joint epimorphism of 2026-12-20-050322 in the tilted heart, applied to the independent maps vᵢ, gives Uᵐ/vX∈t. Thus K∈t.

Here are details of the coinduction identification. Put C=Hom_A(W,P), with the W-action by precomposition with right multiplication. Identify it by

    (p,(uᵢ)) ↦ [w↦wp+Σᵢ bᵢδ(w)uᵢ]

with the construction of D using **a full basis** bᵢ of Hom_A(T,P)=Hom_W(T,P). This follows by evaluating at 1 and then using W/A=T⊗DU on the left. The action formula is the derivation rule and the chosen subspace D is W-stable. The adjoint of q is (q,v), with zeros in all added coordinates. Thus C/X contains K with quotient a sum of copies of U, so K is its torsion radical.

For a nonzero A-submodule J⊆K in t, J is W-stable by the source test for t. The inverse image d⁻¹J is in f and has p=r−p(J)<r. It contains a negative A-label Z with at most that weight by a filtration in f. Then Z admits W and its inclusion in Uᵐ is W-linear by the target test for f. The deviations of d on Z lie in J∩P. They are the values, up to sign, of Σ bᵢδ(w)zᵢ. On each nonzero z these span P. Indeed choose a functional λ on U for which some λ(zᵢ) is nonzero. The map Σ λ(zᵢ)bᵢ is a nonzero map of positive labels, hence epic, and δ takes all values t⊗λ for t∈T. This proves P⊆J.

For the Ext formula, injectivity follows from Hom_A(Y,U)=0. Push an extension of Y by N out to X. The resulting extension lifts to S by the extension comparison 2026-12-12-222204 for nested stages A,S, since X and DY embed in F on their respective sides. Give it the resulting W-action. The pushout has an A-map to P equal to q on X and zero on the original middle term. Its adjoint into C extends (q,v), so it gives a W-map on Y into C/X, with image in K by the source sign. On the original middle term the adjoint takes values in the kernel of evaluation at 1. Projecting to Uᵐ and using the minus sign in d gives precisely the pullback assertion, up to sign on the map Y→K.

## Two more inputs

Use the induced module H=f(W⊗_A N) of 2026-12-20-053849 and put a=(b₁,…,bₘ):Tᵐ→P. Then

    H = X ×_P Tᵐ         over A,

with W-map π onto X and A-map z onto Tᵐ such that ker z=N and

    qπ=az,           z(wy)−wz(y)=δ(w)ᵐvπ(y).                     (4)

Here δ(w)ᵐ acts diagonally. Every A-map N→U extends over H to a W-map by induction, since U∈f. Also z identifies ker π with ker a. Write cᵢ=vᵢ|N and c=v|N.

Use the mixed pairing theorem 2026-12-20-050812 over the original base B at the two negative labels N,U. For η∈Ext¹_B(U,N) and l∈Hom_B(N,U), the two products l_*η and l*η vanish simultaneously by cyclicity and trace injectivity. Moreover the subspaces of η killed by l are linearly ordered by inclusion. All hypotheses hold since N and U are B-bricks in 𝒦.

## Every map U→K over the original base

Put D=Σ vᵢX⊂U and V=U/D∈t. The sum defining D is direct by ordinary joint evaluation. Let dᵢ:U→K be the coordinates of d and put G=Hom_W(U,K). Then

    Hom_B(U,K)=Hom_A(U,K)=⟨d₁,…,dₘ⟩ ⊕ G,
    G=Hom_W(V,K).                                                  (5)

The coordinating agent also obtained the second equality in the first line and the assertion that G kills all vᵢX from the matrix calculation for maps from H to K.

Take t:U→K over the original base B. Pull back (2) to a class η in Ext¹_B(U,N). The pushout along cᵢ is zero, since cᵢ extends to Uᵐ. Thus t cᵢ lifts to Uᵐ by cyclicity. Such a lift is A-linear since U∈f, so extends to a W-map ℓ:H→Uᵐ. Hence for some B-map g:Tᵐ→K we have

    dℓ − t vᵢπ = g z.

The map g is W-linear by the source sign. In particular t vᵢπ and thus t vᵢ is A-linear. This implies t is A-linear. Indeed its defect is a left B-map on (A/B)⊗_B U vanishing on the image from vᵢX, and U/vᵢX∈t gives (A/B)⊗_B(U/vᵢX)=0.

Write the defect of t over W as βδ with β:T→K a W-map. This uses End_W U=k and the universality of δ. Comparing the defects in the last display, using (4) and the defect of d, gives the tensor identity

    Σ j b_s ⊗ ℓ_s − β ⊗ vᵢπ = Σ g_s ⊗ v_sπ.

Since the b_s are independent, every ℓ_s vanishes on ker π. Thus g kills ker a by the display before the tensor identity, so g=ρa for an A-map ρ:P→K. This ρ is a scalar multiple of j by the Ext formula at P. Hence β is in the span of the j b_s. The defects of the d_s are exactly these independent coefficients against δ, proving the first decomposition of (5).

When t is W-linear write ρ=λ j. The tensor identity now gives ℓ=λ vπ, whence t vᵢπ=0 by d v=j q and (4). This proves the assertion on G. Every nonzero member of G has image in t containing P, since V belongs to t.

In particular

    G ≅ {η∈Ext¹_B(U,N) : (cᵢ)_*η=0 for all i},                   (6)

by the boundary sequence for (2), using End_B U=k. The radical of End_B K has dimension m dim G and consists of all W-linear maps acting trivially on P. In fact End_B K=End_W K by the source sign. It is local by the assertion on submodules in t, and the kernel of its map to End P=k is its radical. For an endomorphism in this kernel, composition with d is W-linear since the deviations of d lie in P. Conversely any row in Gᵐ kills vX by (5), so descends to K and gives an endomorphism in this kernel.

## Projections and families of indecomposables

Write C=⟨v₁,…,vₘ⟩. For a nonzero subspace Λ⊆C choose a basis l₁,…,l_s, write l:X→Uˢ for the column, and put

    Q_Λ=Uˢ/lN,            R_Λ=Uˢ/lX.

These are in t by the same joint epimorphism as above, and R_Λ admits W via this quotient. The module Q_Λ has a distinguished submodule P=lX/lN using q. Every nonzero B-submodule of Q_Λ in t contains P and Hom_B(P,Q_Λ)=k. In particular Q_Λ is indecomposable.

To see this, the scalar matrix giving l from v induces a map Π_Λ:K→Q_Λ over A from the two presentations with kernel N, inducing the identity on N. This maps P isomorphically to P by d v=j q. Since p(Q_Λ)=r−s p(U)<r every positive A-sublabel Y of Q_Λ admits W. Its inclusion lifts to K by the Ext formula and Hom_A(Y,U)=0, using the two presentations. Thus its image contains P. Any nonzero B-submodule in t is A-stable and contains such a label. For Hom_B(P,Q_Λ)=Hom_A(P,Q_Λ) use the injection into Ext¹_A(P,N), or the submodule assertion. Indecomposability follows by quotient closure of t.

For two nonzero subspaces Λ and Λ' the following are equivalent.

* There is a map Q_Λ→Q_Λ' nonzero on P.
* Λ'⊆Λ.

All maps are A-linear by the source sign. The backward direction uses the scalar matrix of the inclusion on the lists of basis maps. For the forward direction write the restriction to P as a scalar c. The map induces a W-map h:R_Λ→R_Λ' by the source sign. Let ω_Λ be the W-extension of R_Λ by X given by l. Then Q_Λ is the A-pushout of ω_Λ by q. Hence the W-extension

    ξ=cω_Λ−h*ω_Λ'

has pushout along q split over A. Equivalently its middle term has an A-map to P restricting to q on X. Factoring the commutator of this A-map through δ as in (1), and extending the bᵢ to a basis, shows that each vᵢ extends to the middle term as a W-map. Thus u_*ξ=0 for all u∈C. For u∈Λ' one has u_*ω_Λ'=0, whereas u_*ω_Λ=0 precisely when u extends along l to Uˢ by a W-map to U, i.e. u∈Λ by End_W U=k. This proves c=0 unless Λ'⊆Λ.

Consequently at each fixed s with 0<s<m the modules Q_Λ for s-planes Λ are pairwise nonisomorphic indecomposables of one composition vector. Every cross map kills P, but every nonzero cross map has image containing P. The following determines all such maps for a general target.

## Every map U→Q_Λ lifts to K

Write p:Uˢ→Q_Λ for the quotient and denote the scalar matrix sending v to l by L. For every nonzero Λ the square

    Uᵐ  --d--> K
    L |        | Π_Λ
    Uˢ  --p--> Q_Λ

is a pullback over A. Both rows are onto and the induced map on kernels is the identity of N.

Let t:U→Q_Λ be any B-map and η its boundary in Ext¹_B(U,N). Fix a nonzero u∈Λ. The pushout of η by u|N is zero, since u|N extends along l|N to Uˢ. Thus t u|N lifts to a B-map N→Uˢ by cyclicity, and this lift is A-linear by the target sign. Extend it over H to a W-map ℓ:H→Uˢ. Then

    pℓ − t uπ = g z

for a B-map g:Tᵐ→Q_Λ, necessarily A-linear by the source sign. Each component of g lifts uniquely to K. Indeed its class in Ext¹_A(T,N) comes from a map T→K by (2), and Hom_A(T,U)=0. Denote this lift by g' and note it is W-linear by the source sign.

On J=ker π the pair (g'z,ℓ) gives a map J→Uᵐ by the pullback square. It is A-linear, so W-linear by the target sign. Its composite with d is W-linear too since z restricts on J to a W-map. But the deviations of d have zero common kernel, as in the calculation for (2). Therefore the map from J is zero. We conclude that ℓ factors through π by a W-map X→Uˢ, and g factors through a by a map P→Q_Λ, necessarily a scalar times the inclusion.

It follows first that t u is A-linear, and second that the projection of t u to R_Λ is W-linear. Indeed Uˢ→R_Λ is W-linear and g dies under projection. Since U/uX∈t the same defect argument as for (5) implies that t is A-linear and its projection to R_Λ is W-linear. For the latter assertion use (W/A)⊗_A(U/uX)=0.

Pull back ω_Λ along this W-map U→R_Λ. Its pushout along q splits over A by the lift t to Q_Λ, so each vᵢ kills the pullback class by pushout over W as in the subspace comparison above. Over B this pullback is the pushout of η by N→X, by the natural square of the two presentations. Thus (cᵢ)_*η=0 for every i. Applying the boundary for (2), take a B-map t':U→K with this boundary. The difference t−Π_Λ t' lifts to a scalar column U→Uˢ by End_B U=k, and hence lifts through K as well. This proves the assertion for every Λ.

In particular (5) gives

    Hom_B(U,Q_Λ) = p Hom_B(U,Uˢ) ⊕ Π_Λ G.

The second projection on G is injective because the map from G to Ext¹_B(U,N) is injective. For a line Λ=k u the calculation also proves

    ker[(u|N)_*: Ext¹_B(U,N)→Ext¹_B(U,U)] = G

under (6). Hence the mixed pairing of 2026-12-20-050812 restricted to the span of the cᵢ and the quotient Ext¹_B(U,N)/G has independent entries. Indeed every nonzero element of that span has zero kernel on the quotient, and the cited relation-tensor argument applies on these subspaces by taking a complement of G.

## Dimensions and the common quotient

For any nonzero Λ and Λ' with dim Λ=s,

    hom_B(Q_Λ,Q_Λ') = s dim G + 1_{Λ'⊆Λ}.                         (7)

The s dim G term consists of precisely the maps killing P. All of them factor through the fixed quotient Vˢ of Q_Λ, then through K by a row in Gˢ, then through Π_Λ'. In particular **m≥2 forces G≠0**, and every W-map U→K then vanishes on the m independent copies of X in U.

Indeed let a map Q_Λ→Q_Λ' kill P and precompose with Uˢ→Q_Λ. Each component is the sum of a projected map in G and a scalar column as just proved. The projected maps in G already kill D, so the scalar matrix must send lX into l'N. If this scalar matrix is nonzero, some component is a nonzero combination of lᵢ, hence monic on X. But |l'N|=|N|<|X|, a contradiction. Conversely every row from G descends by (5). This proves (7). When m≥2 take two distinct lines. There is a nonzero map between the corresponding Q by the equal-class test, proving G≠0. This proof uses minimum loss only at the current elementary step.

The dual statements apply to minima of positive sign by interchanging the roles on the opposite side.

## All maps from modules generated modulo t

For a finite W-module Y let D_Y⊆Y be the sum of the images of all W-maps U→Y. If Y/D_Y∈t then

    Hom_B(Y,K) → Hom_B(Y,Q_Λ)

is onto for **every** nonzero Λ, where B is the original base. Equivalently the kernels on Ext¹_B(Y,N) of pushout along u|N, as u ranges over the nonzero vectors in C, all agree. This applies to every W-module in t and to every module over any sufficiently late fixed genuine stage containing S. In both these cases the Hom map is an isomorphism, since Hom_B(Y,U)=0.

When Y belongs to t the proof is short. For t:Y→Q_Λ the map t is A-linear and its projection to R_Λ is W-linear by the source sign. Pull back ω_Λ as before. Its pushout by q splits over A and the rest of the argument for U works without change. In particular K is the torsion radical of Hom_A(W,Q_Λ), since both W-modules in t represent the same functor there. If Λ is proper and nonzero, Q_Λ admits no W-action. Otherwise its identity would lift to K, splitting Π_Λ over B, impossible by indecomposability of K and the kernel U^(m−s) being nonzero.

For general Y replace t:U→Q_Λ by t:Y→Q_Λ, and u by γu:X→Y in the lifting argument, where γ:U→Y is any W-map. The boundary η∈Ext¹_B(Y,N) is killed by pushout along γu|N. This suffices to infer the reverse pullback vanishing by cyclicity, using injectivity of the infinitesimal trace only for N, independently of any brick hypothesis on Y. Thus t γu is A-linear and its projection to R_Λ is W-linear for every γ. Now Y/(Σ γuX) lies in t, since D_Y/(Σ γuX) is generated by U/uX∈t. The two defect tests again show that t is A-linear and its projection to R_Λ is W-linear. The argument with ω_Λ therefore applies.

For modules over a sufficiently late fixed genuine stage, the condition on D_Y follows from the uniform generation of 2026-12-20-055810. To check the use of W-maps there, every original-base map U→Y is W-linear at that threshold. Its defect has image generated on the left by W/B, a fixed module in t. This module has zero Hom into every sufficiently late stage simple, by their lengths and signs, and hence into Y. The same simple test gives Hom_B(Y,U)=0. The assertion about kernels follows from the Hom surjections for the lines Λ=k u, by the corresponding boundaries.
