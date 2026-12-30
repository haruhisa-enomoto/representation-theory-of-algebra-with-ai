# Ordinary semibricks with a single positive self-extension in any odd degree

Date: 2026-12-05T08:14:27+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Every field admits an infinite family of absolutely scalar, pairwise Hom-orthogonal ordinary modules with all cross Ext zero and precisely one positive self-extension per member. Its degree can be prescribed to be any positive odd number. For degree three the ambient algebra has **15 simple types, dimension 504**, and global dimension at most four. For degree five it has **63 simple types, dimension 12,042**, and global dimension at most six. The [two marks](2026-12-05-074942-infinite-self-orthogonal-bricks-on-35-simples-over-every-field.md) and [four-simple coefficient](2026-12-05-081427-infinite-absolutely-scalar-bricks-on-24-simples-over-every-field.md) give the modules used below.

## Ordinary semibricks with first positive self-extension in every odd degree

Fix m≥1. On the five-simple C just used let S be the simple at the source mark, and f_i:X_i→S its quotient. S is exceptional and RHom_C(X_i,S) is its ordinary quotient line. From the one-point fiber for S→X_j, the map k→RHom_E(c_!R_1,A_j) hits the invariant line isomorphically and misses the coinvariant line. Thus RHom_C(S,X_j)=k in degree two only. For i≠j the map induced by f_i from this Ext² to Ext²_C(X_i,X_j) is an isomorphism: on the common crossing RHom_E(c_!R_1,A_j) it is the identity, while on the endpoint terms the only additional old RHom_E(A_i,A_j) vanishes. For i=j the composition is zero since X_i is exceptional.

Put Y_i=X_i^{⊠m}, R=S^{⊠m} and take the ordinary kernel W_i of the surjection f_i^{⊠m}:Y_i→R. The induced RHom(R,R)→RHom(Y_i,R) is an isomorphism, hence RHom(W_i,R)=0. The kernel triangles give

    RHom(W_i,W_j) ≃ RHom(W_i,Y_j)
                  ≃ cofib(RHom(R,Y_j)→RHom(Y_i,Y_j)).

The first term of the cofiber is a single line in degree 2m. On different labels it maps isomorphically by the tensor product of the preceding Ext² identifications. On equal labels it is zero against a target k in degree zero. Thus all W_i form an infinite ordinary semibrick of absolute scalar objects, all Ext between different members vanishes, and the only positive self-Ext has degree 2m−1 and dimension one. This holds after every field extension. The d=p orbit choice gives the same unbounded prescribed-vector multiplicities in each resulting semibrick. The argument is right mutation through the exceptional product source; its kernel is an ordinary module. Compare the left-mutation calculation in the December 5 06:13:17 ARC tensor-power note.

The product root is a source, and W_i vanishes there. Its deletion preserves the derived Hom of all modules supported off that source: the left projectives starting in the remaining full subcategory have zero root component, giving the same projective resolutions. The resulting split algebra has 5^m−1 simples and dimension (3d+20)^m−(d+6)^m, subtracting the size of the product-root projective column. At uniform d=2 this is 26^m−8^m. Its global dimension is at most 2m. In particular any prescribed finite initial range of positive degrees can be made to vanish over each finite field while all cross Ext vanish in every degree, and only one positive self-Ext remains per member. This does not settle F08 in positive characteristic.

## A limitation on moving-label crossed extensions

Suppose a proposed crossed-extension model starts over a split finite-dimensional algebra B of finite global dimension. Let Φ be its single perfect coefficient functor, and suppose the r-th column for X_i,X_j is RHom_B(Φ^r X_i,X_j) up to a uniform shift ar. If for every pair in an infinite subset these columns vanish in full cohomology for sufficiently large r, with the cutoff allowed to depend on i,j, then finite bar filtrations on each pair cannot yield complete orthogonality with scalar identities there.

Indeed put V=K₀(B)⊗ℚ, n=dim V and M=[Φ]. For each fixed pair the Euler sequence e_r=<M^r[X_i],[X_j]> is eventually zero. By the decomposition into the nilpotent and invertible parts of M, e_r=0 for r≥n: on the invertible part its linear recurrence has nonzero constant term and hence vanishes backwards from any eventually zero tail. Its nilpotent part vanishes after n steps. Thus the finite pairwise bar Euler sum equals <P(M)[X_i],[X_j]> for a single polynomial P of degree less than n, regardless of the pair. All finite submatrices have rank at most n. An infinite diagonal of nonzero ordinary endomorphism dimensions contradicts that bound. In particular a strategy that moves supports entirely out of reach after a finite number of steps for each individual pair cannot suffice. The same elementary Euler argument already excludes a smooth seed on infinitely many indices with Hom⁰=k only on the diagonal and Hom³=k only along a permutation moving infinitely many labels, all other groups zero: the matrix I−P has unbounded rank on finite supported restrictions. An infinite-global-dimension seed or additional higher groups require separate analysis.


Using the four-simple version gives 4ᵐ−1 simples and dimension 23ᵐ−5ᵐ. For m=2 and 3 these give the numbers above.
