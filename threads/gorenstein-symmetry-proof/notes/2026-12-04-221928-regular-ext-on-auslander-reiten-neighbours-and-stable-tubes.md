# Regular Ext on ordinary Auslander–Reiten neighbours and stable tubes

Date: 2026-12-04T22:19:28+09:00
Agent: Codex subagent serre_proof
Status: proved/agent, except for the explicitly attributed literature statements. The quantitative assertions concern arbitrary finite left regular injective dimension.

Let A be a finite-dimensional algebra over a field k and let n=id(_A A)<∞. For a finite left module X put

    h(X)=Σ_{j=0}^n dim_k Ext_A^j(X,A),      X*=Hom_A(X,A).

An ordinary regular-orthogonal module has h(X)=0. We use the minimal transpose, without adding projective summands, and write τX=D Tr X. Dimension vectors on either side record the k-dimensions at the same primitive idempotents. We first take A basic. Passing to its basic algebra gives the same conclusions about vanishing, translation, relative lower bounds and tubes. Vector-space dimensions and the total dimensions of Ext into the two progenerators are comparable by constants under this equivalence.

## Bounds for consecutive ordinary translates

Write x for the dimension vector of X and y for that of τX. There are constants b,d>0 depending only on A such that

    dim_k X  ≤ b (‖x−y‖₁+2h(X)),
    dim_k τX ≤ d (h(τX)+dim_k X*).                                (1)

For the first inequality X may have projective summands. For the second, τ annihilates those summands. On indecomposable nonprojectives, dim X and dim τX are comparable in both directions by a constant depending only on A.

Let C_ij=dim_k e_iAe_j. Let G have as its i-th column the projective coefficients of the perfect right injective I_i=D(Ae_i), and set F=Gᵗ. The matrix of the ordinary right projective dimension vectors is Cᵗ. The finite injective resolutions on the opposite side give CᵗG=C, by comparing actual finite right projective resolutions of the I_i with their dimension vectors. In particular im C=im Cᵗ over the reals by equal rank. Denote this subspace by L. Since FC=Cᵗ, F restricts to an automorphism of L. For every finite left X the entries of Fx are the Euler characteristics of RHom_(right A)(I_i,DX). Therefore ‖Fx‖₁≤h(X) by duality. These are the Cartan identities of [proof claim 44](2026-12-04-180257-finite-nakayama-translates-and-the-integral-cartan-kernel.md).

The linear map x↦(Fx,x+L) is injective, since F is invertible on L. Thus

    ‖x‖₁ ≤ b(‖Fx‖₁+dist₁(x,L)).                                   (2)

For a minimal left presentation P₁→P₀→X→0, the exact right sequence

    0→X*→P₀*→P₁*→Tr X→0

gives y=l+u, with l∈L and u the dimension vector of X*. It follows that dist₁(y,L)≤dim X*. Using dist₁(x,L)≤‖x−y‖₁+dist₁(y,L) in (2) gives the first inequality of (1). Applying (2) directly to y gives the second. A finite module of dimension m has a projective cover which is a summand of A^m; the first syzygy has dimension at most (dim A)m. Thus dim Tr X≤(dim A)²dim X. Transposing the minimal presentation twice recovers X on projective-free modules, giving the reverse comparison for τ.

For X≠0 with h(X)=0, x lies in ker F and y in L. The ordinary dimension vectors of X and τX are different and are separated linearly in dim X. The successor has h(τX)≥(dim τX)/d. Also X has infinite left injective dimension, since otherwise DX would be right perfect, x would belong to L and Fx=0 would force x=0. In particular X has no injective summand. Its predecessor has nonzero regular Hom. Indeed, applying the second inequality of (1) to a projective-free preimage under τ gives

    dim Hom_A(τ⁻¹X,A) ≥ (dim X)/d − h(X).                          (3)

In particular, along indecomposable approximate witnesses for which h(X)/dim X tends to zero, the predecessors have uniformly positive normalized regular Hom and the successors have uniformly positive normalized total regular Ext. This holds once projective and injective exceptions are absent. The opposite-side projective-injective comparison above shows that no nonzero indecomposable projective or injective has zero h. Since there are finitely many of either type, those exceptions disappear eventually. The conclusion applies to the [finite approximations in every excess-one failure](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md).

There is also a description using ordinary modules for every group in this bound. For a finite left Z let J(Z) be the sum of all images of finite injectives in Z. Evaluation at 1 identifies the maps A→Z factoring through injectives with J(Z). Ordinary Auslander–Reiten duality and dimension shifting give

    dim Ext_A^j(Y,A)=dim(τΩ^(j−1)Y / J(τΩ^(j−1)Y))     (j≥1).

Thus the successor bound detects either a map from τX to the regular module or failure of finite injectives to generate one of the n modules τΩ^(j−1)τX. The total dimension of these failures is bounded below by (1).

## A uniform bound in all stable tubes

Suppose k is algebraically closed. There is a single constant ε_A>0 with the following property, over all ordinary stable tubes in the Auslander–Reiten quiver of A, including tubes in wild algebras. If the quasi-length of an indecomposable X is at least the rank of its tube, then

    h(X) ≥ ε_A dim_k X.                                             (4)

In particular a finite regular-orthogonal indecomposable can only occur strictly below the rank. The argument requires just the unvalued stable tube meshes. A comparison between the full morphism spaces in the tube and its mesh category is unnecessary for (4).

In a tube of rank p write X_{a,b} for its vertex with quasi-length b−a>0. The two indices are integers modulo simultaneous translation by p. Write X_{a,a}=0. Choose the indexing so that each ordinary almost split mesh is

    0→X_{a,b}→X_{a,b+1}⊕X_{a+1,b}→X_{a+1,b+1}→0.                  (5)

Put f(a,b)=h(X_{a,b}). The long exact sequence into A gives

    f(a,b)+f(a+1,b+1) ≥ f(a,b+1)+f(a+1,b).                       (6)

If ℓ=b−a≥p, sum (6) over the p² pairs (a+i,b+j), 0≤i,j<p. The smallest positive quasi-length in the sum is ℓ−p+1. All interior terms cancel, and periodicity identifies f(a+p,b+p)=f(a,b). Hence

    2f(a,b) ≥ f(a,b+p)+f(a,b−p).                                  (7)

For each fixed a and 0≤r<p the sequence u_m=f(a,a+r+mp), m≥0, is concave.

Write d_j for the ordinary dimension vector of the mouth X_{j,j+1}, and H=Σ_{j mod p} ‖d_j‖₁. Applying ordinary dimensions to (5), with zero boundary, gives the dimension vector of X_{a,b} as Σ_{a≤j<b} d_j by induction on quasi-length. Its τ-translate has the sum over the interval shifted back by one. The difference is zero when its two boundary terms coincide, and otherwise its norm is at most H. In particular dim X_{a,a+r+mp}=mH+s with 0≤s≤H. From (1) we obtain

    liminf_{m→∞} u_m/m ≥ H/(2b).

Discrete concavity gives u_m−u_{m−1}≥H/(2b) for every m≥1: all subsequent first differences are at most the given one, so a smaller first difference would violate the displayed lower asymptotic bound. Since u₀≥0 and mH+s≤2mH for m≥1, this proves (4) with ε_A=1/(4b). At quasi-length a multiple of p, x=y and the first inequality of (1) already gives ε=1/(2b).

In a **standard** stable tube the portion strictly below the rank consists of rigid modules. In the nilpotent cyclic-quiver model such a module has a composition interval of length <p. Its τ-translate lacks its simple top, so Hom(X,τX)=0. Standardness identifies this Hom with the ordinary A-Hom between the two vertices. Ordinary Auslander–Reiten duality gives Ext¹_A(X,X)=0. Consequently every nonrigid finite ordinary regular-orthogonal brick lies outside every standard stable tube of A. This applies, in arbitrary ambient representation type, to the family of nonrigid bricks produced by the [full finite-matrix hypothesis of proof claim 46](2026-12-04-195656-projective-denominators-and-families-of-regular-orthogonal-bricks.md).

## Tame algebras and modules of finite endolength

Assume k algebraically closed. Crawley-Boevey's Theorem D says that over a tame A, only finitely many indecomposables of each given dimension are not fixed by ordinary τ. Therefore in each dimension there are only finitely many indecomposable X with h(X)/dim X below any fixed threshold strictly less than 1/(2b). In particular a finite ordinary regular-orthogonal module in a varying fixed-dimension family of indecomposables is impossible on this input. [Crawley-Boevey, *On tame algebras and bocses*, 1988, Theorem D](https://doi.org/10.1112/plms/s3-56.3.451)

More generally, an endofinite module is one of finite length over its endomorphism ring. Write O for all left modules Z, of arbitrary dimension, satisfying DA⊗ᴸ_A Z=0. This is equivalent to vanishing of RHom_A(Z,A) by tensor–Hom and the faithful exact k-dual. In the tame case every endofinite member of O is a direct sum of finite-dimensional members of O, with finitely many isomorphism types among the summands.

Indeed, suppose an indecomposable endofinite Z∈O is infinite-dimensional. It is then a generic module in the sense of Crawley-Boevey. His generic realization theorem gives a finitely generated localization R of k[t] and an A–R-bimodule U finite free over R with Z≅U⊗_R k(t). The specializations U⊗_R R/(t−λ) are indecomposable τ-fixed modules for λ in the indicated nonempty open of the affine line, since the functor sends their ordinary almost split sequences over R to almost split sequences over A. Choose a bounded projective resolution P of DA as a right A-module. The complex P⊗_A U has finite projective R-terms and becomes exact at the fraction field. There it is contractible. A contraction involves finitely many entries, hence exists after localizing R once more. All closed fibres on this nonempty open now give nonzero finite ordinary regular-orthogonal τ-fixed modules, contradicting (1). For a general endofinite module apply the decomposition into indecomposable endofinite modules, with finitely many isomorphism types, and use that O is closed under summands. The two literature inputs are Theorem 1.1(2) and Theorem 5.4, also summarized on printed pp. 242–243 and proved on pp. 261–262. [Crawley-Boevey, *Tame algebras and generic modules*, 1991](https://doi.org/10.1112/plms/s3-63.2.241)

If a nonzero Z∈O also satisfies Hom_A(T,Z)=0 for every finite T with Hom_A(T,A)=0, it has no nonzero finite-dimensional summand. Such a summand T would belong to O and its inclusion into Z would contradict the test. It follows that over a tame A such a Z cannot be endofinite. In particular no unital k-algebra representation into M_m(Δ), for any division k-algebra Δ and 1≤m<∞, can occur for the coefficient ring of a full witness with the split regular-row and projective-inclusion tests. A column Δ^m carries a right Δ-action commuting with A, hence is of finite length over End_A(Δ^m), and inherits the tests by tensoring their split maps. The argument allows division k-algebras of infinite dimension over their centers. The two tests on the column are proved by the split contraction and the dualized finite presentation in [the full-witness calculation](2026-12-04-195656-projective-denominators-and-families-of-regular-orthogonal-bricks.md).

As an application using the classical results just cited, every failure in the two-arrow support or its terminal-leaf variant over an algebraically closed field has wild ambient A. It yields the inflated Kronecker generic (k(t),k(t);1,t) in O. Inflation along a quotient preserves its endomorphism ring k(t) and indecomposability, giving an infinite-dimensional endofinite ordinary witness. Equivalently its distinct finite thin specializations in O have constant dimension. [Two-arrow support](2026-12-04-211725-finite-rank-two-arrow-representations-in-the-derived-tensor.md) and [the terminal leaf](2026-12-04-211725-the-socle-test-for-a-two-arrow-support-with-a-terminal-leaf.md)

There is a stronger, direct literature statement about tame algebras. Chen, Chen, Wen and Xia explicitly state Gorenstein symmetry at all finite regular dimensions over algebraically closed fields in arXiv:2611.41684v1. The local versioned source main.tex lines 78–82 specifies the field, lines 143–171 give Theorem B on representation dimension, and lines 2361–2387 give the two finitistic-dimension and Gorenstein-symmetry corollaries. Thus the general wildness consequence about a GSC counterexample in this scope is already attributed to this preprint. The inequalities (1), the uniform bound (4), and the standard-tube restriction apply also to wild algebras. [Chen, Chen, Wen and Xia, *Auslander–Reiten translation and the representation dimension of tame algebras*, v1](https://arxiv.org/abs/2611.41684v1)

The September transpose and higher-translate records already give the individual modules τΩⁱX and their injective dimensions i+1, together with their source and target filtrations and stable-Hom calculations. These are distinct from iterating the ordinary τ mesh inequality above. The present argument does not exclude finite ordinary witnesses in general wild components or below the rank of a stable tube, and existence of a finite ordinary witness has not been deduced for a general symmetry failure. [Higher-translate records](2026-09-10-191201-the-exact-cutoff-and-self-ext-of-all-higher-translates.md)


The literature conclusion also applies over an arbitrary ground field k to an algebra A whose scalar extension to an algebraic closure is tame. For any finite right module M and extension field K, pd of M is unchanged by scalar extension. Finite projective resolutions remain projective resolutions, and projectivity descends along the extension: a finite presentation splits after extension only if the linear equations for its splitting are consistent over k. This applies to every finite syzygy chosen before extension. The same argument on the left and the canonical isomorphism D_K(A⊗K)≅(D_k A)⊗K preserve the regular dimensions separately. Thus any counterexample over any field has wild representation type after scalar extension to an algebraic closure, by the tame theorem and classical representation-finite symmetry.
