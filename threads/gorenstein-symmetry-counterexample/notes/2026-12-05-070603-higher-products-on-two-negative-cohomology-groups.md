# Higher products on two negative cohomology groups and two vertices

Date: 2026-12-05T07:06:03+09:00
Agent: two_object_dg
Status: proved/agent

Let C be a proper connective dg algebra over an arbitrary field k, with H⁰(C)=k² and all its negative cohomology in degrees −s and 2−r(s+1), for integers s≥1 and r≥3. The k-dual DC is perfect as a right module exactly when it is perfect as a left module. In particular this covers arbitrary higher products between two labels with cohomology only in degrees 0,−1,−4.

Put S=ke⊕kf=H⁰(C), X=H^(−s)(C) and W=H^(2−r(s+1))(C). By minimal transfer over the separable vertex algebra S there is a strictly S-unital model on S⊕X⊕W, with all radical binary products zero. The only possible higher product on nonunit elements is μ_r:X^(⊗_S r)→W, by cohomological degree. Conversely any such map defines a minimal algebra, since W annihilates every nonunit operation. Any nonzero μ_r gives a genuinely nonformal model: in the r-ary identity for an isomorphism to the formal minimal model the invertible linear component on μ_r would vanish, since all target products of two negative-degree elements and all lower source nonunit operations vanish.

Draw the arrows of X and W between the two vertices with their given multiplicities. If their union is strongly connected and μ_r≠0, then the only finite-dual possibility, up to label exchange, is the following. There are a>0 forward arrows e→f in X, a single reverse arrow y in X, no loops, and one forward generator w of W. The operation is cubic and defines an a-by-a bilinear form

    μ₃(x,y,x′)=B(x,x′)w     (x,x′∈eXf).

Both duals are perfect exactly when B is nonsingular. For a zero higher product on a strongly connected quiver the only finite cases consist of two opposite single arrows. For triangular quivers symmetry follows from the dg triangular reduction.

## Weighted obstruction

Give every X weight one and W weight r. The operations respect the weights. Let H_ij(t) be the cohomological Euler characteristic by weight of e_i C e_j. If DC is perfect on the right then

    H(t⁻¹)ᵀ H(t)⁻¹ ∈ Mat₂(ℤ[t,t⁻¹]).

Indeed a homogeneous minimal semi-free resolution of each D(Ce_i) has finitely many cells. To see the finiteness after retaining the extra weight, one may choose homogeneous bases at successive projective covers in the usual construction over a proper connective algebra with split semisimple H⁰. Its reduction to S has zero differential. Forgetting the weight still gives a minimal resolution, so perfection of the ungraded object forces finitely many generators. The Euler row of the module is therefore a Laurent combination of the two projective rows. The proper realization on the left is tested by applying the right argument to the opposite A∞ algebra, for which the role of the two arrow directions is interchanged. The same observation applies to any simple claimed perfect below.

For the dimension matrices A of X and B of W, the signs in H are ε=(−1)^s and (−ε)^r. Replacing t by −εt normalizes it to I−At+Bt^r.

## The two-by-two matrix obstruction

Let A and B be two-by-two matrices with nonnegative integer entries. Assume both off-diagonal entries of A are positive and B≠0. Put H(t)=I−At+Bt^r with r≥3. If H(t⁻¹)ᵀH(t)⁻¹ has Laurent-polynomial entries over ℚ, then up to a simultaneous permutation of labels

    r=3,   A=[[0,a],[1,0]],   B=[[0,1],[0,0]],   a≥1.

The Laurent condition holds for these matrices.

Here are the details. Write A=[[p,a],[b,q]], T=tr A, E=det A, U=tr B and K=tr(adj(A)B). The determinant is

    D(t)=1−Tt+Et²+Ut^r−Kt^(r+1)+det(B)t^(2r).

Put G=t^r H(t⁻¹)ᵀ. The matrix GH⁻¹ must be polynomial since its denominator D has constant term 1. If B is nonsingular, GH⁻¹ is bounded at infinity and hence constant. Thus G=CH for some constant matrix C. The term −Aᵀt^(r−1) in G has no counterpart in CH, impossible. We may assume B has rank one. The determinant of the original Laurent matrix is D(t⁻¹)/D(t), so D is reciprocal up to scalar. Indeed D divides t^deg(D) D(t⁻¹) and they have the same degree. The leading coefficient of D is ±1, and D(t) equals that coefficient times t^deg(D) D(t⁻¹).

Suppose first K≠0. Reciprocity gives K=±1 and U=KT. If T,U>0 this gives K=1, T=U. For r≥4, E=0 because the reciprocal coefficient in degree r−1 is zero. For r=3, the coefficient in degree 2 is its own negative, giving the same vanishing. Hence A and B have rank one, and C=A−B has trace 0 and determinant −1. We will use the following consequence of GH⁻¹ being polynomial. At t=1 (or at −1 whenever D(−1)=0), one has ker H(t)⊂ker H(t)ᵀ since G(t) is a nonzero scalar multiple of H(t)ᵀ. A singular matrix of rank one with this property is symmetric: a decomposition xyᵀ forces the vectors x,y to be proportional. Now H(1)=I−C has rank one since C has eigenvalues ±1, so C is symmetric. The integral symmetric matrix C satisfies C²=I. Its rows have norm one, so it is a signed permutation. If C were off-diagonal with both signs the same, rank one of both A and B would give ab=(a∓1)(b∓1), impossible for positive integers a,b. Thus after swapping vertices C=diag(1,−1). It follows from det A=det B=0 that p=q+1 and ab=pq, in particular q≥1. We have

    B=[[q,a],[b,p]],  T=2q+1≥3,
    D=1−Tt+Tt^r−t^(r+1),   H₁₁=1−pt+qt^r.

The numerator of (GH⁻¹)₁₂ is (1−t^(r−1))(a t G₁₁+b H₁₁), where G₁₁=t^r−pt^(r−1)+q. Modulo D the parenthesis equals (a+b)H₁₁, by t^(r+1)=1−Tt+Tt^r. There is a real root ξ of D in (0,1): D(0)=1, D(1)=0, and D′(1)=(r−1)T−(r+1)>0. Since ξ^(r−1)≠1, divisibility forces H₁₁(ξ)=0. But D(ξ)=−ab(ξ^r−ξ)^2≠0 if H₁₁(ξ)=0. This is a contradiction in characteristic zero for the *integer Euler dimensions*, independently of the base field of the dg algebra.

The other possibility with K≠0 is T=U=0. Both matrices have zero diagonal. The rank-one B has just one positive entry, say B₁₂=c>0. Now D=1−ab t²+bc t^(r+1). The two off-diagonal entries of H(t⁻¹)ᵀ adj(H) give, after multiplication by monomials and harmless signs, b−a t²+c t^(r+1) and c−a t^(r−1)+b t^(r+1). Each must be a scalar multiple of D by its degree and constant term. The first comparison gives b=1; the second gives r=3 and c=1. Direct substitution gives the Laurent property in this case.

It remains to handle K=0. If U=0 the rank-one B has one off-diagonal entry and K is strictly negative, a contradiction. Thus U>0 and the reciprocal D=1−Tt+Et²+Ut^r has U=1. For r≥5 we would have T=E=0, impossible since det A=−ab when T=0. For r=4, we have T=0. Up to vertex exchange write B=[[1,c],[d,0]] with cd=0. Then K=−bc−ad=0 forces c=d=0. Here the lower-left numerator of H(t⁻¹)ᵀ adj(H), multiplied by t, is −a+b t². Its degree is smaller than r and it is nonzero.

For r=3 reciprocity gives E=−T, and B has the same form [[1,c],[d,0]], cd=0. From K=0 we get q=bc+ad. Since H(−1)=I+A−B has zero determinant by E=−T and U=1, it is symmetric by the kernel argument (including the zero-matrix case). This says a−c=b−d. We may transpose A,B when considering these rank and symmetry conditions, so it suffices to treat d=0. Then a=b+c, q=bc. The equation pq−ab=−p−q gives p(q+1)=b². As q+1=bc+1 is relatively prime to b, it must be 1. Hence q=c=d=0, a=b and p=a². This conclusion also holds in the transposed case, without assuming the Laurent-divisibility hypothesis is invariant under transposition. The lower-left numerator multiplied by t is again −a+b t², impossible since deg D=3. This finishes the proof.

## A reverse arrow supplied only by W

Suppose the union of the arrows in A and B is strongly connected, but at least one off-diagonal entry of A is zero. If A,B≠0, dual perfection is impossible except when X and W each supply a single arrow in opposite directions and there are no loops. The algebra in this exception is formal with projective-injective regular modules up to shifts on the primitive summands.

For details, the full-rank B exclusion and all determinant identities above hold whenever A≠0. Suppose rank B=1. If just one off-diagonal entry of A is nonzero, label so A₁₂=a>0, A₂₁=0. Strong connectivity requires B₂₁=d>0. If K=0 and U>0, reciprocity at degree r gives E=−T for r=3, T=0 for r=4, and T=E=0 for r≥5. Here E=pq≥0, hence T=0 in all cases. Then K=−ad<0, a contradiction. If K=0 and U=0 then B, having rank one and a reverse arrow, consists only of that reverse entry, again giving K=−ad<0.

For K≠0 and T,U>0 the rank-one, integral symmetric involution C=A−B follows as above using only the trace and determinant identities and H(1). It cannot be diagonal because B₂₁>0 and A₂₁=0. Thus its two off-diagonal entries equal −1, making B₁₂=a+1 and B₂₁=1 with unchanged diagonal. But det A=0 gives pq=0, contradicting det B=pq−(a+1)=0. The remaining reciprocal case T=U=0 gives zero diagonal for A,B. Necessarily B consists of the single reverse entry d. Then D=1+ad t^(r+1) forces ad=1. No r-step X-paths exist, so the higher operation vanishes. Each right and left injective is a shift of a projective, since both vertices have exactly one incoming and one outgoing arrow and all radical products vanish.

If A is diagonal and nonzero, strong connectivity requires both off-diagonal entries of B nonzero. Rank one implies both diagonal entries of B are positive, so U≥2 and K=qB₁₁+pB₂₂≥T>0. Reciprocity gives K=1 and U=T, which is impossible. Finally if A or B vanishes, the algebra is a formal radical-square-zero algebra in one common degree. Applying the weighted Euler test to H=I+zN (a change of variable by a signed monomial) gives the corresponding strongly connected classification directly. For invertible N, (zI+Nᵀ)H⁻¹ would be constant, so NᵀN=I. For singular N the degree-one determinant 1+tr(N)z cannot be reciprocal because both diagonal entries of N are positive. Hence the finite case consists of one arrow each way with no loops, which again gives shifted projective injectives. The same divisibility argument works in the signed original variable: individual degrees are integral multiples of its common weight, and the formulas are polynomials in that monomial.

If the union is not strongly connected, the dg algebra is triangular by the ordering of its two labels. The [triangular descent and local theorem](2026-12-05-030044-local-degree-zero-algebras-and-triangular-components-of-a-proper-dg-algebra.md) then gives symmetry: asymmetry would have to descend to one of the two diagonal algebras, each of which has local degree-zero cohomology.

## The exceptional trilinear operation

Let r=3, b=c=1, d=0. Then |w|=−3s−1. For right modules set P_i=e_i C and I_i=D(Ce_i). The cohomological dual I_e has a generator y* at f in degree s, taking y to e*. The linear map from the suitably shifted P_f determined by y* induces this isomorphism on cohomology. Hence I_e is perfect for all B.

Let x₁,…,x_a be a basis of eXf. Form the finite twisted module P with one e-cell g in degree 3s+1 and a cells u_i of type f in degree 2s. Its only twisting entries send u_i to gx_i. Compositions of two twisting entries are zero at the cell level. Map P→I_f by assigning g↦w* and u_i↦0 under the twisted Yoneda description of maps to a right A∞ module. The map is closed because the binary action w*·x_i vanishes. In the underlying vector complex of P each u_i differentiates to gx_i, all other terms having zero differential. The surviving basis is g at e in degree 3s+1, u_i y at e in degree s, and gw at f in degree zero. The closed map takes g to w* and gw to the dual of f. On u_i y it is, up to the common shift sign, the functional

    x′ ↦ w*(μ₃(x_i,y,x′)) = B(x_i,x′).

Indeed, evaluation of a closed twisted Yoneda map on a cell with one arrow on the right sums its ordinary module action and its module action with one internal twisting entry. Here the former vanishes for u_i and the latter is the indicated action of the two arrows on w*. There are no terms with two twisting entries. In particular this map is a quasi-isomorphism exactly when B is nonsingular, giving a finite right perfect model then.

If B has nullity h>0, its cone has cohomology k^h at e in degree s−1 and k^h at e in degree s, with no other cohomology. Transfer to a strictly unital minimal A∞ module on this graded S-space. No radical binary action is possible because every radical arrow, including w, changes the label. An action on two or more negative inputs reduces degree by at least 2s+1. Thus the cone is a direct sum of 2h shifted copies of the right e-simple. That simple is nonperfect: its Euler row times H⁻¹ has first entry 1/(1−at²+t⁴), which is not Laurent. Hence I_f cannot be perfect. Reversing the arrows and relabelling e,f replaces B by ±Bᵀ; its rank gives the same condition for the left dual.

## Generators of different cohomological degrees

The same classification holds for a minimal model S⊕X⊕W with arbitrary strictly negative generator and output degrees, under the structural assumption that all nonunit operations vanish except for the specified operation μ_r:X^⊗r→W. Give each homogeneous x∈X of cohomological degree d the internal bidegree (1,d), and each w∈W of degree c the bidegree (r,c+r−2). The operation preserves both components. With weight variables t,z, specialize z to −1 and t to −t in the bivariate Euler matrix. An X-entry contributes −t and a W-entry contributes +t^r, including the original cohomological sign. Thus the same numerical lemma applies. Evaluation in the two-variable argument is legitimate as an identity F H=H(t⁻¹,z⁻¹)ᵀ of matrices over Laurent polynomials for a finite homogeneous model; the specialized H still has determinant with constant one.

In the exceptional form write d_i=|x_i|, d_y=|y| and c=|w|. The same P uses |g|=−c and |u_i|=−c+d_i−1. Give g first internal weight −3 and u_i weight −2. The map of the middle pieces in shifted degrees is the same square matrix B, with B_ij possibly nonzero only when d_i+d_j=1+c−d_y. The shift and bar signs multiply the entries by harmless scalar signs on each homogeneous degree block. Its rank and the rank on reversing all arrows still agree: the opposite triple-product sign is constant on each block with a specified d_i and its uniquely complementary d_j. All cohomology of the evaluation cone has first internal weight −1, even when it occupies many cohomological degrees. Every nonunit module operation strictly increases the first weight, so in a weight-graded minimal model the cone splits as shifts of e-simples. This proves the singular and nonsingular alternatives without a common generator degree. In the one-arrow-each-way formal case with distinct generator degrees the two injectives are still shifts of projectives separately.
