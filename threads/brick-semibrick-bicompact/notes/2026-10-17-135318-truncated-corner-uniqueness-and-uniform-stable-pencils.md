# Truncated-corner uniqueness and uniform stable pencils

Date: 2026-10-17T13:53:18+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Theorem and scope

Let k be algebraically closed, of arbitrary characteristic. For a triangular
algebra

    Lambda=[[B,0],[M,R]],
    B=k[y]/y^b,       R=k[t]/t^r,

with arbitrary finite-dimensional bimodule M, finite-size semibrick
uniqueness implies brick-finiteness.

This proves the implication for two truncated-polynomial corners, not for
arbitrary local corners, nontriangular algebras, or arbitrary numbers of
simples. It uses no computation. Its load-bearing inherited dependencies
are the U reductions and stability theorem, the presentation obstruction,
projective-source kernel duality, and Claims 142--144, together with the
constructing-agent reduction below. No independent audit is claimed.

Assume a counterexample of least dimension in this quotient-closed class.
The [faithful-branch reduction](2026-10-17-133129-faithful-branches-and-minimal-truncated-corner-models.md)
puts its input into a centre-k cyclic sum model C=R+B and leaves only

    (r,b)=(3,6),(3,7),(4,8),(5,10).

In each case

    dim C=r+b-1,       ty=f(t)+g(y),
    f in t^2 R,       ord_y g=3.

All four residual families will now be excluded by explicit infinite
common-weight stable semibricks. Their coefficients are unrestricted
subject to being such sum models. These are not four isolated tests.

## 1. The single mixed relation is sufficient

In these cases C has the presentation

    C=k[t,y]/(t^r,y^b,ty-f(t)-g(y)).                       (1)

Indeed reduce a mixed monomial using ty=f(t)+g(y). Give t weight two and
y weight one. Every term from f raises weight; every term from g does not
decrease weight, and a weight-preserving term decreases the t-exponent.
Nonzero monomials have bounded exponents because t^r=y^b=0. Therefore
reduction terminates in the span of 1,t,...,t^(r-1),y,...,y^(b-1).
The quotient in (1) surjects onto C, which already has that dimension,
so it is isomorphic to C.

Consequently a module with corner operators Y,T and arrow map F is
specified exactly by

    Y^b=0,       T^r=0,       T F Y=f(T)F+F g(Y).          (2)

There are no additional bimodule relations being omitted.

## 2. The old module used in every pencil

Let W=C/R, identified as a vector space with rad B, and write

    e_i=y^i,       1<=i<=b-1.

Let S be multiplication by t on W and let J be multiplication by y on
rad B. The preceding reduction proved

    S^r=0,       S J=f(S)+g(J),       S e_1=g(y),
    S(span{e_i,...,e_(b-1)}) subset span{e_(i+2),...,e_(b-1)}.   (3)

In fact its leading shift of length two has a nonzero constant coefficient,
but only the containment and the identities in (3) are needed below.

Put phi(t)=f(t)/t, a polynomial divisible by t. This notation does not mean
inverting the singular operator S.

For each corner-size pair choose s and p_lambda as follows:

| r | b | s | p_lambda(y) | resulting dimensions (u,v) |
|---|---|---|---|---|
| 3 | 6 | 2 | y+lambda y^3 | (8,6) |
| 3 | 7 | 2 | y+lambda y^3 | (9,7) |
| 4 | 8 | 3 | y+lambda y^3 | (11,9) |
| 5 | 10 | 3 | y^2+lambda y^3 | (13,11) |

All parameters lambda in k are allowed. Write p_lambda also for its vector
in W. The key terminal identity is

    f(S) phi(S)^(s-1) p_lambda=0.                         (4)

For the first two rows the polynomial operator is divisible by S^3; for
the third it is divisible by S^4. For the last row it is divisible by S^4,
which raises y-degree by at least eight, while p_lambda starts in degree
two and y^10=0. Thus (4) is characteristic-free.

## 3. Explicit modules

Take the source B-module

    V=B v_0 direct-sum (B/(y^s)) z_0.

Set K_lambda=span_k{v_0,z_0+p_lambda(Y)v_0}. These two vectors project to a
basis of V/YV. As old vector space take

    N=W direct-sum span_k{z_1,...,z_(s-1)}.

Define the surjective arrow F_lambda:V->N by

    F_lambda(v_0)=0,
    F_lambda(Y^i v_0)=e_i             (1<=i<b),
    F_lambda(z_0)=-p_lambda,
    F_lambda(Y^j z_0)=z_j            (1<=j<s).

Its kernel is exactly K_lambda. Define the old operator T_lambda by

    T_lambda|W=S,
    T_lambda z_j=-f(S) phi(S)^(j-1) p_lambda.              (5)

Since f is divisible by t^2, (5) gives T_lambda^r=0. To check the mixed
relation in (2), use (3) on the long source summand. On z_0 it is the
j=1 formula in (5). On the intermediate z_j it follows from

    f(T_lambda)z_j=phi(S) T_lambda z_j=T_lambda z_(j+1).

On the last z_(s-1) it is (4). All terms from g(Y) vanish on the short
source summand since s<=3 and ord g=3. Thus (2) holds on every basis vector.
This gives actual Lambda-modules X_lambda, not merely linear framing data.
Their old restrictions are all isomorphic to W direct-sum k^(s-1): replacing
z_j by z_j+phi(S)^j p_lambda makes T_lambda kill those extra vectors.

## 4. Ordinary Hom spaces

Any morphism X_lambda->X_mu has a B-linear source map alpha satisfying
alpha(K_lambda) subset K_mu. Since the arrows are surjective, alpha also
determines the old map uniquely. Put w_lambda=z_0+p_lambda(Y)v_0 and write

    alpha(v_0)=a v_0+b_0 w_mu,
    alpha(w_lambda)=c v_0+d w_mu.

The relation Y^s z_0=0 imposes the polynomial identity modulo y^b

    c y^s+d y^s p_mu-a y^s p_lambda
        -b_0 y^s p_lambda p_mu=0.                         (6)

For lambda!=mu, the four displayed polynomial factors are independent.
Writing p_lambda=y^a_0+lambda y^c_0, the selected table has c_0!=2a_0,
and the distinct diagnostic degrees are

    s,       s+a_0,       s+c_0,       s+2a_0,

all strictly below b. The difference p_mu-p_lambda isolates the third
monomial, while the product has coefficient one in its diagnostic degree.
Thus (6) forces a=b_0=c=d=0. The source map is zero because v_0,w_lambda
generate V; surjectivity of F_lambda then forces the old map to be zero.

For lambda=mu, the three polynomials y^s,y^s p_lambda,y^s p_lambda^2 are
independent, including in characteristic two. Equation (6) forces
b_0=c=0 and d=a. Hence the ordinary endomorphism ring is k. Therefore

    End(X_lambda)=k,
    Hom(X_lambda,X_mu)=0                 for lambda!=mu.

This argument bounds actual module Hom spaces by source-map constraints;
it does not assume that every kernel-preserving source map commutes with
the constructed old action.

## 5. One common stability weight

Write u=b+s and v=u-2, and take theta=(v,-u). Let a_0 be the initial
exponent of p_lambda, either one or two in the table. Every nonzero line
in K_lambda generates a B-submodule of dimension at least b-a_0:
all lines except k w_lambda have a unit coefficient on the long summand
and generate length b; the remaining line has length
max(s,b-a_0)=b-a_0. In every row

    b-a_0>u/2.

For a nonzero proper submodule (U,L) of X_lambda, put d_0=dim U.
If U intersection K_lambda=0, then dim L>=d_0 and its weight is at most
-2d_0, strictly negative unless U=0, in which case the nonzero old part
has negative weight. If the intersection is a line, then d_0>u/2 and

    theta(U,L)<=-2d_0+u<0.

If the intersection has dimension two, then U contains K_lambda, which
generates V, so U=V and surjectivity forces L=N. That is not a proper
submodule. Thus every X_lambda is theta-stable.

## Conclusion

Each residual algebra has an infinite common-weight stable ordinary
semibrick in the indicated fixed dimension, in every characteristic.
Any two distinct parameters already contradict its two-simple uniqueness
property. Hence the presumed minimal counterexample cannot exist, proving
the theorem for triangular algebras with two truncated-polynomial corners.

The construction also establishes E-infinitude for the residual families,
but the reduction to those families used U, specifically stability of all
mixed bricks. It does not prove E-finite implies brick-finite for every
algebra in the class, and does not settle any unrestricted named conjecture.
The full running goal remains open.
