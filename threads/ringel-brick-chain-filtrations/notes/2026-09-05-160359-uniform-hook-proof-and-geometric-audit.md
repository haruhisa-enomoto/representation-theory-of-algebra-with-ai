# A uniform hook-length proof and the geometric filtration count

Date: 2026-09-05T16:03:59+09:00
Agent: Codex (GPT-6)
Status: proved/agent; not owner-checked

This note replaces the hive argument for quadratic-exponential growth with
the same hook-length inequality used for the length-244 example. It also
checks the geometric assertions by an incidence-variety argument and fixes
the Schur-function conventions. This is a second derivation by the same
agent, not a separate-reviewer certification.

Throughout, the field is C. Representations have column-vector arrow maps;
with traversal-order multiplication of paths these are right modules.
Write f(M) for the number of actual brick chain filtrations of M. A brick
chain filtration has nonzero homogeneous factors of types B_1,...,B_t,
with Hom(B_i,B_j)=0 for i<j. In the filtrations counted below every factor
is itself a brick.

## 1. The uniform lower bound

Let Q_q have q>=3 parallel arrows 1->2. For a,b>=1 set

```text
beta=(a,a),  gamma=((q-1)b,b),  alpha=beta+gamma.
```

Let P_(a,b) be the partitions contained in the rectangle b^a. If c denotes
a Littlewood--Richardson coefficient, allowing any number of inputs, put

```text
K(q,a,b) = sum_{nu,lambda_1,...,lambda_(q-1) in P_(a,b)}
          c(lambda_1,...,lambda_(q-1);nu)^2.
```

Sections 3--4 verify that a nonempty Zariski-open set of representations
of dimension alpha consists of bricks with exactly K(q,a,b) two-step
brick chain filtrations whose first term has dimension beta. This is an
exact count for that first-term dimension, not for all filtrations.

For any nu in P_(a,b), put D=|nu| and let H(nu) be its hook product. Then

```text
(1)   K(q,a,b) >= (q-1)^D D! / H(nu)^2.
```

Here is the complete dimension argument. Write k=q-1 and let f^lambda
denote the dimension of the complex Specht module indexed by lambda.
For every weak composition D=d_1+...+d_k, restriction to the Young
subgroup S_(d_1) times ... times S_(d_k) gives

```text
f^nu = sum_{lambda_i partitions of d_i}
       c(lambda_1,...,lambda_k;nu) product_i f^(lambda_i).
```

Cauchy--Schwarz and the regular-representation identity
`sum_{lambda partitions of d}(f^lambda)^2=d!` imply

```text
sum_{lambda_i partitions of d_i} c(lambda_1,...,lambda_k;nu)^2
    >= (f^nu)^2 / product_i d_i!.
```

Every input of a nonzero coefficient is contained in nu: this follows
from the two-factor Littlewood--Richardson rule and iteration, using
commutativity to place any specified input first. Thus the rectangle
restriction discards no nonzero term. Summing over the weak compositions
uses `sum D!/product_i d_i! = k^D`. Finally, the hook-length formula
`f^nu=D!/H(nu)` gives (1).

The classical dimension identities and a related unrestricted sum-of-squares
bound are in Pak--Panova--Yeliussizov, *On the largest Kronecker and
Littlewood--Richardson coefficients*,
[arXiv:1804.04693v2](https://arxiv.org/abs/1804.04693v2), local source
`references/items/arxiv/1804.04693v2/source/arxiv-source.tex`,
lines 681--688, 716--718, and 1165--1217. We do not claim these identities
or the use of dimension estimates for Littlewood--Richardson coefficients
as new. Formula (1) applies them to the specified quiver count.

## 2. Staircases give quadratic-exponential growth

Take q=3 and a=b=n, and use the staircase
`delta_n=(n,n-1,...,1)`. Its size and hook product are

```text
D_n=n(n+1)/2,
H_n=product_{j=0}^{n-1}(2j+1)^(n-j).
```

Indeed, a cell (i,j) has hook length `2(n-i-j+1)+1`, where rows and
columns start at 1. The hook length 2r+1 occurs n-r times. Consequently,

```text
(2)   K(3,n,n) >= L_n := 2^D_n D_n! / H_n^2.
```

All logarithms in this section are natural. We have the sharper estimate

```text
(3)   log L_n = (1-log 2)n^2 + O(n).
```

An exact recurrence makes the asymptotic elementary. Put D_0=0 and
H_0=L_0=1. Since `H_n/H_(n-1)=(2n-1)!!`,

```text
L_n/L_(n-1) = 2^n product_{j=1}^n(D_(n-1)+j) / ((2n-1)!!)^2.
```

For n>=2 every factor in the product is `(n^2/2)(1+O(1/n))`, uniformly
in j. Therefore its logarithm is `n(2 log n-log 2)+O(1)`. Stirling's
formula applied to `(2n-1)!!=(2n)!/(2^n n!)` gives

```text
log((2n-1)!!) = n log n + n log 2 - n + O(1).
```

Subtracting yields
`log(L_n/L_(n-1))=2(1-log 2)n+O(1)`. Summing proves (3).

It follows that general bricks M_n of dimension (3n,2n), hence composition
length m=5n, satisfy, for an absolute constant C,

```text
log f(M_n) >= ((1-log 2)/25)m^2 - C m.
```

Since `1-log 2>0`, these counts exceed m! for all sufficiently large n.
Together with claim 39, `f(M)<=2^(m^2)` over algebraically closed fields,
this establishes the quadratic order of the exponent in uniform bounds.
In particular, no bound `2^o(m^2)` can hold, even on bricks over the fixed
three-arrow Kronecker algebra. No optimal leading constant is claimed.

The same inequality (1) retains the existing length-244 witness: q=5,
a=47, b=30 and `nu=(30^24,29,28,...,7)`, of size 1134. Its exact
certificate gives

```text
4^1134 * 1134! > 16 * 244! * H(nu)^2.
```

Thus one argument proves both the asymptotic theorem and the smaller
counterexample. Hives are no longer needed for either. The existing
[integer and Sage/QPA certificates](../../../results/paper-conjecture-resolutions/smaller-kronecker-counterexamples.md)
remain the evidence for the finite examples; no new module search or
claim of minimality is made here.

There is a useful comparison with Ringel's other invariant: each M_n is a
brick, so its minimal brick chain filtration length is 1. The number of
filtrations can therefore have this growth even at the minimum possible
brick chain complexity.

## 3. The common open set of actual brick filtrations

The following argument verifies dominance and reducedness without using
positivity of the counting formula. This avoids a possible circular
justification of the generic count.

First produce Hom-orthogonal bricks U,V of dimensions beta,gamma. Let
U have maps `I_a,D_a,E_a,0,...,0`, where D_a is diagonal with distinct
entries and E_a has every entry 1. Let V have first q-1 maps the
coordinate projections from `(C^b)^(q-1)` to C^b and final map

```text
[D_b+t I_b, E_b, 0,...,0].
```

Endomorphisms of U commute with D_a and E_a, hence are scalar.
For V the projection maps force the source endomorphism to be diagonal
by blocks, with every diagonal block equal to its target endomorphism.
The last arrow forces that target endomorphism to commute with D_b and
E_b. Thus V is also a brick.

For a map V->U, write Y for its target component and X for its source
component. The first arrow gives `X=[Y,0,...,0]`; the second arrow's
second block forces Y=0. Thus Hom(V,U)=0. For a map U->V the first q-1
arrows determine the source blocks from the target component Y. The
last arrow becomes `tY+L(Y)=0`, with L independent of t on the
ab-dimensional vector space of Y's. Its determinant is a monic polynomial
in t of degree ab. Choose t outside its finite root set. Then
Hom(U,V)=0 as well.

Let R=Rep(Q_q,alpha) and
`G=Gr(a,a+(q-1)b) times Gr(a,a+b)`. On G let S_1,S_2 be the tautological
subbundles and Q_2 the quotient bundle at vertex 2. The bundle

```text
E=(S_1^* tensor Q_2)^(direct sum q)
```

has rank qab=dim G. Restricting arrow maps induces a surjective vector
bundle map `R tensor O_G -> E`. Its kernel is the universal incidence
variety Z of subrepresentations. Thus Z is smooth and irreducible,
`dim Z=dim R`, and its projection p:Z->R is proper.

For a subrepresentation W of M, an infinitesimal deformation in the
ordinary Grassmannians is a collection of graphs of maps
`phi_i:W_i->M_i/W_i`. Linearizing arrow invariance gives exactly the
equations saying that phi is a representation homomorphism. Hence

```text
ker(dp at (M,W)) = T_W Gr_beta(M) = Hom(W,M/W).
```

At `(U direct-sum V,U)` this kernel vanishes. Since Z and R are smooth
of the same dimension, dp is an isomorphism there, so p is etale at that
point and is dominant. Its critical locus is a proper closed subset of Z.
Its image in R is closed, by properness, and has dimension strictly less
than dim R. Outside that image, all fibers are zero-dimensional and
reduced. More precisely, p there is proper and etale, hence finite etale.
It is surjective because a proper dominant p has image all of R.

Let F be the locus in Z where the tautological subrepresentation or its
quotient has endomorphism dimension greater than 1. Upper semicontinuity
of endomorphism dimension makes F closed; the same split point proves
it is proper. Again `dim p(F)<dim R` and p(F) is closed. Its complement
therefore ensures that **every** counted subrepresentation and quotient
is a brick on one common nonempty open set.

Finally, the ambient brick locus is nonempty. The hereditary Euler formula
and Hom(V,U)=0 give

```text
dim Ext^1(V,U) = -<gamma,beta> = q(q-2)ab > 0.
```

Take a nonsplit extension `0->U->M->V->0`. Hom(U,V)=0 forces all
endomorphisms of M to preserve U. The induced map
`End(M)->End(U) times End(V)` is injective, since its kernel is Hom(V,U).
Its image consists of scalar pairs compatible with the nonzero extension
class, so the two scalars agree. Thus End(M)=C. The ambient brick locus
is open, and intersects the preceding open sets because R is irreducible.

On that intersection every point of Gr_beta(M) gives bricks W,M/W with
Hom(W,M/W)=0, hence a two-step brick chain filtration. Conversely, a
two-step filtration with the specified first-term dimension is such a
point. If W and W' were isomorphic submodules, an isomorphism W->W'
followed by `W'->M->M/W` would be zero, implying W' is contained in W.
Their equal dimensions then give W'=W. Thus distinct points give distinct
first brick isomorphism classes, in particular distinct filtration types.

**Attribution.** The incidence variety and tangent-space statements are
standard quiver geometry. More specifically, DSW already prove the common
open-set assertion for arbitrary invariant nonempty open loci of submodules
and quotients, not just brick loci. The checked source is
`references/items/arxiv/math-0507393v2/source/arxiv-source.tex`,
lines 973--1045; lines 940--972 prove the needed Hom-vanishing and a
semi-invariant basis result. Accordingly, this section is a verification
and specialization, not a claim to a new general geometric lemma.

## 4. The count and the complement convention

On the common open set, Gr_beta(M) is the reduced zero scheme of the
section of E defined by M. Its number of points is the top Chern number
`integral_G c_(qab)(E)`. Let x_1,...,x_a be the Chern roots of S_1^*
and y_1,...,y_b those of Q_2. The dual Cauchy identity gives

```text
product_{i,j}(x_i+y_j)
  = sum_{lambda in P_(a,b)} s_lambda(x) s_(bar(lambda)')(y),
bar(lambda)=(b-lambda_a,...,b-lambda_1).
```

Here a prime means transposition. In the Chow ring at vertex 2,
`s_(mu')(Q_2)=s_mu(S_2^*)`, because `c(S_2)c(Q_2)=1`.
Consequently, in the Schubert bases `sigma_lambda=s_lambda(S_i^*)`,
the contribution of one arrow is
`sum_lambda sigma_lambda^(1) sigma_bar(lambda)^(2)`.
This explains the untransposed complement in the DSW formula; using
quotient-bundle Chern roots without this identity would transpose the
wrong partition.

Taking the q-th power and integrating over both Grassmannians yields

```text
N = sum_{lambda_1,...,lambda_q in P_(a,b)}
    c(lambda_1,...,lambda_q;((q-1)b)^a)
    c(bar(lambda_1),...,bar(lambda_q);b^a).
```

For polynomial GL_a representations, rectangle duality says
`V_bar(lambda)=det^b tensor V_lambda^*`. Complete reducibility and this
identity show that the two displayed coefficients agree. Complementing
all q indices therefore rewrites N as
`sum c(mu_1,...,mu_q;b^a)^2`. Tensor-Hom adjunction gives

```text
c(mu_1,...,mu_q;b^a)
  = c(mu_1,...,mu_(q-1);bar(mu_q)).
```

Since complementation permutes P_(a,b), this is exactly K(q,a,b).
This also checks the count independently of the semi-invariant approach.
The preceding small Sage checks compare this Chern-root calculation and
the Schur-square sum for unequal rectangle sizes as well as equal sizes.

The general intersection formula is due to Crawley-Boevey and is reproduced
and expressed through Schur functors by Derksen--Schofield--Weyman,
*On the number of subrepresentations of a general quiver representation*,
[arXiv:math/0507393v2](https://arxiv.org/abs/math/0507393v2),
J. London Math. Soc. 76 (2007), 135--147. Exact local source locators:
lines 324--355 for the incidence variety, 384--443 for the formula and
generic reducedness. Their general count, not a new correspondence between
arbitrary Kronecker modules and tableaux, is the literature input here.

## Canonical implications

Replace the weaker hive-specific growth statement in claim 56 by (2)--(3),
retaining the rectangular theorem and its existing exact certificates.
The geometric audit found no gap in the counterexample. Record the stronger
attribution to DSW for the common open set. The proofs remain proved/agent;
minimality of the length-244 example remains open.
