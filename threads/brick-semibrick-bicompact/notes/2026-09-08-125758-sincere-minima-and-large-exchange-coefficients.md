# Sincere labels at dimension minima and arbitrarily large coefficients

Date: 2026-09-08T12:57:58+09:00
Agent: codex
Status: proved/agent

## Two refinements of the dimension descent

At a minimum-dimension non-functorially-finite two-simple bicompact
heart as in Claim 107, if both homogeneous label categories are
functorially finite, both labels are sincere: each has nonzero space
at every ordinary simple vertex of a basic algebra.

The approximation coefficient in that claim has no absolute bound,
even when the cross-Hom space has dimension one and the starting
torsion class is functorially finite. A loop-and-arrow algebra below
realizes every positive coefficient n. Its large coefficient still
gives a strict descent to an extreme heart.

## Minimality forces opposite approximation directions

Write the two simples of the bicompact heart as U,D[-1]. Use the
minimum in the component of covers with functorially finite homogeneous
label categories, as in
[Claim 107's proof](2026-09-08-125118-two-simple-bicompact-dimension-descent.md).
Suppose both Filt(D) and Filt(U) are functorially finite. The two
approximations are

    f:U -> W_D,       g:W_U -> D,

with W_D in Filt(D) and W_U in Filt(U). Let d=dim D and u=dim U.
Claim 107 gives

    dim W_D>=2u,       dim W_U>=2d.

Each approximation is monic or epic because its cone, up to shift,
is the other simple of an intermediate heart. The first inequality
forces f to be monic, and the second forces g to be epic. Thus

    supp U is contained in supp D,
    supp D is contained in supp U.

Here extensions of copies of a module have exactly its support.
The two supports are therefore equal.

If a vertex j were outside this common support, its ordinary simple
S_j would satisfy Hom(D,S_j)=0=Hom(S_j,U). But bicompactness and the
singleton canonical boundaries give

    D^perp=F(U),       {}^perp U=T(D).

This would place the nonzero S_j in both halves of a torsion pair,
a contradiction. Therefore the common support is all vertices.
This proves sincerity. It does not prove either label faithful.

## A family with coefficient n and cross-Hom dimension one

Fix n>=1. Let A_n have a loop x at vertex 1, an arrow a:1 -> 2,
and relation x^n=0. Use left representations and composition-of-maps
products. A basis consists of x^i for 0<=i<n (with x^0=e_1), e_2,
and a x^i for 0<=i<n. Hence dim A_n=2n+1.

Let D=S_1. Its homogeneous category consists of all modules supported
on vertex 1 and is equivalent to mod R_n for R_n=k[x]/(x^n).
Write T=Filt(D). This is a functorially finite torsion class: it is
the additive closure of the n indecomposable R_n-modules, viewed as
A_n-modules. Its only nonzero torsion subclass is itself, because
every nonzero object has quotient D and every object is D-filtered.

Let U be the injective hull I_2 of S_2. Explicitly, U_1 has basis
v_0,...,v_(n-1), U_2=k, and

    x v_i=v_(i-1) for i>=1,       x v_0=0,
    a v_0=1,                    a v_i=0 for i>=1.

The basis of paths ending at vertex 2 identifies this representation
with I_2. End_A(U)=k: an endomorphism at vertex 1 is a polynomial in
the single Jordan block x, and compatibility with a forces all its
nonconstant coefficients to vanish. The vertex-2 scalar is then the
same constant. Also Ext^1_A(U,U)=0 because U is injective.

For an arbitrary module X, Hom(D,X)=ker(x_X) intersect ker(a_X).
Thus X belongs to F=T^perp exactly when its socle has no S_1
summand. Its injective hull is then a sum of copies of U. It follows
that F=Sub U=F(U). Hence D and U are the singleton canonical lower
and upper semibricks of this bicompact pair.

A map U -> D is determined by the image of the top of its cyclic
R_n-module at vertex 1, so dim Hom_A(U,D)=1. The minimal left
Filt(D)-approximation is

    q:U -> W,

where W_1=U_1 as an R_n-module, W_2=0, and q is the identity at
vertex 1 and zero at vertex 2. Every map to a module supported on
vertex 1 factors uniquely through q. Thus q is the required minimal
approximation. Its target is the indecomposable projective R_n-module
and has D-filtration length n. The coefficient is therefore exactly n.

The map q is epic with kernel S_2. The corresponding lower cover
is 0. In the notation of Claim 107, s=1, l=n+1, and the dimension
change is

    n+2 -> 1+|(n+1)-n|=2.

For n>=2, dim Ext^1_A(D,D)=1, and its reduced one-dimensional
representation variety is a point. Thus the crossed label is open
with only one self-extension direction, yet its coefficient is
arbitrarily large. The bound a<=r p_D from Claim 107 is attained:
r=1 and p_D=n.

## Canonical implications

A two-simple counterexample with both homogeneous categories finite
can be sought at a minimum where both labels are sincere and both
approximation inequalities are non-decreasing. Large coefficients
alone are insufficient: the explicit functorially finite pairs above
have arbitrarily large coefficients and descend immediately.

The useful quantity is the dimension-weighted inequality a s<2l,
not an unweighted upper bound on a. No uniform control of that ratio
or its behavior under mutation has been established for general
bicompact pairs. No computation or data files were used.
