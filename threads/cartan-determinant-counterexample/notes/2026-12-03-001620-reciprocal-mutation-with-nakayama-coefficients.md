# A reciprocal two-vertex coefficient algebra at Tor dimension four

Date: 2026-12-03T00:16:20+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

## The coefficient theorem

Use homological indexing. Let Q be a proper connective dg algebra over a field k with H₀Q=H a split basic finite-dimensional algebra, H₁Q=K and no other homology. Suppose all pairs of discrete simples have Tor over Q zero above degree four. Assume that the left H-action on K factors through a quotient Γ, isomorphic up to opposite to the cyclic Nakayama algebra with two vertices and arrows x:1→2, y:2→1 subject to yx=0. Products in the displayed quiver are read in traversal order. Assume that Γ has left simple Tor amplitude at most two as a Q-module and that W=K⊗^L_Q Γ is discrete. Both conditions hold if Γ belongs to add(_H K). In these hypotheses, if H has finite global dimension then det C(H)=det E(Q), where E(Q) denotes the signed Peirce Euler matrix.

Write C for the ordinary Cartan matrix, P for the Peirce matrix of K and E=C−P, with the left projective column convention. Set D=P E⁻¹ and D'=P C⁻¹. These inverses are integral: the minimal simple projective-cell resolutions over Q have length at most four, and we assumed finite global dimension over H. The columns of D and D' give the signed dimensions of F=K⊗^L_Q(−) and K⊗^L_H(−) on the simples, by evaluating their finite resolutions. In particular C=(I+D)E and D'=D(I+D)⁻¹. The image of D lies in the subgroup V spanned by the two Γ-simples, since K is supported there on the output side. Thus det(I+D)=det(I+D|V). The only possible signs are +1 and −1.

We recall the triangles, including the bimodule structures needed to apply them. The Q-bimodule truncation K[1]→Q→H and its long exact Tor sequences give Tor^Q_{i+2}(H,N)≅Tor^Q_i(K,N) for i≥0 and discrete left N, with the analogous right-module formula. Here the case i=0 uses H⊗^L_Q N→N and the cokernel in degree zero, or directly H_i(Q⊗^L_Q N)=0 for i>0. Every pair of discrete finite modules has Tor at most four by composition series. Thus K has simple Tor amplitude at most two on either side, and Tor^Q_i(K,K)=0 for i>0 by the same isomorphism with right factor K. In particular U=K⊗^L_Q K is the ordinary H-bimodule K⊗_H K. Truncating K⊗^L_Q H now gives an (H,H)-bimodule triangle

    U[2] → K⊗^L_Q H → K → U[3].                                  (1)

The (H,Γ)-bimodule H⊗^L_Q Γ likewise has only Γ and W as homology in degrees zero and two. Its map to Γ exhibits the ordinary Postnikov triangle with fiber W[2]. The left H-actions on the homology identifications follow from the Q-linearity of the triangle computing them. For every Γ-module Y, tensoring over Γ gives a triangle in D(H)

    F(Y)[2] → H⊗^L_Q Y → Y → F(Y)[3],                             (2)

since F(Y)=W⊗^L_Γ Y by associativity. For a Γ-projective A the left term before shifting is a discrete Γ-module. The middle term of (2) has a representative of H-projectives in degrees [0,2] for Γ-projective A, or [0,4] for any finite Γ-module: extend a minimal Q-projective-cell resolution of the given module along Q→H. The hypotheses on Γ preceding the theorem hold under Γ∈add(_H K) because K has Q-amplitude two and U is discrete.

Write d(Y)=pd_H Y. Applying Hom(−,N[t+2]) to (2) for ordinary H-modules N gives

    d(Z) ≤ max(0,d(A)−3)                                           (3)

for every indecomposable summand Z of F(A), when A is Γ-projective. More generally if F(Y) contains a shifted module Z[j] as a derived summand then

    d(Z)+j ≤ max(2,d(Y)−3).                                        (4)

These inequalities follow by vanishing of the Hom groups from the middle term in shift t+2 and from Y in shift t+3 when t exceeds the stated right-hand side. If a projection identifies a module with a summand in D(Γ), it still does so in D(H) on restriction.

To label the Γ-modules use right-module representatives, identifying the opposite presentation with Γ as necessary. The five indecomposables are the two simples s=(1,0), t=(0,1), the projectives A₁=(2,1), A₂=(1,1) with tops s,t respectively, and R=(1,1) of length two with top s. Indeed the indecomposables of this cyclic Nakayama algebra are the quotients of the uniserial projectives by their radical powers. Their radical filtrations give four short exact sequences

    0 → A₂ → A₁ → s → 0,       0 → s → A₂ → t → 0,
    0 → s → A₁ → R → 0,        0 → t → R → s → 0.                 (5)

The three modules s,t,R are nonprojective over H, since an H-projective supported on Γ remains projective after extending scalars to Γ. Write α=d(s), β=d(t), m=max(α,β), p=d(A₁), q=d(A₂), r=d(R). All these dimensions are finite and at most m by composition series. For an extension 0→L→B→N→0 one has d(B)=d(L) if d(L)≥d(N), and d(B)=d(N) if d(N)≥d(L)+2, by the long exact Ext sequence. Applying this to (5) yields the following exhaustive cases.

* If α≥β+2, then q=r=p=α, and only t can appear in F(A₁) or F(A₂), by (3). If β≥α+2 then q=r=p=β, and only s can occur.
* If α=β, (5) gives q=r=p=m. Because m≥1 and max(0,m−3)<m, both images vanish.
* If α=β+1, one has q=p=m. The dimensions of s,t,A₁,A₂ are all at least m−1, and at least one. Thus only R can occur in the two images. Its class equals [A₂]; adding arbitrary nonnegative multiples of this class to the two projective columns gives determinant 1 plus the multiplicity in the second column, hence positive. More explicitly these columns form (I+D|V)CΓ, where CΓ has columns (2,1),(1,1) and determinant 1.
* If β=α+1 then r=m. The nonprojectives s,t,R have dimensions at least m−1 and at least one, so only A₁,A₂ can occur in the images. In the Γ-projective basis the matrix of D|V is then nonnegative. A negative det(I+D|V) requires positive off-diagonal entries in both positions, since otherwise this determinant is the product of positive diagonal entries. Thus A₂ is a summand of F(A₁) and A₁ a summand of F(A₂). Applying (3) in both directions forces p=q=0. In particular the input A_i and all F(A_i) are H-projective. Also F²(A_i) is discrete, since F(A_i) lies in add(A₁⊕A₂) and F is discrete on these. Its zeroth homology is U⊗_H A_i: both zeroth tensors are ordinary tensor products. On the other hand H₂F(A_i)=0 by discreteness. Tensor (1) with the H-projective A_i. In degree two it identifies H₂F(A_i) with U⊗_H A_i. Thus F²(A_i)=0 for both i, which makes D|V nilpotent. Its unipotent translate has determinant 1, a contradiction.

It remains to exclude negative sign in the first case, in which all indecomposable summands of both F(A_i) are isomorphic to a single simple Z. The image of D|V is on the line spanned by [Z], since the [A_i] form an integral basis. If det(I+D|V)=−1, its nontrivial eigenvalue gives D[Z]=−2[Z]. The Γ-projective resolution of Z has length at most two by the first two sequences of (5). Apply W⊗_Γ(−). The resulting complex has terms copies of Z and differentials scalar matrices since End Z=k. It splits in D(Γ), hence D(H), as Z^a⊕Z^b[1]⊕Z^c[2]. The signed dimension implies a−b+c=−2, so b>0. Applying (4) gives d(Z)+1≤max(2,d(Z)−3), forcing d(Z)≤1. On tensoring (1) with Z over H, connectivity gives H_iF(Z)≅Tor^H_i(K,Z) at i=0,1. The higher ordinary Tor groups vanish since d(Z)≤1. Hence D'[Z]=(a−b)[Z]=(−2−c)[Z]. But D'=D(I+D)⁻¹ gives D'[Z]=2[Z], a contradiction over the integral Grothendieck group. This completes the theorem.

## Simultaneous mutation with reciprocal active arrows

Here is a negative unit in the nonhereditary case of the theorem. Use a host Λ over an arbitrary field and right projectives P_z=e_zΛ. There are two active vertices s₁,s₂, six other vertices u_i,v_i,t_i for i=1,2, and arrows

    x:s₁→s₂, y:s₂→s₁,
    a_i:s_i→u_i, b_i:u_i→s_i, c_i:s_i→t_i, d_i:s_i→v_i,
    m_ij arrows ε:v_i→s_j,     (m_ij)=[[0,2],[1,1]].

Kill the paths yx, y a₁, y d₁, b_i a_i, b_i d_i, a_i b_i c_i and all d_i ε. Also kill b_i w h_j for each legal nonempty active word w:s_i→s_j (namely x,y,xy) and each exit h_j=a_j,d_j,c_j. Redundant relations may be discarded. The quotient by all complement vertices is the previous algebra Γ.

An ε can occur only first in a legal word. Following an a_i b_i return one may traverse active arrows, but no exit is possible: the immediate exits a_i,d_i are forbidden by b_i, and c_i by a_i b_i c_i, while all exits following a nonempty active word are forbidden by the final group of relations. The pure active words have bounded length, giving finite dimension. The kernels of the projective covers of the right arrow ideals a_iΛ, d_iΛ are respectively b_i c_iΛ≅P_ti and ⊕_j P_sj^{m_ij}. The c_iΛ, εΛ and xΛ are projective because no minimal defining relation starts with these arrows. The kernel for yΛ is xΛ⊕a₁Λ⊕d₁Λ. The kernel for b_iΛ is the sum of a_iΛ,d_iΛ and the nonzero w h_jΛ with source i: for w=x the x-prefixed ideals are copies of the unprefixed ideals, and for w=y or xy only the sink path w c₁ survives. These are disjoint monomial branches. Thus each arrow ideal has projective dimension at most two, and the bound is attained by yΛ because d₁Λ has nonzero kernel in its projective cover. Each projective radical splits into its outgoing arrow ideals. Therefore gldim Λ=3. The path-length grading makes det C(Λ)=1 by graded simple resolutions and the constant term I.

Mutate the shifted projective generator simultaneously at s₁,s₂. Keep each complement P_z[1] and replace an active summand by T_i=[U_i→P_si] in degrees −1,0. Put B_i=P_ui⊕P_vi⊕P_ti with maps a_i,d_i,c_i. The domain U₁=B₁⊕B₂⊕P_t1 uses the B₂ maps prefixed by x and the last arm xy c₁; U₂=B₂⊕P_t1 uses the last arm y c₁. These paths form precisely the first visits to the complement, giving minimal right approximations, and their images are disjoint path branches. Write M_i=e_iΓ for the cokernel. One obtains

    Ω²M₁=(P_t1 ⊕ 2P_s2) ⊕ (P_t2 ⊕ P_s1 ⊕ P_s2),
    Ω²M₂=P_t2 ⊕ P_s1 ⊕ P_s2.

Indeed x prefixes do not alter annihilators and the two extra sink arms have zero kernel. The positive-degree self-Hom of T vanishes by the right approximation, and the triangles recover the host projectives. With H=End(T)^op and Q its connective dg end on the same convention, H₁Q=K has K_ij=Hom_Λ(H⁰T_i,H⁻¹T_j) in source-row convention. This gives C(H)=E+P, with E integrally congruent (up to transpose) to C(Λ), so det E=1. The simple Q-Tor bound is four: the two-term silting heart is carried to host complexes with ordinary cohomology in −1,0, and the host has global dimension three. The H-quotient by maps factoring through complement stalks is Γ^op. To see surjectivity on cokernels lift first between the degree-zero projectives, then through the right approximations. A chain map inducing zero on cokernels is homotopic to one with zero degree-zero component by projectivity, and then factors through its degree −1 domain placed in the stalk degree. Thus active left H-modules are right Γ-modules.

Let t(Y) be the largest submodule of Y supported at the two active vertices. The left H-column of K at summand j is t(H⁻¹T_j), since Hom(M_i,Y) evaluates its i-component. In P_s1 the paths a₁b₁ and x a₂b₂ generate copies of M₁ and M₂ respectively, giving t(P_s1)=M₁⊕M₂. In P_s2 the path a₂b₂ gives t(P_s2)=M₂. These are exhaustive: pure active paths can all exit along a c-arrow, while any legal return through u has the indicated first return and then only active continuation. In P_ui the submodule is b_i rad M_i; b_i itself can exit along c_i. The other columns are t(P_vi)=⊕_j t(P_sj)^{m_ij} and t(P_ti)=0. In particular M₁,M₂ both occur as left summands of K, so the coefficient theorem applies.

For F=K⊗^L_Q(−), the two F(M_i) are discrete by this summand property and (1). Their ordinary values are the active columns of K modulo its right complement trace. In the active column i divide t(Ω²M_i) by all images of t(P_z) under maps P_z→Ω²M_i for complement vertices z. Indeed these are exactly the maps P_z[1]→T_i on the −1 terms, and postcomposition gives the trace in question. At a constituent P_s1, mapping from u_l along any legal path ending in a_l sends b_l rad M_l to the radical of the corresponding summand starting in a_l b_l. All paths ending in d_l kill every ε-initial class, while the sinks have zero t. Thus its quotient is s⊕t, and the same calculation at P_s2 gives t. Accordingly

    F(M₁)=2t ⊕ (s⊕2t),         F(M₂)=s⊕2t.

The inclusion x:M₂→M₁ lifts by the inclusion of the B₂ domains and sending the extra y c₁ arm to the xy c₁ arm. Thus F(x) includes the bracketed site-2 summand. Conversely y:M₁→M₂ lifts by killing the a₁,d₁ and all x-prefixed arms, and taking the c₁ arm to the y c₁ arm. Since that sink arm has zero kernel, F(y) vanishes. The presentation M₂→M₁→s gives F(s)=2t, and the projective resolution M₂→M₁→M₂→t, with maps x,y, gives H₀F(t)=s⊕2t, H₁F(t)=2t and H_jF(t)=0 for j>1. In particular K^{⊗^L_Q 3} has positive homology, since M₂ occurs in K and t in F(M₂). The signed simple columns give

    D|V=[[0,1],[2,0]],         det C(H)=det E · det(I+D|V)=−1.

By the coefficient theorem H has infinite global dimension, regardless of characteristic. For this specific construction there is also a short singularity proof from (3): F(M₂) contains both s and t, so if d(M₂)>0, (3) would put both simples strictly below d(M₂), contradicting its composition filtration. If d(M₂)=0, (3) forces both simples H-projective, contradicting their nonprojectivity over Γ.

The defect has no decomposition into external bimodules L⊗_k N. In such a decomposition the image of left multiplication by x between the two active rows would split in its target as a right H-submodule: choose on every finite-dimensional vertex space of L a vector-space projection onto the image of x. The row map here is right multiplication by x on each t(Y), via the lift M₂→M₁. In the u₁-column its image is zero, since the s₁-component of b₁ rad M₁ is spanned by b₁xy and yx=0, whereas the s₂-component contains b₁x. Choose ε:v₂→s₁. The path ε a₁ defines a stalk map P_u1[1]→P_v2[1] carrying b₁x to the nonzero class ε a₁b₁x, which lies in the image of x there. A right H-linear projection onto this image would therefore have to kill the class by naturality and fix it by its projection property. This contradiction proves nonexternality.
