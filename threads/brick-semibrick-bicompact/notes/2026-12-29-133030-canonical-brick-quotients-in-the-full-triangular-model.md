# Canonical bounded quotients in the full triangular model

Date: 2026-12-29T13:30:30+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Let Λ be triangular with finite-dimensional diagonal algebras R,S and upper-right bimodule Z. Consider modules x=(U,B,X), denoting the structural data by the S-module map j:B→Hom_R(Z,U). Call x full if j is injective and the values of j span U. Suppose there are only finitely many full bricks in bounded dimensions, over an algebraically closed field. In [rectangular dual](2026-12-29-133030-a-triangular-algebra-for-the-marked-submodule-problem.md) this applies directly when Z=M, in particular with disjoint mark supports. The last paragraph discusses the distinction when M is proper.

Let P be any brick quotient of U. There is one full brick

    X_P=(P,B_P,inc),       B_P⊂Hom_R(Z,P),

such that every R-map u:U→P induces a unique Λ-map x→X_P with R-component u. The induced map is epic on a dense open subset of Hom_R(U,P). The association is functorial on the collection of brick quotients of U: every R-map P→P' induces a unique Λ-map X_P→X_{P'} with this R-component. All sizes of X_P are bounded in terms of dim P and Z alone.

Indeed for an epimorphism u the image of B by Hom_R(Z,u)j is an S-submodule B_u. Its evaluation jointly spans P since x is full. The inclusion defines a full brick with U-part P since the action on P determines every endomorphism. Two choices of image yield isomorphic bricks only if those actual images coincide, since every automorphism of P is scalar. By the bounded finiteness assumption there are finitely many possibilities. The space of maps to P is irreducible and epimorphisms form a nonempty open subset. On the maximum-rank open of the family of images, the Grassmannian-valued map must therefore be constant. Denote its value by B_P. Inclusion in this fixed image is a closed linear condition, so it holds for all u. Compatibility with maps P→P' follows by composing a generic epimorphism with the given map. This proves the assertions. In particular X_P does not map nontrivially into x when x is a larger brick, by composition with a generic epimorphism.

Dually a brick submodule Q⊂B yields a canonical full brick Y_Q over it. Every S-map Q→B induces a unique map Y_Q→x, and all maps between the tested brick submodules lift functorially. If x is an isolated full brick, (1) in [flat open](2026-12-29-133030-the-algebras-at-the-two-ends-of-a-constant-rank-factorization.md) gives a simultaneous restriction on all structural variations y at U,B. For any u:U→P and v:Q→B the map u y v is the evaluation of a morphism Y_Q→X_P. In fact write y=α X+X β, and use the lift of uα composed with the lift of v, plus the lift of u composed with that of βv.

If fullness is imposed only using a subbimodule M⊂Z, the above arguments still work for P for which the generic B_u stays jointly injective on M. One sufficient condition is Hom_R(Z/M,P)=0. Similarly use the dual condition at Q. Without such a guard, the constructed brick with injective joint action of Z can fail the stronger test for M, so finiteness of M-full bricks alone has not been invoked in that case.
