# Kernel duality and commutant obstructions for local framings

Date: 2026-10-17T11:03:45+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Work over an algebraically closed field k of arbitrary characteristic.
Modules are finite left modules. For a finite-dimensional algebra R and a
nonzero left R-module M, write

    Lambda(R,M)=[[k,0],[M,R]],       l=dim_k M.

A module is a triple (V,N,f), with f:M tensor_k V -> N R-linear. Call it
source-generated when f is epic. The ordinary endomorphism ring is used
throughout. U denotes finite-size semibrick uniqueness.

## 1. Dualizing the kernel

There is an exact contravariant equivalence between the source-generated
categories for Lambda(R,M) and Lambda(R^op,DM). This assertion does not
require R to be local. Its dimension transformation is

    (u,d) |-> (u,lu-d),

where u=dim V and d=dim N.

For X=(V,N,f), put K=ker f. Dualize

    0 -> K -> M tensor V -> N -> 0

to obtain the epic framing

    DM tensor DV -> DK.

Define Phi(X)=(DV,DK,g) using that framing. Applying Phi twice recovers X
under the canonical double-dual identifications.

Here is the ordinary Hom verification. A map X -> Y is uniquely determined
by its source map alpha:V_X -> V_Y; it exists precisely when

    (id_M tensor alpha)(K_X) subset K_Y.

Under the perfect dual pairing, this is equivalent to

    (id_DM tensor Dalpha)(DN_Y) subset DN_X,

which is precisely the condition for a morphism Phi(Y) -> Phi(X).
This proves full faithfulness and the reversal of composition. In a short
exact sequence of source-generated modules, both the source vector spaces
and old modules are exact. The corresponding sequence of kernels is exact
by the snake lemma. Dualizing proves exactness of Phi for the inherited
exact structures. No derived equivalence or change of ambient module side
is being assumed in this construction.

## 2. Consequences when R is local

Now assume R is basic local. Every mixed brick is source-generated: if
coker f is nonzero, a nonzero map from it to the simple socle of N produces
a nonscalar endomorphism of (V,N,f) with zero source component. The only
old-only brick is the ordinary simple S_R.

Thus Phi gives a bijection on all bricks except S_R, reversing all Hom
spaces within its domain. It interchanges the source simple S and the
source projective P=(k,M,id), since their kernels are M and zero. Adding
the old simple on each side gives equality of brick cardinalities. In
particular brick-finiteness is equivalent for the two framing algebras.

It also preserves U. Any semibrick pair other than the ordinary-simple pair
consists of mixed bricks: the old simple maps nontrivially to every mixed
brick, and every mixed brick maps nontrivially to the source simple.
Moreover P cannot occur in such a pair, since Hom(P,X)=V_X for every
source-generated X. Hence Phi takes every nonordinary pair to a
nonordinary pair, and its inverse does the same.

### Stability and E-finiteness

Suppose a mixed brick X other than P is stable for weight theta=(a,b),
in source/old order. Its old socle gives b<0. The reflected weight is

    theta'=(-a-lb,b).                                      (1)

It vanishes on Phi(X). To prove stability, take a proper nonzero submodule
Y' of Phi(X), and let Y'_g be its source-generated submodule with the same
source space (the image of the framing). If its source is zero, its weight
is negative because b<0. Otherwise Y'_g is nonzero and proper; the quotient
Phi(X)/Y'_g is source-generated too. Exactness of Phi identifies Phi(Y'_g)
with a proper nonzero quotient of X. Therefore

    theta'(Y'_g)=-theta(Phi(Y'_g))<0.

Adding old dimensions from Y'_g to Y' can only decrease theta', so Y' also
has negative weight. This proves stability. The transformation (1) is
involutive, as is Phi.

An infinite fixed-dimension stable family has only finitely many possible
exceptions among S_R,S,P. Reflect the others. They remain nonisomorphic,
have a common dimension vector and weight, and are stable. Using the
recorded E-infinitude/stable-family equivalence (brick-conjectures:5),
E-finiteness is equivalent for Lambda(R,M) and Lambda(R^op,DM).
This argument transports actual stable modules, not just numerical fans.

## 3. Every input subquotient inherits the three finiteness properties

Let M'' subset M' subset M. If Lambda(R,M) is brick-finite, E-finite, or
satisfies U, then so does Lambda(R,M'/M'').

Top quotients of the input are algebra quotients, so inherit these
properties. For a submodule M', first reflect to Lambda(R^op,DM). The
surjection DM -> DM' gives an algebra quotient Lambda(R^op,DM'). Reflect
back to Lambda(R,M'), and then take the input quotient by M''. The zero
input gives k times R and is harmless. Quotient descent for E-finiteness
also follows directly by inflating stable families.

In particular, suppose M is uniserial. If any length-four interval M'/M''
has commutative faithful R-action, that action is k[t]/(t^4): it contains
a regular nilpotent, whose commutant is precisely the polynomial algebra.
The length-four stable family from Claim 137 therefore excludes U and
E-finiteness for the original framing.

This supplies an explicit dimension/weight transport. If dim M'=a and
length(M'/M'')=4, start with the standard stable family of dimension (2,4)
and weight (2,-1) in that interval. Reflect at length a, inflate into the
dual length-l input, and reflect back. The resulting ambient family has

    dimension (2, 2(l-a)+4),       weight (l-a+2,-1).        (2)

Consequently EVERY length-four interval of a uniserial input satisfying U
must have noncommutative faithful action, not just the top interval.

## 4. An endomorphism-algebra criterion for an infinite semibrick

Return temporarily to arbitrary finite-dimensional R and nonzero M. Put
C=End_R(M). Suppose dim C>=4 and C contains an element x for which
1,x,x^2 are linearly independent. Then Lambda(R,M) has an infinite semibrick
of dimension (2,l).

Choose y so 1,x,x^2,y are independent, put x_lambda=x+lambda y, and consider

    X_lambda=(k^2,M,(id_M,x_lambda)).

Choose a linear functional ell on C that vanishes on 1,x,y and satisfies
ell(x^2)=1. Set

    Q(lambda,mu)=ell(x_mu x_lambda).

This is a polynomial of degree at most one in each variable, with Q(0,0)=1.
A morphism X_lambda -> X_mu has old component beta satisfying

    beta=a id+b x_mu,       beta x_lambda=c id+d x_mu.      (3)

Applying ell to the second equation gives b Q(lambda,mu)=0. If
Q(lambda,mu)!=0 and lambda!=mu, equation (3) forces all four scalars to
vanish, since 1,x_lambda,x_mu are independent. For lambda=mu and
Q(lambda,lambda)!=0, it instead gives End(X_lambda)=k.

There are only finitely many parameters at which Q(lambda,lambda)=0 or
one of the row/column polynomials Q(lambda,-), Q(-,lambda) vanishes
identically. Remove them. From the remaining infinite set choose parameters
successively, avoiding the finitely many zeros of Q in both directions
against those already chosen. This yields infinitely many pairwise
Hom-orthogonal bricks. The construction works also when k is countable;
no uncountability assumption or generic-pair-to-every-pair inference is used.

This criterion only uses ordinary endomorphisms of M. It does not require
commutativity of C, localness of R, or an essential-surjectivity claim for
another module category.

## 5. For uniserial inputs the family can be made stable

Assume again R basic local and M uniserial of length l. A regular nilpotent
T in rad R identifies

    C=End_R(M) subset k[T]/(T^l).

In particular C is commutative local. If dim C>=4 and (rad C)^2!=0,
choose x in rad C with minimal nonzero T-valuation d. Then 2d<l and
x^2!=0. Choose y in rad C outside span(x,x^2). Every element of rad C
has valuation at least d, so x_lambda has valuation exactly d after
excluding at most one further parameter.

Use the family in Section 4 with these choices. Every remaining X_lambda
is stable for the common integral weight

    (l,-2).

Indeed a source line with nonzero id_M coefficient maps onto all of M.
The other source line maps onto x_lambda M=T^d M, of length l-d>l/2.
Both give strict negative weight for a proper submodule with source
one-dimensional. Old-only submodules have negative weight, and the full
source generates M. This checks every submodule.

Thus U or E-finiteness forces the following alternative:

    dim End_R(M)<=3,  or  (rad End_R(M))^2=0.               (4)

The implication from a nonzero radical square to the chosen x^2!=0 is
valid in every characteristic: in a truncated polynomial algebra the
square of an element of least valuation d has leading degree 2d. There
is no polarization argument or division by two.

## 6. Relation to the existing length-five and row tests

For the recorded length-five family Z_b=E24+bE13, the bottom length-four
interval has commutative action at b=1. Formula (2) gives dimension (2,6),
explaining the earlier special-fibre family structurally. At b=0 its
commutant is k I+k T^2+k T^3+k T^4, with nonzero radical square. Section 5
gives dimension (2,5), explaining the other special fibre. Neither argument
classifies the remaining parameters.

For k[T] plus all strictly upper first-row matrices on k^l, the top
length-four interval is polynomial when l>=5. For k[T] plus all strictly
upper last-column matrices, the bottom length-four interval is polynomial
when l>=5. Thus both framing families are E-infinite already for l>=5,
with stable dimensions (2,4) and (2,2l-4), respectively. This improves the
l>=7 detection threshold of the numerical presentation test for the
first-row family; it does not invalidate that test or its earlier scope.

## Canonical implications

Record kernel duality as a separate reusable mechanism: it applies to
arbitrary local inputs, preserves actual Hom spaces, and transfers all
three properties to every input subquotient. Record the endomorphism-algebra
criterion separately; its general form also applies beyond local inputs.
These are structural exclusions and transport results, not a full proof
of finite-size uniqueness. The infinite families satisfy the expected
conjectural conclusions and are not eligible counterexamples. No QPA
computation or new data file was needed.
