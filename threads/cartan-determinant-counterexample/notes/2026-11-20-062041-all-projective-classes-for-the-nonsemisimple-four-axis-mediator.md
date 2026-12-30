# Determinant stratification of the two returning extension classes

Date: 2026-11-20T06:20:41+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited, with integral and Laurent-polynomial certificates.

Fix any ground field and the mediator T=K/k(u+v) from [the integral nonsemisimple connector](2026-11-20-061147-a-nonsemisimple-mediator-with-an-all-field-negative-cartan-unit.md). Choose nonzero p=p₁r₁+p₂r₂+p₃r₃ in the three-dimensional Ext¹_M(T,Y), and q=q₁r₂+q₂r₁+q₃r₄ in Ext¹_M(T,gY). Their independent scalar multiples give the same middle module

    E(p,q)=(K⊕Y⊕gY)/k(u+v+p+q).

Write a=[(p₁,q₂)≠(0,0)], b=[(p₂,q₁)≠(0,0)], c=[p₃≠0], d=[q₃≠0], and h=[c+d>0]. The determinant of the basic endomorphism algebra after adjoining E(p,q) to M is

    s(p,q) = −4+3(a+b+c+d)−h.

Consequently the only ordinary negative units are the two common physical coordinate-line choices (r₁,r₁) and (r₂,r₂). The preceding certificate proves exponential projective growth there over every field. For a half-turn-stable repair a=b and c=d, by comparing Hom into L,gL and C,gC below. The sole stable ordinary unit with determinant +1 is thus the joint pure point (r₃,r₄), already excluded by the nonunit cubic evaluation 4. No ratios over extension fields change these conclusions.

Put Q=K⊕Y⊕gY and ℓ=u+v+p+q. For each target X let e_X be the dimension of End-evaluation, namely the span of f(ℓ) for f∈Hom(Q,X). The column h(M,E)=h(M,Q)−h(M,k) is independent of p,q. Indeed K→T is surjective on Hom from M and all four branch sources, and this property passes to the pushout. On the other side h(E,X)=h(Q,X)−e_X. As the map Hom(Q,Q)→Hom(Q,E) is surjective, e_E=e_Q−1. The integer column of weights w=C_M⁻¹h(M,E) has nonzero entries −4 at T₂, 3 at L,gL, 1 at A,gA, −2 at B,gB, 4 at C,gC, and −1 at D,gD. Thus the Schur factor is −1+Σᵢwᵢeᵢ−e_Q. The constant and weights follow from the universal old Hom matrix.

| target X | e_X |
| --- | ---: |
| T₂,B,gB | 0 |
| L,gL | a,b |
| A,gA | 1,1 |
| C,D | c |
| gC,gD | d |
| K | 1+h |
| Y,gY | 2,2 |

For a cyclic target with at least two of x₂,x₄,x₁−x₂,x₃−x₄ nonzero on its top modulo the second radical, any map from K,Y,gY has image in the radical. Otherwise its top functional would be proportional to at least two of the four distinct source covectors. Thus evaluation of the gluing line can only reach the square layer. Write hⱼ for the square-layer coefficient of the image of the j-th source branch in a fixed target square. For the x₁-square coordinate the three operators x₂,x₄,x₃ vanish on the target radical in that coordinate. They force h₁=h₂=h₄=0, leaving only h₃. Conversely any h₃ is attained when the x₁-square is nonzero by sending the source top into the x₁-line of the target radical according to the third source covector. The x₃-square similarly reads only h₄. For the x₂-square, vanishing on x₁ gives h₁ℓ₁+h₃ℓ₃=0 for two independent covectors, hence h₁=h₃=0, and x₃,x₄ also give h₂=h₄=0. The x₄-square is identical after exchanging channels. This proves the B,C,D rows and their mirrors, including the inhomogeneous D since the only target actions being used are on its radical. For L and gL the cyclic quotient reads the indicated coefficient on either source. For A, the K-quotient sends u to the nonzero square. Only the third source first branch could contribute a first radical vector. The copy where it is retained on the chosen vector is Y, whose third square vanishes; any map from it to A must therefore kill that first coordinate modulo the second radical. The argument for gA is the half-turn.

Finally the K-diagonal gives the line k(u+v). The branch maps into K vanish on the top and may supply u from p₃ and v from q₃, independently when present. For the target Y, evaluation includes its one-dimensional square and the line of p modulo its squares. Its self maps act scalarly on the top; maps from gY to Y kill the top, so these exhaust the image. The argument for gY is symmetric. Substituting the table proves the formula. When both c,d are one, K splits off once in the presentation; replacing E by its remaining indecomposable makes integral row and column subtractions, preserving the Schur factor. Otherwise E itself is indecomposable. The lifting argument using the four top covectors in the preceding note holds over all fields.

## The two coordinate boundaries

If q=0, p≠0, the basic addition is gY and Vₚ=(K⊕Y)/k(u+v+p). The K-square v cannot be read from Y, so the two diagonal top scalars of a compatible lift agree, proving indecomposability of Vₚ. Use the old base M⊕gY, of determinant −1, and Q′=K⊕Y. Its weights C_old⁻¹ h(old,Vₚ) at T₂,L,gL,A,gA,B,C,D,K are respectively −2,1,1,−1,1,−2,4,−1,1, with all others zero. The constant preceding Σwᵢeᵢ−e_Q′ is zero. The same evaluation calculation gives the basic determinant

    2−[p₁≠0]−[p₂≠0]−3[p₃≠0].

The only negative unit occurs at p=r₃. A map Y→K reading r₃ as u transforms the relation into v+r₃ʸ. Both terms have cubic degree one, so K⊕Y and its quotient give an explicit grading. The integral cubic evaluation of the reduced M⊕gY⊕Vₚ is 2, hence the three-sheet cover determinant is −4. The reflected boundary is identical. Both branches zero give M⊕Y⊕gY⊕T, of determinant zero. Neither one-sided family is fixed by the half-turn.

## Distinct points adjoined simultaneously

For two joint nonzero parameters e=(p,q) and f=(p′,q′), every map Q→E_f lifts to Q. Its evaluation on ℓ_e has rank e_Q(e) minus the dimension lost on projecting away the line ℓ_f. That line is in the evaluation image precisely when p′ is proportional to p and q′ to q: its K coordinate u+v is always available, and the two branch evaluation images modulo squares are exactly kp and kq. Consequently, for any collection of distinct projective parameters, the relative Schur matrix has (i,j) entry s_i−1+δᵢⱼ. This proves the parameter classification up to isomorphism as well, by right minimality of the Q presentations. Duplicate copies of the old summand K are removed by the same row and column operations as above. The full determinant is therefore 1+Σᵢ(sᵢ−1).

For a genuinely asymmetric orbit pair the Schur block has diagonal s, off-diagonal s−1. Its fixed and anti factors are 2s−1 and 1. Thus both final sector signs equal −1 precisely when s=1. Besides the single fixed pure point already treated, every such pair has a representative with p=r₃+αrⱼ and q=rⱼ in physical coordinates, j=1 or 2 and α arbitrary. The half-turn sends it to the partner supported on the opposite physical branch. These are distinct projective points for distinct parameters.

The presentation of this representative can use v+p+q in its line by reading the r₃-coefficient as u. For j=1 all its terms are cubic homogeneous (v and r₁,r₃ have degree one). For j=2 and α≠0 the mixed weights of r₃ and r₂ break that grading. Indeed the intrinsic projected line kp in Y modulo J² is preserved under isomorphic relative-cover lifts, while the cubic character twist changes its ratio. As in the preceding note one may extend the field to contain a primitive cube root, or in characteristic three use 1+ε over the dual numbers. Thus this is a genuine continuous family of inequivalent nongradable sign units on two added objects, rather than additional single-object negative points.

## Exclusion of both orbit families

For j=1 the regular three-sheet cover has determinant 28² over every field for every value of α. After moving the u term into r₃, keep the three summand tops of Q in degree zero. Both parts of p and the whole normalized gluing line are homogeneous in degree one. Use the opposite grading for the conjugate. The graded commuting equations split by degree. For α≠0 their nonzero pivots over ℤ[α,α⁻¹] are units ±αⁿ; for α=0 the corresponding integer equations have unit pivots. Evaluation at a primitive third root gives 28 in each case. For j=2 and α=0 shift the gY top by two to put q=r₂ in the same degree as v+r₃, and use the inverse shift on the half-turn. Its primitive cubic determinant is 10. In all three cases the ordinary reduced evaluation is 1, and the regular cover determinant is the norm of the nonunit primitive evaluation. The usual T₄ truncation and graded-cover comparison imply infinite global dimension over every field.

For j=2 and α≠0 the nongradable orbit has the stronger ordinary recurrence Ω²F(k) ⊇ F(k)² over every field. Here F=Hom(M⊕E⊕gE,−). Put t=α and work over the Laurent ring ℤ[t,t⁻¹]. Use the line v+(r₃+t r₂)ʸ+r₂ᵍʸ to define E in the Q model. The two approximation domains, after any field specialization with t nonzero, are

    P₁ = L⊕gL⊕A⊕gA⊕E⊕gE                       (dimension 58)
    P₂ = T₂⁴⊕B²⊕gB²⊕K³⊕E²⊕gE²                  (dimension 163).

There are integral Laurent matrices giving 0→N₁→P₁→k→0 and 0→N₂→P₂→N₁→0, with dimensions 57 and 106 for the kernels. Their derivation uses the specified rational QPA map bases at t=1,2 to select candidate monomial entries. The exactness proof then treats t as an indeterminate. It verifies each of the four arrow-commutation identities, the zero composites, and the full ranks of the inclusions and quotient maps using only pivots ±tⁿ. These identities prove underlying exactness after every specialization. The kernel arrow matrices satisfy the original relations by their injection into the corresponding domain.

For each of the sixteen retained sources X, the verifier computes the Laurent ranks of the commuting equations for Hom(X,N₁), Hom(X,N₂), and Hom from X to the summands of both domains. Eliminating all nonzero equations using only monomial units gives the indicated Hom dimensions over every field with t≠0. At each of the two steps the Hom dimensions of the kernel and the target sum to that of the domain. This proves Hom-exactness after every specialization, without assuming that QPA's choices at the two rational sample points remain a basis elsewhere. Finally two Laurent maps k→N₂ and two maps N₂→k commute with the arrows, and their composite matrix is exactly the identity of k². Thus F(k)² splits from the second syzygy of F(k) in this projective partial resolution. As the regular summand is retained, F(k) is indecomposable and nonprojective. Removing projective summands therefore preserves its multiplicity in a minimal second syzygy, and Ω²ⁿF(k) contains at least 2ⁿ copies of F(k).

This settles every individual point, including the two one-sided boundaries, which has an ordinary determinant −1 or gives a negative unit on descent from a half-turn-stable addition with ordinary determinant +1. It also settles every asymmetric point whose two-object orbit can have these signs. The rank-one formula gives the numerical determinants for larger collections; it does not decide smoothness for all larger collections of distinct points.

## Reproduction

Run four_axis_return_class_strata.py with uv from the repository. It imports the shared four-axis QPA and integral-model libraries and no other experiment. It contains the QPA basis indices for the two finite maps and both diagonal splittings. Its JSON output gives the Schur weights and constants, the four primitive cubic evaluations, the Laurent kernel dimensions and the Hom dimensions for each retained source. All symbolically verified ranks and composites are over ℤ[t,t⁻¹], so the final recurrence has no exceptional prime or nonzero value of t. The determinant stratification and reduction to the two paired lines are proved above; the script verifies the exact matrix inputs used there.

[The computation record](../../../results/cartan-determinant-counterexample/2026-11-20-four-axis-return-class-strata.md) gives the regeneration command and integral outputs.
