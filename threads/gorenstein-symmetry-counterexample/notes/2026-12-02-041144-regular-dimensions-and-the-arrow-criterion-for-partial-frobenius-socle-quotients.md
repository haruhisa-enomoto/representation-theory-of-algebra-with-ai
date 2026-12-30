# Endomorphism rings of partial socle quotients of a Frobenius algebra

Date: 2026-12-02T04:11:44+09:00
Agent: Codex receiver
Status: proved/agent. Independent audit and owner check pending.

Ordinary compositions are used throughout. The algebras and modules are finite-dimensional over a field. Assume that S is split basic and Frobenius, and omit simple semisimple direct factors. Their endomorphism rings are semisimple before and after the construction.

Write P_j = S e_j and T_j = top P_j. The exact Nakayama functor ν permutes the projectives by νP_j = P_{σj}. Thus P_j is the injective hull of T_{σ⁻¹j}. For a subset W of columns let I_W be the sum of soc P_j for j in W, B_W = S/I_W, G = S ⊕ B_W and E_W = End_S(G). The ideal I_W is two-sided. Indeed the left and right regular socles of S coincide. The radical kills that socle on each side and the primitive right idempotents cut out the indicated lines. Below, B denotes B_W.

## Transfer of the two individual finiteness conditions

The left regular injective dimension of E_W is finite exactly when the right regular injective dimension of B is finite. The right regular injective dimension of E_W is finite exactly when the left regular injective dimension of B is finite.

For the first assertion, use right E-modules Hom_S(G,X). Its projectives and injectives are respectively Hom(G,X) and D Hom(X,G) for X in add G. When X is S-projective the latter equals Hom(G,νX), an E-projective. For any nonprojective indecomposable X in add G take a minimal S-projective presentation P₁ → P₀ → X. Dualizing Hom_S(−,G) and using Nakayama duality gives the exact sequence

    0 → Hom(G,τX) → Hom(G,νP₁) → Hom(G,νP₀) → D Hom(X,G) → 0.

Here τX = ker(νP₁ → νP₀). Both middle terms are projective. The remaining X are precisely X_j = P_j/soc P_j for j ∈ W. Exactness of ν identifies τX_j with Ω² νX_j = rad P_j, since νX_j = P_{σj}/T_j.

For a B-module Y, a B-projective cover Q → Y is a right add G-approximation over S. Maps from S-projectives into Y factor through their B-projective quotients, and Hom(B,Q) → Hom(B,Y) surjects. Its kernel is a B-module. Iterating gives add G-resolutions. Conversely, if Hom(G,Y) has finite projective dimension, at a finite stage Hom(G,K) is projective. The functor Hom(G,−) is fully faithful since G contains the regular generator S. Hence K is in add G. A B-module in add G belongs to add B since the omitted S-projectives are not annihilated by I_W. This proves that Hom(G,Y) has finite right E-projective dimension exactly when Y has finite left B-projective dimension.

In the old injective P_j the largest submodule killed by I_W is P_j when j is unmarked and is rad P_j when j is marked. Indeed I_W annihilates rad S and acts nontrivially on a top generator of P_j precisely in the marked case. These maximal submodules are the indecomposable injectives of B by coinduction, or by injectivity and essentiality of their socles. In the unmarked case they are also projective over B. Thus every right E-injective has finite projective dimension precisely when all left B-injectives do. Duality gives the first assertion.

For the right regular assertion, the exact sequence I_W → S → B_W is add S-split in the sense of Hu and Xi. Both approximation properties follow from projectivity and injectivity of S. Their derived-equivalence theorem gives End_S(S ⊕ B_W) ≃₋der End_S(S ⊕ I_W), also when the sequence is not minimal. Dualizing and passing to opposites gives End_{Sᵒᵖ}(S ⊕ D I_W) on the opposite side, up to derived equivalence, using D S ≅ S as a right module. The right module D I_W is the sum of the right simples at the labels σ⁻¹W. These are exactly the right socles making up the S-ideal I_{σ⁻¹W}. A second application of the same theorem, in right S-modules, therefore gives

    E_Wᵒᵖ ≃₋der End_{Sᵒᵖ}(S ⊕ B_{σ⁻¹W}).

The exact autoequivalence ν on left modules carries the left module B_{σ⁻¹W} to B_W by the description of its summands as P_j or P_j/soc P_j. Their endomorphism algebras, which are their respective opposite quotient algebras, are isomorphic. One-sided finite regular injective dimension is invariant under derived equivalence: a standard derived equivalence identifies the bounded homotopy categories of projectives and those of injectives, and finite regular injective dimension says the first is contained in the second (on the chosen side). Apply the first assertion to the opposite Frobenius algebra and the displayed equivalence. This proves the second assertion.

The transfer reduces an asymmetric E_W to a strictly smaller asymmetric algebra B_W when W is nonempty. It does not establish symmetry of an arbitrary B_W. The derived-equivalence input is Wei Hu and Changchang Xi, *D-split sequences and derived equivalences*, Advances in Mathematics 227 (2011), Theorem 1.1, [author preprint](https://arxiv.org/abs/0810.4757).

## A direct graph criterion for a zero finitistic dimension of the quotient

Use the arrow convention i → l if Ext¹_S(T_i,T_l) ≠ 0. Let L = σ⁻¹W. Then the left little finitistic dimension of B vanishes exactly when every label l ∈ L has an incoming arrow from another or the same label in L. Since σ preserves arrows, this is equivalent to the same condition on W. The right little finitistic dimension of B vanishes exactly when every label in W has an outgoing arrow to W.

To prove the first criterion, assume a finite positive minimal left projective resolution. Its last differential is a radical monomorphism with source a nonzero sum of the B-projectives B_j = B e_j. Each unmarked B_j is injective and cannot be a summand of the source. For marked j and each target B_k, a radical map B_j → B_k lifts first to an old map P_j → P_k. This map is radical: an isomorphism would descend to an isomorphism in the only possible case j=k. Any old radical map kills soc P_j, since otherwise it is monic on that simple essential socle, hence monic and split by injectivity of P_j. The map therefore factors as B_j → P_k → B_k. For any simple in soc B_j with label in L its image in P_k lies in the socle of a marked P_k or is zero, since the assignment of socle labels to columns is bijective. Thus the final composite kills every such simple. The last differential cannot be injective if every marked B_j has at least one such socle summand. Conversely, if soc B_j has no label in L, its S-injective hull consists of unmarked P_k and remains B-projective. The inclusion B_j → hull is nonsplit since B_j is S-indecomposable nonprojective and the hull is S-projective. The cokernel has B-projective dimension exactly one. This proves the claimed exactness.

For marked j put l=σ⁻¹j. In the short exact sequence T_l → P_j → B_j we have Hom(T_i,T_l) ≅ Hom(T_i,P_j) and Ext¹(T_i,P_j)=0. Thus Hom(T_i,B_j) ≅ Ext¹(T_i,T_l) for every i. This proves the incoming-arrow formulation. In the opposite algebra the removed socle labels are W and the Ext quiver reverses, which proves the outgoing-arrow formula. This is also an explicit expression here of Hyman Bass's characterization of zero finitistic dimension for perfect rings, *Finitistic dimension and a homological generalization of semi-primary rings*, Transactions of the AMS 95 (1960), Theorem 6.3, [published paper](https://doi.org/10.1090/S0002-9947-1960-0157984-8).

In particular if the marked subquiver has no sources and no sinks, both finitistic dimensions are zero. If B is not self-injective then both its regular injective dimensions are infinite by applying the two zero bounds to the nonprojective injectives on each side. With only one of the two graph conditions the argument establishes the corresponding one-sided zero bound.

## The old stable category

Every S-module Y with no projective direct summand is killed by soc S. Otherwise some projective P_j maps to Y nontrivially on its essential socle, hence splits off Y. Let P → Y be its S-projective cover. For the B-syzygy we have

    Ω_B Y = Ω_S Y / I_W P.

Indeed P/I_WP → Y is a B-projective cover. The socle of Ω_S Y equals the socle of P because the latter maps to zero in Y. Thus I_WP is exactly the sum in Ω_S Y of the socle parts with labels in L. The quotient operation can be repeated after dropping old projective summands. Any B-projective, viewed in the stable S-category, is a sum of suspensions ΣT_l for l∈L, because S is Frobenius and B_j=P_j/T_l. In particular if id(B_B)=d<∞, each rad P_j=Ω_S T_j for j∈W has a B-projective resolution of length at most d. The triangles of that resolution express T_j as an iterated extension of summands in

    add Σ² T_L, add Σ³ T_L, ..., add Σ^{d+2} T_L,   T_L=⊕_{l∈L} T_l.

Consequently thick(T_W) ⊆ thick(T_{σ⁻¹W}). Iterating the exact Nakayama functor gives equality since σ acts with finite order on vertex sets. This is a necessary test on the marked support, without a converse.

## A non-Nakayama-invariant marked two-sheet example

Use travel-order products in this example. Let H have vertices a,b,c, a loop x at a, arrows u:a→b and v:b→c, relations x²=xu=0, and no further relations. Its dimension is seven. Put R=H×H, let θ exchange its factors, and form the 28-dimensional Frobenius algebra S=R ⋉ (DR)_θ, twisting the right action. Evaluation on the dual summand against 1 is a Frobenius form: for (r,f)(s,g) it gives g(r)+f(θs), which is nondegenerate. Write t_i for vertex t on sheet i modulo two. The socle path from t_i ends at t_{1−i}, so the Nakayama permutation exchanges the sheets.

In addition to the two copies of x,u,v there is an arrow y_i:a_i→a_{1−i} dual to x_i, and r_i:c_i→a_{1−i} dual to u_i v_i. These are the duals of the maximal paths in H. Multiplication of the dual basis gives the common socle element

    ω_{a_i} = x_i y_i = y_i x_{1−i} = u_i v_i r_i.

The socle element starting at b_i is ω_{b_i}=v_i r_i u_{1−i}. Kill ω_{a_0} and ω_{b_0}. This is a 26-dimensional quotient B, with marked left columns W={a₁,b₁} and marked left socle labels L={a₀,b₀}. In travel order the only arrows within either of these two-vertex sets are x_i and u_i. Thus the internal pattern has a loop, an outgoing edge from the loop, and one sink. The marking changes under the Nakayama permutation.

Both regular dimensions are infinite. On the right the nonzero right simple kx₀ at a₀ is a summand of rad(e_{a₀} B). Indeed in the old right projective the only surviving product of x₀ with an arrow was x₀y₀=ω_{a₀}, now killed. In the radical the other paths (the submodules generated by y₀ and u₀) have no products with a nonzero component along the length-one path x₀. Thus Ω_B top(e_{a₀}B) contains that same simple. Its projective dimension is infinite since it is nonprojective. In the right B-injective rad(e_{a₀}S), the minimal projective cover has a copy of e_{a₀} B mapped by left multiplication by x₀, one for its x₀ top generator. The radical of this cover contains kx₀ as a direct summand, and x₀²=0 puts kx₀ in its kernel. A summand of the ambient radical contained in that kernel remains a summand of the kernel. This right B-injective has infinite projective dimension.

For left modules take the left B-injective rad(S e_{a₁}) and its projective cover, with a summand B e_{a₁} mapped by right multiplication by the top generator x₁. In the old left projective the only surviving length-two path ending with x₁ was y₀x₁=ω_{a₀}, now killed. Hence kx₁ is a simple direct summand of rad(B e_{a₁}), and Ω_B top(B e_{a₁}) contains itself as a summand. The kernel of the cover of rad(S e_{a₁}) contains this same simple as a summand because x₁²=0. This proves infinite projective dimension of a left B-injective. By the transfer, the two regular dimensions of E_W are also infinite. All steps work over any field.
