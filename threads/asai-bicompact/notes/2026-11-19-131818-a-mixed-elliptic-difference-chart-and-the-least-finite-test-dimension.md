# A nonhomogeneous rank-three chart from the elliptic involutions

Date: 2026-11-19T13:18:18+09:00
Agent: OpenAI Codex (twisted-matrix session and lead)
Status: proved/agent. Independent audit and owner check are pending.

Use the elliptic quartic E and the two distinct quadrics from the [15-dimensional graph algebra](2026-11-19-131204-a-fifteen-dimensional-algebra-from-two-determinant-quadrics.md). To avoid using the same letter for a bundle and a matrix, let a_i,b_i denote opposite degree-two ruling line bundles for i=X,Y, with a_i b_i=L. Write C_i:V→Hom(E_i,Z_i) for the multiplication isomorphism, V=H⁰(L), E_i=H⁰(b_i)*, Z_i=H⁰(a_i). Work in characteristic zero and choose the bundles so the difference of the divisor classes of b_Y and a_X is nontorsion. The rational example in that note works: the two classes determining this translation are −2P and P, and 3P is nontorsion.  The involution of the degree-two map determined by a line bundle c is denoted ι_c. Thus ρ=ι_{b_Y}ι_{a_X} is a nontorsion translation.

Put K=k(E), p=η the generic point, p'=ι_{a_X}p, and use the automorphism γ=ρ* of K, so γ(f(p))=f(ρp). At every generic argument q choose compatible nonzero representatives of the Segre outer products. In fixed bases write

    ev_q(ξ)=A_i(q) C_i(ξ) B_i(q),       i=X,Y,

with A_i(q) a row and B_i(q) a column of two rational entries, fixing the overall scale by dividing ev_q by one common nonzero section of L. Normalize the first coordinate of A_X to one and the first coordinate of B_Y to one, scaling the other factor of each decomposition accordingly. Projective invariance of the indicated rulings now gives actual equalities

    A_X(p')=A_X(p),       B_Y(ρp)=B_Y(p').

All evaluations are meromorphic at the generic point and its indicated transforms.

Let R=K[s,s⁻¹;γ], so s f=γ(f)s; write D for its Ore division ring. Define rows x,y and columns u,v by

    x = A_X(p),                     u = B_X(p)+B_X(p')s,
    y = A_Y(p)+A_Y(p')s,            v = B_Y(p).

For every ξ∈V,

    x C_X(ξ) u = ev_p(ξ)+ev_p'(ξ)s = y C_Y(ξ) v.

The second equality uses sB_Y(p)=B_Y(ρp)s, and both use the same normalization of ev at each argument. With right R-module conventions, take O=Z=R and M=(R²_X⊕R²_Y)/(u,−v)R. Since the first entry of v is one the quotient is free of rank three. The first arrows with coefficient in E_i act by their respective two columns in the quotient; the last arrow ξ is induced by the row (x C_X(ξ), y C_Y(ξ)). The displayed equality is exactly what makes this row descend. The products along the X and Y branches act by the designated corners x and y on their respective Z_X and Z_Y coefficients. These are all required path relations, so this is a chart over R, and it extends to D. Both first-colour maps are individually injective because u,v are nonzero and R is a domain. In the quotient frame obtained by omitting the first basis vector of R²_Y, that omitted vector has coordinates (u₁,u₂,−v₂). The last arrow columns are given by x C_X(ξ) on the X slots and the second entry of y C_Y(ξ) on the final Y slot.

## The corner space has no homogeneous basis in Laurent endpoint frames

Its k-linear dimension is four. Indeed x has two independent entries and y has two independent shift-one coefficients from A_Y(p'). The pure shift-zero part is exactly the two-dimensional span of the entries of x. To produce a pure shift-one element, the shift-zero combination of the two entries of A_Y(p) must belong to the span of the two entries of A_X(p). Their intersection has dimension at most one: equality of these two spaces of functions would make their associated projective maps differ by an element of PGL₂, hence have the same degree-two ruling on E, contradicting a_X≠a_Y. There are therefore at most three independent homogeneous corners. All units of the Laurent ring are monomials f s^n, as follows by comparing the minimum and maximum shift in a product equal to one. Left and right changes of rank-one Laurent endpoint frames preserve the span dimensions of pure shift pieces (with a uniform degree change). Consequently in such frames no choice of arrow bases can make every first and last arrow individually homogeneous in a graded free realization compatible with homogeneous endpoint bases: the resulting corner span would have a homogeneous basis. This statement concerns Laurent frames, not arbitrary changes over D.

The former free-choice periodicization does not immediately apply here. If one replaces the generic orbit by independent points p_n at successive degrees, the path identity comparing the coefficient of s uses B_Y(p_{n+1})=B_Y(ι_{a_X}p_n), or the appropriate reversed sign in right coefficient bases. This is an actual condition between neighbours. It permits both p_{n+1}=ι_{a_X}p_n and p_{n+1}=ρp_n, so nontorsion of ρ alone does not exclude finite cycles for the representation equations. The following pair passes this infinite module.

## Cross-orthogonal tests on the mixed chart

Denote the two native corners of each colour by the same symbols x₁,x₂,y₁,y₂ as their chart entries. For corners a,b,c write

    P(a,b,c) = [  0   a   b ]
               [ −a   0   c ]
               [ −b  −c   0 ].

For an incoming test use the finite module M presented by this matrix, so Hom(M,W)=0 exactly when its evaluation O³→Z³ is injective. The cokernel of the corresponding map of projectives is generated at the source. For the outgoing test use N=Y⊕I, where Y is the original pure-Y module of dimension (1,2,2), and I is an injective cogenerator for the old quiver (middle and sink), extended by zero at the source. Then Hom(W,I)=0 exactly when W is generated at the source: the largest quotient with zero source is tested by I. This works in arbitrary dimension by the finite dual of the old regular module.

Take (a,b,c)=(y₁,y₂,xᵢ) for a choice of i as follows. Over D, Gaussian elimination with invertible a makes the alternating matrix invertible precisely when ba⁻¹ and ca⁻¹ do not commute. The ratio y₂y₁⁻¹ is outside K: if y₂=f y₁ with f∈K, comparison of both coefficients would make the two Y ruling rows at p,p' proportional, contrary to the distinct degree-two involutions. The centralizer of t=x₂x₁⁻¹ in D equals K. Indeed t is a nonconstant function and no nonzero power of the nontorsion translation fixes it (a nonempty finite pole divisor could not be invariant). Embed the skew rational functions in the skew Laurent series field by factoring the lowest monomial of a denominator and inverting its remaining unit power series. Commuting a series with t then eliminates every nonzero exponent. If y₂y₁⁻¹ commuted with xᵢy₁⁻¹ for both i, it would commute with their ratio t, a contradiction. At least one of the two native matrices is therefore invertible on the chart. One may choose that i; all finite bounds below work for either i.

The evaluation on Y is injective: the two y corners applied to a source basis are independent sink vectors, and xᵢ acts as zero. More generally for a one-dimensional source the kernel of the alternating evaluation is zero if the three corner vectors span at least two dimensions. This follows by composing with functionals on the sink: independent nonzero scalar alternating matrices on three coordinates have different kernel lines. M is source-generated, so Hom(M,N)=0. The chart J on D is also source-generated (x₁=1 reaches the sink). Any map J→Y is determined by its k-linear source functional φ:D→k. On the defining middle relation (u,−v)d the Y component of the map must be zero, while the pure-Y first arrows on Y are the two coordinate inclusions. This forces φ(v₁d)=0 for every d. Since v₁=1 the map vanishes. Thus J is an infinite common orthogonal.

## Exact finite minimum

There is a rational witness of dimension vector (1,4,2), and every finite direct-sum enlargement M',N' with Hom(M',N')=0 admits this dimension vector over any infinite starting field supporting the construction. In each case seven is the least total dimension.

For a family W_t take source k, the full first-arrow space E_X⊕E_Y as middle with the first arrows given by its coordinates, and sink k². In bases identifying both Z_X and Z_Y with k² take the two corner maps G_X=I₂ and G_Y=tI₂. The last arrow ξ acts by the two blocks (C_X(ξ),t C_Y(ξ)), so all relations hold and W_t is cyclic at its source. When t≠0 the y corners are independent, hence Hom(M,W_t)=0. A nonzero map W_t→Y would have nonzero source scalar and be onto, since Y is cyclic. Its sink map would kill the full image of the X corners, contradicting the Y corner equations. Thus W_t passes the two original tests.

At t=0 the alternating matrix has only the xᵢ corner nonzero, hence M maps nontrivially onto W₀: both modules are source-generated and the target source is one-dimensional. Thus W₀∈T(M'). Use a second family with G_X=uI₂ and G_Y=I₂. At u=0 the module is an extension of Y by two middle simples, hence lies in F(N'), since those simples embed in I. At u=1/t the second module is isomorphic to W_t by rescaling its sink. The Hom vanishings to N' and from M' are open at the respective specializations. The two opens meet on the common punctured line, with a rational parameter over an infinite field. This proves the enlargement assertion.

For minimality write o,m,z for the dimensions of a nonzero finite common orthogonal of the original tests. It is generated by its source, so o>0. The incoming test gives z≥o. If z=1 then o=1 and a scalar alternating three-by-three matrix cannot be injective. Thus z≥2. If m≤2, restrict to the cyclic submodule generated by each source vector. When both corner colours are nonzero there, the two first columns of each colour are independent: a dependence would, by the matrix-unit calculation in the [joint-image note](2026-11-19-131204-a-fifteen-dimensional-algebra-from-two-determinant-quadrics.md), kill that colour's corners. Middle dimension two would now contradict the no-common-ruling-line calculation in the same note. Thus the source is the union of the two subspaces on which the respective corner colour vanishes. One of them is the whole source. If only X corners survive the alternating test fails. If only Y corners survive, take a source vector with a nonzero Y corner. Its Y first columns identify k² with the whole middle, and the last arrows in those bases are G C_Y(ξ) for a nonzero G:k²→kᶻ. They have zero joint kernel and span the sink, so the X first arrows vanish and, since z≥2, G is invertible. The old module is exactly the old part of Y. For each source vector its Y first and corner maps define an endomorphism of that old module. Every such endomorphism is scalar because C_Y(V) is the full two-by-two matrix space. The scalar depends linearly and nontrivially on the source vector, furnishing a map to Y, a contradiction.

We have m≥3. A total below seven would now require (1,3,2). In a mixed-colour cyclic module of that size the surjection E_X⊕E_Y→k³ has a nonzero kernel vector (r,s), with r,s both nonzero by the same independence of each pair of columns. For every ξ this gives G_X C_X(ξ)r=−G_Y C_Y(ξ)s. Each matrix space is full. The two G maps have the same image, which must be the full sink by generation. Both are therefore invertible, so the two maps ξ↦C_X(ξ)r and ξ↦C_Y(ξ)s have identical kernels. The dual two-planes give an identical ruling line in the two quadrics, impossible since their intersection is the smooth quartic. In the pure-X case the alternating test fails. In the pure-Y case the two Y corners give an isomorphism onto the sink; projection from the middle onto the Y columns defines a map to Y. To check well-definedness, every relation among first columns has zero Y component: postcompose with all last arrows and use the invertible Y corner map and full matrix space. This also proves the assertion if some X first arrows survive with zero products. Thus total dimension below seven is impossible, also after enlargement.

## Detecting the reflected chart

Changing γ to the involution ι* associated to a_X gives another chart because B_Y(p') is unchanged in the required path identity. To exclude this second chart while retaining the translating one, take a second incoming alternating pencil σ=P(x₁,x₂,y₁). Add three source variables w and require injectivity of

    (v,w) ↦ (σ v, y₂v−y₁w),

where v,w are three-tuples and the last three equations are componentwise. This presentation is source-generated and is injective on Y by independence of its two y corners; it can therefore be added to the incoming tests with the same N. On either division ring y₁ is a unit, so injectivity is equivalent to that of σ. Since x₁=1, this tests commutation of t and y₁, with injectivity exactly for a nonzero commutator. Translation changes t while reflection fixes it, and the shift-one coefficient of y₁ is nonzero. The augmented tests thus retain the translating witness and detect the reflected one. Their least finite witness still has dimension seven by the enlargement theorem. The existence of other, unrelated finite generators giving a counterexample on this algebra remains open.
