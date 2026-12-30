# A reciprocal Cartan condition for terminal projective rows and a family passing integral duality

Date: 2026-11-18T19:02:56+09:00
Agent: Codex /root
Status: proved/agent for the graded conditions, the construction and the regular obstructions. The minimal projectives and extension dimensions of the two specified cyclic modules are verified-computationally over ℚ. Independent audit and owner check are deferred.

The original five-vertex Γ,J admit ordinary triangular realizations whose graded Cartan determinant is 1+y and whose graded Cartan matrix and reciprocal transpose generate the same integral Laurent lattices. This holds in an unbounded family. The first member has an added left module presented by a single mixed linear relation and an added right module presented by two quadratic relations. Both give positive third extensions into the original ideal, so every realization with those two cyclic modules has both regular dimensions infinite. The construction distinguishes a fully compatible nonconstant determinant from a match of determinants alone.

## The common kernel over a ring of truncated polynomials

Write G for the old Cartan matrix, J_c for the matrix of original ideal dimensions, and m,u,b,c for the ordinary vectors of the source M, added left module U, added right row B and intermediate row C. All vectors are columns. Put A=J_c G⁻¹, H₀(y)=G+yJ_c and H(y)=H₀(y)+yu bᵀ. The old-to-intermediate block of the full graded matrix L(y) is H(y)a, where a is the multiplicity vector of the old projective column P. Its determinant is

    p(y)=det H(y)+y² cᵀ adj(H(y))m.

These blocks and the three auxiliary sources are in the [graded Cartan calculation](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md#necessary-compatibility-of-the-graded-kernels), with the added rank-one term in H. The matrix H₀(y) is unimodular because A is nilpotent.

If either ordinary regular dimension is finite, the appropriate row or column lattice of L(y⁻¹)ᵀ lies in that of L(y) over ℤ[y,y⁻¹]. The determinant quotient, after clearing the power of y, is constant since a polynomial and its reverse have the same degree and nonzero endpoint coefficients. Applying reversal twice shows that constant is ±1. Since p(0)=1 the leading coefficient of p is ±1, and the comparing Laurent matrix is unimodular. Taking reciprocal transpose then yields equality of both row and column lattices. In particular L(y) and L(y⁻¹)ᵀ have the same right kernel after reduction modulo any Laurent polynomial.

In a common right kernel write the coordinates as (x,p₀,g,s₁,s₂,s₃), with x in the five old positions and p₀ the intermediate coordinate. The original kernel equations give g=−s₃, s₂=0, s₁=−yp₀ and s₃=−y mᵀx. The transpose equations in the g and s₁ columns give g=0 and mᵀx+s₁=0. Hence all five extra coordinates vanish, leaving precisely

    H(y)x=0,        H(y⁻¹)ᵀx=0,        cᵀx=mᵀx=0.

This calculation works over each truncated local polynomial ring as y is a unit there. The kernel over a residue field has dimension at most one, since H₀ is invertible and H differs from it by rank one.

## A terminal projective coefficient cannot have a nonconstant determinant

Take B=G₄ᵏ, k≥1, so b=k e₄, and put t=k u₄. The projective column, intermediate row, modules, actions and products are otherwise arbitrary. Either finite regular dimension requires p(y)=1 and u₄=0. The argument uses the integral dimensions and works over any characteristic in which the original dimension tables G,J_c hold.

For a root ζ of multiplicity l, work over the characteristic-zero ring ℂ[y,y⁻¹]/(y−ζ)ˡ. The Smith form of L over the local discrete valuation ring has a single nonunit elementary divisor because the residue kernel has dimension one. Its valuation is l. There is consequently a common kernel vector whose reduction at ζ is nonzero. Its old part x is a scalar-unit multiple of x(y)=H₀(y⁻¹)⁻ᵀ e₄ by the second old equation. Indeed the scalar k y⁻¹uᵀx multiplying this column, up to sign, cannot vanish on reduction. Also x₄ is a unit by the first old equation, since b=k e₄.

The five entries of y⁴x(y) are (−2)⁴⁻ⁱ(y+2)ⁱ for i=0,…,4. This is checked by multiplying by H₀(y⁻¹)ᵀ, using Gᵢⱼ=binom(5,j−i) above the diagonal and the [matrix A](2026-11-18-184252-a-terminal-source-matches-all-positive-extensions-and-the-inflated-projective-row-returns.md#solving-for-the-receiver-from-the-desired-comparison). Since x₄ is a unit, y+2 is a unit here. The last row of H(y)x(y)=0 reads 2yx₃+(1+(2+t)y)x₄=0. Thus (y−ζ)ˡ divides

    (t+2)y²+(2t+1)y+2.

It follows that p divides this quadratic over ℂ. The linear coefficient of p is t. In degree two its constant coefficient one would force p to equal half the displayed quadratic, whose linear coefficient is t+1/2. In degree one its unit leading coefficient forces t=1 and ζ=−1, where the quadratic has value two. Only p=1 remains. In particular taking C=e₄(J⊕U⊗G₄) to give both original and added evaluations cannot repair positive U₄, regardless of the source or either action.

## Designing an integral family at the root −1

Let v=(1,4,6,4,1)ᵀ and w=(1,−1,1,−1,1)ᵀ. Fix any integer n≥0 and set

    x=(−n−1, 0, n, 1−2n, 3n−3)ᵀ,
    u=H₀(−1)x   =(2n, 7n+2, 9n+5, 5n+4, n+1)ᵀ,
    b=H₀(−1)ᵀx =(n+1, 3n+5, 3n+8, n+5, 1)ᵀ,
    m=c=v.

The design comes from imposing xᵀAʲGx=0 for 1≤j≤4 and xᵀGx=1. On v-perpendicular vectors x=(a,d,h,f,−a−4d−6h−4f), the degree-one and degree-two forms both equal −4(a+3d+3h+f)², and the third and fourth vanish. Set a=−3d−3h−f. The remaining form xᵀGx is (d+2h+f)². Taking d=0,h=n,f=1−2n gives the displayed integral family. Thus u,b are nonnegative and unbounded in size without a search over relations.

Now bᵀx=uᵀx=1, vᵀx=0 and wᵀu=wᵀb=0. By the defining quadratic identities bᵀG⁻¹Aʲu equals one at j=0 and zero at 1,…,4. The rank-one determinant formula gives det H=1+y. Since H(y)w=v and vᵀw=0, the second term in p vanishes. The full kernel at −1 on each side is generated by the column (x,0,0,0,0,0)ᵀ, using the displayed equations and the simple determinant root. Therefore adj(L(y))L(y⁻¹)ᵀ vanishes at −1. Every entry is divisible by 1+y over ℤ[y,y⁻¹], so L(y)⁻¹L(y⁻¹)ᵀ is integral Laurent. Its determinant is y⁻¹. The inverse is again integral Laurent, which gives the whole graded dual containment. This is independent of P and all module structures.

The same x gives two invariant Grothendieck classes for the signed coefficient K. On the left take the virtual sum of the old projectives Λeᵢ with coefficients xᵢ. Signed tensor sends it to the sum of the old columns K eᵢ with those coefficients, which has the same old vector because (J_c+u bᵀ)x=Gx and has zero field because cᵀx=0. On the right use the sum of the old induced projectives eᵢΛ with coefficients xᵢ. Its unsigned tensor is the old induction of the row xᵀ(J_c+u bᵀ)=xᵀG; its signed field source has Euler characteristic xᵀm=0. It too is fixed. A right object whose old Euler vector is b therefore survives every signed power since its pairing with the first class is one, irrespective of its field. The corresponding assertion holds for old left vector u. Multiples and shifts have the same nonvanishing when their scalar Euler coefficient is nonzero.

## A realization by cyclic modules

At n=0 take U=P₄/Γ(s+h) on its terminal generator and B=G₀/(ef G₂+eh G₂). In the exterior normal forms for U one can eliminate the rightmost s on the generator. The extra exterior relation is d₀h=−ef. Indeed the action on Λ(W)/(ef) given by s on a homogeneous form a as d₀a−(−1)ᵈᵉᵍ⁽ᵃ⁾ a h is well defined, squares to zero on that quotient and satisfies the required arrow relations. It gives the inverse to the exterior normal-form quotient. For B, use normal forms with s on the right. Its removed subspace is the exterior right ideal (ef,eh), with and without a final s. Counting the remaining words gives the stated vectors u,b.

For example take P=P₄, M=U⊕Y with Y of vector (1,2,1,0,0), and let C be the semisimple module of vector v. Let the first product be projection onto U at any generator of the one-dimensional B₄. Map the terminal simple summand of C to the terminal socle of B and take P₄→U to be the cyclic cover. This gives a nonzero added structural action and a nonzero first product. One can take zero original components. At larger n the same graded construction is realized by modules of the displayed vectors, for instance semisimple modules with a nonzero marked map and a nonzero terminal action. The algebra is the ordinary three-source realization in each case.

For the two cyclic modules at n=0 the minimal projectives of the reflected right module U are G₀,G₁,G₃²,G₄⁵. Those of B are G₀,G₂²,G₃⁵,G₄⁹. For both, ordinary Hom and the first two extensions into all five original rows vanish, and the third-extension dimensions in row order zero through four are

    reflected U       8   30   42   26   6
    B                 10   38   54   34   8.

In particular Ext³(U,J e₀) has dimension six after reflection, and Ext³(B,e₀J) has dimension ten. The [exact QPA calculation and polynomial checks](../../../results/gorenstein-symmetry-counterexample/reciprocal-cartan-and-cyclic-receivers.md) give the presentations and bases convention.

For any member of the displayed numerical family, a nonzero Extᵈ(U,J eⱼ) in degree d≥2 forces infinite left regular dimension. In the opposite regular input D(K eⱼ) the old restriction contains D(J eⱼ). The unsigned added term in degree d is Ind B tensored with the corresponding positive Tor space. The incoming unsigned structural map into the added term factors through degree-zero field complexes and has zero component there. The original unsigned term, including the structural cone, has homology only in degrees zero and one since the left columns of J have projective dimension at most one and P is projective. The signed field source is a sum of shifts of the projective E. Its entire degree-d block consequently splits off, as the cone of a map from copies of E into copies of Ind B. The map may have arbitrary rank and use the entire space B⊗P. This block has old Euler vector ±t b, with t the positive target multiplicity. It survives by the fixed left class. Its homology is in shifts d and d+1, so it maps to zero in the ordinary regular target.

Likewise a nonzero Extᵈ(B,eᵢJ) for d≥2 forces infinite right regular dimension. At D(eᵢK) the old input contains D(eᵢJ). In degree d the old added output has the form U⊗Tor_d(B,Z) for this old restriction Z. The unsigned field in that degree has no structural component into the original term since it factors through the rows eⱼJ of projective dimension at most one. The projectivity of P separates this field degree. The signed source projects to the added term by a map of field complexes from the input field, whose homology degrees are zero and minus one. It therefore misses degree d. After splitting the field complexes this gives a direct summand in shift d with old part a positive number of copies of U and with the induced structural maps into that part. This is the [higher added tensor calculation](2026-11-18-152156-the-higher-added-tensors-force-a-cyclic-row-of-zero-alternating-sum-to-have-one-quartic-relation.md#higher-added-tensors-in-the-regular-evaluations); for arbitrary P and joint actions one retains the entire field in that degree together, so simultaneous diagonalization of the structural maps is unnecessary. Its old Euler vector pairs nontrivially with the fixed right class, and its positive shift maps to zero in the ordinary regular target. These two arguments apply independently of the choices of M,C of vector v, P and the products.

## Canonical implications

A terminal projective added row forces determinant one under either finite regular dimension. Nonprojective added rows can realize integral Laurent duality with a nonconstant determinant in arbitrarily large dimensions. In the displayed family the root itself supplies two fixed classes that detect the higher added extensions. The two explicit cyclic modules fail in degree three on opposite sides.
