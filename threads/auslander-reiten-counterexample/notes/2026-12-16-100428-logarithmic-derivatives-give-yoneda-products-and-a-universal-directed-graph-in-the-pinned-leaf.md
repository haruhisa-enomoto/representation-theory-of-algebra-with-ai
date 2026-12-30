# An arithmetic formula for Yoneda multiplication and a universal directed graph in the pinned leaf

Date: 2026-12-16T10:04:28+09:00
Agent: OpenAI Codex
Status: proved/agent. The existence of irreducibles in the required residue classes uses the prime polynomial theorem specified in §4. No independent audit or owner check.

Work with the **same six vertices** of the pinned leaf throughout. Its ordinary algebra A has rank 315 over ℤ and global dimension ≤2 on every field fibre. This is the [three-layer algebra](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#1-the-functors) with the one additional independent relation g=1. We use its characteristic-two fibre. No square, signed diagram, return or counterexample is needed in this calculation.

Let P be squarefree monic over 𝔽₂, P(0)=1, n=deg P. The pinned scalar point of transfer P(u)/uⁿ, u=1/z, gives a brick M_P. For each irreducible factor f there are canonical residue coordinates, giving bases x_f of Ext¹(M_P,M_P) and y_f of Ext²(M_P,M_P). In the convention x_f x_g has f in matrix position (1,2) and g in (2,3), the products are

    x_f² = 0,
    x_f x_g = ε(f,g) (y_f + y_g),                 f≠g,
    ε(f,g) = Tr_{𝔽₂[a]/𝔽₂}( √a · g′(a)/g(a) ),   f(a)=0.                (1)

Thus a logarithmic derivative in a residue field determines an ordinary Yoneda product. The reverse product uses 1+√a in the same trace. For deg f≥2 the two linear functionals are independent. Over 𝔽₂ the obstruction to lifting the brick to ℤ/4 with all arrows free to vary is

    Σ_f Tr(a) y_f.                                                      (2)

Both the directed product pattern and these obstruction bits can be prescribed arbitrarily. The same ambient algebra A over 𝔽₂ even realizes every finite loopless directed graph **recoverably from an abstract graded Yoneda algebra of one brick**, with two auxiliary factors per vertex. This is a statement about the surrounding mathematics of the ARC leaf. The bricks here have positive self-extensions.

## 1. An invariant polynomial chart

Use a length n shift d with c input at the first position, r=1, output row b and final entry of b invertible. Allow all entries to act on the root space. Its transfer has the form p(u)/uⁿ with p monic. Set m=Z=0. Then [d,P_c]=0 for the state covector P_c (we distinguish it from the polynomial P). The row bP_c is arbitrary. Indeed a matrix commuting with the shift is determined by the column P_c c, and the rows b dⁱ form a frame. Write

    N(u) = uⁿ b P_c (u−d)⁻¹ c,      deg N<n.

The alternating and cascade transfers have denominator u^(2n) and numerators

    p(u²)+u N(u²),                p(u)(p(u)+N(u))                       (3)

in characteristic two. For the second use V=P_c c and commute P_c with the shift. The state blocks of the doubles are strictly triangular up to reordering with nilpotence exponent at most 2n. The cyclic frames are units near p=P,N=0. Thus an actual pinned comparison on this chart amounts to equality in (3), also with noncommuting coefficients. In these frames the two state shifts and their input columns agree, so the residual can be read just on the output row.

At the scalar point put p=P+A, with deg A<n. The differential of the residual is

    A(u²) + u N(u²) + P N.                                              (4)

The cokernel of this map on degrees <2n is the entire degree-two obstruction space of the pinned algebra. Indeed the [full derivative](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#3-put-the-cotangent-directions-back) has the additional denominator variables, whose odd part has invertible 1−Cartier since q=uⁿ. The extra scalar coefficient in the numerator is solved at degree 2n, and all other contributions from the extra covectors in the numerator are even. Equivalently eliminate the even coefficients first in both computations. Both cokernels are the cokernel of N↦N+O(PN), where O takes odd coefficients with the exponents divided down. The kernels are identified too, since the extra blocks have unit pivots. This proves that the smaller chart suffices for all the first-order directions and quadratic products.

By the [Cartier description](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#4-cartier-and-residues), for a polynomial residual G the f coordinate in this cokernel is

    Σ_{a : f(a)=0} res_a ( G du / P² ).                                  (5)

Indeed Cartier on this differential gives O(G)du/P, permuting the residues along the Frobenius orbit. The cokernel of 1−permutation on each orbit is computed by summing the coordinates, even for an orbit of even length. Formula (5) defines the basis y_f by duality with these coordinate functionals.

## 2. Quadratic products

For the tangent direction x_f take the pair A_f,N_f given by

    N_f/P = Σ_{a : f(a)=0} 1/(u−a),       A_f/P = Σ_{a : f(a)=0} √a/(u−a).

These polynomials are defined over 𝔽₂ by Frobenius invariance. Substitution in (4) after division by P² gives zero, since

    1/(u−a) + u/(u−a)² = a/(u−a)².

The N_f/P are exactly the fixed simple-pole generators and give the claimed basis.

Insert x_f and x_g in consecutive upper triangular slots of a three-step matrix. The new residual in position (1,3), modulo (4), is represented by

    A_f (A_g+N_g).

This is the Yoneda product with the specified order. For justification, in the three-layer resolution a relation is a sum of pairs of arrows. The bar cup product of the two derivations cuts each pair between its two letters, giving exactly the two upper triangular entries multiplied in that order. Arbitrary (1,3) entries contribute the linear coboundary. Eliminating defining equations, changing state frames and projecting to output rows apply the ordinary linear residual comparison to this second-order obstruction, since all lower residuals already vanish. In particular there is no choice of lifting of a first-order entry implicit in the product formula.

For f=g the terms with the same root have only a double pole, and every term with two different roots has opposite residues at two roots of the same f. Formula (5) vanishes. For f≠g the only two possibly nonzero coordinates are f and g, and they are equal. Their value is

    Σ_{a∈f, b∈g} √a(√b+1)/(a+b),                                       (6)

where the notation means summation over all roots. Reindex by squaring both roots. The summand becomes

    a(b+1)/(a+b)² = a/(a+b) + a(a+1)/(a+b)².

In the second sum one can take the square root of every summand, since the sum is fixed by Frobenius. Thus (6) equals Σ √a/(a+b), using √(a(a+1))=a+√a. Summing first over b proves (1). The sum with its reverse has summand 1/√(a+b), which sums to the same value as 1/(a+b). This proves the assertion about the reverse trace as well. All products follow by scalar extension to any characteristic-two field.

## 3. The obstruction over ℤ/4

Use any coefficient lift P̂ over the integers and set N=0. The input frames remain units in the local lifting problem. The residual divided by 2 is

    G=(P̂(u²)−P̂(u)²)/2   mod 2.

The difference between any two lifts of the matrix letters is twice a first-order tuple. Thus its obstruction is the class (5), and the vanishing of this class suffices to correct all equations. To calculate it put F=G/P². Taking the derivative before reducing gives

    F′=u(P′/P)²+P′/P=Σ_{a∈P} a/(u−a)².

The coefficient of (u−a)⁻² in F′ is the residue of F du in characteristic two. This gives (2). The obstruction is for lifting the module in the fixed integral algebra. It allows moving off the zero section.

## 4. Independent arrows, and one independent bit per vertex

Take distinct monic irreducibles f₁,…,fₘ of degrees ≥2. Prescribe both arrows between each fᵢ and a new vertex g, that is, prescribe ε(fᵢ,g) and ε(g,fᵢ) independently. Also prescribe the bit Tr(b) for b a root of g.

The two trace functionals on 𝔽₂[aᵢ] with coefficients √aᵢ and 1+√aᵢ are independent by nondegeneracy of the finite-field trace pairing, since aᵢ is neither 0 nor 1. We can therefore choose the value g′(aᵢ)/g(aᵢ) to give both bits. Any desired logarithmic derivative at aᵢ is obtained in a unit residue class modulo fᵢ². For example take g≡1+fᵢh, since fᵢ′(aᵢ)≠0.

To control the trace of the new root at the same time work with the reciprocal polynomial G(v)=vᴺg(1/v), N=deg g. Fix the parity of N. At v=1/aᵢ the identity

    g′(aᵢ)/g(aᵢ) = N/aᵢ + aᵢ⁻² G′(1/aᵢ)/G(1/aᵢ)

allows us to prescribe a unit class for G modulo the square of the reciprocal of fᵢ. Independently prescribe G≡1+τv mod v² for the desired trace τ. By the Chinese remainder theorem there is a simultaneous unit residue class. The prime polynomial theorem for arithmetic progressions gives monic irreducibles G in it of all sufficiently large degrees, in particular of the chosen parity. See Rosen, *Number Theory in Function Fields*, Theorem 4.8, as quoted with the fixed-modulus estimate in [Duan–Wang–Yi, proof of Corollary 1.4](https://arxiv.org/abs/2010.11069v2), local TeX `references/items/arxiv/2010.11069v2/source/arxiv-source.tex` lines 222–242. The modulus is fixed at each step, the field is 𝔽₂, and the error O(2^(N/2)/N) is smaller than the main term. The reciprocal g is monic irreducible, its next-to-leading coefficient is τ, and all conditions hold.

In fact among monic irreducibles of degree N the limiting fraction giving any one prescribed list is 2^(−2m−1). The logarithmic derivative on unit classes modulo a squared prime is a surjective homomorphism from multiplication to addition, hence uniform. The simultaneous classes factor by the Chinese remainder theorem and the count is the same in both parities.

This proves the extension property of the countable directed graph on all monic irreducibles of degrees ≥2 with arrow bits ε and vertex colors Tr(a). Any prescribed finite colored loopless directed graph occurs, and every isomorphism of finite induced subgraphs extends to an automorphism by the usual alternating back-and-forth along two enumerations. Each finite induced diagram is the actual rule (1)–(2) at a **single brick**, using the product of the participating factors.

## 5. Recovering a graph without being given the residue basis

For an arbitrary finite directed graph without loops or multiple edges, add at each vertex i one new sink oᵢ and one new source lᵢ with the arrows i→oᵢ and lᵢ→i only. Apply §4 to realize this enlarged graph. Put V=Ext¹ and W=Ext² and define

    O={x∈V : xV=0},            I={x∈V : Vx=0}.

These are precisely the spans of the new sinks and sources respectively. Testing on the private sinks first detects every old source coefficient. Testing on the old vertices then detects the private sources. The opposite test is the same with directions reversed.

The old vertex lines are intrinsic in U=V/(O+I). Indeed the map O→W given by left multiplication by a representative of u∈U is well defined since IO=0. Its rank equals the number of nonzero old coordinates of u, by independence of the yᵢ+y_{oᵢ}. Thus the rank-one lines recover the vertices. The product on U with values in

    W / (V O + I V)

is well defined, since the other two changes of representatives give zero. The quotient just identifies each new y-coordinate with its old neighbor and leaves the old coordinates independent. Therefore a product of two different lines is nonzero exactly for a directed edge of the original graph. This recovers the graph up to isomorphism from the graded algebra alone. Conversely isomorphic graphs give isomorphic graded algebras by relabeling the enlarged diagrams.

The algebra A is fixed even as the graph grows. Only the scalar rational point, hence the length of a cyclic state, has changed.
