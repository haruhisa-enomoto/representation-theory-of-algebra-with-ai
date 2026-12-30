# A length-four local-action dichotomy

Date: 2026-10-17T09:23:30+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Result and campaign scope

Let k be algebraically closed, of arbitrary characteristic, R a basic
finite-dimensional local k-algebra, and M a uniserial left R-module of
length four. Let

    Lambda = [[k,0],[M,R]],       Rbar = R/ann_R M.

There is an exact dichotomy:

- If Rbar is commutative, Lambda has the known infinite stable semibrick
  of source/old dimension (2,4).
- If Rbar is noncommutative, Lambda has at most eight bricks; every brick
  has total dimension at most seven, and every mixed brick has simple socle.

In particular finite-size semibrick uniqueness holds for every triangular
one-point extension of a basic local algebra by a module of dimension at
most four. The local algebra itself can have arbitrarily large dimension
and can be wild. This is a partial class, not a resolution of any of the
four full targets.

We use the Hom-faithful restriction in
[Claim 137](../CLAIMS.md#137-uniserial-local-framings-admit-hom-faithful-polynomial-restriction),
proved in the [preceding note](2026-10-17-091318-uniserial-local-framings-and-polynomial-restriction.md).
All modules here are finite left modules. Endomorphisms are ordinary.

## 1. The minimal noncommutative action in length four

Choose a regular nilpotent element T in the image Rbar acting on M, as in
the preceding note. Choose a basis e1,...,e4 such that

    T=E12+E23+E34,       m=e4.

The radical flag of M is its unique submodule flag, so every element of
Rbar is upper triangular with constant diagonal. The subalgebra k[T]
is contained in Rbar. Put

    Z=E13,              R_* = k[I,T,Z].

Then R_* has basis I,T,T^2,T^3,Z and presentation

    T^4=0,  Z^2=0,  TZ=0,  ZT=T^3.                         (1)

The relations span an algebra of dimension at most five, and the five
listed natural matrices are independent, proving the presentation.
The natural module M is R_*/R_*Z, with generator m, and has length four.

If Rbar is not k[T], then it contains Z. Indeed, after subtracting a
scalar matrix take a nonpolynomial element

    r=aE12+bE23+cE34+dE13+eE24+fE14.

If a!=b, the element rT-bT^2-dT^3 is (a-b)E13. If a=b but b!=c,
Tr-cT^2-eT^3 is (b-c)E13. If a=b=c, subtract aT; nonpolynomiality
then says d!=e, and r-aT-eT^2-fT^3 is (d-e)E13. These alternatives
work in every characteristic. Thus

    Rbar=k[T]  or  R_* subset Rbar.                           (2)

The first alternative is exactly commutativity: the centralizer of a
regular nilpotent matrix is k[T].

Set Lambda_*=[[k,0],[M,R_*]]. It has dimension ten. As in Claim 137,
restriction of source-generated modules to the polynomial-framing algebra
is Hom-full. Consequently restriction from Lambda to Lambda_* preserves
bricks and distinguishes their isomorphism classes in the second case of
(2). Old-only and source-only bricks remain the two ordinary simples.
It suffices to classify Lambda_*-bricks.

## 2. Source-generated models and a Jordan-type bound

A mixed brick is source-generated. Its source map is injective at the
chosen generator m, so identify the source with a subspace W of its old
module N. The operators on N satisfy (1), and

    k[T]W=N,                ZW=0.                            (3)

Conversely these data give a source-generated module: Z kills each source
vector, exactly the condition for a map R_*/R_*Z -> N. Its endomorphism
ring is

    {h in End_(k[T])(N) : hW subset W},                       (4)

by Hom-faithful restriction. In particular a nonzero square-zero map
in (4) disproves brickness.

Write C_j=k[T]/(T^j), and let

    N = C_4^m direct-sum C_1^a direct-sum C_2^b direct-sum C_3^c,
    v=dim N,       u=dim W,       D=dim End_(k[T])(N).

The linear map End_(k[T])(N) -> Hom_k(W,N/W) has kernel (4). Hence a
brick satisfies D-u(v-u)<=1 and therefore 4D-v^2<=4. The identity
Hom(C_i,C_j)=k^min(i,j) in dimension gives

    4D-v^2 = 3a^2+4b^2+3c^2+4ab+2ac+4bc.                    (5)

All terms involving m cancel. For nonnegative integral a,b,c, (5) is at
most four only when at most one of a,b,c is nonzero and it equals one.
Thus the old module is either C_4^m or C_4^m direct-sum C_j for one
j in {1,2,3}. This is an unrestricted argument, not a finite search.

## 3. The extra action kills excess source multiplicity

First suppose N=C_4^m. Choose generators v1,...,vm in W whose images
form a basis of N/TN. They give a C_4-basis. Put L=W intersect TN, so
W=span(v_i) direct-sum L. By Z v_i=0 and ZT=T^3, any element of L
has zero coefficient at each T v_i. Thus L subset T^2 N.

If L!=0, send the v_i arbitrarily into L, not all to zero, and extend
T-linearly. The resulting h kills L, preserves W, and has h^2=0. This
contradicts brickness. Hence L=0. All constant matrices on the v_i now
preserve W, so m=1. This gives the source-one brick with old module C_4.

Now suppose N=C_4^m direct-sum C_j, m>=1 and 1<=j<=3. Choose v1,...,vm
in W projecting to a basis of the length-four part of the top. They
generate a free direct summand F=C_4^m: their projection matrix onto any
original C_4^m summand has invertible constant coefficient and is invertible
over C_4, so their span is the graph of a map to the shorter summand.
Choose a complementary C_j generator z. A further source vector can,
after subtracting constant combinations of the v_i and absorbing a unit
polynomial in z, be written

    w=z+T a+T^2 b+T^3 c,

where a,b,c are constant linear combinations of the v_i. Then

    W=span(v1,...,vm,w) direct-sum L,       L=W intersect TN.

For ell in L write its F-component as T a_ell+T^2 b_ell+T^3 c_ell
and its shorter component as Tq(T)z. The identity ZT=T^3 and j<=3 give

    0=Z ell=T^3 a_ell,

so a_ell=0. Therefore

    L subset T^2 F + T(C_j),              T^2 L=0.            (6)

If L!=0, choose vectors ell_i in L, not all zero. Write a=sum a_i v_i
and define a T-linear endomorphism by

    h(v_i)=ell_i,             h(z)=-T sum_i a_i ell_i.

It is well-defined on C_j because T^2 L=0. It kills T^2 F and T(C_j),
hence kills L. Direct substitution gives h(w)=0. Thus it preserves W,
is nonzero, and squares to zero, again impossible. We conclude L=0 and
u=m+1. In this Jordan type

    D=4m^2+2mj+j,         v=4m+j,
    D-u(v-u)=m^2+(j-2)m+1.

The brick inequality now forces m(m+j-2)<=0. With m>=1 and j>=1,
the only possibility is m=j=1. Hence the only additional old Jordan type
is C_4 direct-sum C_1, with source dimension two.

## 4. The remaining mixed Jordan type has one brick

Let N=C_4 v direct-sum k z. The preceding choice of source basis gives

    W=span(v,w),       w=z+aTv+bT^2v+cT^3v.

If a=0, the T-linear map h(v)=w, h(z)=0 preserves W and squares to zero,
since T^2 w=0. This is not a brick.

If a!=0, replace v by v'=v+(b/a^2)w. The vector z'=w-aTv' is killed
by T. Since v',z' have independent top images and v' has length four,
they give another decomposition C_4 direct-sum C_1. Dividing z' and w
by a puts the source plane into the normal form

    W=span(v,z+Tv).                                         (7)

For (7), a T-linear endomorphism preserving W must send
v to alpha v+beta(z+Tv). Its value on z lies in span(T^3v,z).
Applying it to z+Tv and comparing coefficients forces beta=0, the
T^3v coefficient to vanish, and the z coefficient to equal alpha.
Thus (4) consists exactly of scalars.

The compatible Z is uniquely determined by (3):

    Zv=0,   ZTv=T^3v,   ZT^2v=ZT^3v=0,   Zz=-T^3v.           (8)

These operators satisfy (1), including in characteristic two, so (7)--(8)
really define a brick. Its dimension vector is (2,5). Its old R_*-socle
is k T^3v: ker T is span(T^3v,z), and (8) excludes z from ker Z.
There is no source socle because the source map is injective.

## 5. Complete count and transport

When the old module has no length-four block, (5) leaves a single C_j,
j<=3. The short polynomial-framing classification used in Claim 137
applies. All those models extend: on M/k e1 the extra operator Z is
zero, so one obtains each source-one quotient C_j and the source plane
span(1,T) in C_3.

Together with the preceding sections, the complete Lambda_* list is:

- the two ordinary simples;
- the four source-one quotients, of dimensions (1,j), 1<=j<=4;
- the polynomial plane brick of dimension (2,3);
- the brick (7)--(8), of dimension (2,5).

There are exactly eight. All mixed bricks have simple socle. The largest
total dimension is seven. No first brick BT theorem is needed to deduce
finiteness: the list is complete.

If Rbar is noncommutative, (2) and Hom-faithful restriction inject its
mixed bricks into this list. Their source maps remain injective, and their
old socles under Rbar are nonzero subspaces of the simple R_*-socles.
They therefore still have simple socle. Some of the eight models may
not extend to Rbar; surjectivity of the injection is not asserted.

If Rbar is commutative, it is C_4, M is its regular module, and Lambda
has the polynomial-framing algebra as a quotient. The infinite stable
semibrick with source plane span(1,T+lambda T^3), old module C_4, and
common weight (2,-1) is the existing construction in the
[local-Nakayama note](../../brick-conjectures/notes/2026-09-11-084421-local-nakayama-one-point-extensions.md).
Inflation preserves its Hom spaces, submodules, dimension vectors, and
stability, proving the first half of the dichotomy.

Finally suppose dim M<=4 without a uniseriality assumption. If M=0,
Lambda=k times R and its only bricks are the two simples. If M is nonzero
and not uniserial, the projective-brick Grassmannian argument gives an
infinite semibrick, as recorded in Section 3 of the preceding note. If M
is uniserial, lengths at most three are brick-finite by Claim 137, and
length four is covered here. Thus every brick-infinite algebra in this
whole class has an infinite semibrick; in particular it cannot satisfy
finite-size uniqueness.

## Canonical implications and next boundary

Extend Claim 137 with the noncommutative length-four bound and this exact
local one-point consequence. Keep the eight-model calculation in this note,
not as another catalog census. All full targets remain open.

The new mechanism is stronger than a finite screen: an extra local operator
constructs a nonzero square-zero endomorphism whenever source multiplicity
exceeds the old top multiplicity. Longer inputs have additional Jordan types
and need not admit the same annihilating operator. Nor has this triangular
model been made available for every minimal counterexample. The next useful
question is whether semibrick uniqueness forces enough such operators or
forces a bounded multiplicity by another method. Simply checking more
individual two-point presentations would not establish that bridge.
