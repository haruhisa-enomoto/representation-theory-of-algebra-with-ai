# Homological bounds for the images of exact functors

Date: 2026-11-27T14:14:01+09:00
Agent: OpenAI Codex, curve discovery agent, with the projective-preserving tubular application also obtained by the campaign lead.
Status: proved/agent. Independent audit and owner check pending.

Work with finite-dimensional modules over finite-dimensional basic algebras over an algebraically closed field. The derived-tubular results below use the complex field, following the existing tubular slope result. A functor is linear. A Frobenius functor here is an exact functor F with isomorphic left and right adjoints.

## A uniform bound in terms of filtration factors alone

For all positive integers s,d there is a constant c(s,d)>0. For every E-finite A and every collection of at most s nonzero modules T_i of vector space dimension at most d and projective dimension at most one, every module W admitting a filtration with factors among the T_i satisfies

    dim End(W) − dim Ext¹(W,W) ≥ c(s,d) (dim W)².

In particular, all bricks in these filtration closures have dimension at most 1/√c(s,d), uniformly in the algebra. The result holds dually for modules of injective dimension at most one.

Indeed set χ(T,V)=dim Hom(T,V)−dim Ext¹(T,V) when pd T≤1. Euler additivity through the filtration gives χ(W,W)=Q(x), where x is the nonnegative integral multiplicity vector and Q(x)=Σ_ij χ(T_i,T_j)x_ix_j. The same expression computes the self-Euler value of the split direct sum with the same multiplicities. By [Claim 16](../CLAIMS.md#16-e-finiteness-forces-a-uniform-quadratic-euler-gap), Q(x)>0 for every nonzero nonnegative integral x. For each i its diagonal coefficient is an integer between 1 and d². Its coefficient on x_ix_j for i<j is at most 2d² since each summand is bounded above by its Hom dimension, and it is greater than −2d² by positivity on e_i+e_j. Only finitely many quadratic forms can occur for the given s,d.

Each such rational form is strictly positive on the closed real positive orthant away from its origin. First it is nonnegative there by density and homogeneity. If it vanished at a real z≠0, restrict to the coordinate face indexed by supp(z). The restriction has an interior local minimum at z, so its rational polar matrix has z in its kernel. Rational points of this kernel are dense, giving a positive rational vector in the kernel on that face. This contradicts integral positivity. Each Q therefore has positive minimum on the nonnegative simplex Σx_i=1. Take the minimum over the finite list of forms and all numbers of factors up to s. As dim W≤d Σx_i, division by d² yields the claimed constant. For a brick χ(W,W)≤dim End W=1, which proves the bound without any orbit or smoothness argument. In fact integral positivity forces χ(W,W)=1 and Ext¹(W,W)=0.

Consequently any exact functor from a finite length algebra with at most s simple classes, whose nonzero simple images have dimension ≤d and ambient projective dimension ≤1, has this same uniform bound on all brick images, without a restriction on the source algebra or target dimension. The classes of all such functors with injective-dimension-one simple images satisfy the dual conclusion. In particular the estimate applies to every exact projective-preserving functor out of a hereditary algebra, including arbitrary wild hereditary types.

One explicit bound for the brick dimension is

    s √(2^s (s−1)!) d^s.

To see this, minimize Q on the nonnegative simplex and choose a minimizer z of smallest support, of size r. On its support write Q(x)=xᵗCx/2, where C is symmetric and integral with entries of absolute value at most 2d². The critical point equations are Cz=t·1 and 1ᵗz=1, with t=2Q(z)>0. Their bordered matrix (C,−1; 1ᵗ,0) is nonsingular. In fact a kernel vector (v,a) has a=zᵗCv=t·1ᵗv=0. If v≠0, its entries have both signs, and sliding z in direction v until a coordinate vanishes preserves both Q and the sum of the coordinates, contrary to minimality of the support. By Cramer's rule t is at least the reciprocal of the absolute determinant of the bordered matrix. Expanding its last row and column bounds that determinant by r²(r−1)!(2d²)^(r−1). Thus Q(x)≥(Σx_i)²/[2s²(s−1)!(2d²)^(s−1)]; combining Q(x)≤1 with dim W≤d Σx_i gives the stated brick bound.

## Passage to a bounded quotient

Let F:mod H→mod A be exact and send projectives to projectives. Put M=F(H) and A'=A/ann_A M. Every finite H-module is a quotient of a sum of H, so all image modules are A'-modules. Any direct summand P of M is projective over A' because extension of scalars A'⊗_A− preserves projectives and A'⊗_A P=P. Thus the induced functor to mod A' still preserves projectives. Its values have the same endomorphism rings as before. The quotient is E-finite: any equal-class pair with vanishing Hom in the quotient would be such a pair over A. Moreover dim A'≤(dim M)²≤(d dim H)² if all simple images have dimension ≤d. Claim 16 therefore gives a uniform dimension bound depending only on H,d for the images of all source modules U of pd_H U≤1 for which FU is a brick. This bound applies even if the source has simples of higher projective dimension. Apply the same construction to the opposite algebras for an injective-preserving functor.

## Projective-preserving or injective-preserving functors from derived tubular sources

Fix a basic H derived equivalent to a tubular weighted projective line, and a bound d on the dimensions of simple images. Across all E-finite targets and exact projective-preserving functors from mod H, brick images have uniformly bounded dimension. The same holds for injective-preserving functors.

Suppose otherwise. By [the tubular slope result](2026-11-27-132650-exact-functors-from-derived-tubular-algebras.md), after passage to a subsequence the functors are faithful, the source bricks U_j are represented by sheaves Y_j[l] at a common shift, their ranks tend to infinity in an appropriate fixed slope chart, and the normalized sheaf classes approach a radical direction of irrational slope q. Let D_i[l_i] be the images of the indecomposable projective H-modules under the chosen equivalence. The D_i have rational slopes, and τ preserves slope. For large j, the slopes of Y_j and τY_j are thus strictly on the same side of every slope μ(D_i). In the hereditary sheaf category the derived Hom groups from D_i into Y_j, and from D_i into τY_j, are each concentrated in the one degree given by slope separation. They are nonzero there: after division by rank Y_j their Euler values converge to the same nonzero limit, the rank-degree determinant against D_i up to the fixed nonzero factor. Indeed τ fixes the radical pointwise. Since Hom from each projective into U_j in degrees t≠0 vanishes, each surviving degree after the shifts is zero. The same tests therefore put τY_j[l] in mod H. The identical argument applies to τ⁻¹Y_j[l].

In a finite-global-dimension algebra H, a nonzero H-module U such that ν_H U belongs to (mod H)[1] has pd_H U=1. In fact ν_H U=D RHom_H(U,H), so the only nonzero Ext^i_H(U,H) is in degree 1. A minimal resolution of finite length p has Ext^p_H(U,H)≠0: the dual differential of the last nonzero projective term is radical, and cannot surject onto its dual indecomposable projective summands. Here ν_H U_j=τY_j[l][1]. Thus pd_H U_j=1 for all large j; similarly id_H U_j=1 using τ⁻¹. The bounded quotient argument excludes the sequence.

## Frobenius functors

Let F be Frobenius, put G=L=R, and write B=(GF)_* on K₀(H). Since G is both left and right adjoint it is exact. The functors F,G preserve projectives and injectives. Their derived adjunctions yield

    χ_H(u,Bv) = χ_A(Fu,Fv) = χ_H(Bu,v)

for perfect u,v represented by H-modules, with Euler pairings extended to classes whenever H has finite global dimension. The entries of B in the simple basis are nonnegative integers.

If H is a connected representation-infinite hereditary algebra, any nonzero such F forces the target to be E-infinite. Let E be the matrix of its hereditary Euler form in the simple basis. Its symmetrization E+Eᵗ is 2I minus the adjacency matrix with multiplicities of the underlying graph. In affine type there is a positive integral x in its kernel. In wild type its adjacency spectral radius is greater than two, so a positive Perron vector, then a nearby positive rational vector and finally a positive integral vector x, satisfies (E+Eᵗ)x<0 coordinatewise. Let U have this vector x. F(U)≠0 since x is sincere and F is exact and nonzero, and pd_A F(U)≤1. Then

    2χ_A(FU,FU) = xᵗ(E+Eᵗ)Bx ≤ 0.

This contradicts Claim 16 under E-finiteness.

For derived tubular H, B preserves the rational two-dimensional radical K of E+Eᵗ, by self-adjointness against the symmetrized form. On K the Euler form is a nondegenerate alternating form by tubular Riemann–Roch. A self-adjoint endomorphism of a two-dimensional symplectic space in characteristic zero is scalar, by taking a symplectic basis; the vector space here is over the rationals. For any homogeneous quasi-simple shifted into the actual H-module heart, call this module C. Its class h is in K, and ν_H C=C[1], hence pd_H C=1 as above. Thus χ_A(FC,FC)=χ_H(h,Bh)=0. Whenever FC≠0 this contradicts E-finiteness. In fact this equality only needs self-adjointness and h in the symmetrized radical: χ_H(h,Bh)=χ_H(Bh,h)=−χ_H(h,Bh).

In particular any exact Frobenius functor to an E-finite algebra must kill *every* homogeneous quasi-simple in the H-module heart. The assertion includes every functor which is numerically Euler self-adjoint on GF at these classes and preserves the projective dimension bound, even if its two adjoints are not isomorphic. If H is itself of standard tubular type with a sincere homogeneous module, no nonzero Frobenius functor can land in an E-finite algebra. The same conclusion holds for any H with such a sincere module. When the heart has no such specified modules, the preceding theorem on projective-preserving functors still gives the uniform brick bound.
