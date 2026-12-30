# Primitive deletion, the two sector signs and an ungradable ADR family

Date: 2026-11-19T23:56:47+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

The finite polynomial identities used to distinguish the vertices were checked by exact arithmetic. This note uses the established four-vertex socle-deformation presentation. The compatible Hochschild class is unnecessary for the obstructions.

## Two necessary sign conditions

Let H be the Cartan matrix of a split finite-global-dimension algebra R, and choose a primitive q with qRq=k. Put f=1−q. Ordering q last gives

    H = [[G,u],[vᵀ,1]],       S=G−uvᵀ.

The quotient B=R/RqR and the kernel K of fRq⊗qRf→fRf have signed matrix C(B)−dim K=S. In particular any common permutation symmetry of B and K must commute with S. The arguments below require only this numerical symmetry. Suppose det H=+1, as holds for all the hosts considered below.

If an involution on S has negative invariant determinant, the anti-invariant determinant is negative as well, since their product is det S=det H=1. Consequently both restrictions have a negative real eigenvalue, counting multiplicity in the full S. Also the real symmetric part of H must have negative index at least two. In fact, the + and − eigenspaces of the permutation involution are orthogonal for the symmetric part of S. Each restricted matrix of negative determinant has a real negative eigenvalue, and a real eigenvector gives a strictly negative value of its symmetric part. Their span is a negative two-plane. The embedding x↦(x,−vᵀx) identifies the bilinear form with matrix S with the restriction of the form with matrix H, since H(x,−vᵀx)ᵀ=(Sx,0)ᵀ in column notation. This proves the negative-index assertion. In particular it rules out all hosts whose projective Euler form has negative index at most one, irrespective of gradings. The inertia is invariant under derived equivalence because the Euler form on perfect complexes is preserved up to integral congruence. For example any presentation derived equivalent to a path algebra with at most one adjacency eigenvalue greater than two satisfies the inertia restriction: in the simple basis its symmetrized Euler form is I minus half the undirected adjacency matrix, with arrow multiplicities.

There is also a polynomial test directly on old corners:

    p_q(t)=det(tI+S)=Σ_(J⊆vertices(f)) t^(|f|−|J|) det H_(J∪{q}).

Indeed the right side is the expansion of det(H+t diag(I_f,0)), and elimination at q gives the middle expression. Two negative sector signs require at least two positive real roots of p_q, with multiplicity. In particular at least one intermediate coefficient must be negative, since p_q(0)=1 and the leading coefficient is one. Thus some cardinality has a negative *sum* of principal corner determinants containing q. A single negative corner determinant does not imply this test is passed.

## The ungradable hosts

Start with Zeng's commutative local ten-dimensional algebra on x,y,z, with radical fourth power zero, xy=z³, yz=x³, zx=y³ and the pure powers through degree three as radical basis. For any integer r≥0 attach r independent length-three rays, each with pure powers through degree three and all mixed products zero. Assign residues 1 to x,y and all new generators and residue 2 to z. Take the based cyclic cover Λ_r on ℤ/4 and put R_r=ADR(Λ_r). Its sixteen primitive summands are T(i,a)=e_iΛ_r/e_iJ^a for i mod 4 and 1≤a≤4. These are finite-global-dimension quasi-hereditary hosts.

The [original four-vertex construction](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-141606-nonlocal-adr-corners-of-a-four-vertex-socle-deformation.md) proves non-gradability for r=0. Its argument extends to the new rays. A grading torus fixes the primitive idempotents after conjugation. In the tangent space of residue-one arrows from each vertex, the product of distinct axes vanishes in radical degree two and the individual squares are independent. Comparison with a diagonal coefficient at the next vertex, nonzero at the identity, forces every off-diagonal torus coefficient to vanish. The residue-two tangent space has a sole axis. In a positive grading the weights along x,y,z would be positive. Comparing the coefficients of the prescribed pure cubes in the lifted mixed relations and summing the weights over the four starting vertices gives X+Y=3Z, Y+Z=3X, Z+X=3Y. Corrections in radical degree at least two can only give cubes of the initial participating axes in these products. Extra axes have zero mixed products. The three equalities contradict positivity. The ambient ADR algebra contains Λ_r, up to passage to its opposite, as its corner on all full-length summands, so it too cannot be positively graded.

In source-row convention the old Hom dimensions are

    H_((i,a),(j,b)) = 1_(i=j,a≥b)
        + Σ_(d=max(1,b−a))^(b−1) [(2+r)1_(i=j+d mod 4)+1_(i=j+2d mod 4)].

A map is the image of the cyclic generator. Every pure coefficient of length at least b−a in the target is killed by the a-th radical power. Conversely a coefficient of a smaller pure length is detected in its first nonzero layer by multiplication on the same ray. The independent new rays have the same length as x,y and the same residue. This gives the formula above from the coefficient calculation of the cited construction.

The only summands with qRq=k have length one or two. For lengths three and four the coefficient z² returns to i. Rotating the four original vertices leaves just q=(0,1),(0,2) to consider. For either deletion S has trivial vertex permutation group for every r≥0. In particular no pair of old vertices can be swapped by a symmetry of B and K.

Here are the polynomial checks. Color vertex x by (S_xx, Σ_y S_xy, Σ_y S_yx). For q=(0,2), take all 105 unordered pairs of the remaining fifteen vertices and the monic gcd of their three color differences in ℚ[r]. The gcds and multiplicities are

| gcd | multiplicity |
|---|---:|
| 1 | 95 |
| r+2 | 5 |
| r+15/4, r+1, r+17/5 | one each |
| r²+22r/5+17/5, r²+27r/5+34/5 | one each |

They are all positive for r≥0. For q=(0,1) the counts are 93 copies of 1, four copies of r+2, two each of r+10/3 and r+1, and four zero polynomials. The pairs with zero gcd are exactly those within {(1,1),(2,1),(3,1)} and the pair {(1,3),(3,3)}. Hence the singleton color at (0,2) is fixed for all r. Include S_(x,(0,2)) in the color. The new list of 105 gcds consists of 99 copies of 1, four of r+2 and two of r+1. No colors can then agree at a nonnegative parameter.

The [standalone arithmetic check](../../../experiments/cartan-determinant-counterexample/verify_cyclic_adr_schur_symmetry.py) generates the Hom matrix from the displayed expression, takes the two Schur complements and computes these gcds. It also gives two distinctions relevant to construction. At r=0 the coefficients of p_q are strictly positive for both deletions, despite negative diagonal entries of S when q=(0,2). At r=3 and q=(0,2), in contrast,

    p_q(0)=1,       p_q(1/2)=−66891081/32768,       p_q(1)=799432.

Thus this explicit ungradable host has two distinct negative real Schur eigenvalues and passes the root test. It fails the symmetry test. The failed condition in this example is determined by the signed dimensions before one asks for a symmetry of the relative Hochschild class.

Run `uv run python experiments/cartan-determinant-counterexample/verify_cyclic_adr_schur_symmetry.py`. The symbolic replay gives the pairwise polynomial gcd counts and the evaluated characteristic pencils.
