# A faithful local coefficient costs at least eighty dimensions per tip and arm

Date: 2026-12-05T19:23:11+09:00
Agent: single-factor sprint agent
Status: proved/agent. The finite integer enumeration is verified-computationally. Independent audit and owner check are outstanding.

Fix the main algebra, the four marks and the ordinary realization of the cubic in the [192-dimensional construction](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md). Each faithful local coefficient contributes at least 80 dimensions per arm and tip after retaining the auxiliary projectives occurring in its marked resolution. Equality is attained by the two coordinate-point representations over the dual numbers.

Let B be the two-arrow Kronecker algebra over a characteristic-zero field and K its skew extension with a²=0, ax=2xa, ay=ya and a commuting with the idempotents. Let V be the inflated point with x=1 and y=λ≠0. If a finite K-module Y satisfies RHom_K(V,Y)=0, then dim e₀Y=dim e₁Y. No condition on the a action of Y is required.

The skew resolution of V has P₀=Ke₀ and Pₙ=Ke₀⊕Ke₁ for n≥1. For n≥2 its only entries are the two skew loops on the two diagonals and y−2^{±(n−1)}λx on the off-diagonal, up to nonzero diagonal changes of bases. To see this order the two degrees, horizontal index 0 or 1 and vertical index m≥0, in the usual two-row resolution. The skew loop commutes with y and scales x, so a common choice of the horizontal sign and the negative sign on one vertical track makes the mixed squares zero. The sign can also be removed from the matrix rank by constant row and column scalings. In particular each cochain differential from step 1 onward is, up to signs, the evaluation of a fixed block matrix whose entries are polynomials in 2^{n−1} (or in its inverse). This uses the action matrices on Y itself, including its two skew-loop matrices. Its rank is constant for all sufficiently large n because the parameters take distinct values and a nonzero one-variable minor has finitely many roots.

Write d₀=dim e₀Y, d₁=dim e₁Y. The Hom complex has degree-zero dimension d₀ and dimension d₀+d₁ from degree one onward. Exactness forces its differential ranks to alternate between d₀,d₁,d₀,d₁,… . Their eventual constancy gives d₀=d₁.

Now let P be a K–S bimodule that is finite projective on the right, and suppose K→I=End_S(P) is faithful. If every P⊗_S L for a simple left S module L is derived-right-orthogonal to V, the equality just proved gives

    dim(e₀P⊗_S L)=dim(e₁P⊗_S L)

for each such L. The multiplicities of the indecomposable right S-projectives in e₀P and e₁P are therefore equal. This remains true over a nonsplit field, since for each simple one divides both dimensions by the same division-algebra dimension. Hence e₀P≅e₁P. The four Peirce blocks of I have equal dimension, and faithfulness embeds the four-dimensional block e₁Ke₀ into its partner in I. Thus dim I≥16. The pair of x- and y-axis coefficients in the 192-dimensional construction attains this lower bound.

## Allowing visible auxiliary projectives

In the same four-tip construction, keep its main algebra and its ordinary cubic recipe, but allow any faithful coefficient P and keep every auxiliary vertex that occurs in the marked resolution. Then the contribution of each tip together with its arm is at least 80. This remains true whether or not its local Euler derivation becomes inner. It excludes a reduction of 192 by changing this coefficient alone.

Use basic auxiliary projective representatives eᵢS, let Cᵢⱼ=dim eᵢSeⱼ, and let rᵢ and sᵢ be their multiplicities in the two geometric K-vertex summands e₀P and e₁P. Put m=r+s. Omit indices where mᵢ=0, whose retention only increases the size. A visible auxiliary vertex means that its projective occurs in the minimal resolution of the mark, or equivalently some ordinary Ext to its simple is nonzero. Every auxiliary vertex with rᵢ≠sᵢ is visible. Indeed the source and sink dimensions of its simple fiber Y=P⊗_S Lᵢ are rᵢ dim End(Lᵢ) and sᵢ dim End(Lᵢ). The preceding lemma gives RHom_K(V,Y)≠0. In the one-tip cubic bar for this simple, RHom_L(N,Lᵢ)=RHom_Γ(N,F⊗_C Lᵢ)[−1], and the base term is this RHom_K(V,Y), since the fiber is supported on the spatial tip. In the first nonzero total degree its bar-length-zero class can have no incoming differential (the source would have smaller total degree), and no outgoing differential (a cubic insertion lowers the bar length). Hence some ordinary Ext is nonzero. Write vᵢ=1 at those vertices and 0 elsewhere. Counting only the vertices so indicated gives the lower bound

    5 mᵀCm + 5 mᵀCv + vᵀCm + vᵀCv.

Indeed I=End_S(P) contributes once at the local old corner and in four copies on its arm. The four copies are its two first-point positions in each of two main tiers. The retained part P e of the old-to-auxiliary corner also occurs once at the tip and four times on the arm. The remaining parts at the tip are e Hom_S(P,S) and eSe. Their dimensions give the indicated expression. Faithfulness gives simultaneously

    rᵀCr≥2,   sᵀCs≥2,   sᵀCr≥4

by the three corresponding Peirce dimensions of K.

Here is the elementary finite enumeration below 80. The positive multiplicities mᵢ are at most three, since a single diagonal contributes 5mᵢ². A vertex contributes at least 12: for mᵢ=1 it is unbalanced, and for a balanced vertex mᵢ≥2. Thus there are at most six vertices. For each unordered list of pairs (rᵢ,sᵢ), give each diagonal Cᵢᵢ its mandatory 1 and run each of the n² other entry increments from zero to the remaining budget divided by

    5mᵢmⱼ+5mᵢvⱼ+vᵢmⱼ+vᵢvⱼ.

The [integer enumeration](../../../results/auslander-reiten-counterexample/arc-192-tip-coefficients.md) runs through these entries and applies the three faithfulness tests. The only possibilities up to relabeling repeats are

| pairs (rᵢ,sᵢ) | C in that order | cost |
| --- | --- | --- |
| (0,1),(1,1) | [[1,2],[0,2]] | 76 |
| (0,1),(1,1),(1,1) | [[1,0,2],[0,1,0],[0,0,1]] | 76 |
| (0,1),(1,1),(1,1) | [[1,1,1],[0,1,0],[0,0,1]] | 76 |

In each of the last two rows End_S(e₀P)=k×k, so the nonzero square-zero source loop cannot act faithfully. In the first row denote the balanced and unbalanced projectives by A and B respectively. Thus e₀P=A and e₁P=A⊕B, with End(A)=k[d]/d², End(B)=k, Hom(A,B) two-dimensional and Hom(B,A)=0. Normalize the nonzero source loop to d. Write a₁ in lower triangular form with entries h,s,0 on the A diagonal, A-to-B block and B diagonal. Its lower-right block is zero by square-zero. If the A components of both arrows x,y are nonunits, they belong to kd. Consequently xa₀,ya₀ both have zero A components, and their B components lie in Hom(A,B)d. Right multiplication by d has square zero on that two-dimensional space; its image has dimension at most one. This contradicts the independence of xa₀ and ya₀. If x has a unit A component, its skew relation gives h=2d, and a₁²=0 gives sd=0. The relation for y forces its A component to be a multiple of d; hence a₁y=0 and then ya₀=0. If y has a unit A component instead, interchange the two eigenvalues in the same argument. This excludes all three rows.

The argument works directly with a nonsplit basic auxiliary S. Its Cartan entries are k-vector dimensions, and the possibly larger division-algebra dimensions of its simples only strengthen the diagonal bounds in the enumeration. In the first 76-row case the two-dimensional local endomorphism algebra End(A) either is a division algebra (and cannot contain the nonzero square-zero a₀) or has basis 1,d as used above. Passing from a nonbasic auxiliary S to basic projective representatives preserves End_S(P) and counts exactly one projective of each surviving isomorphism class, as required for the basic dimension.
