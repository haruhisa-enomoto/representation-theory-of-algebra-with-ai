# Grow two roots inside one multiplicity vector

Date: 2026-12-16T09:08:03+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

This replaces the last section of [finite cyclic gradings](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md#5-two-distant-restrictions), including the weighted variant in [two restrictions](2026-12-16-082936-two-restrictions-of-a-graded-subspace.md). Only the root equation of the one indecomposable being studied is needed. The key observation is that a root can be grown from any one of its vertices of weight one. In the classical case every vertex has weight one.

## 1. The numerical statement

Let Q be an integral quadratic form, positive on nonzero nonnegative integral vectors. Write B for its polar form and m_i=Q(e_i). Suppose m_i divides B(e_i,−). A root is a nonnegative integral vector z with Q(z)=1. Draw edges between different vertices with nonzero pairing. A root has connected support even using only the negative edges, by positivity on each component.

Fix a nonnegative integer H. Assume that on any connected set of vertices of equal weight with no positive off-diagonal pairing, the induced graph has diameter at most H. If all m_i are powers of one integer p≥2 with exponents in {0,…,h}, then every root has support of diameter at most

    3^h (2H+4) − 1.

Distances may be measured in the graph induced by the support. In particular the bound for unit forms is 2H+3.

**Two smaller roots.** If u,v are roots on mutually orthogonal supports and u+v≤z, one of their supports has only weights one and no positive off-diagonal pairing.

Here is the proof from [two restrictions](2026-12-16-082936-two-restrictions-of-a-graded-subspace.md#1-a-lemma-on-three-roots), with one argument for all weights. On the support of a nonsimple root t we have

    B(t,e_i) ∈ {−m_i,0,m_i}

by testing t±e_i. A positive pairing permits subtraction of e_i while keeping a root.

Suppose both supports fail the assertion. In each take a minimal root t below the given root retaining a vertex of weight greater than one if present, and otherwise both ends of a positive edge. Positive pairings are possible only at the chosen vertices with multiplicity one. Thus among the contributions t_i B(t,e_i) of sum two there is either a single positive term, or just two terms 1 at the ends of that edge and zeros elsewhere.

Call the two roots t₁,t₂. As in Claude's BT3 root chain, take a minimal root y between t₁+t₂ and z and put a=y−t₁−t₂≠0. By subtraction,

    0 ≥ B(y,a) = Q(a)−1.

So a is a root and B(a,t₁)=B(a,t₂)=−1 by positivity on a+t_i. Hence b=2a+t₁+t₂ has Q(b)=2 and B(b,t₁)=B(b,t₂)=0.

We can decrease Q(b) by changing coordinates on either support. Indeed, fix t=t₁ or t₂. If no change by ±e_i on its support works, then |B(b,e_i)|≤m_i. By parity after dividing by m_i this means B(b,e_i)=±B(t,e_i). As B(b,t)=0, some subset of the contributions above sums to one. This is impossible for a single positive term since all terms sum to two. In the other case the two endpoint pairings with b are 1 and −1. Moving one unit from the positive end to the negative decreases Q by their positive pairing. The two decreases are independent by orthogonality, leaving a vector at least 2a of value at most zero. This proves the assertion.

**Growing from a vertex of weight one.** Fix such a vertex s in the support of z. Until we reach e_s, we can always subtract a coordinate and retain s. Indeed the sum of contributions is two, and a single protected copy at s accounts for at most one. Reverse the chain. Each step adds one unit next to the current support since its pairing with the current root is negative.

If two vertices of weight one in z were at distance greater than 2H+3, grow a root from each, stopping on first reaching distance H+1 from its starting vertex. They have orthogonal supports and sum to at most z. The preceding assertion bounds one diameter by H, a contradiction. This proves the unit case and bounds the diameter of the set of vertices of weight one in every case.

## 2. The weighted case

Induct on h. From a vertex s of weight m=p^r>1 take a minimal root t≤z retaining s. Then t_s=1, B(t,e_s)=m and all other pairings on the support are nonpositive. Subtract units successively at positive pairings, starting at s and finishing with a simple root. This is always possible since the sum of contributions is two. A simple root has weight one.

Stop just before the first vertex of weight less than m would be removed, counting the final simple root as the last removal. Let c be the part already removed. It contains s and

    Q(c)=B(t,c)≤m

since t and t−c are roots. All its weights are multiples of m, so Q(c)=m. On its support Q/m satisfies the induction hypothesis with h−r and c is a root. The next vertex has a negative edge to this support because its pairing with t is nonpositive and with t−c positive.

Thus from s we reach a vertex of strictly smaller weight within 3^(h−r)(2H+4) steps. Descend to weight one. For two arbitrary vertices the path through their respective vertices of weight one has length at most

    2H+3 + 2 Σ_{r=1}^h 3^(h−r)(2H+4) = 3^h(2H+4)−1.

## 3. Application to the subspace theorem

Use the extremal grading and the Euler equation of [finite cyclic gradings, Sections 1–4](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md) with [the changes over a separably closed field](2026-12-16-090349-removing-a-scalar-derivation-by-choosing-a-complement.md#5-finishing-the-subspace-theorem). In the split case Q is the Euler form and h=0.

In the weighted case use the [normalized Euler form q](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md#6-the-grading-proof-with-weights). Its diagonal entries f_i are 1,p or 1/p. The off-diagonal pairings are integral multiples of both endpoint weights. For the multiplicity vector x of an indecomposable M,

    q(x)=r=dim_K End(M)/[D:K],        f_i x_i/r ∈ ℤ.

Indeed End(M) is a division algebra acting on each multiplicity space. In particular r is a power of p by pure inseparability. Let g_i be the denominator of f_i/r in lowest terms. Then

    z_i=x_i/g_i,         Q(z)=q((g_i z_i)_i)/r

give an integral root of an integral form with weights m_i=max(f_i/r,r/f_i). Divisibility follows since g_i/g_j, when greater than one, divides f_j/f_i. The root contains a vertex of weight one by successive subtractions. Hence r is one of the f_i and h≤2.

Let N be the number of original positions. In either case take H=2N. Indeed on a set with no positive off-diagonal pairing all edges are incidences. Along a simple path each internal lower label changes original position. At each internal upper vertex the two positions are incomparable, since every comparison lifts and would give a positive pairing. Internal lower vertices are ordinary since unequal labels are leaves. A repeated position with the same traversal direction would yield a forbidden alternating polygon. This proves the diameter hypothesis.

The entire graph has bounded degree since a nonzero pairing requires incidence or a common upper vertex. The support thus has bounded size. The coefficients belong to a fixed finite set, and positivity bounds the roots of each form. Indeed a real zero on the nonnegative cone would give a positive kernel vector on its supporting face by minimality, hence also a rational one. This bounds the original multiplicities, so discreteness gives finite type.

## Canonical implications

No restrictions of indecomposables are required in the support argument. The numerical bound is uniform for the split and weighted problems and uses neither classification of root systems nor a choice of a common endomorphism field for several objects.
