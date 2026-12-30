# Root first returns, grading shifts and the tower of ideals

Date: 2026-12-08T14:01:13+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent, without independent or owner review.

The quotient-tower assertion uses the actual predecessor theorem of the [one-return theorem](2026-12-08-112025-one-outgoing-boundary-return-for-every-height.md), in the ordinary full chart. The delay, two-dilation classification and extension arguments are direct calculations. All statements about the finite-dimensional minimal class are over an arbitrary field unless a characteristic is specified.

## First returns and the actual binary insertion

Write the root inclusion as p:E→X and its projection as p*, P=pp*, V=1−P. For an invertible transition T define the E-endomorphism-valued first-return coefficients

    c_j(T)=p* T(VT)^(j−1) p,       j≥1,
    H_T(t)=∑_(j≥1) c_j(T)t^j.

The full series G_T(t)=∑_(j≥0) (p*T^j p)t^j equals (1−H_T(t))⁻¹. This follows by expanding every path at its first positive root visit, or taking the Schur complement of the V block of 1−tT. In particular a specified initial sequence of first-return coefficients vanishes exactly when the same initial sequence of positive ordinary root moments vanishes. In a q-colour chart T identifies adjacent nonroot colours B_1,…,B_q and maps E⊕B_q invertibly to E⊕B_1. Then c_j(T) can only be nonzero for j≡1 modulo q. A path avoiding a positive root event moves through the successive colours. The same holds for T⁻¹ with reversed colours.

The binary insertion T′ reroutes every old transition into the root to a copy uE instead, followed by the two identity transitions uE→vE→E. All old transitions not entering the root are unchanged. Filter a first-return path in the old block by its V projections to see directly

    H_(T′)(t)=t² H_T(t),       H_((T′)⁻¹)(t)=t² H_(T⁻¹)(t).

For the second formula the added two steps occur at departure from the root. These are identities for arbitrary binary transition modules, with no finiteness or field restriction. They use only the actual T insertion; the adjustments to D and the boundary state do not enter. Write H_(T^±)(t)=t R_X^±(t²). Thus insertion is multiplication by t on both normalized matrix series R_X^±.

Let Λ be the ordinary full one-return chart ring, summing its two vertex objects. Its image under h insertions consists exactly of the modules killed by

    I_h=( c_1(T),c_1(T⁻¹), c_3(T),c_3(T⁻¹), …, c_(2h−1)(T),c_(2h−1)(T⁻¹) ).

Each root expression here is viewed inside eΛe at the fixed root idempotent e. The known result gives the case h=1: the ordinary full residuals force r=s=0 after the two specified root inversions, r=p*Tp, s=p*T⁻¹p, and when r=s=0 the two extra denominators equal already invertible K_+,K_−. Exactly these modules have a unique predecessor up to canonical isomorphism, by its explicit complement proof. The delay identity proves the assertion for h by induction. This specifies the essential image on all ordinary modules. Hence Λ/I_h is Morita equivalent to Λ: the exact fully faithful h-fold insertion identifies its module category with the entire module category of this unital ordinary quotient. All I_h are idempotent ideals. Indeed the first residual identities in the ordinary ring are r(K_+−rθ)=0, (K_−−bs)s=0. Thus r=r²θK_+⁻¹ and s=K_−⁻¹bs², whence I_1=I_1². Alternatively the full subcategory of modules killed by either I_h is closed under ordinary extensions by full faithfulness on Ext¹ of h-fold insertion. For an ideal I, extension closure of annihilated modules implies I=I² by applying it to 0→I/I²→Λ/I²→Λ/I→0. This proves idempotence for every h. One can instead apply Morita equivalence at each stage to I_1 and use induction and I_h²=I_h. The odd-cycle mark of length 2j+1 has R_X^+=R_X^−=t^j, as the first nonzero root return is the whole cycle and the V cutoff then stops the path. It factors through Λ/I_j but not Λ/I_(j+1). Thus the resulting chain 0⊊I_1⊊I_2⊊⋯ is strictly increasing over every field.

## Why the covariance gives a character equation

Retain q colours and suppose an invertible D_a acts by the identity on the root on both sides, preserving V, and satisfies D_aT=T^aD_a exactly for a divisor a≥2 of q. Write H_T(t)=t H(t^q). The moments of G_T satisfy p*T^(aj)p=p*T^j p. In the formal expansion

    G_T(t)=∑_(l≥0) t^l H(t^q)^l

the summand indexed by l has only exponents congruent to l modulo a. Retaining terms with exponent divisible by a and dividing their exponents by a therefore gives (1−tH(t^(q/a))^a)⁻¹. The moment identity equates this with (1−tH(t^q))⁻¹. Hence

    H(z^a) = H(z)^a.

This holds over arbitrary root endomorphism algebras without commuting coefficient assumptions. It applies to the untwisted zero-state marks in the actual binary charts. The deformed one-return chart has a different covariance relation on general objects; its delay/ideal proof above uses no exact covariance.

For a binary pair of standard marks with root weights x,y, the upper off-diagonal part U(z) of this identity on an upper triangular extension is

    U(z²) = (z^x+z^y) U(z).

With q arbitrary and a=q the coefficient multiplying U is ∑_(j=0)^(q−1) z^(jx+(q−1−j)y). This is exactly the subdivision polynomial previously obtained by eliminating the interior rectangles on raw pairs, up to the labelled exponent translation. Its two monomials on the diagonal are the two actual first-return times. For x≠y every formal solution U is a constant scalar or matrix times z^x−z^y: divide by that Laurent polynomial in k((z)) and use V(z²)=V(z). Such a Laurent series is constant, as its first nonconstant exponent after removing the constant would have to equal twice itself. At x=y divide by z^x to get V(z²)=2V(z). A nonzero solution in characteristic other than two would have valuation zero and a constant equal to twice itself; in characteristic two the substituted series is zero. Thus the solution at equality is zero in every characteristic. The constant multiple at inequality is exactly the change of root splitting by a constant matrix. This gives an intrinsic source of the subdivision tangent and its one gauge direction.

## The six-colour classification, including root multiplicities

Suppose q=6 and impose two exact covariances D_2T=T²D_2 and D_3T=T³D_3 with D_2,D_3 as above; they need not be assumed to commute. Over every field the normalized transfer series of any finite-dimensional such system is

    H(z)=∑_(n≥0) e_n z^n,

with finitely many nonzero, pairwise orthogonal idempotents e_n on E whose sum is the identity. The same conclusion holds for just binary covariance with two colours in characteristic different from two.

Indeed H(z^2)=H(z)^2 makes e=H(0) idempotent. Relative to E=eE⊕(1−e)E, all off-block coefficients vanish: at a least nonzero off-block degree k>0, the off-block contribution to H² is exactly that coefficient from multiplication by e on the appropriate side, while H(z²) has no such term there. The block on eE has constant identity. At its first positive degree the coefficient is multiplied by 2 in H², and by 3 in H³ if the latter identity is used. A power substitution on the other side contains no such coefficient there by minimality. In every field one of 2 and 3 is nonzero, forcing constancy of this block. The complementary block has zero constant. If nonzero, divide by the least power of z occurring; each power identity persists. Its new nonzero constant term is an idempotent. Iterate. Each step splits a nonzero summand of the finite root space, and the extracted exponents strictly increase until only a possible zero-series summand remains. That leftover is zero for invertible finite-dimensional T: on it all positive ordinary root moments vanish by G_T=(1−tH(t^q))⁻¹. But a scalar polynomial relation for T with nonzero constant term expresses the identity as a linear combination of positive powers of T, which after compression forbids this root summand. For q=2 in odd characteristic only the square identity was used.

Call a rooted transition system reachable when the T^j pE for j≥0 span X, and observable when p*T^j x=0 for every j≥0 forces x=0. The standard six-colour cycles with basis e_0,…,e_(6n), T translation, D_2,D_3 the two multiplication permutations modulo 6n+1, and root e_0 satisfy both. Every finite-dimensional reachable and observable six-colour system with the two exact covariances is their canonical direct sum with multiplicities, indexed by E_n=e_nE. Its category is equivalent to finite-dimensional nonnegatively graded vector spaces of finite support.

Here is an elementary reconstruction. Put N_n=6n+1. The moments on E_n are 1 at multiples of N_n and zero at all other nonnegative indices. Thus p*T^j(T^(N_n)−1)pE_n=0 for all j, so observability yields T^(N_n)pE_n=pE_n. For 0≤a<N_n the vectors T^a pE_n are linearly independent across a and n: apply p*T^b to a supposed relation and project to E_n to isolate the unique a≡−b modulo N_n. Reachability supplies the remaining assertion that the sum is all of X. The root projection is the designated first coordinate. The colour of each vector T^a pE_n for 0<a<N_n is forced to be 1+((a−1) mod 6), because it misses the root until the full period and the only non-colour-preserving return of T from B_6 goes into E⊕B_1. By D_jT^ap=T^(ja)p each dilation is the specified permutation, including its action on every multiplicity. A system morphism restricts at the root to an intertwiner of the transfer series and hence preserves the E_n separately. Conversely any graded map extends on these bases and then commutes with all operators. The same proof describes the binary odd-characteristic case.

Reachability and observability are each stable under extensions of such diagrams. For reachability the span contains the reachable subobject and surjects onto the quotient, and for observability an invisible vector projects to an invisible quotient vector and then lies in the observable subobject. As a consequence the ordinary Ext¹ groups between the standard cycles in the six-colour two-dilation chart vanish: a middle term in an extension is reachable and observable, hence a sum of these cycles and a sequence in the resulting semisimple graded category. For two binary marks in arbitrary characteristic, the off-diagonal calculation above instead makes the transfer split on the chosen root after a constant shear. The same moment reconstruction shows directly that their extension is split. This computes Ext¹ in the major uncorrected covariance category; its derived higher equations still have to be treated to obtain the sphere/presilting construction.

A genuine characteristic-two exception to the one-dilation classification already has state dimension three. Let p=e_0 and take colours O=e_1, I=e_2. Set T e_0=e_0+e_1, T e_1=e_2, T e_2=e_0, and set D e_0=e_0, D e_1=e_1+e_2, D e_2=e_1. These matrices are invertible and satisfy DT=T²D in characteristic two by checking the three columns. The system is reachable since p,Tp,T²p span it, and p*,p*T,p*T² are independent, so it is observable. Yet H_T(t)=t+t³, giving normalized series 1+z. The second coprime dilation in the six-colour classification resolves exactly this arithmetic phenomenon.

The use of reachable and observable states is classical realization theory; see Jurij Volčič, *Matrix coefficient realization theory of noncommutative rational functions*, arXiv:1505.07472v2, local TeX `references/items/arxiv/1505.07472v2/source/arxiv-source.tex`, lines 216 and 683, for the classical statement and references to Berstel–Reutenauer §2.2. The classifications above use the explicit reconstruction just given. The source discusses different, noncommutative matrix-coefficient minimality phenomena and is not cited for the two dilation classification.
