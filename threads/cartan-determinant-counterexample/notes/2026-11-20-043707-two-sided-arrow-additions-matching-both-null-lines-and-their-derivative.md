# Positive packets align both kernels and the first radical layer in the fully doubled model

Date: 2026-11-20T04:37:07+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

The source algebra is the uniformly doubled eight-return mixed-route model, with short path of length 2, long path of length 4, and eight return paths of length 2. Old degree-zero blocks are stabilized by isolated vertices before padding.

**Result.** There are 41 positive ordered elementary arrow packets on the left and 29 on the right, and a single transposition of two added vertices A,B, for which the padded matrix K has all the following properties.

* Its entire degree-one coefficient commutes with the transposition.
* At every root of f(t)=1−2t² both null lines lie in the anti-invariant line spanned by b=e_A−e_B. At every root of h(t)=1+2t²−4t⁴ both null lines are fixed.
* At both roots of f the scalar derivative on the anti-invariant line agrees with f′, namely bᵀK′b=2f′.
* Its degree-two entries from the added vertex a1 to A,B are 0 and 2. Thus the packets meet these necessary conditions but still fail the full polynomial symmetry.

The proof includes a procedure to scale the null vectors by arbitrary units modulo f while keeping their required characters at the other four roots. All computations concern integer matrices, independently of the coefficient field of the source algebra.

## Positive operations and root directions

For an ordered elementary padding I+mtE_ij, put y=−t. Its inverse adds m y times coordinate j to coordinate i. Every sequence of such positive coordinate additions describes inverse right padding. Likewise every sequence describes inverse-transpose left padding by transposing the individual arrows and reversing the appropriate order. The accompanying script writes the two resulting lists in their order of action on the two null vectors.

Write s=y². In the endpoint coordinates u,v, the original right null vector is x=(−s,1) and its left null vector is z=(1,−s), both extended by zero at every other vertex. At a root of fh these span the complete null lines. This follows from the endpoint block of the radical Hilbert matrix,

    [ 1+PF    C+P+PFP ]       C=t², P=t⁴, F=8t².
    [ F       1+FP    ]

Here 1+PF=CF at a root and each internal row or column eliminates with a unit pivot. See the [one-sided calculation](2026-11-20-042302-one-sided-padding-and-the-kernel-at-the-negative-conjugate-root.md) for the route proof. Appending isolated coordinates does not alter these assertions.

Create fixed vertices a1,…,a5. Before changing the endpoints, set a1=y(v+2u)=yf and then a_j=y a_(j−1), so a_j=y^j f. In this paragraph coordinate assignments to initially zero entries denote positive shears. Next add 2y times u to v, then y times the new v to u. The new coordinates are

    W_u=−y²+y−2y⁴,      W_v=1−2y³.
    W_u+W_v=f(1+y+y²),   d=W_u−W_v=−1+y−y²+2y³−2y⁴.

For each coefficient d_n of d add 2|d_n| y times a_(n+1) to u if d_n>0 and to v otherwise. Their difference is now d+2y² f d=h d, so the pair is equal modulo h. Modulo f their sum is zero, all a_j vanish and its first coordinate is y−1. For the left null vector start with the roles of u,v interchanged. Its coefficient on the ordered difference e_u−e_v at f is 1−y, and its two endpoint values are again equal at h.

## Scalar test on a one-dimensional complementary space

Suppose K=LHR commutes with the sole transposition A↔B, with f on its anti-invariant line. The equality of its anti-invariant eigenvalue with f follows from the allocation of the roots and its value 1 at zero. At a root a of f write

    R(a)⁻¹ x(a)=ρ b,       L(a)⁻ᵀ z(a)=λ b.

Differentiation gives ρλ bᵀK′(a)b=z(a)ᵀH′(a)x(a); terms involving L′ or R′ vanish by the null conditions. The endpoint block has adjugate −F(a)x(a)z(a)ᵀ at the root, and its determinant is fh. The other coordinates of both vectors are zero, so the endpoint derivative suffices. Since h(a)=1, F(a)=4, and bᵀK′(a)b=2f′(a), we obtain the additional necessary scalar condition

    ρλ=−1/8 mod f.

The two straightforward, symmetric choices of endpoint programs above do not satisfy it. The following positive additions correct it. Write S=ℤ[y]/(f); within the fraction field this is ℤ[1/√2]. A pair of coordinates is called a pair here whenever its values have the form (k,−k) mod f and (l,l) mod h. A parallel pair of positive arrows of multiplicity m adds m y times the source k-value to the target k-value. Crossing the two arrows adds −m y times it. Both choices preserve equality mod h. For a monomial ±m y^d, make a fresh pair, successively copying d−1 positive y multiples into pairs, perform the last addition, and erase the temporary values modulo f by crossed arrows in reverse order. Their residual values modulo h still agree. The same temporary pairs may be reused. Since 2y²=1 in S, every coefficient of S acts by a finite sum of such positive packets with d≥1.

To move a value k to a fresh final pair A,B and multiply it by a unit γ∈S, first add γk to the new pair and then subtract γ⁻¹ times its value from the old pair. All other used pairs vanish mod f, and equalities mod h persist. For the right program take γ=1, implemented as 2y². For the left program take

    γ=y+3y⁴,             γ⁻¹=24y²−16y mod f.

These equal 1/[8(1−y)²] and 8(1−y)², respectively. Now the scalars on b are ρ=y−1 and λ=(1+y)/4, giving 8ρλ=−1 mod f exactly. Only A,B are ultimately swapped; the two coordinates of each old or helper pair are fixed separately. Vanishing mod f on those fixed coordinates gives the required complementary null direction, and mod h the sole requirement is equality at A,B.

## Balancing the Gabriel multiplicities

The preceding sequences have 25 and 37 additions, counting each nonzero arrow multiplicity as one packet. Some incident degree-one multiplicities are asymmetric. Compute the total coefficient at t of LHR by adding the old adjacency and the positive packet multiplicities in their direct orientations. The old adjacency is already invariant because A,B are new. For each pair of edges interchanged by A↔B, add the deficit to the smaller one. To add an arrow i→A or i→B, place it first in the inverse-right program, where its source coordinate A or B in the row operation is zero. To add an arrow A→i or B→i, place its transpose first in the inverse-transpose-left program, which likewise reads a zero coordinate. In this example none of these preparatory additions writes to A or B. Therefore they leave the initial null vectors literally unchanged at all roots, while balancing every coefficient of t. This uses four more individual additions on each side. They are part of the stated packet counts.

The remaining requirement is an actual polynomial identity. For a single transposition with the specified factor on b it says K(t)b=f(t)b and bᵀK(t)=f(t)bᵀ for all t. The existing controls give these vector identities at both roots of f and their scalar derivative there, along with commutation in degrees zero and one. They do not imply the identities even in degree two. In the exact sequences here the coefficients of t² at (a1,A) and (a1,B) are respectively 0 and 2. This is computed just from the product LR through that order: the two tested endpoint coordinates are added vertices, where the old positive-degree Hilbert matrix has zero rows and columns.

The list builder checks both polynomial congruences. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/two_sided_kernel_packets.py

It constructs precisely the positive elementary additions, verifies the invariant and complementary congruences over the rational polynomial ring, checks the integer certificate 8ρλ+1≡0 mod f, verifies the full degree-one balance, and computes the two unequal degree-two coefficients. Producing polynomial commutation beyond these necessary tests, or excluding it for other positive packets on the even model, remains open.
