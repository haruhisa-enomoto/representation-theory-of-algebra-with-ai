# Opposite Kronecker preprojectives and four commuting directions

Date: 2026-12-05T16:39:11+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

There is an infinite self-orthogonal family over ℚ and ℂ whose labels use only the familiar preprojectives and preinjectives of the two-arrow Kronecker quiver. It gives ordinary indecomposables on a split directed algebra with **112 simples, dimension 189,744 and global dimension at most ten**. The construction explains why the same pair of classical families gives both the first-extension example and an all-positive-degree example. It also illustrates why the word “brick” matters. The first module has a 1,024-dimensional square-zero endomorphism radical.

## Put the two orientations together

Write K for the Kronecker algebra and Pₙ for its dimension-(n,n+1) preprojective, with its two coordinate inclusions. Let Iₙ be its dimension-(n+1,n) dual, with the coordinate projections. On C=K⊗K⊗K⊗K take

    Eₙ = Pₙ ⊗ Pₙ ⊗ Iₙ ⊗ Iₙ,     n≥1.

For two preprojectives Hom(Pₙ,Pₘ) has dimension max(m−n+1,0), while Ext¹(Pₙ,Pₘ) has dimension max(n−m−1,0). The preinjectives give the same formulas with n and m exchanged. Hence Eₙ has scalar endomorphisms and no positive self-extensions. Between two distinct indices the only possible group is in degree two. Its dimension in either direction is ((m−n)²−1)², also correct when the distance is one. Two factors supply Hom and the other two supply Ext¹. For example n=1,m=3 gives dimension nine. One may equally view these as the cohomology of O(m−n,m−n,n−m,n−m) on four copies of the projective line.

At two adjacent vertices in the first Kronecker direction the dimensions of Eₙ are in the ratio λₙ=n/(n+1), since the other three coordinates cancel. Fix these two vertices once and for all. The numbers 1/2,2/3,3/4,… distinguish every label. Two copies of a second extension between Eₙ and Eₘ are removed by the map

    (s,t) ↦ (s−t, λₘs−λₙt).

Its determinant is λₘ−λₙ, which is nonzero at different indices. The remaining issue is implementing those two comparisons with a single finite ordinary algebra when the coefficient algebra has global dimension four.

## Truncate the dual comparison at its third column

Let P be the tensor fourth power of the usual length-one Kronecker projective bimodule resolution of its diagonal. Use cohomological degrees −4,…,0. Write Θ=Hom_(Cᵉ)(P,Cᵉ) with exchanged sides. Its evaluation gives RHom_C(Θ⊗ᴸX,Y)=D RHom_C(Y,X). This is termwise tensor–Hom duality on the finite projective resolution. At each of the two designated vertices there is a map from Θ to P projecting the vertex summand and including it in the same summand of P⁰. Its pairing against an endomorphism is the ordinary matrix trace at that vertex. Take the difference with the two traces sent to separate copies of P, and write

    F=Cone(Θ→P⊕P),     G=F[1].

For a pair of labels the complex RHom_C(F⊗Eₙ,Eₘ) is the fiber of two copies of their old Hom complex mapping to the dual of the reversed Hom complex. For Eₙ itself the two scalars (1,λₙ) give equal weighted traces, so lift to a map fₙ:F⊗Eₙ→Eₙ. All terms of F⊗Eₙ are projective over C, so this is represented by an ordinary chain map. On different labels the reversed degree-two group enters the fiber in degree −1 and the two old groups enter in degree two. On a self-pair only the kernel of the two traces survives in degree zero. Thus the fiber of the map from the two endpoint Homs into this crossing, taking the difference of compositions with fₙ and fₘ, has zero positive cohomology. In degree two the difference of compositions is the invertible displayed matrix. On the diagonal it maps the endpoint scalars onto the single crossing line.

To make actual ordinary modules retain only the six terms in degrees −5,…,0 of G, discarding the positive degrees and their outgoing differentials. Call this quotient complex G′ and put F′=G′[−1]. The chain map fₙ factors through F′⊗Eₙ since all the discarded terms of F are in degrees at least two. For every pair of labels precomposition induces

    RHom_C(F′⊗Eₙ,Eₘ) → RHom_C(F⊗Eₙ,Eₘ).

It is an isomorphism on cohomology in degrees ≥0. Indeed the former Hom complex is the truncation of the latter obtained by retaining just degrees ≥−1, with the differential out of degree −1 unchanged. Both use ordinary Hom termwise because their source terms are projective. Degree −1 may increase. Applying the two endpoint fibers shows that every positive extension still vanishes.

Use the [ordinary quiver of complexes](2026-12-05-144840-an-ordinary-quiver-of-complexes-for-the-finite-global-dimension-bricks.md) with X on the C block and a six-term complex Z of C-modules mapping to G′⊗X. To form Mₙ put X=Eₙ. Use G′⊗X itself at the first five positions. At the final position add an extra copy of Eₙ, and put the component fₙ on the last differential into that copy. Its inclusion and projection give the short exact sequence whose endpoint fiber was just computed. Evaluation at the original C block distinguishes the labels. The kernel on ordinary Hom of the map to the two endpoints factors from the quotient of one such short exact sequence to the submodule of the next. Two kernels compose to zero. On a diagonal the endpoint scalars which lift are precisely the common scalars. Thus End(Mₙ) is local with scalar quotient and square-zero radical. This proves indecomposability for the entire family in both fields.

More explicitly, the diagonal radical is dual to the cokernel of the degree-one coboundary into degree two of the old cochain complex for (Eₙ,Eₙ). This follows from Θ¹ and Θ² in the retained crossing, with the old branches having no negative cohomology. The discarded next term had removed precisely the rank of the old degree-two coboundary. The self-pair has no old degree-two or higher cohomology, so this rank is dim C³−dim C⁴ in its calculating cochain complex. Put u=2n(n+1), v=n²+(n+1)²=u+1. Each of the four hereditary factors has dimensions v,u in its two self-Hom cochain positions. Hence the radical has dimension 4vu³−u⁴. For n=1 this is 1,024.

## Count the ordinary algebra

There are sixteen simple types in C and dim C=256. The six-term radical-square-zero oriented line has dimension eleven, hence the two diagonal blocks have total dimension 12·256. Each of the two copies of P contributes 16⁴ to the off-diagonal dimension in the quiver-of-complexes formula. Indeed in one factor the two projectives have vector dimensions 3 and 1, giving total vertex weight 3²+1²=10 and arrow weight 2·3·1=6. Tensoring the resolutions multiplies these weight polynomials. For Θ only terms 0,1,2 survive the truncation. Their combined weight is the sum of the first three coefficients of (10+6t)⁴, namely 10,000+24,000+21,600. The total is **189,744**. The simple count is 16+6·16=112. The global-dimension bound is max(4,4+5+1)=10 by the projective resolution for the ordinary complex quiver. Therefore 113 of the modules already give an oversized family. Its algebra is directed, so the [ordinary homological incidence embedding](2026-12-05-142441-ordinary-modules-of-rational-directed-algebras-embed-homologically-in-incidence-modules.md) also transports these same modules and all their Hom and Ext to a fixed poset and then a Boolean lattice.

