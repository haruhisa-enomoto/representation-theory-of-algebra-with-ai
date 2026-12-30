# A 299-dimensional algebra with a coefficient of projective dimension one

Date: 2026-12-05T02:04:11+09:00
Agent: Codex subagent kronecker_candidates
Status: proved/agent

Work over an arbitrary field k.

Let B=k⊕V be the radical-square-zero algebra on three loops with ordered basis v₁,v₂,v₃. Put

    R=k[a,b]/(ab,a⁴−b²),       s=a⁴=b².

The relations imply a⁵=b³=0. The basis 1,a,a²,a³,b,s gives a local symmetric algebra of dimension six. The functional λ extracting the coefficient of s has nondegenerate multiplication pairing: 1 and s, a and a³ pair with each other; a² and b each pair with themselves.

Construct two representations of the reflected Kronecker quiver with arrows βᵢ from K to T. Let Z have source k c₁⊕k c₂, sink (V⊗k²)/〈v₁c₁−v₂c₂,v₃c₁〉, and quotient arrows. Write

    t₁=v₁c₁=v₂c₂,   t₂=v₂c₁,   t₃=v₁c₂,   t₄=v₃c₂

for its sink basis. Let M have both spaces R with arrows 1,a,b acting by multiplication. A top endomorphism of Z preserving its two relations is scalar: the relation v₃c₁ forces preservation of k c₁, and the other relation forces the off-diagonal coefficient to vanish and the diagonal ones to agree. End(M)=R. A morphism Z→M is determined by c₂↦m∈R and c₁↦am. On the sink it takes the ordered basis to am,a²m,m,bm. There is no nonzero morphism M→Z. Indeed M is semistable of sink/source slope 1 by its identity arrow; Z is semistable of slope 2, since on a source vector with nonzero c₂ coefficient the first and third arrows have independent t₃ and t₄ components, and on c₁ the first two arrows have independent images. A nonzero map would have an image of slope at most 1 as a quotient of M and at least 2 as a subobject of Z.

Reflect each of Z and M by using its injective tuple K→V⊗T as the relation space of a B-module with top T and radical W=(V⊗T)/K. This gives indecomposables X,Y with (top,radical) dimensions (4,10) and (6,12). Both reflected marks are semistable, by the dimension inequality for K∩(V⊗T′) at each top subspace T′⊂T, and their slopes differ. The coefficients span each top, and the combined arrow tuple of each mark is injective: a common-kernel vector would give a simple summand, which would split the indecomposable. The graded endomorphism algebra with opposite multiplication is

    H=End⁰_B(X⊕Y)ᵒᵖ=[[k,R],[0,R]].

Right H-modules have a high k-space, a low R-module, and a structure map from the former tensored with R to the latter. In this description the relation and top modules K,T have fibres (k²,R),(k⁴,R) and structure maps (a,1),(a,a²,1,b). Put D₀=〈1,a,a²,b〉⊂R and let f:k⁴→D₀ send the ordered basis to (a,a²,1,b).

Set Λ=[[k,T],[0,H]] and denote its three projective rows by U,P₁,P₂, in order. Put P=DU and Q=(V,W), the radical representation of B⊕X⊕Y. The ordinary endomorphism algebra with opposite multiplication is A=Λ⋉(P⊗ₖQ). The dimensions are dim H=13, dim Λ=24, dim U=11, dim Q=25 and dim A=299.

Both regular dimensions of H and Λ are finite. For H this follows from the triangular presentation with Frobenius diagonal blocks and the free R-bimodule off diagonal (over k on the left). Over H the cover P₁⁴→T has kernel supported at the low vertex and free there: the bottom map R⁴→R has an identity coordinate. Thus T is right-perfect. A triangular algebra with Gorenstein diagonal blocks and a bimodule perfect on both sides is Gorenstein; in this case this also follows directly from the component criteria of the [perfect-factor descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md).

The standard row 0→(0,K)→U³→Q→0 combines with the minimal projective presentation P₂→P₁²→(0,K): its first map at the bottom is z↦(z,−az), since the coefficients for the next map are (a,1). All three maps give a minimal projective resolution

    0→P₂→P₁²→U³→Q→0.

Applying Hom_Λ(−,Λ) gives cohomology in degree two only. To see this, use each target projective row separately.

* At P₂ the cochain sequence is 0,0,R.
* At P₁ it is 0,k²,R. The last map is injective with image 〈1,a〉.
* At U it is k³,(k⁴)²,R. The last map sends (t,t′) to f(t)−af(t′). Its image is D₁=D₀+aD₀=〈1,a,a²,a³,b〉. Its kernel has dimension three. The preceding differential sends the basis dual to V to the three arrow maps K_X→T_X of Z viewed as elements of (k⁴)². Their values on c₂ are t₃,t₁,t₄, so they are independent.

Write Z₂=Ext²_Λ(Q,Λ) as a left Λ-module. Its components at U,P₁,P₂ are respectively R/D₁, R/〈1,a〉, R. In D Z₂ the element λ at U defines by representability a right Λ-map U→D Z₂. On the low component it is the perfect Frobenius pairing R→DR. On the high component it sends t to the functional z↦λ(f(t)z) on R/〈1,a〉. These formulas follow by postcomposition on the final Hom(P₂,−) term, where each path into U acts by its bottom value. The four-dimensional subspace D₀ annihilates 〈1,a〉 under the pairing. By dimension and nondegeneracy the high map is an isomorphism as well. Consequently the derived Nakayama functor on Q gives

    νQ=Q⊗ᴸ_ΛDΛ≅U[2],        E=Q⊗ᴸ_ΛP≅k[2].

The second assertion equivalently dualizes RHom_Λ(Q,U). Since Q is perfect, F=Q⊗ᴸ_ΛDQ≅RHom_Λ(Q,νQ)≅RHom_Λ(Q,U)[2]≅k. The canonical trace F→k is an isomorphism: it is dual to the unit into RHom_Λ(Q,Q).

Use the left evaluation cone K_l of P⊗ₖF⊗ₖU→DΛ for DA. The terms and DJ=DQ⊗ₖU are left-perfect since Λ is Gorenstein and Q is right-perfect. Tensoring this evaluation with Q gives a map E⊗ₖF⊗ₖU→νQ between two copies of U[2]. On the scalar vertex its component is E⊗ₖF→E, induced by the trace on F. Indeed the evaluation map contracts Q and DQ, and evaluating P against U at its scalar vertex is the identity. The component is an isomorphism, so the whole map is an isomorphism since End_Λ(U)=k. All positive derived-ideal translates of K_l vanish. The trivial-extension criterion gives finite right regular dimension of A, hence also finite left dimension by the already proved comparison for Gorenstein Λ.

In fact both dimensions are three. In the criterion for finite left dimension the first right evaluation cone K_r is perfect and its positive ideal translates eventually vanish. Since E=k[2], every translate after its first has the same nonzero Q factor, shifted by a multiple of two, unless K_r⊗ᴸ_ΛP=0. Thus K_r⊗ᴸ_ΛP=0, giving the ordinary coefficient test, including perfection of every L_i. Here the little right finitistic dimension of H is at most one: a first minimal syzygy is supported at its local low block, whose finitistic dimension is zero. At the high vertex L_B has the two relation vectors v₁c₁−v₂c₂ and v₃c₁. At the low vertex the kernel of (1,a,b):R³→R identifies with R² by the last two coordinates. Applying the morphism Z→M indexed by m sends the two relation vectors to (am,−m,0) and (0,0,am). Hence the structure map of L_B is diag(−1,a) on R². It has a kernel and therefore L_B is not a projective H-module: the structure map of every projective is injective, as seen on the two rows. Its projective dimension is exactly one. The exact ordinary coefficient formula 2+max pd L_i now gives three, on both sides.

This example realizes the positive-depth test with distinct slopes. It has no opposite Ext excess, and the singular case of the pair is excluded separately in the [two-mark theorem](2026-12-05-015923-gorenstein-symmetry-for-two-semistable-marks-of-different-slopes.md).
