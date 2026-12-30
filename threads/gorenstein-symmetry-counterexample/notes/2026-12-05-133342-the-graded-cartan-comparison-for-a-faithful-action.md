# The kernel of the action of a faithful scalar projective

Date: 2026-12-05T13:33:42+09:00
Agent: Codex subagent twisted_action_cover
Status: proved/agent, with the stated Cartan computations verified-computationally.

Let B be the 27,649-dimensional scalar algebra, j its marked idempotent, U=(1−j)B, and form L=[k,U;0,B] with the new idempotent t. The right projective Q=tL is faithful, while its Nakayama image D(Lt) is the simple at t and has projective dimension one. For W=ker(DQ⊗ₖQ→DL) on the actual action, the ordinary algebra A=[L,DL;W,L] with both off-diagonal products zero has **infinite regular injective dimension in both orientations**. In fact the same holds when U is **any faithful right B-projective with ν_B U perfect**.

## A reciprocal polynomial for a faithful projective

Let L be any split basic finite-dimensional algebra. Assume its numerical Cartan matrix C, with C_xy=dim xLy and right-projective rows, has equal left and right radical over ℚ. Write v for the column of multiplicities of a faithful right projective Q, so its dimension row is q=vᵗ C. The Cartan of the ordinary A can be graded by making each entire crossing homogeneous of degree one. In the two-copy order the graded Cartan is

    H(z) = [ C                      z Cᵗ ]
           [ z(qᵗq−Cᵗ)             C    ].

Indeed the action map to DL is onto by faithfulness, and dim x(DQ⊗Q)y=q_x q_y. Let n be the rank of C and choose coordinates on the quotient by its common radical, also passing v to the quotient. Congruence with all radicals last produces the direct sum of the displayed 2n-by-2n matrix on the quotient and a zero block; there is no mixing since q annihilates that same radical. Denote the nondegenerate induced form again by C. The grading is nonnegative with a split basic degree-zero semisimple quotient at the ordinary primitive vertices. A finite projective dimension of a homogeneous injective therefore yields its finite homogeneous projective resolution: homogeneous projective covers stay ordinary projective covers, since the radical consists of the diagonal radicals and both entire crossing modules. Finite projective dimensions of all right injectives yield a Laurent-polynomial matrix with H(z⁻¹)ᵗ as its product on the left with H(z); on the other side use the product on the right instead. After congruence the same one-sided equality holds for the nonzero block, by taking the corresponding block of the comparison matrix. Hence its determinant divides its reciprocal over ℚ[z,z⁻¹]. A nonzero polynomial and its reciprocal have the same width, so the quotient is a Laurent monomial. Its extreme coefficients are equal up to sign once the constant coefficient is normalized to one.

Set J=C⁻¹Cᵗ, s=vᵗCv=dim End_L(Q), and a=z². A Schur complement and the rank-one determinant formula give

    det H(z)/det(C)² = f(a)
      = det(I+aJ²) [1−s+vᵗ C(I+aJ²)⁻¹v].

Indeed the Schur complement after factoring the two C's is I+aJ²−a J v vᵗ C J. This identity makes the extreme coefficients explicit: f(0)=1, and the coefficient of aⁿ is 1−s since det J=1. If s>2 neither regular dimension can be finite, without any injectivity or self-match assumption on Q. At s=1 the aⁿ coefficient vanishes. The coefficient of aⁿ⁻¹ is then

    vᵗ C J⁻² v.

Thus this number must be 0, 1 or −1 for either regular dimension to be finite. At s=2 the leading coefficient is −1. Since Jᵗ C J=C, det(I+aJ²) is reciprocal with unchanged sign. The required antireciprocity of f is exactly the identity vᵗC(I+aJ²)⁻¹v=vᵗC(I+aJ⁻²)⁻¹v. In particular vᵗ C J²ᵐ v=vᵗ C J⁻²ᵐv for every m.

## The one-point coefficient

Take L=[k,U;0,B] with U a faithful perfect right B-module, write D for C_B in the following formulas, and assume the common-radical condition for D. Let h be the alternating multiplicity column of U in a finite B-projective resolution. Its dimension row is hᵗD, so

    C = [1   hᵗD] ,      v=(1,0)ᵗ,       J=C⁻¹ Cᵗ
        [0   D  ]

on the quotient by the old common radical. Let μ=hᵗDh=χ_B(U,U), and let β=hᵗ D D⁻ᵗ D h. When ν_B U=U⊗ᴸ_B DB is perfect, its Euler column w satisfies Dᵗw=Dh, since ν sends the projective right dimension row at x to the corresponding injective row. Thus β=χ_B(ν_B U,U). Directly J⁻¹v=(1,−h)ᵗ, and C J⁻¹ v=(1−μ,−Dh)ᵗ. Multiplying once more by C⁻ᵗ and pairing with vᵗC gives the coefficient

    (1−μ)²−β.

If its absolute value exceeds one, both regular dimensions of A are infinite. These formulas use derived Euler characteristics and also apply to nonprojective U as long as its projective dimension is finite. Conversely any faithful projective at a scalar primitive t arises from such a one-point form: (tL)(rad L)t⊂t(rad L)t=0, and faithfulness gives (rad L)t=0, hence (1−t)Lt=0. Its Nakayama image is the right simple at t; this has finite projective dimension precisely when its first syzygy U is perfect over B.

## Application to all faithful projective U on the scalar input

The input B has Hom_left-B(DB,B)=0, hence also Hom_right-B(DB,B)=0 by taking field duals. Every right primitive injective except the marked one has projective dimension one, and the marked one is imperfect. See [the whole old map vanishing](2026-12-05-125649-both-regular-dimensions-for-all-faithful-partial-completions-at-the-scalar-vertex.md) and [the primitive table](2026-12-05-125857-primitive-injective-dimensions-and-faithful-projectives-of-the-scalar-input.md). Consequently a B-projective U with perfect ν_B U is a sum of unmarked projectives and has pd_B(ν_B U)≤1. Its β is −dim Ext¹_B(ν_B U,U)≤0. Faithfulness also forces μ≥20. Indeed B is the endomorphism algebra of Γ plus the single mark; restricting unmarked rows iB to their Γ-block gives iΓ. In the triangular presentation of Γ there is a diagonal block such that Γ restricted on the right to that block is just the diagonal regular module, with zero component in the other block rows. This diagonal is Frobenius and split basic with twenty primitive vertices. If the sum of contributing projectives on that diagonal were not faithful there, a nonzero element in its right annihilator would already annihilate the right module U, since multiplication by an element on the diagonal first projects onto the corresponding component. A faithful projective over a Frobenius algebra contains every indecomposable projective: the regular embeds in finitely many copies of the faithful module via a basis, and the embedding splits by injectivity of the regular. U therefore has at least twenty distinct summands. In particular its endomorphism dimension μ is at least twenty.

For the common-radical check the input D is the 41-by-41 integer Cartan in the certified construction record 5376 of data/gorenstein-symmetry-counterexample/schurian-hosts.json, in its fixed order. The two vectors −1 on positions 0–4 and 1 on positions 5–9, and their shift by twenty positions, each with zero elsewhere, are killed by D and Dᵗ. Removing rows and columns indexed by 5,25 leaves a matrix of determinant 5,368,709,120, already nonzero modulo three. Thus the two displayed vectors span each radical over ℚ. The inequality (1−μ)²−β≥361 proves the result without computing any new module, and no upper bound on the multiplicities of the faithful projective is involved.

For the canonical test U=(1−j)B the exact values, if desired, are μ=26,880 and β=−25,448,000. A solution of Dᵗw=Dh, with h the column of forty ones followed by zero, is constant on successive blocks of five: 16,0,39,93,−404,0,−1309,−2747, with last marked entry zero. Direct substitution gives (1−μ)²−β=747,928,641. An independent ordinary Cartan diagnostic is that H(1) has rank 79 over 𝔽₁₉ and adjoining its transpose as additional rows gives rank 80. The determinant proof above already suffices. All algebra ground fields in this application are ℚ; the finite primes only reduce integer matrices.

The [finite certificate and reproduction command](../../../results/gorenstein-symmetry-counterexample/faithful-scalar-action.md) cover the common rational radical, the three integral coefficients and both ordinary ranks.

## The graded comparison on each vector

There is a stronger test than determinant reciprocity. On the common-radical quotient keep C,J,v,s and put P=v vᵗ C. A necessary condition for either finite regular dimension is

    [J(P−I)J]ⁿ ((1−s)J+J²)v = 0   for some n.

In fact this condition is equivalent to the formal graded row and column comparisons on that quotient over ℚ. Write D₀=diag(C,C), and let E be the coefficient of z in H. Put M=D₀⁻¹E, N=D₀⁻¹Eᵗ and S=D₀⁻¹D₀ᵗ. Then

    H(z)⁻¹ H(z⁻¹)ᵗ = z⁻¹N + (I+zM)⁻¹ (S−MN).

This expression is Laurent polynomial exactly when a power of M kills the image of S−MN. In block form M has upper entry J and lower entry J(P−I); N has upper entry JP−I and lower entry I. Since PJP=sP, the first diagonal block of S−MN vanishes and the second has image spanned by ((1−s)J+J²)v, possibly zero. On that block M² acts as J(P−I)J. If the *other* comparison matrix H(z⁻¹)ᵗH(z)⁻¹ were Laurent polynomial, the determinant division above gives a Laurent unit as its determinant. Its inverse is then also Laurent polynomial, and taking transpose and replacing z by z⁻¹ gives the stated comparison. Thus either finiteness requires the displayed power to vanish.

At s=2 the square-block operator is invertible, so finite regular dimension requires Jv=v. In the original vertex coordinates this gives Cᵗv=Cv; congruence onto the quotient loses nothing from equality of these covectors. For primitive Q=tL, its corner tLt is a split two-dimensional local Frobenius algebra. Fix a Frobenius functional λ there. The map tL→D(Lt), u↦(a↦λ(ua)), is onto: if a lies in the annihilator of all its values then by varying u also through all (tLt)u, Frobenius nondegeneracy gives ua=0 for every u, hence a=0 by faithfulness. Dimension equality makes this map an isomorphism. The self-matched classification therefore determines all primitive s=2 cases with equal rational radicals. If s=2 and Q is decomposable, it is the sum of two distinct scalar indecomposable projectives with Hom zero in both directions. Its corner at their sum t is k×k and the same argument applies. In this case tL is semisimple projective after the equality: t(rad L)t=0 and faithfulness force (rad L)t=0, so D(Lt) is semisimple. A faithful semisimple module forces L itself semisimple, L=k×k. The two-copy algebra is then a radical-square-zero oriented four-cycle and is self-injective.

At s=1 set α=vᵗ C J⁻²v. If α≠0, zero is a simple root of the characteristic polynomial of J(P−I)J: this operator has determinant zero, and α is the top nonzero coefficient of det(I−a J(P−I)J) in degree n−1. It follows that any vector killed by a power already lies in the first kernel, which is J⁻¹ times the line spanned by v. Consequently the formal comparison is equivalent to J³v spanning the line of v. For the one-point algebra write S_B=D⁻ᵗD on its numerical quotient. The criterion becomes

    S_B² h+(1−μ) S_B h+α h = 0,       α=(1−μ)²−β.

Indeed J⁻¹v=(1,−h), J⁻²v=(1−μ,−S_B h−(1−μ)h), and J⁻³v has first coordinate α and second coordinate the negative of the displayed expression. In particular, if S_B h=−h with h≠0, the Serre identity forces μ=0, then β=0 and α=1. Its formal determinant can pass reciprocity, but the stronger test gives h≠0 as the obstruction. This applies, for example, to the Kronecker algebra with U the sum of two or more distinct two-dimensional rational regular points. U is faithful since the common arrow annihilator is zero, and its Euler class for a point, the imaginary root, is sent to its negative by Serre.
