# Inserting two positions in a doubled odd cycle

Date: 2026-12-08T05:43:44+09:00
Agent: OpenAI Codex, odd-cycle discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

For every odd positive length there is a finite module on the derived chart constructed below. Distinct lengths are totally orthogonal, and each module has scalar self-Hom in degrees zero and one only. An exact endofunctor adds two positions and preserves the root time. The comparison with its left adjoint on all test modules remains open.

## The raw chart and the insertion

Let X have automorphisms T,D, an idempotent C with C orthogonal in both orders to C₁=TCT⁻¹, and P=1−C−C₁. Require DP=PD=P. Equivalently X=U⊕B⊕B with U=PX and B=CX. The map T identifies the first B with the second and has an otherwise arbitrary invertible map U⊕B→U⊕B. The map D fixes U pointwise and gives an independent automorphism of B⊕B. This is a finite smooth hereditary graph chart. Its proper mark at N=2n+1 has basis e_i at i mod N represented by 0≤i<N, T e_i=e_(i+1), D e_i=e_(2i), C selects the odd representatives, and P selects 0. The full covariance DT=T²D holds on the marks.

Adjoin two copies u,v of U. Put X′=iX⊕uU⊕vU and use i also for the inclusion. The new cyclic step is

    T′i=iT+(u−i|U)PT,   T′u=v,   T′v=i|U.
    C′i=iC,  C′u=u,  C′v=0,  P′=iPπ.

The map is always invertible, with the source and range splittings giving its inverse. Write e_j=T′^j i|U, so u=e_{−2}, v=e_{−1}. Set

    J=i(1−C)+T′⁻² i C,    D′i=JD,    D′u=e_{−4},    D′v=e_{−2}.

Here J identifies X with the complement of e_{−4}U and e_{−2}U. Indeed Ad_T² C=C+P−Ad_T P, applied to C′, and C′=iCπ+P′_{−2}, give Ad_{T′⁻²}(iCπ)=iCπ+P′_{−1}−P′_{−4}. The subtracted last idempotent is a summand since P′_{−2} is a summand of C′. Thus D′ is invertible and fixes P′ pointwise on both sides. On the standard mark D′ doubles residues mod N+2. Old even outputs of D stay in their place and old odd outputs move back two positions. The two extra input positions go to −4 and −2.

There is a useful exact defect formula even when DT≠T²D on the input. Write I=i+(u−i|U)P=T′iT⁻¹ and J̃=J+(e_{−4}−e₀)P=D′I D⁻¹. A direct use of the preceding identities gives

    T′²J−JT²=(e_{−4}−e₀)PT².
    D′T′−T′²D′=J̃(DT−T²D)π.

For the first identity set A=T′²i−iT²=(e_{−1}−e₁)PT+(e_{−2}−e₀)PT². The left side is A(1−C)+T′⁻²AC+(1−T′⁻²)i(P₁−P)T². Here PTC=0, PT²C=(P−PP₁)T² and iP₁T²=e₁PT+(e₀−e_{−2})PP₁T². Substitution cancels the PT and PP₁T² terms, leaving the formula. The second follows on iX from PT=PDT, and on u,v directly. Finally D′T′i=J̃ DT, so the normalized endomorphism

    Z=1−(DT)⁻¹T²D

satisfies Z′=iZπ exactly. Any selected block of Z with respect to U,B,C₁, and appropriate finite auxiliary mixed transfers, can therefore be carried through the insertion.

## Reducing the cochain of full covariance

Write x,y for the source and target half-lengths, respectively, so the grid of matrix units has indices 0≤i≤2y, 0≤j≤2x. The degree zero terms of the raw graph have dimensions 1+xy. The degree one terms are logarithmic variations a of T, supported on even-even positions (zero counts as even), and b of D, supported where both indices are nonzero. At the proper marks the derivative of Z is

    (s−1)b + [1−d(1+s)]a,

where s sends both indices back one modulo their respective periods, and d halves both modulo those periods. This follows by differentiating DT and T²D in right logarithmic coordinates, normalizing by (DT)⁻¹. The interior difference columns (s−1)b form a forest with one boundary endpoint per path. Their cokernel identifies a matrix unit with e_r for r=i−j, over −2x≤r≤2y. At (i,j)=(2u,2v) the remaining map is

    e_h ↦ e_(2h)−e_h−e_(h+y−x),     h=u−v.

Indeed the halves after subtracting one are u+y and v+x, including u=0 or v=0. There are (x+1)(y+1) even-even slots, with their equal-difference duplications of total dimension xy. Shifting exponent h by x and the target exponent by 2x turns the map into

    P(z) ↦ P(z²)−(z^x+z^y)P(z),     deg P≤x+y.

If x≠y its kernel is k(z^x−z^y): dividing another solution by this one yields a rational function invariant under z↦z², hence constant by degree. At x=y the kernel is zero; any nonzero Laurent polynomial satisfying f(z²)=2f(z) has least and greatest exponent zero, and its constant must equal twice itself. The full covariance chart therefore has zero first extension between any two marks, including at equal marks. Their ordinary Hom dimension is δ_xy: the intertwiners preserve the unique marked position and the cyclic step, so a nonzero map requires equal periods and then is scalar. Its degree-two cokernel has dimension x+y+1−δ_xy. These are all cohomology groups of the finite *derived* relation chart; an ordinary presentation could have further syzygies.

## Compressing the scalar root

For the first mark x=0, remove the scalar gauge and write the n=y remaining parameters as a polynomial A with A(0)=0, deg A<n, and a scalar a. The raw remaining relation word is A(z²)−(1+zⁿ)A(z)−azⁿ. Project onto the odd-indexed basis by sending z^j to the basis vector of the odd part of j (j>0) and killing the constant. This is the quotient by the constants and all z^{2i}−z^i. It turns the relation into −Π(zⁿ(A+a)). The n exponents n,…,2n−1 represent all n doubling rays in 1,…,2n−1 exactly once. Thus the root-to-tail square matrix is invertible for every n>0, over every field.

The operation is finite on the B slots. Invert 1−D⁻¹C₁; on each mark D⁻¹C₁ halves a positive even index and kills all others. Define G=C(1−D⁻¹C₁)⁻¹D⁻¹TC on B. It sends e_(2s−1) to e_odd(s). The outgoing normalized residual mask L is projection onto B plus G followed by T⁻¹ from C₁ to B. The inverse is compatible with the insertion: D′⁻¹C′₁i=iD⁻¹C₁, while D′⁻¹C′₁ sends v into iX⊕uU and kills u. Thus invertibility is preserved and G′iC=iG. Dually the transpose mask on the marks is given using C T⁻¹D(1−C₁ D)⁻¹ C. Testing all bulk–bulk residuals and the two endpoint masks yields zero cochains in either direction from the root to every other mark. It leaves interior extensions at two positive half-lengths, already in degrees one and two at (1,2).

## A two-sided compression on every marked pair

Set t=y−x. In the range interval −2x≤r≤2y, retain the coefficients at even r outside the closed interval between 0 and 2t. Inside that interval project to the odd part of r with its sign, killing r=0. This gives x+y rows. For t≥0, the even negative rows eliminate the coefficients of P at h<0 triangularly, and the even rows above 2t eliminate all h>t triangularly. The same statement with left and right interchanged holds for t<0. What remains is the preceding odd-part calculation on [0,t] (reverse signs for t<0). Therefore its kernel is the gauge line when x≠y, and the one zero column at x=y. Accounting for the removed gauge, the corresponding pairwise answer is total orthogonality at unequal half-lengths and scalar self-Hom in degrees zero and one at equal half-lengths.

Equivalently one can impose the full normalized relation Z after adding x+y+1 degree-zero free variables to its right side. Index these variables by signed h in [−x,y]. Use column e₀ at h=0. When h is outside the interval from 0 to t use e_(2h−sgn h). On the remaining nonzero h use e_(2h)−e_h. Their span is exactly the kernel of the displayed compression. These columns are independent, including at t=0. Each positive h is carried by the mixed root-to-bulk slot at row 2h−1, and each negative h by the opposite slot. The distinction between inside and outside compares the times when the two odd cycles next return to their marked positions, starting from (2h,0) or (0,−2h). A finite realization must perform this simultaneous comparison and must carry its full derived graph, including left counits at the marks. The following constructions concern this outstanding issue.

## Finite simultaneous first-return states

For a bilinear map slot X→Y write S(H)=T_Y H T_X⁻¹. Use V=1−P, and write E(H)=H−V_Y H V_X for projection onto the union of the axes. For boundary input A define its forward state and positive return by

    W=A+V_Y T_Y W T_X⁻¹V_X,          R₊(A)=E(T_Y W T_X⁻¹).

Use T⁻¹ in place of T for a backward state and R₋. These operators are finite-equation constructions: for each input used below adjoin one new matrix variable W and one relation as displayed. If either argument is a standard odd cycle, its suppressed time step V T and the corresponding backwards step are nilpotent. Thus each state equation has an invertible linear part on the full scalar-cochain slot against *every* other argument. On two marked cycles R₊ sends each boundary grid unit to its next boundary intersection along simultaneous forward movement; R₋ is its inverse permutation.

For an extra root-to-bulk generator z=C z P, set A=Tz. It is supported in C₁ on the left and P on the right. Take a forward state with input A and a backward state with input R₊(A)P. Set A_in=C₁ R₋(R₊(A)P)P. The contribution z + A_in −D⁻¹ A_in−T⁻¹ A_in to the full residual gives exactly the required marked column. At coordinates (2h,0), the next source boundary occurs before or together with the target boundary exactly if 2h≤2(y−x). For this case the contribution has centered differences 2h and h with opposite coefficients; otherwise it has centered difference 2h−1. Use the reversed-side generator w=P w C. Take A=wT⁻¹, forward input A, backward input P R₊(A), and A_in=P R₋(P R₊(A))C₁. Its contribution is w + A_in − A_in D − A_in T. Use an independent c=P c P at the origin. Impose the single full matrix equation Z equals the sum of these three contributions. All the new generators have the zero marked value. The four state equations and the full matrix equation are taken as homotopy relations, with one degree −1 generator apiece in the same matrix slots. The resulting finite derived presentation is smooth by finite cell attachment to the hereditary base. At each pair of finite odd-cycle marks, first eliminate the four invertible state differentials. The preceding compression then gives all their claimed derived maps.

## Transport of the auxiliary states

The simultaneous first-return construction respects inserting two positions at both ends. Here is a finite proof independent of the marked sizes. Write L=V T and R=T⁻¹V for the target and source survivor matrices, and A_Y=P_Y T_Y, B_X=T_X⁻¹|_U. In the three old/u/v blocks, L′ has the nonzero blocks L at (0,0), A_Y at (u,0), and 1 at (v,u). The matrix R′ has the nonzero blocks R at (0,0), B_X at (0,u), and 1 at (u,v). For input iHπ the new forward state has old block W, where W=H+LWR, and blocks

    W′_(u0)=A_Y W R,     W′_(v0)=A_Y W R²,
    W′_(0u)=L W B_X,     W′_(0v)=L² W B_X,
    W′_(uu)=W′_(vv)=A_Y W B_X,
    W′_(uv)=A_Y L W B_X, W′_(vu)=A_Y W R B_X.

Substitution checks all nine recurrence equations, with discrepancies proportional to W−H−LWR when H,W are free variables. On boundary return split F=F₀₀+F₁₀+F₀₁ into its two root/nonroot types, with 1 meaning nonroot. Then

    R′₊(iHπ)=J₊(R₊H),
    J₊(F)= iF₀₀π + T′² iF₁₀π + i F₀₁π T′⁻².

This follows by multiplying W′ by T′ on the left and T′⁻¹ on the right. J₊ preserves all three boundary types.

For backward input H′=J₊H use l′=V′T′⁻¹, r′=T′V′ and I=T′iT⁻¹, Iᵖ=TπT′⁻¹. The first two steps from every sector of J₊H lie in the interior; after these steps l′²H′ r′²=I H Iᵖ. The next step of this last term is i(l H r)π for l=VT⁻¹, r=TV. Thereafter both indices are old nonroot survivors. Therefore the backward state anchored at H′ is represented by the finite expression

    W′ = H′ + l′ H′ r′ + I H Iᵖ + i(W−H)π,

where W=H+lWr. Its boundary return equals i(R₋H)π. These formulas hold for free state variables modulo their displayed defining relations, and their discrepancies factor linearly through the old relations, giving the corresponding map on their degree −1 cells. In particular the true insertion sends z,w,c and each A_in to their old blocks by inclusion. The remaining terms in the full output equation transport by i(−)π too: D′⁻¹ i C₁=iD⁻¹ C₁ and C₁πD′=C₁Dπ; also T′⁻¹iC₁=i T⁻¹C₁ and C₁πT′=C₁ Tπ. This supplies a finite forward substitution on this derived chart. The two one-sided regular-module and marked left-adjoint comparisons still require a proof.

## The degree-one root time

At length 2n+1 take a=e₀₀ as the logarithmic variation of T and b=−Σ_{j=1}^n e_{jj} in the interior variation of D. The displayed derivative has value −e₀₀: in the first part (s−1)b=−e₀₀+e_{nn}, while the a-contribution is −e_{nn}. This includes n=0. Vary c by −1 and put all other new variables zero. This gives a cocycle. The root variation of c vanishes on all gauge boundaries since the marked value of c is zero. The class thus generates the one-dimensional first self-Ext. Insertion identifies c with its old block, so the scalar on first self-Ext is one at every step. Evaluation of the root with the operator c defines a fixed compact two-term test for the scalar and degree-one self-maps, since the Koszul resolution at zero over k[c] has two free terms. This gives the tangent comparison at all marked pairs. A finite-dimensional ordinary ARC witness would additionally require the regular-target comparisons in [the one-sided criterion](2026-12-05-063438-one-sided-marking-with-only-regular-target-comparisons.md).
