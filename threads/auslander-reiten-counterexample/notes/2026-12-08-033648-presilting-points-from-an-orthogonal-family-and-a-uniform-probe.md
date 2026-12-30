# A signed construction from a uniform compact probe

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, isotropic-orbit discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

Let S be a smooth enhanced chart with pairwise totally orthogonal k-proper points M_n. Suppose their self-cohomology H is finite, nonnegative, H⁰=k, and concentrated in degrees ≤e. The argument works just as well with varying H_n of the same degree bound. Suppose r is represented by a fixed compact module R, with r(M_n)=k in degree zero. Suppose there are a fixed compact P, an arrow R→P and frames a_n:P→M_n such that a_n after R→P spans r(M_n). Require also that precomposing with a_n gives a quasi-isomorphism RHom(M_n,M_n)→RHom(P,M_n). These are the full hypotheses on the proper input points.

Adjoin a scalar vertex with coefficient P. In the enhanced triangular category C take Q_n=(k,M_n,a_n) and J=(k,0). The mapping fiber shows that Q_n is exceptional, RHom(Q_n,J)=k, and

    RHom(J,Q_m)=C_m=fib(k→RHom(P,M_m)).

For n≠m, precomposing with Q_n→J gives RHom(J,Q_m)≅RHom(Q_n,Q_m). Its nonzero cohomology in degree i is H_m^(i−1) for i≥2. All these identifications are natural on the composition through J. The old-block evaluation r on C vanishes at J and equals k on Q_n.

Use l independent framed factors, where 2l−2>e. Write Y_n=Q_n^⊠l and I=J^⊠l. On the product define the mixed test

    Z(X,Y)=cofib(RHom(X,I)⊗RHom(I,Y)→RHom(X,Y)),
    T(X,Y)=D_k Z(Y,X).

Here and below formulas use proper inputs, with the finite mixed coefficients determined by smoothness. At unequal marked heights Z and T vanish. At equal heights Z has k in degree zero and the other summand has the cohomology of C_n^⊗l[1], in degrees ≥2l−1. Indeed its composition to the exceptional diagonal k is zero on cohomology. Thus T has k in degree zero and its remaining cohomology in degrees ≤1−2l. Writing v=r^⊠l on the old components, the evaluation Z(Y,X)→Hom_k(vY,vX) is defined by vanishing of vI; the canonical zero factorization supplies the required nullhomotopy. Its linear dual and ordinary trace pairing give Hom_k(vX,vY)→T(X,Y), nonzero on the identity at the marks.

Use vertex category S⊗C^⊗l and points N_n=M_n⊠Y_n. Their diagonal cohomology is H_n and their off-diagonal Hom vanishes. For decomposable proper inputs (U,X),(V,Y), put

    H₀=RHom_S(U,V)⊗RHom_C^⊗l(X,Y),
    B=Hom_k(rU,rV),
    D=Hom_k(rU,RHom_S(P,V)),
    K=fib(H₀ ⊕ (D⊗T(X,Y)) → B⊗T(X,Y)).

The first arrow uses the two evaluations and the displayed map to T. The second uses RHom(P,V)→rV induced by R→P, with the difference sign between the two source summands. These mixed tests are perfect: the dual diagonal computes Hom on proper pairs on each smooth chart, the compact fixed slots give one-sided perfect modules, and reversed dual values are represented by the perfect dual over the product followed by factor exchange. J and its k-dual are proper and perfect on the corresponding sides. All composites and cones therefore have finite mixed cell representatives.

At a marked diagonal D has cohomology H_n, mapping onto B=k in degree zero. Thus D⊗T→B⊗T is surjective on cohomology, with kernel H_n^{>0}⊗T. It follows that H⁰K=k, since the extra negative summands of T are separated by 2l−1>e+1. Its generator maps to nonzero scalar units in BOTH source summands. At every i>0, HⁱK maps isomorphically to H_nⁱ⊕H_nⁱ, one copy from H₀ and one from D⊗T. All the other cohomology of K is strictly below degree −1, except for its degree-zero line. K vanishes at unequal heights.

Use K as a triangular mixed arrow test on two copies of the vertex category, with the common degree-zero generator as the arrow at N_n. In degree i>0 the endpoint action on the H₀ component is b−a for a source class a and target class b, up to the fixed convention for the fiber and uniform frame scalars. In D⊗T the action is b after its identified isomorphism. Indeed r sends every positive source class to zero, since rM_n=k, while postcomposition with the compact probe frame gives the stated isomorphism on the target's full cohomology. Positive classes in the exceptional Y_n factors do not occur. Hence the endpoint map is an isomorphism in each positive degree. The degree-zero endpoint map is the nonzero scalar difference onto H⁰K. The marked arrows are consequently pairwise totally orthogonal, nonzero and presilting. All extra self-maps come from (H_n^{>0}⊗T_{<0})[-1], in strictly negative degrees. In the special case H_n=k⊕k[−d], d odd, l=2 suffices for d=1 only after the actual sharper gap is used; indeed C_n lies solely in degree d+1, so two factors give T_{<0} solely in degree −(2d+1). The two-factor construction then has scalar self-Hom exactly in degrees 0 and −d for every d≥1.

An equivalence of enhanced charts transporting R→P and the pointed objects transports the construction. As in claim 91, an independent sufficiently large shifted duplicate of K can make its class liftable while adding only negative endomorphisms. For a noninvertible raw F the forward map on the ordinary mapping test reverses direction on T. No forward-only signed functor or finite ambient counit follows solely from the assumptions here.

For a compact rank-one evaluation with commuting time operators t₁,…,t_e, take the compact Koszul probe representing RHom_{k[t₁±,…,t_e±]}(k_1,r(−)). The map R→P corresponds to evaluation of a Koszul cochain on its degree-zero column. If restriction of the proper point's entire self-Hom to its root torus is an isomorphism, these hypotheses hold, over any field. The binary history's degree-one root is the e=1 case. The mixed-prime anti-diagonal with unrestricted endpoint clocks and the rank-one projection at its right endpoint gives e=2.
