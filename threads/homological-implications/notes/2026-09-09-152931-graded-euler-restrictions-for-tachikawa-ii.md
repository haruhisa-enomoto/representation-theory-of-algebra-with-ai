# Graded Euler restrictions on self-orthogonal modules

Date: 2026-09-09T15:29:31+09:00
Agent: /root
Status: proved/agent; the stated gradability ingredient is proved/literature
Provenance: /root/fresh_arc_route supplied the Euler argument and the
trivial-extension family. /root/fresh_gsc_route independently audited it and
proved the minimum-dimension coefficient lemma. /root checked both written
arguments. /root/fresh_nakayama_route supplied the host and literature screen.

All modules are finite left modules unless explicitly stated otherwise.
Self-orthogonal means Ext^i(X,X)=0 for every i>0 in the ordinary module
category. The conclusions below restrict possible Tachikawa II witnesses;
they do not resolve that conjecture.

## 1. Graded Euler identity

Let B be a finite-dimensional nonnegatively graded algebra over a field k,
with B_0=k. For a finite graded B-module X put

    H_X(z)=sum_j dim_k X_j z^j,
    E_X(z)=sum_d dim_k End_d(X) z^d,

where End_d consists of B-linear maps raising degree by d. If X is
self-orthogonal, then

    E_X(z)=H_X(z) H_X(z^-1)/H_B(z^-1).                 (1)

To prove this, take a minimal graded projective resolution P_q of X and
let b_q(z) record the degrees of a homogeneous free generating set of P_q.
The least generator degree of P_q is at least min(supp X)+q, since every
minimal differential has entries in B_+=rad B. Thus

    sum_q (-1)^q b_q(z)=H_X(z)/H_B(z)

is a coefficientwise finite identity in Laurent series bounded below.
The degree series of Hom_B(P_q,X) is b_q(z^-1)H_X(z). Its Euler sum is
coefficientwise finite in the opposite completion. Ordinary Ext vanishing
implies vanishing in each internal degree, so that sum is E_X(z), proving
(1). Both sides are rational functions, and the left side is a Laurent
polynomial. This uses no convergence at z=1.

If B is graded Frobenius with one-dimensional socle in degree ell, then
H_B(z^-1)=z^-ell H_B(z). Consequently

    E_X(z)=z^ell E_X(z^-1).                            (2)

In particular End_ell(X) is nonzero, since End_0(X) contains the identity.
The support width of X is therefore at least ell.

A projective-free module over this local self-injective B is annihilated
by soc B. Otherwise the map B→X sending 1 to a vector with nonzero socle
action is injective: every nonzero ideal of B meets its simple essential
socle. It splits because B is injective. A module generated in one degree
and annihilated by soc B has support width at most ell−1. Hence a
self-orthogonal module generated in one degree is projective, after
splitting off any graded projective summands. An ungraded splitting can
be made graded by taking its degree-zero component.

The identity passes two elementary checks. For X=B, E_X=H_B, agreeing
with End_B(B)=B^op. For a graded free module with generator polynomial
r(z), it gives E_X=r(z)r(z^-1)H_B(z), agreeing with its matrix endomorphisms.

## 2. Why this applies to ordinary modules

Assume now that k is algebraically closed, in any characteristic.
Claire Amiot and Steffen Oppermann, *The image of the derived category in
the cluster category*, arXiv:1010.1129v1, prove that every finite module
M over a finitely generated Z-graded algebra with Ext^1(M,M)=0 is
gradable. Exact local source:

    references/items/arxiv/1010.1129v1/source/arxiv-source.tex
    line 264: algebraically closed field convention;
    lines 446–489: twisting theorem and open-orbit consequence;
    lines 491–496: rigidity implies gradability.

The twisting proof is valid in positive characteristic, including an
algebraic closure of a finite field. Passing to the graded opposite
handles the displayed right-module convention of that theorem. Thus every
ordinary self-orthogonal X admits a grading to which (1) applies.

## 3. Divisibility for Hilbert vector (1,2n+1,2n+1,1)

Suppose n≥2 and B has Hilbert polynomial

    H_B(z)=1+(2n+1)z+(2n+1)z²+z³
          =(1+z)(1+2nz+z²).

The two displayed factors are distinct, irreducible and reciprocal over Q.
For the quadratic, n²−1 is strictly between consecutive squares.
Equation (1) implies H_B divides H_X(z)H_X(z^-1). Reciprocity and
primality force each factor to divide H_X. Since their product is monic
with constant coefficient 1, the Laurent quotient is integral. Hence

    H_B divides H_X in Z[z,z^-1],
    (4n+4) divides dim_k X.                            (3)

This argument concerns integer dimensions, independently of char k. It
does not assume that a quotient of nonnegative polynomials has
nonnegative coefficients.

## 4. The smallest admissible dimension forces the regular Hilbert vector

**Coefficient lemma.** Let c≥4 be even, q(z)=1+cz+z², and let H have
nonnegative integer Laurent coefficients. If q divides H integrally and
H(1)=2(c+2), then H=q(z)(z^a+z^b) for integers a,b, possibly equal.

Write H=qS. Let P be the sum of the positive coefficients of S and N
the sum of the absolute values of its negative coefficients. Then P−N=2.
At every negative coefficient s_j, positivity of the coefficient of
z^(j+1) in H gives

    c|s_j| ≤ max(s_(j−1),0)+max(s_(j+1),0).

Summing gives cN≤2P and hence (c−2)N≤4. For c≥6, a negative coefficient
would therefore have to be a single −1, whose two neighbors must sum to
at least c despite P=3. For c=4, N≤2. A single −1 or −2 is excluded by
the same neighbor bound. Two coefficients −1 require disjoint positive
neighbors of total at least eight, unless their positions differ by two.
In that last case P=4 forces their shared neighbor to be 4 and all other
positive coefficients to vanish. The outermost coefficients of S, and
therefore of qS, are then negative. This is again impossible. Thus N=0,
and S has nonnegative integer coefficients of total mass two.

Apply the lemma with c=2n to H_X when dim X=dim B=4n+4. Divisibility
by 1+z and q(−1)≠0 imply

    H_X=z^a q(z)(1+z^d)

for a positive odd integer d. Equation (1), independent of the shift a,
now predicts

    E_X=z^(1−d) q(z)(1+z^d)²/(1+z).

If d≥3, put R_d=(1+z^d)/(1+z)=1−z+z²−⋯+z^(d−1). The coefficient
of z² in qR_d is 2−c<0, and multiplication by 1+z^d does not change it.
Thus E_X has a negative coefficient in degree 3−d, impossible. Therefore

    H_X=z^a H_B,       E_X=H_B.                        (4)

There was no a priori width bound. In particular End_0(X)=k, every
degree-lowering endomorphism is zero, and the graded endomorphism
dimensions are (1,2n+1,2n+1,1). Equal Hilbert vectors alone do not prove
that X is projective; mixed generator degrees remain a module-theoretic
issue.

## 5. A concrete symmetric host

Over an algebraically closed field of characteristic two, take the algebra
A with basis 1,x_0,x_1,x_2,w_0,w_1 and nonzero radical products

    x_0 x_2=w_0,   x_1 x_2=w_1,
    x_1 x_0=w_0,   x_2 x_0=w_1.

All products involving W=span(w_0,w_1) and rad A are zero. This is the
F(T)=T² case of Changchang Xi and Jinbi Zhang, *Examples of nontrivial
presilting objects in a singularity category*, arXiv:2608.29044v1,
`source/8-xz-6-xi3.tex`, lines 173–192. The algebra presentation itself
needs no transcendental element in the base field.

Set B=T(A)=A⋉DA with multiplication (a,f)(b,g)=(ab,ag+fb). The trace
(a,f)↦f(1) is symmetric and nondegenerate. Grade A by (1,3,2) and give
D(A_i) degree 3−i. Then H_B=(1,5,5,1), dim B=12, and B is generated
in degree one by x_0,x_1,x_2,u=w_0*,v=w_1*. Its radical has fourth power
zero and nonzero third power, for x_0x_2u=1*.

The same trivial-extension grading for A_F of degree n has the Hilbert
vector in Section 3. Thus the dimension restrictions apply throughout
that family. In the first host, every possible self-orthogonal module
has dimension divisible by 12; dimension 12 forces (4).

There is an algebra retract C=k⊕ku⊕kv, (ku⊕kv)²=0, into B. The
projection retains the scalar part of A and the restriction of DA to W.
It is multiplicative because rad A annihilates W on both sides.
Inflation followed by restriction is the identity on Yoneda extensions,
so Ext_C^i(k,k) injects into Ext_B^i(k,k). Since Ω_C k=k²,

    dim Ext_B^i(k,k) ≥ 2^i.

In particular this host is neither periodic nor twisted periodic. It is
also outside finite-generation hypotheses that force polynomial Ext
growth. It has five loops, so is not special biserial, and dimension 12
excludes a quantum complete intersection with five minimal generators.
The two-dimensional C-modules with actions u=J and v=λJ, J a nonzero
square-zero Jordan block, give infinitely many indecomposable B-modules.

## 6. Computational check and limitations

After the QPA preflight passed, Rust QPA 0.1.0 through Python checked
this one presentation over GF(2), with right row-vector modules and path
products in traversal order. The exact command is

    uv run python experiments/homological-implications/tachikawa_trivial_extension_host.py

The output is
`data/homological-implications/tachikawa-trivial-extension-host.json`.
It records dim A=6, dim B=12, symmetry, Loewy length four, Cartan matrix
[[12]], regular radical layers (1,5,5,1), dim End(B)=12 and Ext¹(B,B)=0.
The program stores the computed bound-quiver presentation. An initial
unsupported convenience Hom call was replaced by the documented
module Hom-basis method before the successful complete run.

This is a presentation and regular-module check, not a module census.
The field-independent or algebraically closed assertions above rest on
their proofs, not this finite-field calculation. No nonprojective
self-orthogonal module has been constructed.

## Canonical implications

Claim 76 records the general Euler criterion and its minimum-dimension
consequence. Tachikawa II is the active classical target, allocation 41.
The full conjecture remains open in this campaign, and no new resolution
is counted.
