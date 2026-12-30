# A two-term complex preserved by an expanding Kronecker substitution

Date: 2026-12-12T16:05:00+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Over any field k let A be the Kronecker algebra with 17 arrows from vertex 0 to vertex 1. There are a k-linear exact endofunctor F of its module category and a bifunctorial two-term complex C(X,Y) such that

    [F] = ( 1 1 ),        C(FX,FY) ≃ C(X,Y).
          ( 4 5 )

Here the first matrix is in the simple basis. The second assertion is an explicit decomposition up to an invertible two-term summand, natural in both entries. The two terms of C are

    Homₖ(X₁,Y₀)²  →  Homₖ(X₀,Y₁)².

The map is a sum of precompositions and postcompositions by arrows. This gives an invariant complex with nonzero Euler form, although F cannot preserve both ordinary Hom and first extensions. It provides a calculation for adding generators in degrees −1 and −2 when seeking a fully faithful action in three extension degrees.

## Two matrix arrangements

More generally take b≥2, a multiple n of b with n/b+2b ≤ nb, and 2n+1+2b² arrows. Use the names

    g_{i,t}   for i∈{0,1}, 1≤t≤n,
    e,
    l_{uv}, r_{uv}   for 1≤u,v≤b.

Use coefficients D_{uv}(a,c) indexed by two arrows and u,v=1,…,b. Define

    δ(X,Y)(h)ᵤ = ∑_{v,a,c} D_{uv}(a,c) Y(a) hᵥ X(c)

for h in the sum of b copies of Homₖ(X₁,Y₀), with codomain b copies of Homₖ(X₀,Y₁). Write C=(source → target). To specify the coefficients, group the n positions into consecutive groups of size b, with t=(d,t′) where 1≤t′≤b. Let P be the permutation on bn coordinates exchanging the copy number and the position within the group:

    P_{(u,t),(v,s)}=1   if t=(d,v), s=(d,u) for some d,

and zero otherwise. Use

    D_{uv}(g_{i,t},g_{j,s}) = P_{(u,t),(v,s)}    for every i,j,
    D_{uv}(e,l_{uv}) = D_{uv}(r_{uv},e) = 1,
    D_{uv}(e,e) = δ_{uv},

with all other coefficients zero.

Let K be the matrix of the same coefficients with the arrow indices exchanged,

    K_{(u,c),(v,a)} = D_{uv}(a,c).

Then rank K ≤ n/b + 2b. Indeed each of the n/b groups in the g part gives the outer product of the indicators s′=u and t′=v with positions in that group. The two choices of each arrow label i,j just repeat this matrix. The remaining entries use b columns with a=e or b rows with c=e. Choose matrices L,R satisfying

    K = − L P⁻¹ R,                                                   (1)

using the rank bound and the nb intermediate coordinates. This is ordinary matrix factorization over k. The coefficients were all fixed before taking it.

## Substitution

On spaces use

    (FX)₀ = X₀ ⊕ X₁,
    (FX)₁ = (kⁿ ⊗ (FX)₀) ⊕ X₁.

Call the last summand extra. Send g_{i,t} by projection onto Xᵢ followed by its inclusion at position t of the common part. Send e by projection onto X₁ followed by inclusion in the extra part. Both remaining types of arrows act only from X₀ to the common copies of X₁. In position s or t respectively use

    (FX)(l_{uv})ₛ = ∑_c L_{(u,c),(v,s)} X(c),
    (FX)(r_{uv})ₜ = ∑_a R_{(u,t),(v,a)} X(a).

The formulas include the old l and r arrows in the sums. They use no recursively defined matrices. The direct sum formulas on maps give an exact functor by naturality.

## Elimination

Split the inputs of δ(FX,FY) into the common part (maps out of the common part of (FX)₁) and the extra part. Split the outputs using the common and extra parts of (FY)₁. The common-to-common block is P on nb copies of Homₖ((FX)₀,(FY)₀). Indeed summing over i,j in the g terms takes all four blocks of each map. No type of term containing e contributes to this block. The extra-to-extra block comes only from e,e. It is identity on the b copies of Homₖ(X₁,Y₁) and zero on all other blocks.

The maps from extra inputs into common outputs use only the terms r_{uv},e, so the common outputs produced are supported from X₁ to Y₁. The maps from common inputs to extra outputs use e,l_{uv}. Split off the invertible block P by the two triangular changes of coordinates giving the Schur complement. In the remaining differential only the summands of the extra inputs

    hᵥ: X₁ → Y₀

survive the r action, and only the summands of the extra outputs X₀→Y₁ can occur in the correction term. On these summands the differential is the stated δ(X,Y), since the coefficient of Y(a) hᵥ X(c) in output u is precisely the (u,c),(v,a) entry of −L P⁻¹ R. This calculation is natural in X and Y.

The extra-input and extra-output copies of Homₖ(X₁,Y₁) thus split off as another identity complex. The rest is exactly C(X,Y).

In particular F preserves the Euler form b(x₁ y₀−x₀ y₁) of this complex on dimension vectors x,y. For b=2,n=4 one gets the announced 17 arrows and matrix. The ordinary Kronecker Euler characteristic on the first simple is 1 and on its image is 1+n²−(2n+1+2b²)n, by the vertex and arrow resolution. Thus this functor cannot preserve ordinary maps and first extensions together.

## Interpretation by extra arrows

One may adjoin arrows hᵥ:1→0 of degree −1 with zero differential and wᵤ:0→1 of degree −2 with

    d wᵤ = ∑_{v,a,c} D_{uv}(a,c) a hᵥ c.

Substitute the displayed matrices for the ordinary arrows, expanding each h,w into a matrix of independent graded generators. For a generator from i to j take generators from α to β for all entries from a copy of X_α in (FX)ᵢ to a copy of X_β in (FX)ⱼ. Extend the differential by matrix multiplication, using the old arrow symbols in the matrices. Then those other generators reduce by invertible linear changes over the old path algebra and cancellation of identity pairs to the same h and w with exactly the initial differential. This follows from the preceding block calculation directly: the common block and extra identity blocks have scalar inverses, and the two triangular changes just precompose or postcompose a matrix of entries by old arrows. A contractible pair with one differential equal to the other generator, absent from all other differentials, may be deleted quasi-isomorphically by the word filtration by occurrences of such pairs.

This last statement only concerns the extra generators. Extending the same cancellation to the deformation of the ordinary quiver presentation is a separate condition. No fully faithful derived endofunctor or conclusion about regular injective dimensions is obtained here.
