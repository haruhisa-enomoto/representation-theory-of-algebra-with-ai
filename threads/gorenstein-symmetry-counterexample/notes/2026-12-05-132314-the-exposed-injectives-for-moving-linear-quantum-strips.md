# The endpoint injectives for moving linear strips over two quantum exterior factors

Date: 2026-12-05T13:23:14+09:00
Agent: Codex subagent moving_strip_endpoints
Status: proved/agent.

Let E_1 and E_2 be the four-dimensional quantum exterior algebras on x,y and z,t with xy=q₁yx, zt=q₂tz, and zero squares. Let C=E_1⊗ₖE_2, where the two factors commute. Take q₁ nonzero and q=q₂ of infinite multiplicative order. Use the right C-modules of [the linear-strip construction](2026-12-05-124338-endomorphism-algebras-of-perturbed-point-strips.md). Thus M_i has two copies of right E_2, with x carrying the top copy identically onto the bottom and y carrying it by left multiplication by a+ℓ_i, where ℓ_i=−bq^(−i)z+q^i t and b≠0. On a box W_j the two copies are of Q_j, the second-factor point at slope bq^(−2j), and the horizontal slope is a acting by scalars. A flat horizontal has two copies of E_2 and zero perturbation. Allow a=0 as well.

Mark the regular C, a nonempty finite collection of distinct M_i at indices I, finitely many boxes indexed by J, their vertical strips, any further pure vertical strips, and optionally the flat horizontal. Write G for the sum and H(Y)=Hom_C(G,Y) for the right End_C(G)-module, with ordinary composition. If there is no directed contact (i=j or i=j+1 with i∈I,j∈J), the primitive right injective at max I and primitive left injective at min I both have infinite projective dimension. For a contact both regular sides are already infinite by the cited single-grading argument. Thus the regular injective dimensions on both sides are infinite for every nonempty finite set in this family. In particular this settles the two rational examples with q₁=q₂=2, a=b=1, J={0} and I={2} or {2,3,4}. No finite computation enters the proof.

## Extracting the algebra of first-degree-zero maps

Give C and each mark the path-length grading on the first factor alone. Put A=End_C(G) in its induced nonnegative grading by the degree of homogeneous maps. The old marks are the first-factor free rows E_1⊗V. The new marks are mixed horizontals, the flat horizontal if present, and boxes; their two layers V,V lie in degrees zero and one. A degree-zero map from any new object to an old one vanishes. Indeed the new relation yv=x(a+D)v on its top must hold after applying the map, whereas the x and y components of an old first-factor regular are independent there. This forces the whole top map to vanish and x generates the bottom. All negative-degree maps vanish, since all objects are generated in first degree zero. The same observations apply to an additional test M_k.

If H(M_k) were perfect over A, its degree-zero part would be perfect over A₀. To see this, take a finite minimal graded projective resolution. The homogeneous radical consists of the positive-degree part and the radical of A₀, since positive degree is nilpotent. Consequently the minimal graded resolution is also ordinary minimal and ends under the claimed perfection. Its generators have nonnegative shifts inductively. Taking degree zero therefore gives an exact finite resolution by A₀-projectives.

Now restrict this resolution to the idempotent of all new marks. A projective corresponding to an old target restricts to zero, by the degree-zero vanishing just proved. A new target restricts to the represented projective of the new category. This exact restriction gives finite projective dimension for the functor on new objects which assigns their first-degree-zero maps to M_k.

The degree-zero maps between objects with tops V,V' and operators a+D,a+D' are exactly the E₂-linear maps V→V' intertwining D,D'. They compose ordinarily. Thus the new category is the category of these E₂-modules with one commuting operator, taking maps that commute with the operator. It and its functor at the test have an additional genuine grading by path length in E₂: on mixed objects the operator is homogeneous of degree one and it is zero on all other objects. This second grading is required only on this smaller algebra. If the restricted functor were perfect, its vector of polynomial graded Hom dimensions b(s) would admit an expansion

    B(s) x(s) = b(s)

in projective columns, with Laurent polynomial coefficients x(s) over ℤ. Here s records the second degree, B(s) has rows indexed by sources and columns by targets, and the test column uses the same conventions. In fact B(0) is upper unitriangular when horizontals precede boxes, so even a Laurent-polynomial solution has no poles at zero.

## The two polynomial equations

Order the linear marks by increasing index. Write N_ih=1 for h=i+1 and zero elsewhere within the marked set, so that N consists of disjoint strictly upper triangular paths. Write n=|I|, m=|J|, h=1+s, d=s+s²=s h. For k=max I+1, write e for the unit column at max I. When there are no contacts the table of B(s) is as follows; a block entry independent of indices is constant on that block.

                          linear             flat             box
    linear             d+δ_ih+sN_ih            d                s
    flat                      d                h²               h
    box                       s²               s h            δ_jj′+s

The test column has entries d+s e_i on the linear rows, d at the optional flat row, and s² on the box rows. These entries follow directly from the intertwiner condition. For regular second-factor sources and targets a degree-zero scalar survives precisely on the diagonal. There is always the socle, and one degree-one map, with the other degree-one map present precisely at the successor. For a flat the degree-one left or right annihilator of ℓ_i is one-dimensional. A noncontact mixed-to-box map lands in the socle and a noncontact box-to-mixed map has image in degree two. At the missing endpoint there is no box-to-test contact: it would require a box at max I. This would be a marked contact already. The flat-to-box and reverse terms are all the ordinary Homs between the regular E₂ and Q_j. Between two boxes the degree-one map always survives, and a scalar survives exactly when the two slopes coincide.

Let u be the sum of the n unknown linear coefficients, v the optional flat coefficient or zero, and w the sum of the box coefficients. With the flat present its row is d u+h²v+h w=d. Each box row gives w_j=s²(1−u−v)−s(v+w). Dividing the flat equation by h gives s(1−u−v)=v+w, so every w_j=0 and h v=s(1−u). Thus the linear equations reduce to

    (1+sN)x_linear = s e + s(1−u) 1.

Without a flat, the box equations instead give w=m s²(1−u)/(1+m s). Hence the coefficient of (1−u)1 on the right of the linear equations is now s(1+(m+1)s)/(1+m s). These equalities include m=0.

Set D=(1+sN)⁻¹, E=1ᵗD e and S=1ᵗD1, all with integer polynomial entries. Summing the linear equations gives, respectively,

    1−u=(1−sE)/(1+sS)                                 (flat present),
    1−u=(1−sE)(1+m s)/(1+m s+s(1+(m+1)s)S)            (flat absent).

If L is the longest marked chain length and ℓ the length of the last chain, E=∑_{d=0}^{ℓ−1}(−s)^d and S=∑_{chains of length c}∑_{d=0}^{c−1}(c−d)(−s)^d. Thus deg S=L−1 and S(0)=n, while deg E=ℓ−1 and E(0)=1. In either displayed fraction the denominator has degree at least that of the numerator and has constant coefficient one. If the degrees agree, divisibility would force identical polynomials since the constant coefficients are one. In the first fraction their linear coefficients are n and −1; in the second they are m+n and m−1. These differ in ℚ for every n≥1, independently of the characteristic of the module field, since dimensions and Euler multiplicities are integers. Lower numerator degree excludes divisibility as well. This proves that u cannot be Laurent polynomial. Therefore H(M_(max I+1)) is imperfect. The canonical Auslander–Reiten translate calculation τM_i=M_(i+1) and the primitive injective's two-term presentation from the cited construction now give infinite projective dimension at max I.

For the left side take the dual modules over Cᵒᵖ, and regrade each in the first coordinate to start in degree zero. Olds have first length two and news length one, so the degree-zero vanishing new-to-old persists after this duality. On the new-to-new part degree zero uses the duals of the original intertwiners. Regrade the dual regular second factor by length two and each dual point by length one. The (i,j) entry of the dual table is s^(l_j−l_i)B_ji(s), with lengths l_i=2,1, respectively. Consequently the displayed table is unchanged except that N is replaced by Nᵗ. The test k=min I−1 uses transposed contacts, with a box-to-test contact again excluded by the marked no-contact assumption. Now e selects min I. The same polynomial calculation uses the first chain length in place of the last. The left primitive injective there has infinite projective dimension.

## With a flat strip the same two endpoints are infinite even at contacts

Keep all box positions. Let Δ_ij equal one for a mark M_i and box W_j with i=j, and ∇_ji equal one when i=j+1. On the same degree-zero algebra the mixed-to-box table is s+Δ_ij and the box-to-mixed table is s²+s∇_ji. In the test column from rightmost missing k the box entries are s²+s c_j with c_j=1 if j=max I. All other entries are as before.

Let w denote now the column of individual box coefficients and let z=1ᵗw. Subtracting the flat row gives w=s(c−∇x_linear), since s(1−u−v)=v+z. The linear rows then give

    (1+s(N−Δ∇))x_linear = s(e−Δc) + s(1−u)1.

Indeed the scalar remainder d(1−u−v)−sz is hv+z=s(1−u). The matrix N−Δ∇ consists of the same disjoint chains with the consecutive edges that go through a marked box removed. The endpoint e−Δc is e if there is no box at max I and is zero otherwise. In the previous argument substitute these cut chains for the original chains, taking E=0 in the zero-endpoint case. The degree comparison and the positive linear coefficient of the denominator still exclude any polynomial. On the left, the reversed table interchanges Δ and ∇ᵗ and uses the point one below the minimum for the missing test. A box relevant to that test cuts the matching endpoint exactly as before. The same reasoning proves both endpoint infinities with no restriction on contacts.
