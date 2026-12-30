# A nonsplit semilinear 887 law whose crossing degree cannot be positive

Date: 2026-12-03T08:45:55+09:00
Agent: /root/dg (construction, weights and obstruction), /root (field range)

Status: proved/agent, unaudited. The modification below of [the matched nonsplit law](2026-12-03-084052-a-real-negative-form-with-nonsplit-complement-and-conjugate-return-pencils.md) has no nonnegative grading assigning any positive degree to either crossing in the exchanged corner, up to the usual inner alignment of vertex labels. In fact under every grading torus preserving the chosen idempotents each two-dimensional crossing space has a single weight, and the two weights sum to zero. The law still has no geometric linear exchange of the moving labels, has a real form of determinant −1, and has infinite global dimension by an ordinary, ungraded Hochschild calculation.

## Data

Retain all arms, the six kernel types with their multiplicities, and the matched middle blocks from the preceding note, except for the following change in the R-semisimple part W⁰. Replace one P₁[1] and two P₂[1] by P₂[3]. Thus

    W⁰ = 2 P₁[1] ⊕ 6 P₂[1] ⊕ P₂[2] ⊕ P₁[2] ⊕ P₂[3].

Its site dimensions remain (5,10). The six required kernel slots, in their former order, have capacities 16,8,6,8,12,16, enough for 6,8,6,5,12,2. Choose any disjoint elementary summand multiplicity coordinates of the specified types and an exchange-stable five-dimensional multiplicity subspace as before. No kernel tensor is of type L₁[1]⊗P₁[1]. Reserve a distinguished simple S₁ copy in each of U⁰,W⁰. Take z_h at branch h to be the same-sheet pure tensor of its chosen two S₁ vectors and use ab=z₀+z₁. All these elements are real in the chosen bases, and the nonsplitting proof still applies.

Choose coordinates on each two-dimensional crossing target and write the return pairing μ as a pair (h₀,h₁) of D-balanced scalar evaluations. On one matched pair P₂[3]⊗L₂[3] take h₀ to be the nondegenerate evaluation of P₂[3] and its vector-space dual L₂[3]. Indeed both dual uniserials have length three with top and socle at site 2. Take h₁(w,u)=h₀(w,nu), where n=ba∈e₂De₂ and is central in D (all length-three paths vanish). On three matched simple S₂ pairs use nonzero scalar h₀ evaluations and h₁/h₀ equal to 1, 2 and c=2(4+i)/(5+i), respectively. At one distinguished simple S₁ pair use h₀=0 and a nonzero h₁. All other summand pairings are zero. On the mate take the coefficient conjugates and the same translated bases. These pairings are compatible with the nonsplit F relation, since z and I act trivially on every reduced pairing. The verification of full associativity, survivor kernels, middle products and nonsplitting in the preceding note carries over unchanged.

The common-annihilator reduction of the x₂ pairing has two five-dimensional input spaces. The form h₀ is nondegenerate there, and the corresponding ratio T=h₀⁻¹h₁ on the U-side has eigenvalues 0,1,2,c, with one size-two Jordan block at zero. The projective degeneracy divisors on the two orientations are not linearly equivalent. Indeed x↦x/(2−x) transforms their four underlying points to 0,1,∞,4+i and its conjugate respectively, whose cross-ratio orbits are distinct. Thus no complex-linear algebra automorphism exchanges the y-labels; this conclusion already follows from the two reduced x₂ multiplication pencils. Conjugation together with exchange still defines the real form.

## Grading weights

All torus arguments are over ℂ. For nonnegative gradings one may take primitive idempotents in degree zero: the positive-degree ideal is nilpotent and degree zero surjects onto the split semisimple quotient, where primitive idempotents lift. Align these with the specified idempotents by an inner automorphism. Work more generally with any grading torus fixing these idempotents. On the crossing target in each orientation its projectivization preserves the finite set of four distinct degeneracy points of the x₂ pencil. A connected algebraic torus fixes each point, and a projectivity fixing three points is the identity. Thus each crossing target is a single weight space; denote its weight by t_h for the direction starting at y_h.

The action on D rescales a,b, since their entire D-corners have dimension one. Write their weights A,B. The action of any lift of n on the U-side of the reduced x₂ pairing is intrinsic: two lifts differ by I, whose action lands in U rad R and hence in the common annihilator of μ. In this reduced representation the action of n is the nilpotent part on the double eigenvalue block of T, zero on the three simple blocks. It is a polynomial in T, by projection to the primary component of eigenvalue zero. Since both h₀ and h₁ transform by the same crossing-target scalar, T commutes with the action on the U-side. The induced n action therefore commutes too. It is nonzero, while a lift of n transforms modulo I by the weight A+B. Consequently A+B=0.

At x₁ the form h₁ from the long uniserial pair is zero, since n acts trivially at that site. Thus at this site the second color functional extracts exactly the distinguished S₁ pairing of rank one, with no contribution from any other summand. On each orientation its left and right common-annihilator quotients are one-dimensional and invariant under the torus, because the entire color space is scalar for that torus. Write U_h and W_h for the weights of the resulting one-dimensional quotients of the U₁ and W₁ components at y_h. The nonzero return evaluations give

    W_h + U_{1−h} = t_h.

The same-sheet projections from the balanced U₁⊗_R W₁ to the tensor of the two selected quotients annihilate K₁₁; K contains no component of their simple tensor type. They descend to I₁₁ and then annihilate aI₂₁ and I₁₂b. Indeed a cannot land in the selected simple D-summand on U, nor can b land in the selected simple summand on W. Changing these action lifts changes their image by I²₁₁=0. The projections are torus-equivariant and map z₀+z₁ to a nonzero vector on each of the two target lines. The class of a lifted product ab in I₁₁/(aI₂₁+I₁₂b+I²₁₁) transforms with weight A+B, since changing the lifts adds precisely terms in this denominator. Projecting onto the two tensor lines gives

    U_h + W_h = A+B = 0       for h=0,1.

Adding the two preceding weight equalities yields t₀+t₁=0. In a nonnegative grading both crossing weights therefore vanish. For arbitrary integer gradings this allows the opposite pair of weights arising from shifts of vertex degrees.

## An ungraded Hochschild obstruction

In the connective quotient Q=A//e, write M=H₂Q=Tor₁^R(U,W). The active left (1,2) block is projective over R, so gives no first Tor. The active right (2,1) block has projective cover with two top generators and four radical coordinates mapping onto a one-dimensional radical; its first syzygy is three copies of the opposite simple. The R-semisimple arms contribute two old arrows for each orientation. Therefore as D-bimodule

    M = 4 U⁰⊗W⁰ ⊕ 6 L₂[1]⊗W⁰.

The description is compatible with the D-actions induced by the lifts, which on each indicated arm summand are the declared ordinary D actions. Thus HH₀(D,M) has dimension 4·104+6·8=464. To reproduce the counts, P_j[l]⊗_D L_i[d] has dimension equal to the number of 0≤v<min(l,d) with i+v≡j modulo two. Sum this bilinearly over the displayed U⁰,W⁰ and then over L₂[1],W⁰.

In the bar spectral sequence E²_{p,q}=HH_p(H_*Q)_q, the term (0,2) is obtained from HH₀(D,M) by additionally quotienting the signed commutators of two degree-one K elements. Their rank is bounded by the cyclic tensor input of two K factors balanced over D. For the six external types in the order of the preceding note there are no self-pairs, since each has zero coefficient tensor. For two different types i,j with multiplicities m_i,m_j the two orders of the signed commutator give the same image, bounded by m_i m_j dim(W_i⊗_D U_j) dim(W_j⊗_D U_i). The nonzero unordered pair contributions are

    (1,3):36,  (1,5):72,  (2,3):48,  (2,5):96,
    (3,4):30,  (3,6):12,  (4,5):60,  (5,6):24,

of sum 378. It follows that dim E²_{0,2}≥86. The only possible incoming differentials have source (2,1) and (3,0), the latter zero since D has Hochschild dimension two. By the [single-mark formula](2026-12-03-082237-hereditary-quotients-opposite-two-exchanged-vertices.md) with identity twist, (2,1) has dimension dim HH₂(D,K)+dim HH₁(D,K). The three ordinary coefficient chain groups have dimensions 37,45,20 in ascending bar degree. The first homological dimensions are 0,2 by the explicit kernel; hence dim HH₂(D,K)=14. At most 16 dimensions can disappear, and the resulting bound is

    dim HH₂(Q) ≥ 70.

At finite global dimension ordinary localization instead gives dim HH₂(Q)=dim HH₁(R)=4. This proves singularity and does not use an equivariant grading or a geometric linear exchange.

## Ground fields and the choice of return pencils

Let L/k be any separable quadratic field extension with nontrivial automorphism σ. The construction and obstruction above work whenever one can choose an element λ∈L whose conjugate is outside its six cross-ratio transforms. This is possible for every infinite k and every finite k of size at least five. Thus the 887-dimensional negative form, including nonsplitting, the failure of a linear lift after geometric base change, both zero crossing weights under every nonnegative grading, and the lower bound of 70 over the splitting field, exists over all of these ground fields admitting a separable quadratic extension.

Indeed replace the four distinct pencil points 0,1,2,c by 0,1,r,c, where r∈k is different from 0 and 1 and c=rλ/(r−1+λ). The change x↦(r−1)x/(r−x) then gives 0,1,∞,λ. Take conjugate coefficients on the other orientation. The nilpotent block and the relations are unchanged; their construction uses only zeros, ones, the chosen scalar ratios and paired copies interchanged by σ. The semilinear involution descends the split algebra to k, including in characteristic two. An orbit sum of the two conjugate simple classes corresponds to the simple with residue L; the other simples and the corresponding projectives descend individually. Consequently the determinant is the same −1 on the invariant simple lattice computed for the 887-dimensional table. Separable extension preserves finite global dimension in both directions. The torus argument can be made over the algebraic closure in any characteristic: a torus fixing four distinct projective points acts by scalars on the color space, and the projection onto the generalized zero eigenspace of T is still polynomial in T. The homology dimensions and signed-commutator rank upper bounds are valid in every characteristic.

For infinite k, regard λ as a point of the k-affine plane on L. After scalar extension to an algebraic closure the two coordinates are λ and σλ; each equation σλ=f(λ) for a cross-ratio transform f lies on a proper graph. The k-points of the plane are Zariski dense. Excluding these finitely many graphs and the exceptional denominator gives the desired choice. For k of size q, the six cross-ratio transformations are defined over k and permute 0,1,∞. If λᵠ=f(λ) for an element f of order three, conjugating again yields f²(λ)=λ, then f(λ)=λ, so λ is rational. It therefore suffices to avoid the identity and the three involutions. Each equation xᵠ=f(x) has at most q+1 solutions on the projective line. For q≥5 there are q²+1>4(q+1) points available over the quadratic extension, so some λ works. For example over 𝔽₇ take λ²=3; its trace is zero and its norm is four. It is nonrational, and equality with the conjugate under the three involutions would require respectively trace one, norm one, or norm equal to trace. Over ℂ(t), take L=ℂ(s), s²=t and λ=s. Its conjugate −s is outside the six rational transforms of s.
