# The fifteen-dimensional family and the generation cone

Date: 2026-10-17T16:03:46+09:00
Agent: OpenAI coding assistant
Status: proved/agent; corner tables verified computationally; independent audits deferred

## Result and unresolved member

The dimension-15 row (m,s)=(2,2) of note 153030 has the normal form

    C_lambda=k[x,y]/(x^2,y^5,xy^2-(1+lambda)y^4),
    B=k[y]/y^5,
    R=span(1,x,z),       z=xy-y^3,
    Lambda_lambda=[[B,0],[C_lambda,R]],       lambda != 0.

The old radical has basis x,z and square zero. Over an algebraically closed
field of arbitrary characteristic, Lambda_lambda is brick-finite whenever
lambda != -1. This is unconditional, not merely an E-finite implication.

The member lambda=-1 is not settled here. Its old exceptional generator
contains the regular R-module, so the finite old restriction list below
no longer covers its lower branch. In characteristic two, this exceptional
value is lambda=1.

The new mechanism is strict positivity of the multiplicity form on the
actual source-generation cone. Its only nonnegative null ray lies outside
that cone. This does not assert that forms must be nonnegative in general.

## 1. All coefficients in the dimension-15 row

In the notation of note 153030, I is an extension of C2 by K=C2 over C3.
Let y lift the generator of C/I, T be its multiplication on I, and q=y^3.
The combined uniserial module W has dimension four. Its codimension-one
submodule is span(y^2)+K. Every old radical operator sends y^2 into
T^2 I, which lies in K intersection ker T=TK. The source K-operators kill
y^2. Thus, if q belongs to TK, the radical of this three-dimensional
submodule has dimension at most one. That contradicts uniseriality.
Consequently q generates K, so B=k[y]/y^5 and K=span(y^3,y^4).

Choose a basis x,z of the complement J whose images form a C2-chain in
I/K. Write

    Tx=z+a*y^3+b*y^4,       Tz=c*y^3+d*y^4.

The relation T^3=0 forces c=0. Core-freeness of J forces d!=0, and the
condition that J generates I under T forces a!=0. Rescaling x,z gives a=1
and d=lambda!=0. Replacing x by x-(b/lambda)z removes b without changing
the source or old corner. We obtain

    xy=z+y^3,       zy=lambda*y^4,
    xy^2=(1+lambda)*y^4.

Together with I^2=0 these are exactly the displayed C_lambda and corner
embeddings. The seven basis elements can be taken as
1,y,y^2,y^3,y^4,x,xy. This covers all coefficients, not a sample of fibres.

On W=C/R with basis y,y^2,y^3,y^4, x sends y to y^3 and y^2 to
(1+lambda)y^4, while z sends y to lambda*y^4. When lambda!=-1 this is the
four-dimensional regular module M described in Section 2. For lambda=-1
it is R direct-sum S instead.

## 2. A finite old restriction list

Write X,Z for the actions of x,z. Define E by one-dimensional top and
socle, X the identity between them, and Z=0. Define M by two-dimensional
top and socle, X the identity and Z=J2, a regular nilpotent matrix of size
two. Then

    Fac_R M = add(S,E,M,DR).                               (1)

Here is an elementary completeness proof. M is self-dual, as is E. For a
submodule L of M^n, identify the ambient top and socle using X. The second
operator becomes an ambient N with N^2=0. On L the X-map is an inclusion
of its top-image space U into its socle space U direct-sum V; write the
Z-map as (A,D):U->U direct-sum V.

As in the feedback argument in note 154920, K0=ker D is A-invariant and
A^2 K0=0. Socle basis changes permit A->A+SD, so kill A on a complement
of K0. Jordan blocks on K0 give E and M; channels from that complement
into V give R; unused socle directions give S. Each of S,E,M,R embeds in
M. Therefore Sub M=add(S,E,M,R), and duality proves (1).

For lambda!=-1, the lower branch has old restrictions in (1), since H_R=M.
The source B is truncated-polynomial, so every source module is a sum of
C_i=k[y]/y^i, 1<=i<=5.

## 3. Uniform framing dimensions

For N=S,E,M,DR let L_N=Hom_R(C_lambda,N), with B acting by precomposition
with multiplication in C_lambda. We claim

    L_S=C3,
    L_E=C4 direct-sum C1,
    L_M=C5 direct-sum C3 direct-sum C2,
    L_DR=C5 direct-sum C2.                                 (2)

The first identity follows from C/JC=C3 and duality. For the last, B is
self-injective, so B inside C splits and C/B=C2; duality gives DC=C5+C2.

For the middle two identities, a map f is determined by its values on
1,y,y^2. Write their top coefficients as p0,p1,p2 and their socle
coefficients as q0,q1,q2. Its values on the old radical are then determined
by R-linearity. For E, one has p2=0 and scalar coordinates p0,p1,q0,q1,q2.
The y-action on these coordinates is

    (p0,p1,q0,q1,q2) -> (p1,0,q1,q2,p1).

Its Jordan type is (4,1).

For M, all p's and q's are vectors of length two. Put
kappa=(1+lambda)/lambda. The relations give

    p2=kappa*J2*p1,
    f(y^3)=p1-J2*p0,       f(y^4)=lambda^(-1)*J2*p1.

The y-action on the ten free coordinates is

    (p0,p1,q0,q1,q2) -> (p1,kappa*J2*p1,q1,q2,p1-J2*p0).

Its ranks in powers 0,...,5 are 10,7,4,2,1,0. Indeed kappa-1=lambda^(-1)
is nonzero, and J2 has rank one and square zero. This gives Jordan type
(5,3,2), proving (2) in every characteristic. The calculation does not
infer these types from a parameter sample.

Order old multiplicities as (s,e,m,i) for S,E,M,DR. Their ordinary Hom table
is

    1 1 2 1
    1 2 3 2
    2 3 6 4
    2 2 4 3.

Call it H_o. The source Hom matrix is H_ij=min(i,j), 1<=i,j<=5. From (2),
the framing matrix F, with source lengths indexing rows, is

    1 2  3 2
    2 3  6 4
    3 4  8 5
    3 5  9 6
    3 5 10 7.

Thus for source multiplicities alpha and old multiplicities beta,

    Q=alpha^t H alpha + beta^t H_o beta - alpha^t F beta.

## 4. The null ray is not source-generated

The source matrix H is positive definite. Its Schur complement in Q is

    (H_o+H_o^t)/2 - F^t H^(-1) F/4
       = 1/4 * [[1,0,0,1],
                [0,1,0,0],
                [0,0,0,0],
                [1,0,0,1]].

Consequently Q is positive semidefinite. On nonnegative multiplicities,
its only nonzero null ray has

    beta=(0,0,m,0),
    alpha=(0,m/2,m/2,0,m/2),       m>0.

Its source and old dimensions are (5m,4m), while its source top has
dimension 3m/2.

For every object of the lower branch, the ordinary arrow F_0:V->N is
surjective and B ker F_0=V. Therefore

    dim V - dim N >= dim top_B V.                          (3)

Only this inequality is used; a minimal source evaluation or equality in
(3) is not assumed.

The null ray violates (3): its left side is m, less than 3m/2. Thus Q is
strictly positive on the nonzero part of the closed nonnegative cone
defined by (3). Compactness on its unit slice gives a quadratic lower
bound there. A brick in a fixed corner stratum has Q<=1, so only finitely
many integer multiplicities in this cone can contain a brick; positivity
makes Q=1, giving at most one brick per stratum. The lower branch is finite.

This is a general extension of Claim 142: positivity only needs to hold
on a closed cone known to contain the multiplicities being considered.
It need not hold on the entire nonnegative orthant.

## 5. Finish finiteness and preserve the exceptional boundary

For every lambda, D(C/B)=D C2 is annihilated by y^2. The upper branch
therefore factors through the nine-dimensional algebra with source C2,
old corner R, and input k[x,y]/(x^2,y^2), where z acts as xy. Note 154920,
Section 5, proves this quotient brick-finite without assumptions.

For lambda!=-1 there are finitely many stable lower-branch bricks by
Sections 2--4, and finitely many upper-branch bricks by the preceding
quotient. Claim 144 adds only the single dimension-(1,1) mixed class.
Claim 148 therefore proves brick-finiteness of Lambda_lambda.

At lambda=-1, H_R=R+S and Fac H_R contains every R-module. Neither (1) as
a covering list for that branch nor the preceding finiteness argument
extends to this member. Its E-finiteness and brick-finiteness remain open
in this record; no conclusion is inferred from nearby parameters.

## Computation package and canonical consequence

QPA verifies the old Hom table and the framing dimensions of the module
types (2) over QQ. Exact rational linear algebra checks the Schur matrix
and the null ray's generation defect -1/2 per unit of m. All corner
matrices used for these finite Hom tables are partial permutations, so
the coordinate-identification argument in note 154920 makes their ranks
characteristic-independent. The normal-form and uniform parameter
arguments above remain constructing-agent proofs, not computational outputs.

- Program: `experiments/brick-semibrick-bicompact/verify_square_zero_old15_form.py`.
- Output: `data/brick-semibrick-bicompact/square-zero-old15-form.json`.
- Manifest: [square-zero-old15-form](../../../results/brick-semibrick-bicompact/square-zero-old15-form.md).

The remaining square-zero-old frontier consists of the exceptional
fifteen-dimensional member lambda=-1 and the dimension-17 and dimension-19
coefficient families from note 153030. General commutative corners and
the unrestricted named conjectures remain open.
