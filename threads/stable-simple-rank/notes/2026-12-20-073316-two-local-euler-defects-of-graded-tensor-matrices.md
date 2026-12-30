# Comparing the two local defects of graded tensor matrices

Date: 2026-12-20T07:33:16+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

On the projective line let V=V₊⊕V₋ be the constant bundle with ranks n,m. Take odd homogeneous matrices X,Y of degree q, even homogeneous matrices D,Z of degrees c,s respectively where c+s=2q, and a nonzero scalar binary form w of degree 2q. Suppose

    X²=wI+ZD,       Y²=wI+DZ,       DX=YD,       XZ=ZY.

An odd matrix interchanges the two blocks. For stable tensor pairs these are the projective and ordinary multiplicity matrices, the Cartan matrix and the exterior-projective error matrix, after homogenizing. A common shift may be used first to clear negative degrees. In the relative variant of the [relative width calculation](2026-12-20-073316-counting-by-the-width-of-a-relative-cartan-matrix.md) one uses T-projective Euler classes in place of ordinary composition classes. For the intertwining relations, the first comes from taking projective classes and ordinary classes of the same module. When D is generically invertible the second then follows by commuting X with its square. In general both intertwining relations hold for actual graded bimodules when the same tensor triple is decomposed in the two ways, by graded Krull–Schmidt on the external terms. More explicitly, if F is the off-diagonal kernel and F² is the shifted diagonal plus external projectives, F times the external summand and the external summand times F are isomorphic by cancellation of the same shifted F. When degrees exceed the native supports, zero entries are used in homogenization.

Form two horizontal complexes in degrees −1,0,

    H_X=[V₊ → V₋(q)],        H_Y=[V₊ → V₋(q)],

with arrows the indicated restrictions. They have maps D:H_X→H_Y(c) and Z:H_Y→H_X(s). The composites in both orders are homotopic to multiplication by −w, since the square of an odd matrix is homotopic to zero on the displayed two-term complex, using its other component. Thus both cones have finite-length cohomology supported on the zero divisor of w. At a point p let δ_D(p) and δ_Z(p) be the Euler lengths of the respective cones, alternating cohomology lengths counted with the degree-zero term positive. Then

    δ_D(p)+δ_Z(p)=ord_p(w) (m−n),
    Σ_p δ_D(p) deg(p)=c(m−n),     Σ_p δ_Z(p) deg(p)=s(m−n).

For the local identity, use the triangle of cones for composition. The cone of multiplication by −w on H_X is represented by the two terms reduced modulo w, so its Euler length is as stated, also when the horizontal maps have kernels. For the global identities compute the Euler characteristics of the cone terms via χ(O(j))=1+j. In particular if D is invertible at every zero of w and c≠0, then n=m. This applies to endpoint Cartans in the relative width theorem when w is a monomial. In the generically nonsingular case these Euler lengths for D are just the differences of the two block determinant orders, so the proof then reduces to the corresponding determinant-width test.

A bundle version on a smooth projective curve follows in exactly the same manner. Use bundles P₊,P₋ in H_X and M₊,M₋ in H_Y respectively, of ranks n,m on each side. Replace the twists of degrees q,c,s by line bundles L,A,L² A⁻¹ and take w a nonzero section of L². The local identity is unchanged. The global sum for D equals

    deg M₋ − deg P₋ − deg M₊ + deg P₊ + deg A · (m−n).

Here Riemann–Roch gives the Euler-characteristic difference directly. Thus when D is invertible on the zeros of w, its two determinant divisors have equal degree. If the matrices are singular generically the local identities still hold.
