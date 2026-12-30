# The sign of a finite layered localization

Date: 2026-11-19T15:41:11+09:00
Agent: /root/endomorphism
Status: proved/agent, not independently audited or owner-checked.

Work over any field with split basic algebras. Use the notation and one-sided projectivity assumptions from [the layered-host construction](2026-11-19-151154-the-single-tor-obstruction-to-localizing-a-layered-host.md). Thus B_i⊂A contain the common vertex algebra, the layers have finite global dimension, A is projective on both sides over each, C_i=[B_i], C=[A], and N_i=C C_i^{-1}−I is nonnegative. The A-bimodule K_i=ker(A⊗_{B_i}A→A) is projective on both sides, with e_uK_i having right-projective multiplicity row u of N_i. The ring epimorphism from the layered host is homological exactly when Π=N₀...N_{l−1}=0. In that case A has finite global dimension. We use E(X,Y) for a matrix restricted to rows X and columns Y, and write E[X]=E(X,X).

## A determinant formula at arbitrary height

Form the ln-by-ln Cartan matrix H of the host, with diagonal blocks C_i, strict upper blocks C, and strict lower blocks zero. Let Δ have block rows (0,...,I,−I,...,0) indexed by adjacent layers, and put M=Δ H Δᵀ. This is a block tridiagonal integer matrix, with diagonal C_i+C_{i+1}−C, (i,i+1)-block C−C_{i+1}, and (i+1,i)-block −C_{i+1}. Then for invertible C one has

    det M = (∏ det C_i) det(I−(−1)^l Π) / det C.

In particular under the homological criterion Π=0 the exact sign is that of ∏det C_i divided by det M. The criterion itself implies C invertible even without invoking projective resolutions.

Indeed, adjoining the last block coordinate row to Δ gives a unimodular matrix T with T^{-1} taking its last block coordinate to the column J of l identity blocks. Principal Jacobi applied to T H Tᵀ gives det M=(∏det C_i) det(Jᵀ H^{-1}J). Write the block rows of H^{-1}J as X_i. Triangular back-substitution gives C_iX_i=I−C∑_{j>i}X_j. Hence I−C∑_{j≥i}X_j=−N_i(I−C∑_{j>i}X_j), and finally C JᵀH^{-1}J=I−(−1)^lΠ. This proves the identity and the invertibility assertion.

## Two ordinary corners read the sign for two layers

Suppose N₀N₁=0 and put U={u: column u of N₀ is nonzero}. Every row u∈U of N₁ is zero, by nonnegativity. Thus e_u A=e_u B₁ as right B₁-modules under the natural inclusion (the relative quotient has zero multiplicities). Since N₀ has columns only in U,

    C₁(U,all)=C(U,all)=(I+N₀[U]) C₀(U,all),
    q := det(I+N₀[U]) = det(I+N₀) = det C / det C₀.

Consequently, for every column set J of size |U|,

    det C₁(U,J)=q det C₀(U,J).

At least one denominator is nonzero since C₀ is invertible. In particular det C₁[U]=q det C₀[U]; the ordinary corner formula reads the sign directly whenever det C₀[U]≠0. Two directed layers preserve sign under the tensor criterion, with arbitrary orderings of their vertices and arbitrary nonsemisimple intersection: each layer has all principal determinants one. More generally when both layers have all principal minors positive a homological localization preserves their positive sign. A pair of sign-coherent row minors at this U already suffices.

There is a disjoint column calculation. Let L_i=C_i^{-1}C−I. Its entry (u,v) is the multiplicity of the left projective A e_u in K_i e_v, by the opposite version of the earlier proof; thus L_i≥0. The conjugacy N_i=C L_i C^{-1} gives L₀L₁=0. Set V={v: row v of L₁ is nonzero}. All corresponding columns of L₀ vanish, so A e_v=B₀ e_v. The column counterpart is

    C₀(all,V)=C(all,V)=C₁(all,V)(I+L₁[V]),
    det(I+L₁[V])=det C / det C₁.

Neither formula presupposes a semisimple B₀∩B₁.

## Zero rectangles forced by a sign change

If det C and det C_i have opposite signs, K_i has at least two distinct indecomposable right-projective types and at least two distinct left-projective types. Otherwise N_i has at most one nonzero column and det(I+N_i)=1+(N_i)_{uu}>0 (or one for the zero matrix). The same proof on L_i counts left types.

If both layer determinants are positive and a two-layer homological target has determinant negative, U and V above therefore have at least two elements each, and

    e_U A e_V=0.

Indeed e_u A is a right summand of K₀ for u∈U and A e_v a left summand of K₁ for v∈V. Their tensor e_u A e_v must vanish under the criterion. The sets are disjoint since e_u A e_u contains the unit at u. Thus no rank≤3 target can give this sign change with two layers (no connectedness assumption). At rank four U,V partition the vertices, so the target is triangular, with diagonal e_U A e_U and e_V A e_V. Each has finite global dimension if A does: the corresponding module inclusions are fully faithful on derived modules, as directly follows by resolving projectives supported on the closed side, using right modules on one side and left modules on the other. Their determinants multiply to the target's, so one is a strictly smaller counterexample.

At any height, a negative target with all positive layer determinants needs a row of C with at least two zeros. Otherwise e_u A e_{V_i}≠0 at every vertex u for every left-support set V_i of K_i, since |V_i|≥2. Hence e_u K_i≠0 for every i,u. Each N_i then has no zero row, and their nonnegative product cannot vanish. The transpose statement also requires a column with at least two zeros. A strongly connected rank≤3 target has at most one zero per row: in rank at least two every vertex has a nonloop arrow to a different vertex, in addition to its diagonal. Such a target is therefore excluded for any number of layers.

## Both selected principal minors can be negative in a finite example

Let R be any finite-global-dimension algebra of positive determinant and U any nonempty vertex set. Put P=e_U R as a right module. Take the ordinary algebra

    A = [[k, k t, tP], [0, k, P], [0, 0, R]],

where the only nontrivial upper-block composition identifies t⊗P with tP. Label the new vertices a,b in that order. The two subalgebras are

    B₀ = k(a→b) × R,       B₁ = k_a × [[k_b,P],[0,R]].

Their intersection is k_a×k_b×R, while W=A/(B₀+B₁)=tP≠0. All three algebras have finite global dimension by triangular gluing and determinants det R. They satisfy the bilateral projectivity requirements. The omitted part at layer zero is the (k(a→b),R)-bimodule k(a→b)e_b⊗P, projective on each side. The omitted part at layer one is concentrated in the a row as a left k_a-module and is isomorphic on the right to the entire b-projective (its t and tP components). Both omitted parts give direct-sum decompositions on restriction to their layers. Thus N₀ has only a,b rows, each with one entry in each column from U; the only nonzero entry of N₁ is (a,b). Their product is zero. The sign calculation uses exactly the prescribed U on the first pair of minors; both equal det C_R[U].

For an explicit choice take the 36-dimensional global-dimension-three quasi-hereditary R of the November 19 deleted-vertices note [on simultaneous deletion](2026-11-19-130307-simultaneous-deletion-and-two-negative-corners.md). Its vertices are i,j,u,v,a', and on U={j,u,v} the Cartan block is [[3,1,1],[1,2,5],[1,1,2]], of determinant −1. For clarity, R is the one-added-vertex split external extension host of Γ=D×K: D is the two-cycle p:i→j,q:j→i with pq=0, K the four-arrow Kronecker u→v, M the thin right K-module with first arrow identity and others zero, X=D e_i⊕D_k M, Y=e_i D⊕M. The old split-extension corner is Γ⋉(X⊗Y); add the vertex a' by the factor-through-a' multiplication X⊗Y. The simultaneous-deletion note supplies global dimension and all Hom calculations. Hence the example has a nonsemisimple intersection and a nonzero relative W, two negative principal minors in the formula, and a homological localization of positive determinant. The negative signs cancel even though each truncated corner individually has determinant −1. None of these results rules out a negative target when the two corner signs differ or at higher height outside the stated support restrictions.
