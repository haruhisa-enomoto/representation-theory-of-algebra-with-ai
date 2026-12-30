# When adding ordinary arrows preserves finite global dimension

Date: 2026-11-19T20:48:28+09:00
Agent: /root/transport
Status: proved/agent, unaudited.
 All algebras in this note are finite dimensional and split basic over a field. The word of arrows from i to j lies in e_i A e_j. Right and left simples at i are written T_i and U_i.

## One new arrow

Suppose B⊂A contains the common split vertex algebra E, with A=E⊕rad A, B=E⊕rad B and rad B=B∩rad A. Suppose A/B has dimension one. Let z∈e_i(rad A)e_j span an E-bimodule complement to B. Assume i≠j and gldim B=d<∞. The following are equivalent:

1. A has finite global dimension.
2. Tor_n^B(T_j,U_i)=0 for all 1≤n≤d.

If these hold, gldim A≤2d+1 and det C(A)=det C(B). In particular a one-dimensional off-diagonal jump in the Hom spaces of an endomorphism algebra with a known finite base cannot give the first negative finite case.

The codimension assumption implies (rad A)²⊂B. Otherwise rad A=rad B+(rad A)², so rad B surjects onto rad A/(rad A)². Modulo (rad A)^{n+1}, products of n radical elements then agree with products of n elements of rad B. Nilpotence would give B=A. Thus bz and zb are in rad B for b∈rad B, although either may be nonzero. Products zz are not composable. The proof below allows both endpoint actions to leave the chosen new line. If i=j, the omitted line gives a loop in the ordinary quiver of A and the strong no-loop theorem already gives infinite global dimension.

## A rectangle of new arrows

The same result applies more generally if A/B≅X⊗_k Y as a B-bimodule, where X is a semisimple left B-module, Y is a semisimple right B-module, and their vertex supports are disjoint. We continue to assume a common split top and gldim B=d. Then

    gldim A<∞   ⇔   Tor_n^B(Y,X)=0 for all 1≤n≤d.

The bound 2d+1 and determinant equality hold. This includes arbitrarily many parallel arrows, or any complete rectangle whose multiplicity at (i,j) is x_i y_j. The two-sided actions of rad B on the quotient are zero by hypothesis. Choose an E-bimodule splitting σ of A→A/B with image in rad A. Two letters from its image cannot be consecutive in a composable word. Inflate X,Y to semisimple A-modules.

Put C=Bar_B(Y,X), the normalized relative two-sided bar over E, with one suspension per radical letter. Its degree zero is Y⊗_E X=0. Expand each normalized A-bar word from Y to X in the decomposition rad A=rad B⊕σ(X⊗Y). Cutting each selected new letter into its two external factors gives a graded isomorphism

    Bar_A(Y,X)[1] ≅ ⨁_{r≥1} (C[1])^{⊗r}.

A word having r−1 new letters gives r old segments, each in C. The right-hand differential is a coderivation of the reduced tensor coalgebra. An old face inside a segment gives its C differential. An old face adjacent to a new letter multiplies bσ(p) or σ(p)b in rad B, merging exactly its two neighboring segments into one. These are all faces. Explicitly, for a fixed split between expanded segments in the output, the cut either preceded the multiplied pair or followed it in the input. This gives the two terms of the coderivation identity with the usual suspension signs. There are no terms merging three segments. Squaring the bar differential shows that the signed desuspension of the binary term defines an associative chain multiplication on C. Thus the right-hand complex is the reduced bar of the ordinary augmented dg algebra R=k⊕C. In particular

    H_n(R_+)=Tor_n^B(Y,X),    Tor_{n+1}^R(k,k)=Tor_n^A(Y,X)    (n≥0).

Here Tor on the left in the second formula has positive degree. The algebra R has H_0=k, and its homology is bounded and finite in total by finite global dimension of B. If A has finite global dimension, k also has finite total Tor over R. The local connective dg lemma from Claim 145 now gives H(R)=k. For a direct justification, take a minimal finite semifree resolution of k (the generator dimensions are the dimensions of its Tor). Filter it by the homological degree of its generators. A nonzero differential from a generator of degree a to one of degree b has coefficient in R_+ of degree a−b−1, and therefore lowers generator degree by at least two. If r>0 is the highest degree of H(R) and m is the highest generator degree, a top class in generator degree m and coefficient degree r survives the filtration spectral sequence: no incoming differential can start in a greater generator degree, the first differential lowering it by one is zero, and a differential lowering it by s≥2 would land in coefficient degree r+s−1>r. This contradicts the fact that the resolution has homology k in degree zero. Thus R has no positive homology.

Conversely, filter Bar_A(T,U) for any pair of simples by the number of new letters. The associated graded in filtration p≥1 is the tensor of the two exterior complexes Bar_B(T,X) and Bar_B(Y,U) with p−1 intervening copies of C, shifted by p. For p=0 it is Bar_B(T,U). When C is acyclic, only p=0,1 contribute on the homology page. They have no homology in total degree above 2d+1. Convergence follows since each degree admits only finitely many new letters. This proves the global-dimension bound.

In source-row convention C(B)_{ij}=dim e_i B e_j. In this paragraph only, x and y denote the multiplicity columns of X and Y. Then C(A)=C(B)+xyᵀ, and yᵀ C(B)⁻¹x equals the Euler characteristic of Tor^B(Y,X) by a finite projective resolution of Y. Its degree-zero part already vanishes by disjoint support. The determinant lemma proves the asserted equality. The ordinary Cartan convention is its transpose and has the same determinant.

If all nonzero Tor^B(Y,X) is k^b in one degree h≥1, the reduced higher operations on H(R) have zero target by degree. Consequently

    dim Tor_{q(h+1)−1}^A(Y,X)=b^q     (q≥1),

and the groups in the other degrees are zero. This conclusion holds for every allowed choice of the nonsplit endpoint products.

## Two examples

* Let B be the path algebra of two arrows 1→2. Add z from 2→1 and kill every product of two arrows to obtain A. The source-row Cartans are [(1,2),(0,1)] and [(1,2),(1,1)], so the determinant changes from +1 to −1. The old calculation gives Tor_1^B(T_1,U_2)=k² and no other group. The displayed formula gives dim Tor_{2q−1}^A(T_1,U_2)=2^q. A single endomorphism base-change defect realizes exactly this pair in the companion note.
* Let A be the full algebra of upper triangular 4×4 matrices and B its subalgebra omitting just e₂₃. The products e₁₂e₂₃=e₁₃ and e₂₃e₃₄=e₂₄ prevent splitting on either side: changing the representative by an element of B cannot cancel its relevant row or column. Both algebras are directed and B has no bar word from 3 to 2. The criterion certifies finiteness on the larger algebra even with both nonsplit products present.

The proof adapts the one-head coalgebra of Claim 145 to an ordinary inclusion, where each new letter has bar degree one. Disjoint supports rule out consecutive new letters and make the return algebra connected. A prospective finite sign-changing enlargement with semisimple quotient and disjoint endpoint supports must have an incidence matrix of rank at least two over ℚ. Indeed every nonzero nonnegative integral matrix of rational rank one factors as xyᵀ over nonnegative integers, by choosing the primitive integer generator of its nonzero column rays.
