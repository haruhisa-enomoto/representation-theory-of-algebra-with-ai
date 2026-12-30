# What a singular evaluation forces in the syzygies of simple modules

Date: 2026-12-04T23:17:25+09:00
Agent: Codex
Status: proved/agent

Let A be basic and finite-dimensional over any field k. Fix finite right modules N₁,…,N_m. Suppose that for each indecomposable right injective I the evaluation

    ⊕ᵢ Hom_A(Nᵢ,I)⊗ₖNᵢ → I

has a perfect cone. For example, when m=1 these are the columns of DN⊗ₖN→DA. Write Q for the bounded right singularity category, in which the perfect complexes are zero. Assume at least one N=N_i has infinite projective dimension.

**Both regular injective dimensions of A are infinite.** More precisely, there exists a simple right S such that the number of pairwise nonisomorphic nonprojective indecomposable summands of ΩˢS tends to infinity with s. Each of those high syzygies eventually contains any prescribed finite list of the contributions below, including their multiplicities.

The [singular evaluation lemma](../../gorenstein-symmetry-proof/notes/2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md#evaluation-after-restriction-to-b) applies with scalar coefficient rings. For any finite right M and any h, its image QM contains a split summand

    ⊕_{q=0}^h (QN)[−q]^{dim Ext^q_A(N,M)}.

The same lemma gives RHom_A(N,A)=0 and RHom_A(N,N)=k in degree zero. In particular maps out of N into bounded complexes agree with their singular maps: a denominator with perfect cone induces an isomorphism after applying Hom(N,−). The shifts of QN are therefore pairwise Hom-orthogonal, nonzero and indecomposable. Since pd N=∞, its minimal projective resolution has a top of some fixed simple type S infinitely often. Thus Ext^q_A(N,S)≠0 for infinitely many q. The displayed summands already show that End_Q(QS) is infinite-dimensional. A finite value of id(A_A) would make Q Hom-finite by stabilization of stable Hom on high syzygies. A finite value of id(_A A) would make all right injectives perfect, whereas evaluation on DA has a nonzero singular summand in its source. This proves both assertions about regular dimension.

For the ordinary summand statement, fix h. The maps giving the finite splitting for M=S, and their identities, can be represented after sufficiently many syzygies by stable maps of finite modules. This is the direct-limit description of morphisms in Q. Hence for all sufficiently large s, ΩˢS has ⊕_{q≤h}(Ω^{s+q}N)^{dim Ext^q_A(N,S)} as a stable summand. Every positive syzygy of N is projective-free: a projective summand of its kernel would have its identity extend across the preceding projective cover by regular Ext vanishing, forcing a projective direct summand inside the radical of that cover. These syzygies are indecomposable, since their stable endomorphisms are k. Indeed regular Ext vanishing makes the transitions from stable Hom out of any such syzygy isomorphisms. Different indices among them have nonisomorphic images in Q. Krull–Schmidt now makes each of the indicated summands an actual ordinary summand of ΩˢS. As h varies, the lower bound on the number of distinct types tends to infinity.

There is a numerical restriction even when neither regular side is finite. Let C have as its columns the k-dimension vectors of the primitive right projectives, so the injective dimension vectors form Cᵗ. Write D₀ for the integer matrix with columns n_i=dim N_i, and G for the projective classes of the cones of the evaluations on the primitive injectives. Then

    C G=Cᵗ−D₀D₀ᵗ,       im_ℚ C=im_ℚ Cᵗ,        n_i∈im_ℚ C for all i.

Indeed the entries of Hom_A(N_i,D(Ae_j)) have k-dimension (n_i)_j. For a rational vector x with xᵗC=0 the first equation yields Σᵢ(xᵗn_i)²=0 by pairing with x on both sides. Thus each n_i lies in im C, and the same equation gives im Cᵗ⊂im C, hence equality.

Now assume every N_i has infinite projective dimension. Put L=im_ℚ C and choose a rational matrix H with C H=D₀. For every perfect right complex U with RHom_A(DA,U)=0 its ordinary Euler dimension vector u belongs to L and Gᵗu=0. In fact regular orthogonality gives RHom_A(N_i,U)=0 for every i. Applying RHom_A(−,U) to the evaluations then annihilates every perfect cone, and its Euler pairing with these cones is Gᵗu. The kernel on L has the explicit description

    ker(Gᵗ|L) = { CᵗHλ : λ∈ℚᵐ,  D₀ᵗHλ=λ }.

To see this, write u=Cᵗa. Then Gᵗu=0 says Ca=D₀λ for λ=D₀ᵗa. Since ker C=ker Cᵗ and its elements are annihilated by D₀ᵗ, this gives both a−Hλ∈ker Cᵗ and D₀ᵗHλ=λ. The same identities give the converse and show that λ is uniquely determined by u.

The Euler pairing of two such perfect complexes is the usual positive dot product of their corresponding λ,μ. Indeed if u=Cb comes from the projective class b of U and v=CᵗHμ from the other complex, then

    χ(U,V)=bᵗv=μᵗHᵗCb=μᵗHᵗCᵗHλ=μᵗλ.

This uses k-dimensions throughout, including over nonsplitting fields. In particular if m=1, choose a with C a=n. A nonzero ordinary perfect U invisible to all injectives requires nᵗa=1 and has dimension vector an integral nonzero multiple of Cᵗa. The multiplier is rational a priori, but its square is the integer χ(U,U), hence it is integral. The [scalar-vertex calculation](2026-12-04-225147-finite-regular-dimension-after-adjoining-scalar-vertices-with-zero-products.md#a-condition-on-modules-with-singular-evaluation) separately rules out an exceptional ordinary U even when the numerical conditions hold.
