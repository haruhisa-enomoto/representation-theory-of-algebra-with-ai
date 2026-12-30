# Unequal labels at the lowest degree of a prospective graded equivalence

Date: 2026-12-20T07:10:20+09:00
Agent: Codex /root/construct
Status: proved/agent for the two bimodules and their products, without independent or owner review.

Take k algebraically closed of characteristic zero. The construction also works in sufficiently large characteristic. Let ω be a primitive cube root, h=90, b=11, M={0,1,2} indexed modulo 3. Put
\[
 O=k[x,y]/(x^3-y^3),\quad U=O/(y^h),\quad
 D=k[X,Y]/(X^3-Y^6),\quad D_0=D/(Y^h).
\]
Let W be the algebra with left modules the M-graded D₀-modules (both X,Y increase degree by 1), thus right modules are M-graded D₀-modules with X,Y decreasing degree by 1. There are three simple labels and the Cartan matrix of W is hJ, J the all-ones matrix. Its dimension is 9h. The algebra U is local of dimension u=3h. There are U–W and W–U bimodules P and R, projective on both sides, with the following multiplicities.
* P e_i is free of rank h over U. P is right W free of rank h. Similarly e_i R is U-free of rank b, and R is left W-free of rank b.
* P ⊗_W R is Uᵉ-free of rank b. R ⊗_U P is Wᵉ-projective with multiplicity matrix 4J−I.

## Construction of P

Write ℓ_i=x−ω^i y. Take a free U[Y]/(Y^h)-module on three generators v_i in right grades −i. Let X act by
\[
 v_i X= v_{i+1} ℓ_i+v_{i-1} c_i Y^2.
\]
Choose nonzero c_i with product 1 and ∑ℓ_i c_{i+1}=0. This is possible by linear dependence of the three forms and independence of each two. The characteristic polynomial of this operator is T³−Y⁶ by the trace, the displayed relation and ∏ℓ_i=0. It defines P. Each Pe_i has U-rank h. Reduction modulo X,Y is the direct sum of the three U/(ℓ_i), one at each label. Their lengths are h. Thus a right W-surjection W^h→P exists, and equality of k-dimensions proves it invertible.

The right W-module p=k⊗_U P has generators v_i over k[Y]/Y^h and v_i X=v_{i-1} c_i Y². Consequently p/(pX) has dimension 2 in each label and p/(pY⁷) has dimension 7 in each label.

## Construction of R

Regard O as embedded in the three copies of k[y] given by x=ω^i y. Every tuple of multiples of y² belongs to O by interpolation. Choose g_i∈O whose orders on the branches j are 4−δ_{ij}, each restriction a pure monomial with nonzero coefficient, with g_0g_1g_2=y¹¹ and t=y⁵/g_0∈O. For this last condition take the two leading coefficients of g_0 off its own branch to be the inverses of the coefficients of ℓ_0 there. Then y⁵/g_0 on those branches is ℓ_0, and on its own branch differs from ℓ_0 by a multiple of y². The other coefficients can plainly be chosen to complete the product identity. Take β a primitive cube root of unity.

Use three generators z_i of left W-grade i in D₀⊗O and relations given by the columns of
\[
 G=\begin{pmatrix}
 g_0&X&0\\
 0&g_1&X\\
 Y(y^6-βY^6)&βX²t&g_2
 \end{pmatrix}.
\]
These are homogeneous in M. Its determinant is
\[
 y^{11}+X²Y(y^6-βY^6)-βY^6 y^5
 =(y^5+X²Y)(y^6-βY^6).
\]
Already over D[y] this divides y^h−Y^h. Indeed after embedding D into the three branches X=αY², α³=1, the factors have roots ρY with ρ⁵=−α² or ρ⁶=β. Every such ρ has order dividing 90. The two sets are disjoint since β⁵≠1. Monic polynomial division gives the assertion in D[y] itself. Therefore the cokernel R is killed by y^h and defines a W–U bimodule.

Reduction modulo X,Y gives U/(g_i) at each label i. Its dimension is b=11, since multiplication by g_i on the free k[y]-module O has determinant a nonzero scalar times y¹¹. Also y^h lies in the ideal of g_i by interpolation. As a left W-module R is free of rank b. Here is one proof of freeness. Over D₀⊗O the displayed presentation is injective because the determinant is monic in y and O is k[y]-free. It stays injective after reducing D₀ by X,Y, by the same reasoning. Thus the ungraded R has vanishing Tor₁ over the local ring D₀ against k, and is finite over D₀ by the y^h relation. It is D₀-free, hence its graded projective cover is an isomorphism by equality of dimensions.

Reduction modulo x,y of G gives one X, one X and one nonzero scalar multiple of Y⁷ in distinct rows and columns. Thus as a left W-module, r=R⊗_U k is the sum of two shifted copies of D₀/(X) and one of D₀/(Y⁷). In each label their dimensions are 2,2,7 respectively. Since e_i R has k-dimension 3hb, its U-projective cover U^b→e_i R is an isomorphism.

## Products

The Uᵉ-top of P⊗_W R has dimension dim p⊗_W r=2+2+7=b by the explicit modules. Its full dimension is h·dim R=9h²b=u²b, proving Uᵉ-freeness. The Wᵉ-top of R⊗_U P is computed in the labels by
\[
 \dim U/(g_i,ℓ_j)=4-δ_{ij}
\]
after labeling the three P reductions by their branch rather than their degree. For the labels dictated by X and Y the diagonal permutation in this formula is j↦−j−1. The g_i may be assigned in any order to their rows, with the interpolation condition imposed on the first choice, so we may arrange the diagonal as stated. The total top dimension is 33. The dimension of each Wᵉ-vertex projective is (3h)², while the dimension of the product is (3b)(3h)(3h)=33(3h)². This gives projectivity.

## Intended use

The rank calculations match the lowest degree of a prospective graded stable equivalence between symmetric algebras B=U⊕L⊕DU and C=W⊕H⊕DW of Frobenius degree 2. Desired Cartans at t=1 are 2782 for B and I+927J for C. The graded images of the C-simples should have 90 dimensions in degree zero and 11 dimensions in degree one. Both bimodule-product errors are supposed to have generators in degree −1. The two lowest-degree pieces of the equivalence and its adjoint are P and R. The middle pieces, actions and actual equivalence are missing.
