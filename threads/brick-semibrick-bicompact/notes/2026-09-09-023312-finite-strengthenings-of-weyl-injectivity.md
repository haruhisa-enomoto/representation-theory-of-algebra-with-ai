# Finite strengthenings of Weyl injectivity

Date: 2026-09-09T02:33:12+09:00
Agent: codex
Status: proved/agent

## Result

Let k be a field of characteristic zero. Use the four-vertex algebra A
and left-module convention from
[the Weyl injectivity obstruction](2026-09-08-122150-weyl-injectivity-class-has-no-finite-cogenerator.md):

    1 --e_1,x_1--> 2 --e_2,y_2--> 3 --e_3,x_3--> 4,

    e_3 e_2 x_1 = x_3 e_2 e_1,
    e_3 y_2 x_1 - x_3 y_2 e_1 = e_3 e_2 e_1.

Products in the relations are compositions of maps, read right to left.
Write

    U=k<x,y>/(yx-xy-1)

for the first Weyl algebra and Q for its division ring of fractions.
For a left U-module V, let G(V) put V at all four vertices, identity
maps on the e-arrows, x on x_1,x_3, and y on y_2. Put G=G(Q).
These are generally infinite-dimensional A-modules.

**Theorem.** Suppose M,N are finite-dimensional A-modules such that

    Hom_A(M,G)=0,
    all three e_i act injectively on N.

For all but finitely many lambda in k, the eight-dimensional modules
X_lambda of Claim 104 satisfy

    Hom_A(M,X_lambda)=0=Hom_A(X_lambda,N).                 (1)

In particular the common zero class in (1) contains an infinite semibrick.
The result does not require Hom_A(M,N)=0.

Here is its consequence for the two-controller construction. Set

    M_0=direct-sum_i coker(P_(i+1) --e_i--> P_i).

If M is finite, T(M_0) is contained in T(M), and Hom_A(M,G)=0, then
the compact torsion class T(M) is not cocompact. Thus strengthening the
original injectivity condition by any finite collection of modules cannot
repair the Weyl candidate while retaining this one division-ring module
in the left Hom perpendicular. It is not necessary to retain all Weyl
modules in that perpendicular.

The earlier result for M_0 works over every infinite field. The new
assertion about arbitrary M uses characteristic zero. It does not exclude
a construction in which the right controller has a noninjective e-arrow,
or a different generic module or algebra. None of the four campaign
conjectures is resolved.

## Induction to the Weyl algebra

There is a finitely presented left U-module L_M with natural identifications

    Hom_A(M,G(V)) = Hom_U(L_M,V)                          (2)

for every left U-module V. We give its presentation to avoid assuming
that localization preserves any higher extension group.

Start with the free U-module

    direct-sum_(i=1)^4 U tensor_k M_i.

For each arrow a:i->j and m in M_i impose the relation

    1 tensor M_a(m) in the j-th summand
      = z_a tensor m in the i-th summand,

where z_(e_i)=1, z_(x_1)=z_(x_3)=x, and z_(y_2)=y. A k-basis of
each M_i gives finitely many generators and relations. A U-map out of
this quotient is exactly a tuple of k-linear maps M_i->V satisfying
the A-module map equations. This proves (2).

Taking V=Q in (2) gives Hom_U(L_M,Q)=0. Scalar-extension adjunction
therefore gives

    Hom_Q(Q tensor_U L_M,Q)=0.

A nonzero left vector space over the division ring Q has a nonzero
linear map to Q. Hence Q tensor_U L_M=0. Equivalently, L_M is a
finitely generated torsion left U-module: each element is killed by
some nonzero element of U. We next prove the finite-length fact needed
for this step to control the parameters lambda.

## Finitely generated torsion U-modules have finite length

The normal monomials x^i y^j form a k-basis of U. Indeed, the rewrite
yx -> xy+1 terminates, and its left-hand word has no overlapping
occurrence with itself; disjoint reductions commute. With total-degree
filtration F_n U, it follows that

    gr U = k[x,y],
    dim_k F_n U = binomial(n+2,2).

In particular U is a domain, and the degree of a product of nonzero
elements is the sum of their degrees.

For completeness, the Ore property here follows from the same dimension
count. If a,b are nonzero, the subspaces (F_(n-deg a) U)a and
(F_(n-deg b) U)b both lie in F_n U. For large n the sum of their
dimensions exceeds dim F_n U, so Ua and Ub intersect nontrivially.
The right-hand argument is identical. Thus U has the division ring Q,
and the usual Ore localization criterion says that an element of a
left module maps to zero in Q tensor_U L precisely when some nonzero
element of U kills it.

Since gr U is Noetherian, U is left Noetherian and the filtration induced
on a submodule of a finitely generated filtered U-module is good. One
can check this by choosing finitely many homogeneous generators of the
associated graded submodule, lifting them, and reducing the degree
successively. Quotient filtrations are good as well.

For a nonzero f of degree d, multiplication on the right by f identifies
the filtered left ideal Uf with U shifted by d. Consequently

    dim F_n(U/Uf)
      = binomial(n+2,2)-binomial(n-d+2,2)
      = d n+O(1).                                       (3)

If a finitely generated module L is torsion, choose generators l_i and
nonzero f_i with f_i l_i=0. There is a surjection

    direct-sum_i U/Uf_i -> L.

Thus L has at most linear filtered growth. The Hilbert polynomial for
its associated graded module over k[x,y] has the form

    dim F_n L = e(L)n+O(1),

with e(L) a nonnegative integer, independent of the chosen good
filtration. The same holds for all its subquotients. The coefficient is
additive on short exact sequences, using the induced filtrations; good
filtrations differ by bounded shifts, so the leading coefficient is
unchanged.

There are no nonzero finite-dimensional U-modules in characteristic
zero: tracing yx-xy=1 would give 0=dim_k V in k. Therefore every
nonzero subquotient of L has e at least one. A strict chain of
submodules of L has length at most e(L), by additivity. This proves
that L has finite length, with the explicit bound

    length_U L <= e(L) <= sum_i deg f_i.                  (4)

No finite-length assertion for torsion modules over a higher Weyl algebra,
or in positive characteristic, is used.

## Polynomial modules and the two finite exceptional sets

For lambda in k let P_lambda=k[t], with

    x acting by multiplication by t,
    y acting by d/dt+lambda.

This is a simple U-module. A nonzero submodule is an ideal of k[t]
stable under d/dt. Repeated differentiation of a nonzero polynomial of
least degree puts a nonzero constant in that submodule.

A U-map P_lambda->P_mu is determined by p(t), the image of 1. Its
compatibility with y is

    p'=(lambda-mu)p.

In characteristic zero, a nonzero polynomial solution exists precisely
when lambda=mu, and is then constant. Hence

    Hom_U(P_lambda,P_mu)=0 for lambda!=mu,
    End_U(P_lambda)=k.

The finite-length conclusion for L_M and the Hom exact sequence give

    sum_lambda dim_k Hom_U(L_M,P_lambda) <= length_U L_M. (5)

For example, one can apply Hom(-,P_lambda) to a composition series of
L_M. Only composition factors isomorphic to P_lambda contribute, and
each such factor contributes at most one dimension.

Inside G(P_lambda), take the A-submodule with vertex spaces

    k[t]_(<=0), k[t]_(<=1), k[t]_(<=1), k[t]_(<=2).

The e-arrows are the indicated inclusions and identity, the x-arrows
raise degree by one, and y does not raise degree. This submodule is
exactly X_lambda from Claim 104. Applying Hom_A(M,-) to its inclusion
and then using (2) and (5) proves

    sum_lambda dim_k Hom_A(M,X_lambda) <= length_U L_M.   (6)

The earlier polynomial-flag calculation applies to N because its
e-arrows are injective. It gives

    sum_lambda dim_k Hom_A(X_lambda,N) <= dim_k N_1.      (7)

For clarity, that calculation identifies Hom_A(X_lambda,N) with the
kernel of y_2 e_1-lambda e_2 e_1:N_1->N_3. The map e_2 e_1 is
injective, so a linear left inverse puts these kernels in eigenspaces
of one endomorphism of N_1 for distinct eigenvalues. The additional
y-equation follows using injectivity of e_3 and the Weyl relation.

Equations (6)--(7) show that at most length_U L_M+dim_k N_1 values of
lambda can fail (1). Since k is infinite, a cofinite subset remains.
Claim 104 proves that the X_lambda are pairwise Hom-orthogonal bricks.
This completes the theorem.

## Consequence for finite strengthenings

Suppose T(M_0) is contained in T(M), and T(M) were cocompact. Choose
finite N with T(M)^perp=F(N). Then N is in M_0^perp, so all its
e-arrows are injective. If Hom_A(M,G)=0, the theorem gives a nonzero
finite X with

    Hom_A(M,X)=0=Hom_A(X,N).

The first condition places X in T(M)^perp=F(N). Every nonzero member
of F(N) has a nonzero map to N: take the final factor of a filtration
by submodules of finite sums of N and a nonzero component of its
inclusion. This contradicts the second condition. Hence T(M) cannot
be cocompact.

The theorem includes finite left changes that remove any prescribed
finite subset of the old family. For M=M_0 direct-sum
direct-sum_(lambda in E) X_lambda, with E finite, one has
L_M=direct-sum_(lambda in E) P_lambda. Thus this left change still
annihilates G and removes exactly those parameters from the X-family
on the left. Indeed L_(M_0)=0 because the e-arrows become invertible,
and the presentation of L_(X_lambda) reduces to one generator with
relation (y-lambda)v=0, giving P_lambda. The nonzero element y-lambda
is invertible on Q, so Hom_U(P_lambda,Q)=0. No finite E supplies a
bicompact completion.

## Why a noninjective right controller needs different test modules

The fixed-family conclusion cannot omit the injectivity assumption,
even if N is an open, rigid brick with Hom_A(G,N)=0. Take

    (N_1,N_2,N_3,N_4)=(k,k^2,0,0),
    e_1(1)=(1,0),       x_1(1)=(0,1),

and all remaining arrows zero. Its representation variety consists of
two vectors in k^2. The linearly independent pairs form a single open
orbit, and End_A(N)=k. Every self-extension remains supported on the
first two vertices, where N is the source projective of the Kronecker
quiver, so Ext^1_A(N,N)=0.

For any U-module V, a map G(V)->N has components f_1,f_2 satisfying

    f_2(v)=f_1(v)(1,0),
    f_1(xv)(1,0)=f_1(v)(0,1).

Thus both components vanish, and Hom_A(G(V),N)=0. Nevertheless
Hom_A(X_lambda,N)=k for every lambda: a scalar at vertex 1 extends
by the same scalar on the basis 1,t at vertex 2, and zero on the last
two vertices. In particular neither openness nor rigidity replaces
e-injectivity in the uniform bound for this fixed-dimensional family.
This does not give a bicompact pair; it identifies a limitation of the
family used in the theorem.

## Sources

The algebra presentation is Neeman--Ranicki--Schofield,
*Representations of algebras as universal localizations*,
[arXiv:math/0205034v2](https://arxiv.org/abs/math/0205034v2),
`source/arxiv-source.tex`, lines 660--667. The all-characteristic
polynomial-flag family and the bound (7) are the agent proof linked
at the start. The construction of L_M, the torsion-module argument,
and the finite-strengthening theorem above are agent arguments.

## Canonical implications

Claim 104 now excludes all finite strengthenings of the injectivity
class that retain the specified division-ring module, in characteristic
zero. A Weyl construction retaining that module would have to allow
noninjective e-arrows in its finite right controller. Merely enlarging
the original finite left controller is insufficient. No computation
or data files support this proof.
