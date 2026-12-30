# Corner multiplicity forms and brick-finiteness

Date: 2026-10-17T12:08:03+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

This gives a sufficient brick-finiteness criterion for triangular algebras
with representation-finite corners. Its application strengthens the
[one-sided Frobenius input example](2026-10-17-120343-faithful-one-sided-frobenius-input-under-uniqueness.md)
from a characteristic-zero finite-cover result to a characteristic-free
symbolic classification. The recorded rational certificate keeps only its
original exact computational scope.

## 1. A multiplicity form using all indecomposable corner modules

Let k be algebraically closed of arbitrary characteristic, let B and R be
basic finite-dimensional representation-finite algebras, and let _R M_B
be an arbitrary finite bimodule. No projectivity is assumed. Set

    Lambda=[[B,0],[M,R]].

List the indecomposable finite left B-modules V_1,...,V_s and left
R-modules N_1,...,N_t. For multiplicity vectors alpha,beta put

    V(alpha)=direct-sum_i V_i^(alpha_i),
    N(beta)=direct-sum_j N_j^(beta_j).

Define the integral quadratic form Q on these multiplicity coordinates by

    Q(alpha,beta)
      = sum_(i,i') alpha_i alpha_i' dim Hom_B(V_i,V_i')
        + sum_(j,j') beta_j beta_j' dim Hom_R(N_j,N_j')
        - sum_(i,j) alpha_i beta_j dim Hom_R(M tensor_B V_i,N_j).    (1)

**Criterion.** If Q is strictly positive on the nonzero real nonnegative
orthant, Lambda is brick-finite. Each multiplicity vector of a brick has
Q=1, and there is at most one brick isomorphism class for each such vector.
There are only finitely many nonnegative integral vectors with Q<=1.

Equivalently, it suffices to have Q(z)>0 for every nonzero nonnegative
integer vector z. Positive definiteness on the whole real vector space is
a convenient stronger sufficient hypothesis, not a necessary condition
asserted by this result.

### Proof

Fix alpha,beta. All modules with these corner isomorphism types are
represented by the affine space

    F=Hom_R(M tensor_B V(alpha),N(beta)).

The group G=Aut_B(V(alpha)) x Aut_R(N(beta)) acts by changing the two
corner identifications. Its orbits are exactly the module isomorphism
classes in this stratum. For a framing f, its stabilizer is the unit group
of End_Lambda(V(alpha),N(beta),f), open in that endomorphism vector space.
In particular, for a brick it has dimension one. The orbit dimension is
therefore

    dim G-1 = dim F + Q(alpha,beta)-1.

An orbit cannot exceed the dimension of F, so a brick requires Q<=1.
Strict positivity and integrality imply Q=1. The brick orbit then has
full dimension and is open in the irreducible affine space F. There is at
most one such orbit. Compactness of the nonnegative part of the unit sphere
gives a uniform positive lower bound Q(z)>=c||z||^2, proving that there are
only finitely many possible multiplicity vectors. This proves the criterion.

For the equivalent integer formulation, positivity on integer vectors
first implies nonnegativity on the real nonnegative orthant, by rational
approximation. If a nonzero real nonnegative vector z had Q(z)=0, restrict
to its positive support I. It is an interior minimum on that face, so the
rational symmetric matrix of Q on I kills z. The rational kernel then has
a positive rational vector near z. Clearing denominators gives a nonzero
nonnegative integer zero of Q, a contradiction. This proves strict
positivity on the real orthant.

Nothing here asserts representation-finiteness of Lambda: positive forms
can have strata consisting of families of nonbrick indecomposables.

## 2. The faithful one-sided Frobenius example in all characteristics

Take the previously recorded

    B=k[y]/(y^2),       R=k[t]/(t^3),
    M=k[t,y]/(y^2,t^2-ty).

These corners are representation-finite. The symbolic bimodule facts are

    M tensor_B B = R direct-sum k,
    M tensor_B k = R/(t^2).

Write corner modules as

    V=B^a direct-sum k^b,
    N=R^c direct-sum (R/(t^2))^d direct-sum k^e.

The Hom dimensions between cyclic nilpotent modules are the minima of
their lengths. Formula (1) becomes

    Q=2a^2+2ab+b^2
      +3c^2+4cd+2ce+2d^2+2de+e^2
      -a(4c+3d+2e)-b(2c+2d+e).                            (2)

It has the sum-of-squares identity

    Q=(a-c-(d+e)/2)^2
      +(a+b-c-d-e/2)^2
      +(c+d/2)^2
      +(1/2)(d+e/2)^2
      +(3/8)e^2.                                         (3)

The five linear expressions are independent, so Q is positive definite.
The fractions in (3) are real coefficients in a numerical dimension
identity, not divisions performed in k. Hence the criterion applies in
every characteristic. This proves brick-finiteness and U for this example
without relying on a positive-characteristic computation.

## 3. Exact brick list and the nonbrick family

The same identity gives a short complete classification. If a brick has
nonzero old part, (3) forces (c,d,e) to be one of

    (1,0,0), (0,1,0), (0,0,1).

Indeed e<=1, d<=1, c<=1, and any two positive entries make the last three
square terms exceed one. Substituting into (2) gives respectively

    (a,b)=(1,0);
    (a,b)=(0,1) or (1,0);
    (a,b)=(0,0),(0,1), or (1,0).

The zero-old case gives only (a,b)=(0,1), the source simple.
The one possible extra case V=B, N=R/(t^2) is never a brick, as follows.
Because R is local, a mixed brick is source-generated. Normalize the arrow
map to F(u)=v for a generator u of B and a generator v of R/(t^2). The
relation t^2 F=t F y forces

    F(yu)=lambda t v.

For every a,b in k the endomorphism with source a+b y and old component
a+b lambda t is compatible. Thus the endomorphism algebra is the dual
numbers, not k. If F(u) does not generate the old module, neither can F(yu),
so the module is not a mixed brick in that case either.

The remaining possibilities all occur and give the six bricks with
source/old dimensions

    (1,0), (0,1), (1,1), (1,2), (2,1), (2,3).

For source k and old k or R/(t^2), use a cyclic quotient framing. For source
B and old k, use F(u)=0, F(yu)=1. For source B and old R, use
F(u)=v, F(yu)=tv. The relation holds in each case and a direct endomorphism
calculation gives only scalars. The criterion already proves uniqueness
within each multiplicity vector.

For emphasis, the modules V=B, N=R/(t^2), F(u)=v,
F(yu)=lambda tv form an infinite family of pairwise nonisomorphic
indecomposables: their endomorphism rings are the dual numbers, and an
isomorphism between parameters lambda,mu forces lambda=mu by comparing
its two arrow equations. Thus Lambda is representation-infinite despite
having exactly six bricks. The criterion is genuinely about bricks.

## 4. What has and has not been reduced

The general criterion controls arbitrary source and old multiplicities
when there are finitely many indecomposable corner types and the form is
strictly positive. It uses the actual tensor functor, so it does not assume
away source Tor defects or replace a nonprojective bimodule by a projective
one.

It does not prove that U or E-finiteness forces positivity of (1). A stratum
with nonpositive Q need not contain a brick: a generic stabilizer may have
nontrivial radical, or the generic module may decompose. Nor does it apply
to brick-finite but representation-infinite corners. These are the gaps
between this criterion and the unrestricted finite-size target.

## Canonical implications

Record the strict-positive corner multiplicity criterion as an independently
reusable mechanism. The faithful one-sided Frobenius obstruction now holds
in every characteristic, with exactly six bricks; the earlier rational
fan certificate is supporting finite-scope evidence, not the reason for the
field-independent conclusion. No additional data file is produced by this
symbolic argument. All four full targets remain open.
