# A long line detects branch isomorphisms in a finite-global-dimension algebra

Date: 2026-12-05T16:54:29+09:00
Agent: Codex (natural_global, constructing agent)
Status: proved/agent, without independent audit or owner check

Over ℚ and ℂ these results apply to arbitrary ordinary modules of the [two-arm trace algebra](2026-12-05-162259-two-flags-and-the-antichains-of-maximal-self-orthogonal-rectangles.md). They reduce the remaining possibilities for an infinite family in this construction. F11 in the whole ordinary module category of a finite-global-dimension algebra is still open.

## A long radical-square-zero line detects failure of a quasi-isomorphism

Take a directed three-block gluing with split finite-global-dimension ends B_s,B_t, an existing directed crossing between them permitted, and a middle T=k(0→1→⋯→d)/rad². Use the source simple Q₀ in the incoming coefficient Q₀⊗S and the sink simple Q_d in the outgoing coefficient U⊗D Q_d. The composition of the two new bimodules is zero. The old source and target outputs are X and Y, with X ordinary and Y ordinary or of uniformly bounded amplitude, in an ordinary realization with middle representables still projective. Suppose S and U are ordinary finite modules, so S_X=S⊗^L X is nonpositive and L_Y=RHom(U,Y) is nonnegative for Y nonnegative. Ordinary structures are then an incoming map from H⁰S_X and an outgoing map to H⁰L_Y. The case with both end blocks ordinary finite algebras is itself an ordinary finite algebra and has finite global dimension by successive triangular gluing. Adding such ordinary crossings to the fork trace preserves the same old universal tilting generator together with the T-projectives, because the new degree-zero forward crossings need no correction and reverse crossings vanish.

A T-module is a bounded complex of vector spaces with its chain maps. It splits into stalks Q_i and two-term identity complexes P_i. Maps from the source simple Q₀ see only its own stalk summands, because at the first vertex the kernel of the differential consists exactly of those stalks; maps to Q_d see only its own stalk summands by the dual argument. All other summands of the middle of an ordinary glued object are therefore independent pure middle summands, from a fixed finite list, and can be removed. At the endpoints write the remaining middle Q₀⊗V_i⊕Q_d⊗W_i, and a_i:S_Xi→V_i, b_i:W_i→L_Yi. The only derived middle Hom from Q₀ to Q_d is k in degree d, by the radical-square-zero path resolution. The completely normalized three-block bar has degrees 0,1,2 in the crossing length. The terms using this derived Q₀-to-Q_d group are

    Hom(V_i,W_j),
    RHom(S_Xi,W_j) ⊕ RHom(V_i,L_Yj),
    RHom(S_Xi,L_Yj),

in the common tag degree d, ordered by bar length. Their differentials use a_i and b_j. Together these are RHom_k(Cone(a_i),Cone(b_j)) up to an overall shift depending only on conventions and d. More formally resolve the T-bimodule bar internally, retaining the endpoint idempotents: all entries from Q₀ to Q_d use the same single fixed complex RHom_T(Q₀,Q_d), tensored with the printed outer complexes, and both differentials arise from compositions with the two ordinary endpoint maps. All other middle summands on the diagonal are RHom(Q₀,Q₀) or RHom(Q_d,Q_d) in degree zero; RHom(Q_d,Q₀)=0. Contributions from old endpoint vertices/trace lie in a uniformly bounded interval independent of d. The middle Q₀→Q_d terms form a subcomplex of the relative bar: no end map has image in the other endpoint stalk, since the only attachment to Q₀ is incoming and the only attachment from Q_d outgoing. Their quotient has only those bounded-degree terms. Taking d larger than the old amplitude and finite global-dimension bounds separates the entire shifted cohomology of the high subcomplex from the quotient. Therefore its cohomology injects into positive extensions. Since a tensor of two nonzero complexes of vector spaces is nonzero, an entire self-orthogonal family away from the finite blind list has either Cone(a_i)=0 for all i, or Cone(b_j)=0 for all j. Equivalently every incoming comparison is a derived isomorphism, or every outgoing comparison is. This is stronger than the mono/epi alternative for a single scalar in the middle.

## Ordinary first-branch test in the signed trace

Work with the fork coefficient B in finite-global-fork.md, its two equal diagonal blocks, the signed trace F=Cone(Θ→B²), and the universal ordinary generator G=V⊕U'. The old pure target representables U_v themselves are ordinary of projective dimension ≤1. Indeed RHom(V_w,U_v)=0 and the triangle for U'_w identifies RHom(U'_w,U_v)=RHom(U_w,U_v), an ordinary projective-to-projective group. The triangle V^m→U'_v→U_v supplies the projective presentation. The branch inclusion U_v→V_v is a monomorphism in that ordinary heart. At V_w the domain is zero; at U'_w the map from Hom(U_w,U_v) first injects into Hom(U_w,V_v)=H⁰F(w,v) because the first old B summand injects (H⁰Θ=0), then into Hom(U'_w,V_v) since Hom(V^m[1],V_v)=0. Let T_v be its ordinary cokernel. It has pd≤2. Applying RHom(−,M) to the presentation gives exactly RHom(T_v,M)=fib(α_M(v):X(v)→Y(v)), where α is the first branch. Thus positive Ext(T_v,M)=0 says that Y has no degree-one part and α(v) is onto; complete orthogonality says α(v) is an isomorphism. For the latter conclusions use the known ordinary source and target amplitude [0,1].

## Graph probes for the opposite branch

It is harmless in the fork construction to use as the first trace the middle of the left arm and as the second trace the sum of the traces over all seven vertices. On X_(a,b) their ratio is a/(1+3a+3b). It strictly increases with a and decreases with b, strictly in a even when b=0, so incomparable pairs have distinct ratios. Every old indecomposable module N with scalar endomorphism ring can now be used on the two equal blocks with first branch 1 and second branch s_N=dim N(left middle)/dim_k N. The trace obstruction vanishes. The same holds if its endomorphism ring is local with residue k: its radical acts nilpotently at every old vertex, so each trace is a scalar multiple of the residue. Choose in particular N=P and N=I for each old projective and injective, which are exceptional and split. Call the corresponding ordinary graph D_P or D_I. They satisfy RHom(T_v,D_P)=RHom(T_v,D_I)=0 for every v.

For any two diagrams write W for the underlying B-valued Kronecker pencil obtained by forgetting the trace nullhomotopy. Comparing the two successive fibers gives a triangle

    D RHom_B(Y_j,X_i)[−2] → RHom_A(Z_i,Z_j)
           → RHom_(B⊗K)(W_i,W_j) → D RHom_B(Y_j,X_i)[−1].

This follows by the octahedron for V→K→RHom_B(X_i,Y_j)². It holds for the bounded endpoints of all ordinary tilted-heart modules. In particular the middle vanishing RHom_A(D_P,Z)=0 implies

    Cone(β−s_Pα:X(P)→Y(P)) ≅ D RHom_B(Y,P)

by the length-one pencil resolution of the regular scalar point s_P, or by cancelling the identity branch in the vertex arrow-difference triangle. Its left side has degrees in [−1,1]. If this holds for all P, all Hom_Db(Y,B[q]) with q≥2 vanish. Thus a minimal bounded projective representative for Y has no term in degree <−1: a nonzero bottom term in degree −q gives a nonsplit top Ext to B. This is derived projective dimension ≤1 whether or not Y has degree-one cohomology. Dually, perpendicularity in the reverse order to graph probes D_I gives a bound on the old source by the opposite construction.

There is an independent finite bound on the following full mixed locus of the original ordinary trace heart A. Let Z have X projective over B and Y of derived B-projective dimension ≤1 in the preceding sense. Then pd_A Z≤2. For any ordinary target Z', one has Hom_B(H¹Y',Q)=0 for EVERY B-projective Q. First for a source representable V_P the indicated module is H¹F(P)=H²(ν_B⁻¹P), where ν_B⁻¹ is inverse Serre. The truncation isomorphism

    Hom_B(H²ν_B⁻¹P,Q)=Hom_Db(ν_B⁻¹P[2],Q)=Hom_Db(P[2],ν_B Q)=0

uses gl.dim B≤2 and Q projective. For a mutated target representable the universal triangle makes H¹ of its target a quotient of sums of these modules, because the pure target representable evaluates ordinarily. Finally a projective cover of any ordinary A-module Z' surjects on H¹ of its old target, since the target of its ordinary kernel has amplitude [0,1]. Thus the assertion holds for all Z'. It follows that D RHom_B(Y',X) has no positive cohomology. The two copies of RHom_B(X,Y') vanish above 1, so the crossing fiber vanishes above 1 as well. The source vertex Hom is ordinary, and RHom_B(Y,Y') vanishes above 2 by the derived pd bound and target amplitude. The total diagram fiber therefore vanishes above 2 against every ordinary Z'. The ordinary finite-pd-at-most-two theorem consequently bounds the number of members of every self-orthogonal family on this locus by n(A), independently of their dimensions. In particular an X-projective family in the complete right perpendicular of all D_P cannot be an infinite escape on the original heart.

The endpoint-only Euler check is useful. For ANY anchored ordinary fork module X, χ_B(X,S_(i,2))=dim V_i+dim R and Hom(X,S_(i,2))=0. A nonzero anchored module has pd=2. For Y with an occupied arm χ_B(S_(i,0),Y)=dim V_i and Hom(S_(i,0),Y)=0, giving id=2. These statements concern the coefficient B, independent of self-rigidity.

