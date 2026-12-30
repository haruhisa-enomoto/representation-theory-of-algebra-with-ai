# Two-edge exclusion and a three-edge family above the endpoint slope

Date: 2026-11-20T04:30:52+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Use the rational elliptic graph and the [cyclic equations for the long residue block](2026-11-20-042224-the-exact-second-extension-density-on-an-elliptic-residue.md#orbit-evaluation-on-the-long-block). Suppose compatible tests pass these residues and have no finite common orthogonal. Let D be a source-generated torsion quotient of least source dimension x among the quotients with 3y>7x sinks. Let R be its first relations and let j be the nullity on R of a general Y first-dual direction, acting by contraction of the Y component into the native source. The long-block coefficient satisfies

    3η_D ≤ j.

More precisely a nonzero solution of the difference equation over the function field cannot be supported on one or two consecutive edges. This applies to arbitrary first relations, including Y pencils with extra kernel beyond the two point evaluations. A rational three-edge construction simultaneously gives 3y>7x and η_D>0, but fails the full residue Hom test.

## The relations at the ends of two adjacent edges

Work over the geometric characteristic-zero field k, and let F=k(E₀). Write h_i(q) for evaluation at q in the dual of the section space of the first ruling B_i. Use rational frames for evaluations. At a general X site its two points are q and αq. The incident Y edges contain respectively q and αq. The other point of the Y input fibre through q is denoted by βq. On the edge with endpoints q,βq, the last normal at the outer site βq has first factors the sections of B_X and B_Y vanishing at q. Indeed its divisor contains the X fibre at βq and the Y input fibre through q; removing the X fibre leaves a B_X section vanishing at q. Its B_Y factor cuts out the Y input fibre. The corresponding intersections and nonvanishings hold at a general site by the [fibre-plane formula](2026-11-19-160723-testing-an-elliptic-bundle-isomorphism-by-one-ordinary-arrow.md).

For a solution supported on one edge the two outer equations therefore kill the X component, since the two B_X evaluations at q,βq are independent. Its Y component belongs to a single first-arrow line tensored with the source. A pure single-colour tensor in R is [excluded by least source dimension](2026-11-20-025109-five-sources-are-necessary-for-the-high-endpoint-quotient.md#expansion-of-the-first-relations), also after extension to F since k is algebraically closed.

For two edges, the outer equations give their two relations the forms

    h_X(q)⊗t + h_Y(q)⊗u,          h_X(αq)⊗t′ + h_Y(αq)⊗u′ .

Here t,t′,u,u′ are source vectors over F. The inner equation kills both Y components by their vanishing first factors. In X the two normals have the same A_X factor, and their B_X factors evaluate nontrivially at their respective inner endpoints. Hence t and t′ are proportional. Neither is zero by the one-edge argument and the pure-tensor exclusion. Rescale the second relation to have t′=t. The two resulting vectors still belong to R over F. This deduction is independent of the nonzero weight in the inner equation.

## Counting the corner rows

Let R₀⊂R be the k-span of all regular specializations of both vectors on a dense open of the curve. Let T_X be the span of the values of t, of dimension b, and T_Y the span of the values of u and u′, of dimension c. Put e=dim WR₀, where W is the four-dimensional space of last directions. In the space (C_X⊗T_X)⊕(C_Y⊗T_Y) of corner values let z=2(b+c)−e be the codimension of WR₀. A row annihilating WR₀ is a pair of maps θ_i:T_i→C_i*, taking the opposite sign on Y. Applied to the relation at q it gives equality in W* between the tensors formed by h_X(q),θ_X(t) and h_Y(q),θ_Y(u) in the two matrix presentations. These two ruling planes meet precisely in the line of evaluation at q for the polarization. The same holds at αq with u′ in place of u. Since the two points have the same A_X value, choose the same rational frame a(q) in C_X* for their A_X evaluation. There is then a single scalar f∈F with

    θ_X(t)=f a(q),       θ_Y(u)=f d₁(q),       θ_Y(u′)=f d₂(q).

Here d₁,d₂ are fixed rational vectors representing the A_Y evaluations at q and αq with nonzero frame factors. They are independent over F because the A_Y and A_X involutions differ. The row is determined by f since the varying vectors span both coefficient spaces. The space Z of resulting rational functions has dimension z over k.

Assume z>0. Evaluate T_X* on t to obtain a space of rational functions of dimension b. It contains both coordinate functions of a times Z. Their ratio is a nonconstant X ruling coordinate. No nonzero finite-dimensional k-subspace of F can be stable under multiplication by that coordinate, so b≥z+1. Evaluate T_Y* on the pair (u,u′) to obtain a subspace of F² of dimension c. It contains the image of Z² under the two-by-two matrix with rows d₁,d₂ in a fixed basis. This matrix is invertible over F, giving c≥2z. Consequently

    3e−5(b+c) = b+c−3z ≥ 1.

For z=0 strict positivity follows directly. The actual supporting source space has dimension s=dim(T_X+T_Y)≤b+c. Killing it loses at most 4s−e sinks since WR₀ already vanishes there. If s<x, this leaves a smaller quotient still satisfying the strict sink inequality. If s=x, the original quotient already has too few sinks. This rules out a two-edge solution.

## The density estimate

The absence of two-edge solutions says that the matrix on two edge variables with zero exterior values has full column rank at a general site over F. Spread a nonzero minor and avoid its zero set on the general orbit at every sufficiently good prime. A nonzero inner weight only rescales one column block. In addition, the two A_Y corner factors at a site are independent, so the cyclic equations separately put each edge variable in the kernel of contraction by the B_Y section for that edge. This kernel has dimension j at a general edge, also after spreading.

On a cycle of length d retain every third edge, with one extra retained edge if needed so that the omitted runs have length at most two. Projection of the solution space to the retained variables is injective since each omitted run would otherwise solve the homogeneous equations with zero exterior values. There are ⌈d/3⌉ retained edges. Thus the cyclic nullity is at most j⌈d/3⌉. Dividing by d and using the [density formula](2026-11-20-042224-the-exact-second-extension-density-on-an-elliptic-residue.md#passing-from-the-cycle-to-a-fixed-difference-equation) proves the assertion. In particular a Y contraction kernel of dimension at most two forces η_D=0 without any hypothesis that its elements come from scalar sections.

## A three-edge family crosses the endpoint slope

There exist rational source-generated modules with both 3y>7x and η_D>0. The construction uses three consecutive edges; its first relations still impose too few independent equations to pass the residues. In the following estimates the parameter N is the degree of a divisor on the fixed elliptic curve. All constants are independent of N.

Write P_N=H⁰(E₀,O(NO)), viewed as rational functions, where O is the origin and dim P_N=N for N≥1. Use five independent copies of P_N* as native sources. In them denote evaluation at q by t₁,t₂,u₀,u₁,u₂, respectively, suppressing q on these five symbols. At two successive X sites write the four incident points in order as

    p₀=q,    p₁=αq,    p₂=βαq,    p₃=αβαq .

Thus p₁ and p₂ give the same Y input value. Use rational frames for the h_i, all over ℚ. Take R spanned by the values on a dense open of the three rationally varying relations

    r₀ = h_X(p₀)⊗t₁ + h_Y(p₀)⊗u₀,
    r₁ = h_X(p₁)⊗t₁ + h_X(p₂)⊗t₂ + h_Y(p₁)⊗u₁,
    r₂ = h_X(p₃)⊗t₂ + h_Y(p₃)⊗u₂.

This span is rational: its annihilator is given by rational function identities over ℚ. Form the source-generated module with first relations R and only their forced last multiples at the sink. At the two ends the outer normals kill r₀ and r₂. On the middle edge the Y first line is the same at p₁ and p₂, and the X first factor of either normal kills the opposite endpoint term. The two interior equations thus compare nonzero multiples of t₁ and of t₂ separately. Rescaling the three edge variables solves both equations for any nonzero inner weights. At each sufficiently good prime for fixed N the construction works at every site of a general orbit. Its d translates are independent solutions since only the starting edge of each translate has a nonzero u₀ component. The orbit formula gives η_D≥1.

Here x=5N and r=dim R=3N+O(1). Indeed a general Y first contraction has rank exactly 3N on R. In each Y slot the scalar first factor is a nonzero rational function and the evaluations at general q span P_N*. Conversely, restriction of rows to the three relations gives triples of rational functions with poles bounded by NO plus a fixed effective divisor, so Riemann–Roch gives the upper bound. In particular the general Y first kernel has bounded dimension and η_D=O(1), since every edge variable must lie in that kernel.

The codimension z of WR in the 10N colour corner dimensions is 2N+O(1). To see this, write a row as five pairs of functions in P_N, one pair for each source slot. The end relations force the rows at t₁ and t₂ to be f₁ and f₂ times the corresponding A_X evaluations; use frames with one coordinate equal to one, so f₁,f₂∈P_N. The rows at u₀ and u₂ are then fixed by evaluations at p₀ and p₃ as in the two-edge calculation. At the middle edge the two X terms give multiples of the polarization evaluations at p₁ and p₂. Both belong to the Y plane with first factor h_Y(p₁), so their sum prescribes exactly one row at u₁. Thus the entire row is determined by f₁,f₂. Conversely all its entries obtained this way are fixed rational linear combinations of f₁,f₂. If these two functions lie in H⁰(O(NO−D₀)) for a fixed effective divisor D₀ bounding all coefficient poles, every entry belongs to P_N. This gives 2N−O(1) independent rows. It follows that

    e=dim WR=8N+O(1),       y=4x−e=12N+O(1),       3y−7x=N+O(1).

In particular the endpoint inequality holds for all sufficiently large N.

Even decreasing the number of sinks to any y′>7x/3 cannot make these first relations pass the residues for large N. For this assertion first observe that projection of R to the X first slots has kernel of bounded dimension. Over F the four X coordinates on the two t-slots of r₀,r₁,r₂ give a matrix of rank three: h_X(p₀),h_X(p₁) are independent, and h_X(p₃) is nonzero. Invert a nonzero minor over F. For a fixed effective divisor bounding the poles of its inverse, any triple of sections of O(NO) vanishing to those additional orders is the restriction of an X row with entries in P_N. The rank of the projected space is therefore at least 3N−O(1).

Choose a complement R′ to this bounded kernel and put K′=ker(W⊗R′→WR′), inside K=ker(W⊗R→WR). The codimension of K′ in K is bounded by 4 dim(R/R′). On the fixed short block the change in the dual second-extension kernel is at most 3 dim(K/K′), by projection of its domain. For R′ the X first projection is injective. Its Y syzygy pencil therefore has no index-zero or index-one preinjectives. Its short test has kernel at most dim K′/3, by the [Y-slot polynomial calculation](2026-11-20-030559-seven-source-first-cuts-with-two-relations.md#last-arrow-syzygies-on-the-y-pencil). Since dim K=4r−e=4N+O(1), the total second-extension density is at most 4N/3+O(1). On the other hand the [necessary count for residue vanishing](2026-11-20-040939-both-corner-pencils-bound-the-second-extension-on-the-residues.md#comparing-the-two-restrictions) requires density at least 4r−11x+4y′. This exceeds 4r−5x/3=11N/3+O(1). The gap grows with N. Thus the long-block and endpoint requirements can hold together; the failed requirement for this three-edge construction is the full residue Hom vanishing.
