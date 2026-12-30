# The fourth Euler power of the three-quotient 165-site source

Date: 2026-11-19T23:56:47+09:00
Agent: /root/endomorphism
Status: verified-computationally for the specified integer determinant. The transfer argument is proved/agent, unaudited.

The source is the three-quotient pullback induced over the active reverse quartic R₀, with the J matrix and the 21+129 private sink copies of the profile `two_leaves_and_source_over_reverse`. Use the ordinary product of site algebras as the base B. Let t be the endomorphism of the ordinary Grothendieck group induced by the signed relative bimodule [R]−[B] under derived tensor. Adding 1,200 equal-bimodule pairs in consecutive degrees changes t by zero.

For this profile the exact signed determinant of (1+t)(1+t⁴) is

    −1190290585441060769221357435379503096985597401267485726470175937070250425.

The positive integer on the right is det(1+t⁴); det(1+t)=−1. The calculation below gives a degree-independent satellite elimination and a small certificate modulo five.

## The scaled native transfer

Use a formal scalar z on each signed bimodule in t, irrespective of its homological degree. On an external bimodule U⊗DW, derived contraction of its right factor against a left factor V has scalar Euler characteristic χ(V,W). Factor the actions through the lists of physical factors. Sylvester's identity det(1+AB)=det(1+BA) then expresses det(1+zt) by the incidence and contraction matrices on the factor slots. This identity holds over Z[z], including when some slot vectors are linearly dependent.

At an ordinary satellite the only incoming class is the regular dual DE. Every outgoing left factor is E, and χ(E,E)=0, so passage through the site vanishes. Framing old factors on incident arrows does not alter this statement. At a private site v on i→v→j the regular dual DY, DB₀ and DK can enter. On the exiting regular left factor Y the pairings against these three are (0,1,−1). The two exiting classes Q*=Y/S_bb and B₀ both end at DX_i. Their sum equals the sum of the two older classes Q₁,Q₂, each of which has exactly the same pairing row (0,1,−1). The two positive signs agree. Consequently the two exits together have row (0,2,−2) with common destination DX_i. This identity is valid after scaling: both summands get z. Every intermediate satellite-to-satellite arrow ends in the regular dual. At the second satellite such an entrance annihilates all aggregated exits. The satellite-only block has square-zero transfer (two consecutive intersatellite arrows pair to zero) and determinant one. It follows that the only nonzero old-to-old Schur corrections pass through one private site; all longer contractions vanish identically in z. Induced tails ending in a regular satellite have the same zero transfer when continued to old sites.

For v as above put h_v=X_i−L₄,j−L₅,j and let e_v consist of 2 DX_i−DX_j plus the matched terminal DL_l,j and all its actual third-old DX_k and DT_k, with multiplicities. Let h be the 30×50 matrix of these columns, e the 50×30 matrix of these rows, and V the 30×30 matrix of all *direct* signed physical old-to-old incidences. The full three-quotient induction adds F_i e_v to this physical V per v, where F_i=L₄,i+L₅,i+S_i. The initial itself still has old left factor X_i. Indeed it is the pullback of the induced module along X_i→F_i. The one-site Schur term is −z²h_v e_v. Both steps of this transfer are physical arrows. The direct induced summands carry just z.

Write H for the corrected raw packet-and-external Euler matrix (9×9) tensored with I₅. The three old packet families, each present twice and included in t, give 2zI₁₅. The resulting polynomial is

    p(z)=det(1+zt)
        =det(I₄₅ + H diag(2zI₁₅, zV−z²he)).

A second linear model pads h above with 15 zeros, giving h', and e on its left with 15 zeros, giving e'. Its constant matrix is

    T = [[diag(2I₁₅,V)H, h'], [e'H, 0₅₀]].

Schur reduction at the identity 50-block proves p(z)=det(I₉₅+zT) as a polynomial. In particular the powers of T give the same fourth determinant as the physical native classes. The raw 45 old slots retain the original packets; eliminating them once at z=1 would lose their spectral contribution.

## Integer verification

The exact determinant in Q[z]/(z⁴+1) has the following four coefficients in ascending order:

    −1642553390454065967, −1504936869582554048,
     3680641870944902401, −3880956248707763811.

Writing these as a,b,c,d, take the product over the four primitive eighth roots. For a conjugate pair the product is A±√2 B, with A=a²+b²+c²+d² and B=ab+bc+cd−ad. Therefore det(1+t⁴)=A²−2B², since the product of the factors 1+zt at these four roots is 1+t⁴. The signed extended determinant follows by multiplication. The verifier also computes det(I₉₅+T⁴) directly over Z. All input data are read from the canonical 165-site experiment profiles. PARI/GP evaluates the order-45 pencil directly in the eighth cyclotomic field.

    uv run python experiments/cartan-determinant-counterexample/verify_terminal_exchange_165.py --fourth-euler-factor

For a short obstruction, the cyclotomic remainder modulo five is 3+2z+z²+4z³. It is divisible by z²−2 in F₅[z], and z⁴+1=(z²−2)(z²+2). Accordingly a degree-two prime over five divides the cyclotomic value, and 25 divides its norm. More generally every height 4(2d+1) on this same source retains the nonunit factor because 1+t⁴ divides 1+t^{4(2d+1)} in Z[t].

## Exact tuning equations

For a single old sink destination k, changing any of its old connector multiplicities J_ik perturbs the DT_k column of the scaled old incidence by z S_i. Changing a private sink multiplicity on v→k perturbs it by zF_i−z²h_v. All other columns stay fixed. Thus the determinant at 1 and the four coefficients of its cyclotomic remainder are simultaneously affine-linear integer functions of the chosen variations in a single sink column. Keeping p(1)=−1 is one exact linear equation. Unit norm is the Pell equation A²−2B²=1 on the four new affine coefficients. These exact conditions allow new profiles to be tested without constructing any derived tensor powers.

The factor and the two source determinants have been verified computationally on the one specified profile. The transfer and the tuning equations are proved/agent. The arithmetic exclusion applies to this profile and all odd multiples of truncation height four on it.

The integer replay output records the source determinant, the cyclotomic remainder and the new signed determinant.
