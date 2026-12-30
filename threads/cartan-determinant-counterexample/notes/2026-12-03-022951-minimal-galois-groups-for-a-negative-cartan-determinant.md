# Minimal Galois groups for a negative Cartan determinant

Date: 2026-12-03T02:29:51+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

CDC over every field is equivalent to the conjunction of CDC over all separably closed fields and invariance of the Cartan determinant under separable quadratic scalar extension for every finite-global-dimension algebra. More precisely, whenever a negative determinant becomes positive after extension to a separable closure, there is an intermediate finite separable extension at which it is negative and flips to positive over a quadratic extension. The label group at the intermediate field can be taken to have a cyclic normal subgroup of odd order and 2-power index.

## The fixed dimensions controlling the signs

Let A have finite global dimension over k. Choose a finite Galois extension L/k realizing its full separable permutation action on the geometric simple labels, and write G for this permutation group. Let V be the real vector space on the labels. Use the matrix M of composition multiplicities after extension to a separable closure and passage to a basic representative. Equivalently take the Cartan matrix of the geometric basic algebra and divide each row by the dimension of its purely inseparable residue thickening. The [separable orbit-sum comparison](2026-12-03-014000-geometric-gradings-and-the-commutator-ideal.md) gives, simultaneously for every subgroup H≤G,

    det C(A over L^H) = det(M on V^H) = ε(H) ∈ {1,−1}.

Indeed separable extension preserves the radical and finite global dimension, and extension of projective and simple classes has identical Schur-index factors on the matching orbit sums. The real invertible matrix M commutes with G. Its full determinant is the determinant over a separable closure, including in imperfect characteristic. One may choose L inside that closure just to trivialize the labels; further separable Schur-index changes have no effect on determinants.

For the direct sum W of real generalized eigenspaces of M with negative real eigenvalues, one has ε(H)=(−1)^(dim W^H). This follows by taking H-invariants in the complex generalized eigenspace decomposition, pairing conjugate nonreal eigenvalues. Thus any integer Brauer relation among permutation characters of a subgroup K≤G gives a sign identity. Explicitly, if Σ_H n_H Ind_H^K 1=0, pairing this character with the character of W restricted to K gives Σ_H n_H dim W^H=0, hence ∏_H ε(H)^(n_H)=1.

Take K inclusion-minimal among subgroups with negative sign. All coefficients of K itself in its Brauer relations must be even. The coefficient ideal is ℤ for groups that are not quasi-elementary, pℤ for noncyclic p-quasi-elementary groups, and zero for cyclic groups. This is T. Dokchitser, *Solomon’s induction in quasi-elementary groups*, sole numbered theorem, local v1 source at `references/items/arxiv/1006.5752v1/source/arxiv-source.tex`, lines 41–81. Consequently K is cyclic or has a cyclic normal subgroup of odd order with 2-power quotient. [Primary source](https://arxiv.org/abs/1006.5752v1)

If N is normal in K of odd index then ε(N)=ε(K). Indeed the quotient acts on W^N, and its nontrivial irreducible complex characters come in distinct conjugate pairs: the Frobenius–Schur indicator of each is zero since squaring permutes a finite odd-order group and the character averages to zero. The nontrivial part therefore has even real dimension. A minimal cyclic K must consequently be a 2-group, by taking N to be its 2-Sylow. A nontrivial K of either remaining type surjects onto C₂. Any index-two kernel gives the promised sign change. If K is trivial the separable-closure determinant is already negative. This proves the asserted equivalence, with separable scalar extensions only. Over perfect fields the separably closed alternative is a split counterexample.

For further constraints let r=dim over 𝔽₂ of Hom(K,C₂). Each of the 2^r real linear characters χ of order dividing two has odd multiplicity in W: this holds for the trivial character by the negative sign at K, and for a nontrivial χ by decomposing W^(ker χ) into its trivial and χ parts. Hence there are at least 2^r negative real generalized eigenvectors counted with multiplicity. A normal odd-index step can always be discarded. A subgroup of odd index without normality need not preserve the sign.

## Why the 2-Sylow test alone loses information

There is a five-label nonnegative integral matrix with trivial, C₂ and C₃ fixed determinants all +1 and S₃ fixed determinant −1. Take its natural orbit X of size three and sign orbit Y of size two. Write J for the all-ones matrix, of the dimensions given by the block. Use

    C_XX = 2J−I,    C_XY = 2J,
    C_YX = 3J,      C_YY = 4J−I.

On the two orbit sums the matrix is [[5,4],[9,7]], with determinant −1. The complementary representations are the standard representation from X and the sign representation from Y, with C=−1 on each. A transposition fixes one extra direction, a 3-cycle fixes one extra direction, and the trivial subgroup fixes all three extra directions. In particular a cyclic Sylow 2-subgroup may miss a negative sign for the whole group. A radical-square-zero algebra realizes this matrix and is singular. The [corner trace calculation](2026-12-03-023820-the-five-simple-symmetric-group-candidate-and-its-scalar-corner.md) excludes every split finite-global-dimension realization with these label symmetries.

The same calculation gives the following constraint for the entire two-orbit matrix family. Write C_XX=aI+bJ, C_YY=cI+eJ, C_XY=fJ, C_YX=gJ. If all fixed determinants are units and S₃ alone is negative, we must have a=c=−1 by the C₂ and C₃ fixed spaces. Then

    (3b−1)(2e−1) + 1 = 6fg.

In particular b is even and e≡1 mod 3. With diagonal entries positive this forces b≥2 and e≥4. The displayed example realizes both equality bounds numerically.

## The trace of a three-cycle in the remaining strict-action family

Suppose a split algebra of finite global dimension with the two orbit types and the signs just specified exists over an algebraically closed field of characteristic prime to six, with a strict vertex-permuting S₃ action. The [skew-group character formula](2026-11-21-235200-exact-skew-group-lefschetz-determinant-and-odd-order-invariance.md) gives an additional constraint in the Eisenstein integers. A three-cycle h fixes the two Y labels and no X labels. Let A₀ be its trace on the diagonal corner at the first Y and B₀ its trace on the corner from the first Y to the second. Use complex Brauer traces in positive characteristic. A transposition exchanges the two vertices and takes h to its inverse. The h-trace matrix is therefore, up to transpose,

    [[A₀, B₀], [conjugate(B₀), conjugate(A₀)]].

Its determinant is a real rational integer and an algebraic unit by the formula, hence ±1. Modulo 1−ζ₃ the traces reduce to their integer dimensions e−1 and e. As e≡1 mod 3 the determinant is −1 mod 3. It follows that |B₀|²=|A₀|²+1. This also computes the other factors of the ordinary skew Cartan determinant: the identity factor is −1, the three-cycle factor is −1, and the transposition factor is the trace on the single X-corner fixed by that transposition. Thus the skew algebra has negative ordinary determinant precisely when this last trace is −1. The C₂ skew algebra for the same transposition gives that same sign, since its identity-sector determinant is +1. Neither condition on the trace constructs the required algebra.
