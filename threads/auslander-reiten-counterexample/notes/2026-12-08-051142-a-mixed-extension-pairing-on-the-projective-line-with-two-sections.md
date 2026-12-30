# A mixed extension pairing on the projective line with two sections

Date: 2026-12-08T05:11:42+09:00
Agent: OpenAI Codex, isotropic orbit discovery assignment.
Status: proved/agent, without independent or owner review.

Let P be the projective line, p=(x=0), q=(y=0), with distinct rational points, and r_a the derived fiber at a. Let D be the proper directed dg diagram category with two vertices. An object is (V,J,u,v), where V is perfect over k, J is perfect on P and u,v:V⊗O→J. This is represented by a finite triangular chart over the Beilinson tilting algebra of P. For any object X put C_X=cofib(u_X), π_X:J_X→C_X, e_X=π_Xv_X and B_X=fib(e_X). The marked X_n has V=k, J=O(n), u=x^n and v=y^n, for n≥0.

## Two functors of the marked pair

All coefficients below are contravariant in the first variable X and covariant in the second Y. They are perfect mixed kernels on D. Indeed each term is obtained from perfect curve or scalar diagonals by applying proper, perfect vertex functors, evaluations at points and finite cones. Define A(X,Y) as the fiber of

    RHom_P(J_X,J_Y) ⊕ RHom_k(V_X,V_Y)
          → RHom_P(V_X⊗O,J_Y) ⊕ RHom_k(V_X,r_pJ_Y),
    (f,λ) ↦ (f u_X−u_Y λ, r_p(f) r_p(v_X)−r_p(v_Y) λ).

Thus A is the ordinary two-vertex mapping comparison for the full u arrow and the v arrow evaluated only at p. Define

    D#(X,Y)=fib(RHom_P(C_X,V_Y⊗O) → RHom_k(V_X,V_Y)),

by precomposing with e_X and using RHom_P(O,O)=k. There is a canonical identification D#=RHom_P(B_X,V_Y⊗O)[−1]. Put D⁰(X,Y)=fib(D#(X,Y)→RHom_k(r_qB_X,V_Y)[−1]), using the ordinary evaluation at q.

There is a natural map μ:D⁰→A. In the fiber description of D#, a morphism h:C_X→V_Y⊗O comes with a nullhomotopy of h e_X. Use f=v_Y h π_X and λ=0. The first component of the comparison for A has the canonical nullhomotopy of π_Xu_X. The second has the chosen nullhomotopy of h e_X, after applying r_p and composing with r_p(v_Y). These are maps of mixed complexes. Equivalently the morphism of u arrows factors through the arrow 0→C_X, with the first map induced by the quotient triangle for u_X. The two root evaluations at p are then compared using the second supplied nullhomotopy. No invertible evaluation is required to define μ. Set K=cofib(μ).

## Evaluation at m≥n

At X_n the skyscraper C_n is O(n) modulo the image of x^n, supported at p with local module k[t]/t^n in the coordinate t=x/y. The image e_n of y^n is its local generator. Hence B_n=O(−n), embedded as the ideal of the divisor np inside O. This convention also gives C_0=0 and B_0=O. The map D#(X_n,X_m)→RHom_k(r_qB_n,k)[−1] is ordinary evaluation S^n(k²)→k translated to degree one. Its kernel comprises the polynomials vanishing at q and has dimension n. The natural map

    H¹D⁰(X_n,X_m) → Ext¹_P(C_n,O)

is an isomorphism. Indeed the kernel of H¹D#→Ext¹_P(C_n,O) is spanned by the inclusion B_n→O. That inclusion is nonzero, hence invertible on fibers, at q. Both groups on the displayed line have dimension n.

The evaluation of v_n at p is the chosen unit, so A(X_n,X_m) is the fiber of

    RΓ O(m−n) → RΓ O(m),     f ↦ f x^n−x^m f(p).

When m>n, ker H⁰ is zero. A kernel element would equal x^(m−n) times its value at p, so its value at p vanishes. There is no higher cohomology on either side. Therefore H¹ A has dimension n and is its only cohomology. When m=n, the comparison is zero on constants. In this case H⁰ A=k and H¹ A has dimension n+1.

Forget the p comparison in A and apply the exact cone functor to the morphism of u arrows. This gives a natural map A→RHom_P(C_X,C_Y). Its composite with μ sends h to e_Y h because the morphism of u arrows factors through 0→C_X. For m≥n the homomorphism

    Ext¹_P(C_n,O) → Ext¹_P(C_n,C_m)

induced by e_m is an isomorphism. At p it is the map k[t]/t^n → (k[t]/t^m)/t^n which sends 1 to 1 in the chosen local frames. Consequently μ is injective on H¹ at all m≥n. At m>n the dimensions already imply an isomorphism, and at m=n the cokernel has dimension one. In summary, K(X_n,X_m) is zero at m>n, while K(X_n,X_n) has scalar cohomology in degrees zero and one only.

## The polynomial complex in both orders

Write S^d=k[x,y]_d and put S^(−1)=0. The exact complex

    0 → O(−n) —(−y^n,x^n)→ O² —(x^n,y^n)→ O(n) → 0

also holds for n=0. Use it to compute RHom(J_n,J_m). The two-term complex for A has degree-zero terms (a,b,λ)∈S^m⊕S^m⊕k. Its differential has degree-one components

    (−y^n a+x^n b, a−x^m λ, b(p)−λ) ∈ S^(n+m)⊕S^m⊕k.

Here the evaluation at p uses y as local frame. Eliminating a and λ gives A as the two-term complex S^m→S^(n+m), b↦x^n b−y^n x^m b(p). The cone model for C_n uses the first summand of O² mapping to J_n and e_n uses the second. Consequently D# is represented by the degree-one relation variable S^n from O(−n), and the chosen nullhomotopy of h e_n is the zero component on the second generator. The map μ on that variable is multiplication by y^m in the relation component of A, with zero in the other two components. Equivalently, represent the augmented map O⨁O→J_n by the displayed resolution with its two standard lifts. A higher map on the relation summand then extends by zero on both lifts and is postcomposed by v_m. Evaluation at q excludes the monomial x^n in this source. Choosing the sign of that relation variable, K is therefore the two-term complex

    S^m ⊕ y S^(n−1) → S^(n+m),
    (b,a) ↦ x^n b − y^n x^m b(p) + y^m a.

Removing the injective last summand discards precisely the monomials of x-exponent less than n. Identify the remaining quotient with S^m by dividing its monomial basis by x^n. For m<n the remaining map is the identity. For m>n it is I−x^(m−n)y^n·ev_p, which is invertible since the rank-one correction squares to zero. For m=n it is I−y^m·ev_p and has a scalar kernel and cokernel. Hence K(X_n,X_m) is zero for all unequal indices, with scalar cohomology in degrees zero and one at equality.

## Representation by one endofunctor

Let i(V) be the free-source object (V,V⊗O²,ι₁,ι₂). Put

    Ω_X=(V_X, J_X ⊕ V_X O(p), (u_X,0), (v_X,s_p)),

where s_p:O→O(p) is the canonical inclusion. A(X,Y)=RHom_D(Ω_X,Y). This follows by eliminating the extra map V_X O(p)→J_Y, whose restriction along s_p is the derived kernel of restriction at p. Also D⁰=RHom_P(B_X,V_Y O(−q))[−1]. Serre duality identifies this with RHom_D(i(S_X),Y) for S_X=RΓ(B_Xω(q))[2]. Thus K(X,Y)=RHom_D(P_X,Y), for P_X=fib(Ω_X→i(S_X)), the map being the Yoneda dual of μ. At a mark S_n=k^n[1], so P_n is an ordinary diagram with scalar vertex k^(n+1) and curve vertex an extension of O(n)⊕O(1) by O^(2n).

The underlying category D is the derived category of the ordinary hereditary quiver with two sources sending two arrows each into the same middle sink, up to passing to the opposite quiver. Indeed the source projective i(k) and j(O), j(O(1)) for the curve-only embedding j form a tilting collection. The only distinct pairs with nonzero Hom are the two-dimensional Hom(j(O),i(k)) and Hom(j(O),j(O(1))).

The defining finite diagram has an enhancement of the operation (V,J,u,v)↦(V,J(1),xu,yv). Its marked orbit is X_n. The calculation concerns the marked **mixed** coefficient K. The groups RHom_D(X_n,X_n) have Euler characteristic −2n, whereas [P_n]=(n+1)[P₀]. Neither family alone in this chart has the required forward orbit and actual compact left return. A self-mapping realization of K, or another presilting construction based on it, is still required.
