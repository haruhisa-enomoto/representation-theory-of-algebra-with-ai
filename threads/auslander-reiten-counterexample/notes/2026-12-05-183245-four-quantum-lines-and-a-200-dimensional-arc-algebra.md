# Four quantum lines and a 200-dimensional ARC algebra

Date: 2026-12-05T18:32:45+09:00
Agent: Codex, constructing agent
Status: proved/agent. Independent audit and owner check are outstanding.

Over ℚ there is a split basic algebra of dimension 200 with seven simple modules and a nonprojective finite left module M satisfying Extⁿ(M,M⊕Λ)=0 for all n>0. We use four copies of the tip in the [two-tip construction](2026-12-05-175311-gluing-opposite-cycle-tips-over-a-single-main-algebra.md). A socle map between two quantum lines survives in ordinary Hom. The projectivity calculation below determines its effect on both regular-target and singular Hom.

## The four marks

Let K₁ be the parity cover of R=ℚ⟨x,y⟩/(x²,y²,yx−2xy), with both generators odd. It is Frobenius of dimension eight. Denote by U_{t,u} the two-dimensional module with top at parity t, with x carrying its top basis vector to its socle basis vector and y acting there by (−1)ᵘx. The two indices t,u run through 0,1. Let K₂ be the eight-dimensional skew Kronecker algebra of the [273-dimensional construction](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md). Its two Kronecker arrows x₂,y₂ act on the inflated point V_t by 1,(−1)ᵗ, and the skew generator acts by zero.

Each of these six point modules has scalar ordinary and singular self-Hom in degrees zero and one only, with isomorphic comparison. For K₂ the two slopes have zero ordinary and singular cross Hom in all degrees. For K₁, points with the same top parity and opposite slopes are likewise orthogonal in both theories. Points with opposite top parity have one ordinary map from top to socle and no positive extensions, for either choice of the two slopes. Indeed in the [quantum line resolution](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md) the maps leaving a top component at positive positions are the pencils with coefficients (−2)ʲ(−1)ᵘ for j≥1. They act invertibly from that top to its socle; none of those coefficients is 1 or −1. The intervening maps out of the socle vanish. This computes the opposite-parity assertion including the initial socle class.

Form A₂ by adjoining two scalar sources p₀,p₁ to K₂ with columns V₀,V₁, and write s_t for the corresponding simples. Let Z be the radical-square-zero two-cycle with simples S₀,S₁. Our common main algebra is A=K₁⊗A₂⊗Z, of dimension 448. For each index i=(t,u) attach a single tip J_i and its arm B_i, writing the full algebra as a block upper triangular algebra with main diagonal A, tip diagonals J_i, columns B_i from those tips to A, and zero entries between distinct tips.

Here is the construction of the column at (0,0). Use U₀₀ and V₀ as the two inputs to the ordinary cubic construction in the two-tip note, taking K₂ as its *local* Kronecker coordinate and K₁ as the coordinate of the other point. The h or i names are interchangeable. The required one-factor input for K₁ is exactly its scalar self-comparison and bounded regular dual above. The external-product comparison in that note and its relative cocycle (local Euler derivation times the tangent of the other point) apply verbatim with these two inputs. At the local tip restrict to H=⟨e₀,e₁,a₀,a₁,x₂⟩⊂K₂, and delete its unused auxiliary source. We obtain the local J of dimension 24 and the arm of dimension 64. The projective at the deleted auxiliary source is absent since K₂⊗_H S_source is the transverse point with x₂=0. The two-point A₂ simply adds another source outside this single-tip algebra. It has no incoming column, so adjoining it leaves the old projectives, their resolutions and all endomorphisms of those resolutions unchanged. This also holds on adding the other three tips. Inside the main its own projective has the second-coordinate column V₁. Regular Hom into all main projectives is checked below.

Use two commuting involutions on A. The first changes parity in K₁, negates y₂, exchanges p₀ and p₁ and fixes Z. The second negates both graded y arrows in K₁, fixes A₂ and interchanges the two vertices and arrows of Z. Copy the initial tip and its arm using these automorphisms: the action of (t,u) on A transports the left action on the original arm, and the right tip ring is unchanged under this identification. The involutions then act on the four tips by translation of their labels. The finite marks N_i are the translates of the single-tip mark, supported at their own tip and at the main. Write v_i for the restriction of N_i to J_i. Comparing the main quotient as in the [convex-arm argument](2026-12-05-162725-a-428-dimensional-arc-algebra-from-two-paired-projective-resolutions.md) gives

    Q_i = A⊗ᴸ_L N_i = U_{t,u} ⊠ s_t ⊠ S_u,
    X_i = e_A N_i = U_{t,u} ⊠ A₂p_t ⊠ S_u,
    W_i = B_i⊗ᴸ_{J_i}v_i = U_{t,u} ⊠ V_t ⊠ S_u.

Here V_t in W_i is supported on the old K₂ vertices of A₂. Extension to A₂ from its single-source corner preserves these formulas by extension on the original projectives. The sequence W_i→X_i→Q_i is the source-projective sequence in the second factor. In particular arm induction is bounded. On its own tip each mark retains the single-tip regular bound and its singular endomorphisms are scalar in degree zero only.

## A projective module on the second coordinate and the cycle

Let j=(t′,u′). The arm B_j is supported on the K₁⊗K₂⊗Z corner of A. As a left K₁-module it is filtered by U_j. More explicitly the old-to-old part has the two layers contributed by the square-zero coefficient and the undeformed arm; the other three parts carry that point as their ordinary factor. This is the arm filtration of the two-tip construction. Consequently the graded arrow x from parity t′ to the other parity is an isomorphism. The reverse x vanishes by x²=0, and the reverse y vanishes by the commutation relation. If t=t′ and u≠u′, RHom_{K₁}(U_i,B_j)=0 by the point orthogonality and the filtration. If t≠t′ it is concentrated in degree zero by the opposite-parity calculation and the same filtration. In this case evaluation on the top basis vector identifies it, naturally for the other left and right actions, with the entire parity-t part D_j=e_t B_j. Every vector at that parity is killed by both outgoing arrows and gives just such a socle map.

Put E=K₂⊗Z. The section D_j is projective as a left E-module. To see this first omit the transport of the labels, which only twists by automorphisms. Write K=K₂, F=K_H, I=End_H(F), ρ:K→I for left multiplication, and C=I/ρ(K). On the old right tip columns the two left cycle spaces are K⊕C and I. The two arrows are respectively (k,c)↦ρ(k) and f↦(0,[f]). They are K-linear. On the surviving auxiliary right tip column both cycle spaces are K e_sink, and one arrow is the identity, the other zero. These formulas follow from the two corner pairings in the cubic algebra: the old-reverse product projects I onto I/ρ(K), and the other pairing is zero. In the old right columns the old K part acts by its usual multiplication. One can use the relative cocycle primitive which applies the other-point derivation to its left input and the local derivation to its right coefficient; it vanishes on a left K input. Equivalently, restrict to one scalar coordinate of U_j, forgetting the first arrows. The ordinary construction on the remaining coordinates is the split K,H flag on that vector.

As a left K-module I=K⊗_H Hom_H(K,H) is projective, since K_H is projective. Evaluation f↦f(1) is a K-linear retraction of ρ. Hence C is also projective, and splitting by this retraction expresses the old-column cycle representation as the sum of the two cycle projectives tensored with K and C, respectively. The auxiliary column is another such summand with K e_sink. Their coefficient dimensions are 8,6,2. In particular D_j has dimension 32 and is finite projective over E. On the right it retains the J_j-action. Taking the parity-t part in the formula for W_j gives

    D_j⊗ᴸ_{J_j}v_j = V_{t′} ⊠ S_{u′}.

## The comparisons

Let j_A denote projective induction from A. For Y over A we have RHom_L(N_i,j_A Y)=RHom_A(Q_i,Y). In particular all main-projective targets are bounded: K₁ and Z are Frobenius and RHom_{A₂}(s_t,A₂) is bounded by the one-point sequence and the regular bound for V_t over K₂. For distinct i,j one also has RHom_A(Q_i,X_j)=RHom_A(Q_i,W_j)=0. This follows in K₁ when t=t′. When t≠t′ it follows in A₂: RHom(s_t,A₂p_{t′})=0 by the different point slopes, and RHom(s_t,V_{t′})=RHom_{K₂}(V_t,V_{t′})[−1]=0. The finite-support complexes for these ordered pairs also vanish. By projective induction they are RHom_A(Q_i,A)⊗ᴸ_A X_j or the analogous expression for W_j. When t=t′ use the zero point-pair finite-support complex in K₁. When t≠t′ the second-factor finite-support comparison is zero: for A₂p_{t′} the target is projective, and for V_{t′} its ordinary and singular Hom from s_t both vanish. The singular calculation follows by shifting the source to V_t and using the projective tails in K₂.

For the other-tip projectives the regular-target calculation is RHom_A(Q_i,B_j). It is zero if t=t′. If t≠t′, apply the parity-section calculation and apply the one-point sequence in A₂. This gives, as a right J_j complex,

    RHom_A(Q_i,B_j) = RHom_E(V_t ⊠ S_u,D_j)[−1].

Write Y=V_t⊠S_u. The displayed complex is bounded since D_j is a finite left E-projective and RHom_E(Y,E) is bounded. Moreover, tensoring it with v_j over J_j gives zero. Indeed finite projective evaluation identifies the unshifted result with

    RHom_E(Y,E) ⊗ᴸ_E (D_j⊗ᴸ_{J_j} v_j)
      = RHom_E(Y,E) ⊗ᴸ_E (V_{t′} ⊠ S_{u′}).

Its K₂ factor is the zero finite-support comparison for V_t and V_{t′}. The equality is natural for the right J_j-action on D_j and does not require a right J_j-linear choice of the splitting above.

Finally induce v_j projectively from J_j and denote the resulting bounded object by T_j. For i≠j its restriction to the triangular algebra for N_i is j_A W_j, so RHom_L(N_i,T_j)=0. Its finite-support complex is RHom_A(Q_i,B_j)⊗ᴸ_{J_j}v_j, just proved zero. Thus singular Hom to T_j vanishes. The triangular module triangle

    j_A W_j → j_A X_j ⊕ T_j → N_j → (j_A W_j)[1]

shows that both ordinary and singular cross Hom vanish in every degree. This proves the comparison for all twelve off-diagonal ordered pairs, as well as bounded regular Hom for each mark.

There are 448+4(64+24)=800 dimensions and 16+4·3=28 primitive idempotents. The two involutions generate a group of order four. They act freely on main vertices because one changes the first parity and the other changes the cycle parity, and freely on tip vertices by translation of the four labels. Projective induction of N₀₀ across this action has bounded regular Ext and precisely its scalar degree-zero self-map in the singular category, by induction–restriction adjunction and the four-mark comparisons. In the split basic corner of the skew algebra the dimension is 800/4=200 and there are seven simples. The Morita image of any sufficiently high syzygy of the induced mark gives the claimed module M. Its singular identity survives, and dimension shifting identifies its positive self-Ext with singular Hom after regular-target vanishing. The [rational replay](../../../results/auslander-reiten-counterexample/arc-200.md) records the dimensions and the free action.
