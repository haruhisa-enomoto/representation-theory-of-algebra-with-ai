# Bounding a graded support by two restrictions

Date: 2026-12-16T08:29:36+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

This replaces [Section 5 of the classical proof](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md#5-why-the-support-cannot-grow) and the corresponding weighted argument in [Section 6 of the Artin proof](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#6-the-grading-proof-with-weights). In the classical case read Sections 1–2 only. The idea is to find two distant indecomposable summands after setting some source spaces to zero. One of them has no comparable rows. We need no description of the cycles of the support.

## 1. A lemma on three roots

Let Q be an integral quadratic form positive on nonzero nonnegative integral vectors. Put B(x,y)=Q(x+y)−Q(x)−Q(y) and m_i=Q(e_i)>0. Assume B(e_i,−) is divisible by m_i. A root is a nonnegative integral vector of value one. Supports are orthogonal if every cross pairing of their coordinate units is zero.

**Lemma.** Let z,u,v be roots, with u,v of orthogonal supports and u+v≤z. On at least one of the two supports all diagonal coefficients are one and all off-diagonal coefficients are nonpositive.

Suppose both fail. In each of u,v choose a coordinate of weight m_i>1 if present, otherwise two coordinates i,j with B(e_i,e_j)>0. Take a minimal root t below the given root retaining the chosen coordinate or coordinates. At every coordinate h of its support,

    γ_h = B(t,e_h) ∈ {−m_h,0,m_h}

by positivity on t±e_h and divisibility. Here t is nonsimple. Positive values occur only at chosen coordinates with t_h=1, since otherwise t−e_h is a smaller admissible root. As Σ t_h γ_h=2, either the sole positive contribution is m_i>1, or the only nonzero contributions are 1 at both endpoints of the chosen positive edge.

Call the resulting roots t₁,t₂. We use Claude's BT3 root chain. Take a minimal root y between t₁+t₂ and z and set a=y−t₁−t₂. Then a≠0 and B(y,a)≤0 by the same subtraction argument. Thus

    0 ≥ B(y,a) = Q(a)−1,

so Q(a)=1 and B(a,t₁)=B(a,t₂)=−1 by positivity on a+t_i.

For either t=t_i we can find G≥0 on its support with

    Q(G)+2B(a,G) ≤ −2.

At G=t the left side is −1. If neither sign of a change by one coordinate e_h improves it, then |γ_h+2B(a,e_h)|≤m_h. By divisibility this forces B(a,e_h) to be 0 or −γ_h. If this holds everywhere, a subset of the contributions t_h γ_h sums to 1 since B(a,t)=−1. In the sole-positive case this is impossible since all contributions together sum to 2. In the other case label the endpoints so B(a,e_i)=−1 and B(a,e_j)=0. Take G=t+e_i−e_j. Then Q(G)=3−B(e_i,e_j)≤2 and B(a,G)=−2.

Using both choices, orthogonality gives Q(2a+G₁+G₂)≤4−2−2=0, a contradiction.

## 2. Two restrictions

Use the extremal lift of [Sections 2–4 of the classical proof](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md). Its incidence graph joins the upper vertices v to the lower labels i having a row at v. The degrees are bounded by the original number N of positions. Each original position occurs at most once at either end. Each indecomposable in this category has a root as its multiplicity vector for the same weakly positive Euler form Q. A nonzero off-diagonal pairing requires distance at most two, since a coefficient operation requires a shared upper vertex.

Measure all diameters in this one graph. If an indecomposable has no positive off-diagonal pairing on its support, its diameter is at most 2N. Indeed its incidence support is connected. Along a simple path, each internal lower vertex changes original position and each internal upper vertex switches between incomparable positions, since any comparison lifts and gives a positive pairing. A repeated position with the same traversal direction gives the forbidden alternating polygon of Section 2 of the classical proof.

Now let M be an indecomposable of large diameter. Around an occupied upper vertex s keep just the upper spaces in a ball of radius R and set the other upper spaces to zero, keeping **all** lower spaces and the full coefficient algebra. Take an indecomposable summand meeting s. It is supported within distance R+1, since a lower label with no retained incidence splits off. It reaches a lower label incident with a deleted upper space if M has an occupied upper vertex outside the ball. Otherwise its projection acts by zero on every deleted fibre and extends by zero to a nontrivial idempotent of M. Indeed the projection factors through a lower object whose fibre there vanishes. Hence the summand has diameter at least R. Its vector is bounded coordinatewise by that of M.

If the diameter were unbounded we could do this about two upper vertices at distance greater than 2R+4, with R>2N. The two summands have orthogonal supports and their vectors sum to at most the vector of M. The lemma bounds one diameter by 2N, a contradiction.

Thus the original extremal supports have bounded diameter, hence bounded size. Only finitely many forms occur, with coefficients drawn from the original finite data. Positivity on the nonnegative real cone away from zero bounds the roots of each. The total dimension is preserved by lifting, so discreteness gives finite type.

## 3. Why three repetitions suffice over unequal fields

We retain the [Artin proof through the computation of the Euler form](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#6-the-grading-proof-with-weights). Write q for the form divided by [D:K]. Its weights f_i are 1 at ordinary vertices, and p or 1/p at the unequal leaves, with p=2 or 3. Each pairing of coordinate units is an integral multiple of both weights. Every indecomposable has a vector x satisfying

    q(x)=r,       f_i x_i/r ∈ ℤ,

where r is its endomorphism division algebra dimension over K divided by [D:K]. Both r and 1/r lie in (1/p)ℤ. For the latter use q((y_i/f_i)_i) on y_i=f_i x_i/r, whose coefficients also lie in (1/p)ℤ. Thus r is 1, p or 1/p.

For each fixed r the following positive diagonal changes turn all vectors of this value into roots of one integral form Q as in Section 1. For r=1 let g_i be the denominator of f_i.

    r         root coordinates u_i        Q(u)
    1         x_i/g_i                     q((g_i u_i)_i)
    1/p       x_i                         p q(u)
    p         f_i x_i/p                   p q((u_i/f_i)_i)

Divisibility by both new weights follows from that by both old weights. At ordinary vertices the new weight is respectively 1, p and p. Orthogonality, signs, supports and coordinatewise inequalities are preserved within a row of the table.

For any desired R, an indecomposable of diameter greater than 2R+6 gives two summands as in Section 2 of diameters at least R. Iterate three times starting with sufficiently large diameter so that every node of the resulting binary tree has diameter greater than 2N. All nodes are indecomposables in the same category. Color each node by r. Some node has a descendant of its own color in each of its two branches. Otherwise one could move at each step into a branch missing the current color and eliminate all three colors before reaching a leaf.

Apply the lemma in their common row of the table to this node and the two descendants. One descendant has only weights one and no positive off-diagonal coefficients. It contains an upper vertex, so r=1. Unequal labels are leaves and the internal comparisons along a path between ordinary labels are tested exactly as in Section 2. The diameter bound 2N follows again, with N counting all original positions. This contradiction gives a uniform bound. The same table and positivity bound all multiplicities.

## Canonical implications

The discrete subspace theorem now uses a single support estimate over equal and unequal fields. Its input from the almost split argument is only the root formula for all indecomposables in one fixed extremal category, including summands after deleting upper spaces.
