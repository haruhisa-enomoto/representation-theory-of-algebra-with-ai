# Full approximations along a preserved preprojective component

Date: 2026-12-06T23:52:03+09:00

Agent: OpenAI Codex, lead.

Status: proved/agent, pending independent audit and owner check.

Let F be a faithful exact complex-linear functor from the wild m-arrow Kronecker algebra H to an E-finite A, and assume every B_i=FP_i is a brick. Write a_i as in [the Hom recurrence](2026-12-06-230659-translation-invariant-hom-on-a-preserved-preprojective-component.md). By [the trace and mesh argument](2026-12-06-235203-the-trace-and-mesh-restrict-enlarged-kronecker-morphisms-to-one-shift.md), for i≤j the forward Hom dimensions are a_{j−i+1}+c a_{j−i}, with c≥2. The following conclusions constrain the actual modules.

First the quotient K→K' of the relative bimodule given by its preprojective left part is an isomorphism after tensor with any regular module X, or with any sufficiently late preprojective. Indeed put J=ker(K→K'); write λ=(m+√(m²−4))/2. The Tor vanishing for P_n shows J⊗P_n embeds in LF(P_n)=K⊗P_n. Every quotient of J as a left H-module has no preprojective summand, since J has no maps to any preprojective. There are finitely many possible nonzero quotient vectors (x,y); their x are positive and y/x≤λ−δ for a fixed δ>0. Every nonzero J⊗P_n is filtered by such quotients (successive images of summands in an epimorphism J^k→J⊗P_n). Its Hom from P_{n+2} has dimension at least the Euler pairing a_{n+2}x−a_{n+1}y≥δ a_{n+1}x. The trace argument bounds hom(P_{n+2},LF(P_n)) by dim A, thus J⊗P_n=0 eventually. Equivalently Hom(P_n,D(J_H))=0 eventually, so D(J_H) has only preprojective summands by the positive Euler tests on nonpreprojectives. There are no maps from a regular X to such a sum, proving J⊗X=0.

For each fixed i set X=B_i, Y=B_{i+1}, V=Hom(X,Y), h=m+c. The common kernel L of all pushouts Ext¹(Y,X)→Ext¹(Y,Y) along V has dimension c. All pullbacks along V kill precisely this same common kernel by cyclic trace and trace injectivity at the two bricks. The dual universal extension

    0 → X → Z → Y^c → 0

with entries a basis of L is, to multiplicity p=a_{n−1}, the kernel of the evaluation map from Y^{q+cp} onto B_{i+n}, q=a_n, for every n≥2. In particular this kernel is a multiple of a fixed isotype for each adjacent pair X,Y.

There is an exact sequence 0→X^p→Y^q→B_{i+n}→0: the usual projective presentation at i=0 translates along the preprojective component. Derived positive reflection sends the original triangle to a triangle of modules, hence a short exact sequence. Apply F, and call its injection f. The [free deformation argument](2026-11-28-161646-free-formal-deformations-and-the-products-of-three-bricks.md) for the brick quotient shows that at every multiple k a general matrix in Hom(X^{kp},Y^{kq}) is monic with cokernel B_{i+n}^k. It applies to the whole space of maps X^p→Y^q, whose k-by-k matrix amplifications span exactly this Hom, irrespective of the original choice of Kronecker coefficients. Applying Hom(Y,−) and using Hom(Y,X)=0 shows that at these generic matrices the kernel of the pushout coefficient matrix on Ext¹(Y,X)^{kp} has dimension kcp: the middle contributes kq and the quotient has Hom dimension k(q+cp).

For a subspace N⊂Ext¹(Y,X) write VN for the span of pushouts to Ext¹(Y,Y). The rectangular noncommutative rank formula at shape (p,q) identifies the infimum over k of the generic kernel dimension divided by kp with

    max_N (dim N − (q/p) dim VN).

For clarity, in a matrix of independent coefficients of all maps in V, any subspace of Ext¹(Y,X)^p with coordinate projections spanning N has dimension ≤p dim N, while its image span is exactly (VN)^q. The maximum shrunk-space defect is attained on N^p. The full-column blowup criterion with this defect added to the target, or the noncommutative rank theorem, gives the formula. See the [fixed matrix slope test](2026-11-28-155905-a-slope-test-for-cokernels-of-several-maps-between-bricks.md) for the corresponding injectivity criterion.

The maximum is c at each of the infinitely many distinct ratios a_n/a_{n−1}. There are only finitely many integer pairs (dim N,dim VN), so an affine function that attains this same value at two such ratios has zero slope and intercept c. Hence dim L≥c and taking N=L gives the reverse bound. For the original f, L^p is in the coefficient kernel of dimension cp, hence equals it. Extend the original Y^q→B_{i+n} to the full evaluation by choosing cp further maps from Y whose connecting classes form a basis of L^p. Its kernel is an extension of Y^{cp} by X^p, with entries exactly these connecting classes up to the common sign of the pullback convention. A change of basis of the cp copies arranges them by the p coordinates of L^p, making the extension the direct sum of p copies of Z. The argument gives the full evaluation map, without asserting that F preserves isomorphism classes of regular modules.

Thus the new presentations have scalar target endomorphisms, End(Z) of dimension 1+hc by the dual universal extension calculation, and hom(Z,Y)=h+c. For shape Z^p→Y^b the group-minus-parameter dimension is (1+hc)p²+b²−(h+c)pb. At b=q+cp it is p²+q²−mpq. Both injectivity of the underlying module map and injectivity of the map on Ext¹(Y,−) at every realized presentation are finite matrix tests. Their saturated feasible cone has rational boundary and contains the limiting irrational ratio c+λ in its interior on positive shapes. In particular some rational shapes of negative value of the displayed form are feasible. It remains open whether the cokernels at some such shape can be shown to include a brick. A nonpositive dimension count alone does not control stabilizers over End(Z).
