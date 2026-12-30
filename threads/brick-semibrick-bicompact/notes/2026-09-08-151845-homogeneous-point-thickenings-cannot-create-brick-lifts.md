# Homogeneous point thickenings cannot create brick lifts

Date: 2026-09-08T15:18:45+09:00
Agent: codex
Status: proved/agent, using Eriksen's identified uniserial classification

## Strengthening the interval exclusion

Use A, C, E and the nonperiodic correspondence rho from Claim 110.
Suppose the underlying C-module of an A-brick is a finite direct sum

    R=direct-sum_p R_p,       R_p in Filt_C(Z_p).

Then every R_p is semisimple. Thus the brick is one of Claim 110's
intervals I(p,n), and its A-orbit is not open. None can be a
canonical bicompact label. The hypothesis permits arbitrary lengths
and multiplicities of homogeneous point thickenings before the
brick condition is imposed.

This does not cover C-extensions between distinct point modules.
The calculation below identifies their precise direction:

    dim Ext^1_C(Z_p,Z_q)=1  if q=p or q=rho^(-3)p,
                            0  otherwise.

For A, an additional first-extension direction occurs at q=rho^(-1)p.
All three listed points are distinct by nonperiodicity.

## A resolution of a point module

Let S_1 be the three-dimensional generator space of the Sklyanin
algebra, and choose a basis u,v of the two-dimensional subspace
L_p of linear forms vanishing at p. The projective cover of Z_p
over C has kernel generated at vertex 2 by u,v. To check generation
at vertex 3, quotient S_2 by S_1 L_p. The three Sklyanin relations
become the rank-two matrix R_(a,b)(p) on the remaining second-stage
generator space. The quotient therefore has dimension one. Hence
S_1 L_p has dimension five, exactly the vertex-3 kernel of the
projective cover.

There is one syzygy between u,v, giving the minimal resolution

    0 -> P_3 --(l_1,l_2)--> P_2^2 --(u,v)--> P_1 -> Z_p -> 0.

We identify the common zero of l_1,l_2. Write r_1,r_2,r_3 for the
three quadratic Sklyanin relations and put r_lambda=sum_j lambda_j r_j.
As a matrix of coefficients with the left generator indexing rows
and the right generator indexing columns, r_lambda is R_(a,b)(lambda).
The condition r_lambda in S_1 tensor L_p is right contraction
against p equal to zero. Equivalently,

    R_(a,b)(lambda) p=0,

so lambda=rho^(-1)p. The tensor r_lambda can be written uniquely
as l_1 tensor u+l_2 tensor v. Its matrix has rank two; consequently
l_1,l_2 are independent and their span is its column space. Their
common projective zero is the left kernel of that matrix, namely

    rho^(-1)(lambda)=rho^(-2)p.

Here we used R_(a,b)(lambda)^transpose=R_(b,a)(lambda) and the
inverse-correspondence calculation in Claim 110.

Applying Hom_C(-,Z_q) to the resolution gives

    k --(u(q),v(q))--> k^2 --(l_1(rho q),l_2(rho q))--> k.

The first differential vanishes exactly at q=p. The second vanishes
exactly at q=rho^(-3)p. Otherwise each has rank one. Since these
two points are distinct, this proves the stated Ext^1 formula and
also gives

    dim Ext^2_C(Z_p,Z_q)=1 if q=rho^(-3)p, and zero otherwise.

## The additional A-extension direction

In an extension 0 -> Z_q -> X -> Z_p -> 0, choose splittings of
the three vertex spaces. Since the e-arrows of the two end terms
are zero, the new e-blocks are arbitrary scalars E_1,E_2 subject to

    (rho q)_j E_1=p_j E_2       for j=x,y,z.

These equations are independent of the C-extension equations.
Changing the vertex splittings changes no e-block, again because
the e-arrows on the end terms are zero. Therefore

    Ext^1_A(Z_p,Z_q)
        = Ext^1_C(Z_p,Z_q) direct-sum L_(p,q),

where L_(p,q) has dimension one at q=rho^(-1)p and is zero
elsewhere. Thus the A-point extension directions are the self-loop
and the two steps rho^(-1) and rho^(-3). This is a first-extension
calculation; no presentation of the full point-filtered category
by this quiver alone is asserted.

## Homogeneous objects are jets of the smooth point curve

Fix p. The one-simple length category Filt_C(Z_p) has self-Ext^1
dimension one. Eriksen's uniseriality criterion and classification
give at most one indecomposable of each length, and every
indecomposable is uniserial. The identified source is *Iterated
Extensions and Uniserial Length Categories*, arXiv:1804.03405v2,
`source/main.tex`, lines 484--493 and 753--784, with uniqueness
at 570--586; these are the same hypotheses audited in the evidence
for Claim 102.

Every length occurs through jets of the smooth curve E. Choose
a formal parameter t at p and homogeneous representatives of the
formal points p(t),rho(p(t)). Substituting a nilpotent operator T
for t in the point-module matrices defines a C-module J_p(T),
filtered by Z_p. Formal power series are evaluated by their finite
truncations, so these are ordinary finite-dimensional modules.

To check fullness, choose a linear form nonzero at p and rho(p)
and normalize its first- and second-stage maps to the identity.
Every morphism then has the same matrix at the three vertices.
The remaining first-stage maps are the affine coordinate functions
of p(t). At least one has a nonzero derivative, because E is smooth
and embedded in P^2. Its value minus its constant term is itself
a formal parameter. A matrix intertwines that coordinate function
of two nilpotent operators if and only if it intertwines the
operators themselves, by formal inversion. Conversely, an
intertwiner of T commutes with all the first- and second-stage
coordinate functions. Hence

    Hom_C(J_p(T),J_p(T')) = Hom_(k[t])(T,T').

A single nilpotent Jordan block of size n therefore gives an
indecomposable of length n. Eriksen's uniqueness exhausts all
indecomposables and hence all homogeneous objects. We may identify
Filt_C(Z_p) with finite-dimensional nilpotent k[t]-modules in this
way. For distinct p,q, all Hom spaces between the two homogeneous
categories vanish, by induction from Hom_C(Z_p,Z_q)=0.

## An endomorphism preserved by every e-lift

Now take R=direct-sum_p J_p(T_p) with finite support. Choose a
single linear form nonzero at every point in this support and its
rho-image. Normalize both its stage maps to the identity as above.
Every e-block then has E_1=E_2=F.

The commutation equations for a block from p to r say that F
intertwines the affine coordinate functions of p(T_p) with those
of rho(r(T_r)). If p!=rho(r), at least one pair of their scalar
constant terms differs. Intertwining two operators with these
distinct sole eigenvalues forces F=0.

Within each rho-orbit choose formal parameters compatibly: start
at one point and transport by powers of rho. There are no cycles,
so this causes no consistency condition. For p=rho(r) we then
have rho(r(t))=p(t). The same formal-inversion argument used for
fullness gives

    T_r F=F T_p.

At each vertex, let H be the block-diagonal operator with blocks
T_p. It commutes with all C-arrows by construction, and the last
equation shows that it also commutes with both e-arrows. Thus H
is a nilpotent A-endomorphism of every lift of R.

For a brick lift, End_A is k, so H must be zero. Every T_p is
therefore zero, and each R_p is semisimple. Claim 110's interval
classification and non-open-orbit conclusion now apply. In
particular an e-lift cannot remove the nilpotent endomorphism of
a genuinely thickened homogeneous point summand.

## Scope of the remaining case

The strengthened exclusion covers direct sums of all homogeneous
point categories, not merely direct sums of their simples. What
remains among point-filtered C-modules is nonsplit structure
between distinct points, in the direction q=rho^(-3)p. The
argument has not constructed a compatible nilpotent endomorphism
across those mixed C-extensions, and their relations cannot be
inferred from the first-extension quiver alone.

This is a stronger exclusion for the Sklyanin Asai hunt, not a
resolution of any full campaign conjecture. No algebra computation
or data files were used.
