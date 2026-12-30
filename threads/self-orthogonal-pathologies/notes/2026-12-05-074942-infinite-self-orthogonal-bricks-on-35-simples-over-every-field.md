# Infinite self-orthogonal bricks on 35 simples over every field

Date: 2026-12-05T07:49:42+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Over every field one split algebra of dimension **1,462** and global dimension at most **five** with **35 simple types** has an infinite self-orthogonal family of absolutely scalar bricks. The Hom space between any two members is one-dimensional. The family includes arbitrarily many members of the same vector as that vector varies on a fixed algebra in positive characteristic, using the variant specified below. The construction and notation use the [invariant and coinvariant marks, including the right cover and its dimension calculation](2026-12-05-073005-infinite-families-of-absolutely-scalar-self-orthogonal-bricks-over-every-field.md).

## A one-sided product gives 35 simple types

This supersedes the rank and dimension bounds above. All of the absolutely scalar F04 labels exist over every field on a single split algebra of dimension 1,462 with 35 simple types and global dimension at most five. The same-vector statement in characteristic p has the same rank and global dimension and algebra size 17p²+249p+896.

Use C alone as the source block with P_i=X_i, and H=B⊗C as the target with V_j⊠Q_j=U_j⊠X_j. The three mixed tests on (P,V⊠Q) now read

    A=vV⊗RHom_C(P,Q),             D=rQ⊗RHom_E(P_old,V_old),
    T=vV⊗D_k RHom_C(Q,P).

Here A maps by the root trace in C. For D pair a vector in rQ, an old map P_old→V_old, and g:Q→P by the composition

    rQ → rP → P_old(C₀) → V_old(C₀) → vV.

The same enhanced evaluations as above give the maps. At equality both H⁰ traces are nonzero (1,n_i). At inequality A has k in degree two, D is zero, and T has k in degree −2. For K=fib(A⊕D→T) this gives unequal cohomology k in degrees −1 and 2, while at equality H⁰K is the line projecting nontrivially to both branches and H¹K→H¹D is an isomorphism. Glue the two endpoints with a generator of H⁰K. On inequality the only nonzero endpoint group is degree two on the source C block. Its action on H²K, identified through H²A, is precomposition with its Ext² class at the identity branch of Q_j=X_j, multiplied by the nonzero A-component of the arrow at j. Thus it is invertible. On equality the only endpoint tangent is the target B tangent, and its action is nonzero in H¹D by the old restriction isomorphism for U_j, multiplied by the nonzero D-component. The endpoint identities surject onto H⁰K with scalar kernel. Hence every ordered RHom is k in degree zero only, and the former source endpoint X_i distinguishes all labels after any scalar extension.

The representing kernels are the ordinary functors F_A(P)=B e_v⊠P and F_D(P)=(B e_old⊗_E P_old)⊠C e_r, along with F_T(P)=B e_v⊠Θ_C P. The first two are right C-projective and take ordinary P to H-modules of projective dimension at most two. Indeed B e_old is right E-projective, takes E-projectives to B-projectives, and every P_old has projective dimension at most two over E. The target C factor in F_D is projective. The old argument places the cone coefficient in degrees 0,1, and the same universal triangle gives an ordinary tilted heart retaining the marks, with 5+30=35 simple types. Perfect Euler unimodularity again gives a split algebra. For any module in this heart, X is ordinary in C and Y has cohomology in 0,1 over H. The A,D tests from X to Y′ vanish above degree three by the improved projective dimensions. T=D_k RHom_C(Y′_v,X) vanishes above one, so K vanishes above degree three. The two endpoint comparisons vanish above degrees two and five. The final fiber is zero above degree five.

For the dimensions write b,g as in the preceding calculation (at general d with d+6 in place of 8). The new combined cover L has multiplicities 1,8d+17 at C₀,D₀ of the source C, since B e_v has dimension one. The source-column vector of Euler dimensions is

    χ_c=colsum(C_C)_c+(d+6)b_c−g_c.

For d=2 this is (12,−3,−47,−22,−24). The two diagonal dimensions in the tilting formula are now dim H+dim C, and its source Cartan is C_C. Its four terms, in the same order as above, are

    6d²+109d+460,   −21d²−61d+122,   −32d²−87d−10,   64d²+288d+324.

Their sum is 17d²+249d+896. At d=2 the four terms are 702,−84,−312,1156, giving 1,462. The corresponding d=p bounds are 1,462, 1,796 and 2,566 for p=2,3,5. All modules have ordinary endomorphism k, their ordered cross Hom remains the crossing line, and the fixed-vector multiplicity proof is unchanged.
