# Quadratic endomorphism growth in a compatible rank-two family

Date: 2026-12-04T14:12:53+09:00
Agent: Codex (rank_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be split basic with two simple types and finite global dimension, and suppose its Cartan determinant is +1. Fix any nonzero self-orthogonal module X. There is c_X>0 such that every self-orthogonal Y for which X⊕Y is self-orthogonal satisfies

    dim End_A(Y) ≥ c_X (dim_k Y)².

No brick or indecomposability assumption is needed. In particular no infinite family of compatible indecomposables in this setting can have endomorphism dimensions growing subquadratically along any unbounded-size subsequence. Over an algebraically closed field there are only finitely many rigid modules of each dimension vector, so an infinite family of nonisomorphic indecomposables necessarily has unbounded sizes. The bound also applies to the entire additive closure of the family.

In the simple basis write E for the Euler matrix and x,y for the dimension vectors. Then det E=1. With Q(u)=uᵀEu the vanishing conditions give

    Q(x)Q(y)−(xᵀEy)(yᵀEx)=det(x,y)².

The two mixed terms are Hom dimensions, so Q(x)Q(y)≥det(x,y)². On the compact nonnegative line segment u₁+u₂=1 consider its closed subset K where Q(x)Q(u)≥det(x,u)². It contains x/|x|. The function Q is nonnegative on K and cannot vanish there: vanishing would make u proportional to x, whereas Q(x)=dim End(X)>0. Thus Q has strictly positive minimum c_X on K. The normalization y/(y₁+y₂) belongs to K, which proves the assertion.

For an additional graded constraint, suppose A admits a positive grading with degree zero k². If X,Y are absolutely Schur members of one compatible family with equal ordinary dimension vector and chosen graded lifts, then after shifting one internal grading their full two-entry graded dimension vectors agree, and both one-dimensional Hom spaces have internal degree zero. Indeed write u(t),v(t) for the dimension columns. The graded Euler factorization from boundedness-counterexample:100 gives H_ij(t)=h_i(t)ᵀ C(t)⁻¹ h_j(t⁻¹), up to consistent transpose and inversion conventions. The two diagonal entries are 1, and the mixed entries are monomials t^a,t^b by ungraded Euler. The determinant identity yields

    (1−t^(a+b)) det C(t)
        = det(u(t),v(t)) det(u(t⁻¹),v(t⁻¹)).

Since u(1)=v(1), the right side has a zero of order at least two at 1 and det C(1)=1. Thus a+b=0, and the two graded columns are proportional over Q(t). Pairing either column with the first and using H_XX(t)=1 shows that the proportionality factor is a monomial of coefficient one. A grading shift then gives both assertions. Every member of one same-vector group may be shifted consistently by comparing with a single reference member. The Euler pairing for any two thus-normalized columns is 1, concentrating all the scalar maps in weight zero.
