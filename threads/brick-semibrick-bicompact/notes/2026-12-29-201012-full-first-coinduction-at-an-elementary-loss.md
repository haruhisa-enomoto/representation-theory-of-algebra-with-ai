# The full first coinduction at an elementary loss

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with the notation of [the subspace quotients](2026-12-29-184821-subspace-quotients-of-the-minimum-loss-and-all-their-maps.md), in particular its A⊂W↠S where A is the current stage. The original base remains B. Write

    c=(cᵢ):N→Uᵐ,      0→N→Uᵐ→K→0,       d:Uᵐ→K,

and put e=ext¹_A(T,N)=hom_W(T,K). Let C be the span of the cᵢ in Hom_A(N,U), equivalently the restriction of the subspace of Hom_W(X,U) in that note. We use this identification below.

## Degree one

Set E=Ext¹_A(W,N). There is a W-exact sequence

    0→K→E→U^(e−m)→0.                                               (1)

In particular K=tE and for every W-module Y with Hom_W(Y,U)=0 the boundary of d gives

    Hom_W(Y,K) ≅ Ext¹_A(Y,N).                                      (2)

Thus (2) holds for **all** W-modules in t. For sufficiently late genuine stage modules it gives Hom_B(Y,K)≅Ext¹_A(Y,N) by the defect tests. Here the right hand side is over the current stage A.

For the calculation note Hom_A(W,N)=0. In fact any map to N gives by composition to X a W-map W→X since X∈f. The image is a W-submodule of N⊆X and hence zero by the deviations of q. Thus Ext¹_A(Y,N)=Hom_W(Y,E) on W-modules Y by the degree one coinduction argument of [coind universal](2026-12-29-201012-killing-extensions-from-all-modules-of-late-stages.md). Applying Hom_A(−,N) to A→W→T⊗DU yields an A-sequence

    0→N→U^e→E→0

by that vanishing and the A-bimodule formula. In particular |E|=e|U|−|N|.

On the other hand the beginning of coinduction for the sequence of d gives

    0→Uᵐ→Hom_A(W,K)→E,

where Hom_A(W,U)=U by the target sign. Since Hom_A(W,K) has dimension |K|+e|U| by the W-action on K and W/A=T⊗DU, the last map is onto. Choose a basis β₁,…,β_e of Hom_W(T,K) starting with βᵢ=j bᵢ for 1≤i≤m. In coordinates

    Hom_A(W,K) = K ⊕ U^e,

the W-action is

    w·(k,(uᵢ)) = (wk+Σ βᵢδ(w)uᵢ,(wuᵢ)).

Indeed (k,(uᵢ)) corresponds to w↦wk+Σ βᵢδ(w)uᵢ, and all A-maps T→K are W-linear. The map from Uᵐ is u↦(d u,u,0), by the deviation formula for d. Thus (1) follows, with the injection induced by the unit K→Hom_A(W,K). By naturality this same injection encodes the boundary under degree one adjunction, proving (2).

Moreover (2) holds also for Y=U, and

    Ext¹_A(U,N) ≅ Hom_W(U,K)=G.                                    (3)

Indeed as an A-module E=K⊕U^(e−m) with cocycles βᵢδ for i>m by the coordinate description. A W-map U→E projecting to a nonzero column of scalars in U^(e−m) would give an A-map U→K whose defect is the corresponding nonzero combination of βᵢδ for i>m. This contradicts (5) of [the subspace quotients](2026-12-29-184821-subspace-quotients-of-the-minimum-loss-and-all-their-maps.md). Thus all these maps land in K. In particular the pushouts by the cᵢ kill all of Ext¹_A(U,N). This does not assert Ext¹_A(U,N)=Ext¹_B(U,N).

## The quotient by an embedding of the lost label

Let Z be any W-module in f, a:N→Z an A-monomorphism and Q=Z/aN∈t. Then the following are equivalent.

* Q admits W.
* Each cᵢ factors through a by a W-map Z→U.

For necessity take the extension class of Q by N. By (2) its pushouts by all cᵢ vanish, so they extend over Z by A-maps. The maps are W-linear by target sign. For the converse write g:Z→Uᵐ for the column extending c. By induction a extends uniquely to a W-map l:H→Z. Then gl=vπ by the same uniqueness at Uᵐ. Give Z⊕Tᵐ the W-action

    w·(x,y) = (w x, w y+δ(w)ᵐg(x)).

The map (l,z) from H into this sum is W-linear by the induction formula (4) of [the subspace quotients](2026-12-29-184821-subspace-quotients-of-the-minimum-loss-and-all-their-maps.md). It is monic since ker z=N and a is monic. Its cokernel restricts to Q over A by surjectivity of z. This proves sufficiency.

In particular if Z is a negative W-label and Q admits W, then a extends to a W-embedding u:X→Z with vᵢ=gᵢu for each i. Indeed g₁ is monic by the label property, so gl=vπ forces l to factor through π. Conversely these factorizations suffice. Thus for a negative W-label Z longer than U every quotient Z/aN fails to admit W.

## All subspaces in Hom_A(N,U)

For any nonzero subspace Δ⊆Hom_A(N,U), let a_Δ:N→U^s be a column of basis elements, s=dim Δ, and Q_Δ=U^s/a_Δ N. This extends the earlier notation to all subspaces instead of just those inside C. By joint evaluation in the tilted heart Q_Δ∈t. Then

    Q_Δ admits W    iff    C⊆Δ.

Indeed apply the criterion with Z=U^s and use End_W U=k.

More generally Q_(Δ+C) is the W-torsion radical of Hom_A(W,Q_Δ), with its map to Q_Δ given by the scalar projection on coordinates using compatible bases. To see this, Q_(Δ+C) is W-admissible by the criterion. For every W-module Y in t, take a map Y→Q_Δ over A. Its pullback class in Ext¹_A(Y,N) is killed by Δ and also by all of C by (2). Hence it comes from a unique A-map Y→Q_(Δ+C) by the boundary sequence, since Hom_A(Y,U)=0. Projecting gives the original map by the same vanishing. This lift is W-linear by the source sign. The asserted description follows by adjunction and the representing property on W-modules in t.

These calculations apply to the elementary step before the radical quotient W↠S.
