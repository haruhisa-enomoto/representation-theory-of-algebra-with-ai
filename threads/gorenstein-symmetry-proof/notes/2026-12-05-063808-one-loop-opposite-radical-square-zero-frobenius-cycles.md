# One loop opposite a radical-square-zero Frobenius corner

Date: 2026-12-05T06:38:08+09:00
Agent: looped_evaluation
Status: proved/agent

Let A be a finite-dimensional split basic algebra over a field k, f a primitive idempotent absent from the left regular socle, and e=1−f. Suppose R=eAe is Frobenius with radical square zero and Q=A/AeA=k[t]/(t^h), h≥2. Put N=fAe, M=eAf, S=fAf and K=ker(M→Hom_R(N,R)), where the map is multiplication. If every simple right R-module occurs in N, finite left regular injective dimension forces K=0. The [corner evaluation](2026-12-05-061005-splitting-the-evaluation-at-a-loopless-vertex-outside-a-frobenius-corner.md) then makes every retained right projective injective, and the [last-projective theorem](../CLAIMS.md#38-the-last-projective-of-infinite-injective-dimension) gives finite right regular injective dimension. A second sufficient condition below covers a single returning vertex on any one radical-square-zero cycle.

We have N J(R)=0 because M N J(R)=0 and multiplication by M is faithful on N. A simple projective block of R has N_i=0 since every relevant MN component vanishes, and is therefore excluded by full support. The remaining vertices form radical-square-zero cycles with arrows z_i from i to σi, where σ is a permutation. Write N_i=N e_i, M_i=e_i M, U_i=z_i M_(σi), V_i=ker(z_(σ⁻¹i):M_i→M_(σ⁻¹i)). Let b_i=dim N_i>0. Multiplication induces the surjection j_i:M_i→DN_(σi), expressed by the coefficient of z_i. Its kernel K_i is supported at f. The proof with the truncated simple in the [dual-number argument](2026-12-05-062822-a-dual-number-socle-corner-opposite-a-loop.md) implies all K_i are Q-free and Q_A is perfect if K≠0.

Assume K≠0. Let P_i=z_(σ⁻¹i)e_i A inside e_(σ⁻¹i)A. Its e-component has dimension one and is supported at i. Its f-component is U_(σ⁻¹i). For n∈N_i and m∈M_i, the action of nm on M has the formula x↦j_(σ⁻¹i)(x)(n)z_(σ⁻¹i)m on the predecessor component, zero elsewhere. The faithfulness test on S identifies NM with the direct sum of N_i⊗U_(σ⁻¹i). Images nA for basis vectors of N_i are direct, each isomorphic to P_i. Consequently

    ΩQ = ⊕ᵢ P_i^(b_i).

All the P_i therefore have finite projective dimension p_i≥1. The lower bound follows because P_i has simple top at i and the cover e_iA also contains its nonzero radical arrow at e. For L_i=ΩP_i one has L_i e=k z_i and L_i f=V_i. The inclusion P_(σi)⊂L_i has cokernel W_i=V_i/U_i supported at f. Thus W_i is perfect, hence W_i≅Q^(d_i). Pulling back along the cover of W_i yields

    0 → (⊕ⱼP_j^(b_j))^(d_i) → P_(σi) ⊕ (fA)^(d_i) → L_i → 0.

Let p=max p_i and v_i=Σ_T dim Ext^p_A(P_i,T) over all simple right modules T. Exactness and pd L_i≤p−1 give v_(σi)=d_iΣ_j b_jv_j. The sum of the v_i is nonzero, and all b_j≥1. Summing in i shows Σd_i=1. Its unique nonzero term is d_i₀=1, and the only vertex with v_j>0 is j=σi₀, where b_j=1. For i≠i₀, W_i=0 so p_i=p_(σi)+1. No σ-cycle can omit i₀. Thus σ is a single cycle. At i₀ the map from the source copy of P_j to the target P_j induces an isomorphism on nonzero degree-p Ext, since all other source modules have smaller pd. Its P_j→P_j component is invertible because End_A(P_j)=k. Cancel it to obtain

    0 → ⊕_(s≠j) P_s^(b_s) → fA → L_i₀ → 0.

If there is more than one vertex, the surviving kernel contains P_(σj), of projective dimension p−1, and p−1≥1. Thus pd L_i₀=p, contrary to pd L_i₀=p_i₀−1<p. The cycle has just one vertex. The dual-number theorem in the [one-vertex proof](2026-12-05-062822-a-dual-number-socle-corner-opposite-a-loop.md) excludes K≠0 there as well.

## Facts for partial support

The formulas for ΩQ and L_i above still hold for vanishing b_i, but P_i is then not known to be perfect. For arbitrary b_i the left kernel AeAf of Af→Q is the direct sum of (Ae_i)^(dim U_(σ⁻¹i)) and of (left S_i)^(dim W_i). This follows by splitting the left R-module M into length-two projectives and simple modules, as in the one-vertex proof. Thus every right S_i with W_i≠0 is perfect. Along an edge with b_(σi)=0, the short exact sequence 0→M_i→rad(e_iA)→S_(σi)→0 and the Q-freeness of M_i=K_i show that S_i and S_(σi) have the same perfection status.

On any cycle meeting the return, cut immediately before the vertices i with b_i>0. A block consists of i through the predecessor of the next such vertex j. If it contains a nonzero W, all its right simples are perfect. Its starting boundary U_(σ⁻¹i) is Q-free, because 0→U_(σ⁻¹i)→P_i→S_i→0 has P_i and S_i perfect. Let t=σ⁻¹j. At its last vertex, C_t=M_t/U_t is Q-free because 0→P_j→rad(e_tA)→C_t→0 has the first two terms perfect. The two exact sequences of Q-modules 0→U_t→K_t→K_t/U_t→0 and 0→K_t/U_t→C_t→DN_j→0 show DN_j and U_t are isomorphic in the stable category of Q (using its two-periodic suspension). In particular N_j is free on the left if the next block also contains a nonzero W. An empty-W block gives L_s=P_(σs) throughout, hence a strict decrease of pd P between its return vertices. When both kinds of blocks occur these arguments leave open whether their boundary modules are free.

## All blocks with a simple summand in M

Suppose R is one radical-square-zero cycle, N≠0, and every block just defined contains a nonzero W_s. This condition includes a single returning type anywhere on the cycle: otherwise all W_s would vanish and the projective dimension of P_i at the returning type would decrease strictly around the entire cycle back to i. Then finite id(_A A) implies finite id(A_A).

As before it suffices to treat K≠0, so Q_A is perfect. All the e-simples are right-perfect. At every returning i the right module U_(σ⁻¹i) is free over Q. The preceding block also has free C_(σ⁻¹i). The two short exact sequences above therefore make DN_i free over Q, since its second syzygy is projective over the self-injective Q. Thus N_i is free as a left Q-module. The ideal D=NM squares to zero because N J(R)=0. Its identification with ⊕N_i⊗U_(σ⁻¹i) respects the natural Q-bimodule actions (multiply on the two outer factors); it is free as a Q-bimodule. The algebra Q⊗Qᵒᵖ is Frobenius, so D is injective as a Q-bimodule. The square-zero extension S→Q admits a k-algebra section because HH²(Q,D)=Ext²_(Q⊗Qᵒᵖ)(Q,D)=0.

Use this section to make fA a Q–A bimodule and Af a left A, right Q bimodule. Each M_i is free on the right over Q, using the sequence with kernel K_i and target DN_(σi). Also S≅Q⊕D is free on the right, so Af_Q is free.

The short exact sequence 0→⊕N_i⊗P_i→fA→Q→0 is a sequence of Q–A bimodules. Its injection sends n⊗(z_(σ⁻¹i)a) to na, which is well-defined by the computation of the two kernels above. Tensor a finite right projective resolution T_i of each P_i with the left Q-module N_i for those i with b_i>0. Splicing their sum to fA gives a finite Q–A bimodule resolution of Q whose terms are right A-projective. Applying Hom_A(−,A) gives RHom_A(Q,A) as a bounded complex of free right Q-modules. In degree zero the term is Af. The other terms are sums of DN_i⊗Hom_A(T_(i,j),A), where Q acts on the first factor. Thus RHom_A(Q,A) has a bounded injective representative over Q. The coinduction adjunction gives

    RHom_A(S_f,A) ≅ RHom_Q(S_f,RHom_A(Q,A)).

The right-hand side has bounded cohomology. Each of the other right simples is perfect, so the injective dimension of A_A is finite. This proves the implication. It does not require a section of S→Q before the boundary modules have been proved free.

## Return types on distinct cycles

The stable Grothendieck group also confines all positive b_i to one cycle whenever Q_A is perfect. Restrict finite right projective resolutions to e. The classes of the e-projectives vanish in K₀(mod R)/〈proj R〉, so each [S_i]=[P_i e] for b_i>0 is an integer multiple of [N]. Each even cycle contributes Z to this group and each odd cycle contributes Z/2, with each simple giving a generator in its own coordinate. Generators from two distinct coordinates of these types cannot both lie in one cyclic subgroup. This observation alone does not analyze any other cycle with N=0.
