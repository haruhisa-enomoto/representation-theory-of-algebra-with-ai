# Cross-extensions between the JS syzygies

Date: 2026-10-27 13:57:43 JST
Agent: /root/canonical_engineering; coefficient-deformation and bounded-fiber arguments by /root; promoted by /root
The cross-Ext formula and the middle-term dichotomy below are
`proved/agent`, without independent audit or owner checking. The initial
cross-rank observation and the proposed projective-cover interpretation
were supplied by `/root`; this note develops their complete proofs.
The last section preserves a separate proof supplied by `/root`, with
that provenance. No new native computation is needed for these arguments.

## Setup and resolution

Let k be a field containing an element alpha of infinite multiplicative
order, and set

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,vx+y^2,vy-x^2).

The algebra is graded with its four variables in degree one. It has
basis `1,v,x,y,z,vx,vy,vz`, Hilbert function `(1,4,3)`, and radical cube
zero. For c in k put

    D(c)=[[v,y],[c*x,z]],
    L_c=coker D(c),

using column matrices. In this note the parameters are

    a=alpha^s, b=alpha^t, with s,t>=1.

The source resolution of L_alpha has ith differential D(alpha^i).
Its tails give, for every such a, the exact minimal resolution

    ... -> B^2 --D(a*alpha)--> B^2 --D(a)--> B^2 -> L_a -> 0.       (1)

The displayed free generators in homological degree i have internal
degree i. In particular the first syzygy of L_a is L_(alpha*a), with
all its internal degrees increased by one. Without gradings this is
an ordinary module isomorphism. Dimension shifting also gives

    Ext_B^i(L_a,B)=0 for every i>0.                              (2)

The source input is Jorgensen--Sega, arXiv:math-0410257v2,
`references/items/arxiv/math-0410257v2/source/arxiv-source.tex`:
the algebra and its basis are at lines 297--320, the differentials at
426--445, and the resolution and regular-target vanishing at 483--544.
The [coefficient-input note](2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md) records the source conventions and the explicit L_alpha calculation. The present assertions apply directly
over F_2(alpha); they are not inferred from the Q, alpha=2 calibration.

## All cross-Ext groups and their internal weights

Normalize L_b to degrees zero and one. A basis is

    e1,e2,
    w1=x*e1, w2=z*e1, w3=v*e2, w4=x*e2, w5=y*e2, w6=z*e2.

The remaining nonzero actions on its top are

    v*e1=-b*w4, y*e1=-w6.

All four variables annihilate the six w_j. For completeness, the same
quadratic-span calculation used for L_alpha has final determinant b-1;
as b is nonzero and not one, it gives this basis. Thus

    rad L_b=soc L_b=span(w1,...,w6), H_(L_b)(t)=2+6*t.

Apply Hom_B(-,L_b) to (1), and let r_i be the rank induced by
D(a*alpha^(i-1)). Every differential kills radical-valued maps. For
top-valued maps write

    h1=A*e1+B*e2, h2=C*e1+D*e2,
    c=a*alpha^(i-1).

The image is

    (c*C*w1+B*w3+(-b*A+c*D)*w4,
     C*w2+B*w5+(-A+D)*w6).

The B and C directions are independent. The remaining matrix on A,D
is `[[-b,c],[-1,1]]`, of determinant c-b. Consequently

    r_i=3 if b=a*alpha^(i-1), and r_i=4 otherwise.                (3)

In cohomological degree n, the top-valued space has dimension four
and internal weight -n; its outgoing map has rank r_(n+1), and
there are no incoming maps of that weight. The radical-valued space
has dimension twelve and weight 1-n; its outgoing map is zero and
its incoming map has rank r_n. Hence, for every n>=1,

    dim Ext_B^n(L_a,L_b)_(1-n)=8+[b=a*alpha^(n-1)],
    dim Ext_B^n(L_a,L_b)_(-n) =[b=a*alpha^n],                     (4)

and there are no other internal components. Brackets denote the
indicator of the displayed equality. In particular,

    dim Ext_B^n(L_a,L_b)
      =8+[b=a*alpha^(n-1)]+[b=a*alpha^n].                       (5)

The infinite-order hypothesis makes the two equalities mutually
exclusive. It is needed for the stated all-degree profile.

The corresponding Hom calculation is

    dim Hom_B(L_a,L_b)_0=[a=b],
    dim Hom_B(L_a,L_b)_1=12,

with no other weights. In particular the earlier scalar-plus-square-zero
description of End_B(L_a) applies to every member of this syzygy family.

For first extensions, (4) says that the weight-zero component has
dimension nine if a=b and eight otherwise. A weight-minus-one component
occurs precisely when b=alpha*a, and then has dimension one.

## The exceptional class always gives a free middle term

Fix b=alpha*a. The first-syzygy identification in (1) gives the projective
cover sequence

    0 -> L_b -> B^2 -> L_a -> 0,                               (6)

where the left term has its internal grading increased by one if
the sequence is regarded as homogeneous of degree zero. Let

    psi: Omega(L_a) -> L_b

be the ungraded isomorphism from (6), of internal degree -1. This map
represents the nonzero weight-minus-one class in Ext_B^1(L_a,L_b).
Indeed it is top-valued and spans the one-dimensional kernel in the
Hom calculation; the possible maps factoring through the degree-zero
free cover have weight zero on Omega(L_a), so none can remove it.

Every first-extension class with nonzero exceptional coefficient can
therefore be represented by a map

    phi=c*psi+eta: Omega(L_a) -> L_b, c in k nonzero,             (7)

where eta is homogeneous of degree zero. Since Omega(L_a) has degrees
one and two and L_b has degrees zero and one, eta takes its top to
rad L_b and kills its radical. Thus phi induces c times the isomorphism
psi on the tops. Nakayama's lemma makes phi surjective, and both modules
have length eight, so phi is an isomorphism. Equivalently,
eta*psi^(-1) is a square-zero top-to-radical endomorphism of L_b,
making c*id+eta*psi^(-1) invertible.

The extension represented by phi is the pushout of the free cover
along phi. Pushing out along an isomorphism preserves the middle module,
so its middle term is B^2. This proves the conclusion for every addition
of the eight-dimensional weight-zero component, not merely for the
pure exceptional class.

Conversely, if the exceptional coefficient is zero, the extension
has a representative homogeneous of degree zero between the normalized
two-layer modules. Its middle module N is supported in degrees zero
and one and has Hilbert function `(4,12)`. Its degree-one piece is
rad N: it contains the embedded radical of L_b and maps onto the
radical of L_a. A degree-zero socle vector would project to such a
vector in L_a and then lie in such a vector of L_b, so it must vanish.
Consequently

    rad N=soc N=N_1, m_B^2*N=0, topdim N=4, socdim N=12.         (8)

These modules are nonfree. In contrast, B^2 has radical layers
`(2,8,6)`, top dimension two and socle dimension six. All middle terms
have length sixteen.

Thus the nine-dimensional space Ext_B^1(L_a,L_(alpha*a)) has the
following complete middle-term dichotomy:

- On the open set where the exceptional coefficient is nonzero, the
  middle term is B^2.
- On its eight-dimensional zero hyperplane, every middle term is
  annihilated by m_B^2 and has layers `(4,12)`.

There is no nonfree three-layer middle term from a single adjacent
extension, including extensions with both internal weights present.
No assertion about filtrations using several different L_a is made
here. The operation does supply a genuinely B-free module over the
type-three, radical-cube-zero coefficient ring B. Finding an additional
commutative algebra action with vanishing self-Ext remains open.

## Root's nonintegrable coefficient deformation

Provenance: the following separate construction and proof were supplied
by `/root` on 2026-10-27. They are preserved here as `proved/agent`,
without an independent audit.

The element v is an exact self-zero-divisor in B. Multiplication by v
takes `1,x,y,z` to the independent elements `v,vx,vy,vz`, and kills
the latter four. Therefore

    ann_B(v)=vB,
    B is free of rank four over D=k[t]/(t^2), via t -> v,
    B/(v)=C=k[x,y,z]/(x,y,z)^2.                                (9)

This D-algebra has no flat commutative lift to k[t]/(t^3) whose
reduction modulo t^2 is the given D-algebra B. Suppose such a lift
exists. It is free with a basis lifting `1,x,y,z`. Choose those lifts
and write the necessary products as

    x^2=t*y+t^2*a,    y^2=-t*x+t^2*b,
    x*y=t^2*c,       y*z=-t*y+t^2*f.

For an element h of the lift, let h0 be the scalar part of its image
in C. Because rad(C)^2=0, multiplication by an element of rad C uses
only h0. Comparing `(x^2)*y` and `x*(x*y)` in t^2 times C gives

    -x+a0*y=c0*x,

so c0=-1 and a0=0. Comparing `(x*y)*z` with `x*(y*z)` then gives

    -z=f0*x,

which is impossible in C. This contradiction works in characteristic
two as well. It does not impose any further condition on alpha beyond
the stated basis of B.

Accordingly B is an explicit first-order coefficient deformation whose
extension to order three is obstructed. This avoids the earlier
obstruction that applies when the coefficient deformation lifts to
order three. It does not itself provide a coupled action, a rigid
module, or an ARC counterexample.


## A necessary boundedness condition for coefficient-free coupling

Constructing provenance: /root. This argument uses the minimal free Hom
complex construction already recorded in the [flat-coupling note](2026-10-27-130220-proper-semidualizing-kernels-and-flat-coupling.md), at its existing evidence level.

More generally, let B be a commutative Artinian local k-algebra, finite
free over D=k[t]/t², and suppose C=B/tB has residue field k and radical
n with n²=0 and r=dim_k n≥2. Let R be a finite free central B-algebra,
and M a finite R-module free over B. Define

    R0=R/tR, M0=M/tM,
    G=R/m_B R, V=M/m_B M,
    e_i=dim_k Ext_G^i(V,V).

If Ext_R^i(M,M)=0 for all i>0, then the sequence e_i is bounded. More
precisely, all positive Ext_R0^i(M0,M0) have a common dimension h, and

    e_i ≤ h/(r−1) + (e_0−h/(r−1))/r^i,       i≥1.          (10)

In particular e_i≤floor(h/(r−1)) for all sufficiently large i.
The argument does not require a Frobenius hypothesis. If R is Frobenius
over B, regular-target Ext vanishing is additionally automatic for M.

To prove this, take an R-free resolution P of M. Its syzygies are B-free:
each defining short exact sequence splits over B, inductively. Hence
reduction modulo t or m_B is still a resolution, and Hom_R(P,M)
commutes with these reductions. As a complex of free D-modules it has a
minimal free model, with degree-i rank

    h_i=dim_k Ext_R0^i(M0,M0).

Its differentials are t times k-linear maps delta_i:k^{h_i}→k^{h_(i+1)}.
Exactness in every positive degree forces delta_0 to be surjective and
every delta_i, i≥1, to be bijective: cycles contain the entire t-part,
while the boundaries are t times the preceding image. Consequently
h_i=h for every i≥1.

Now regard Hom_R0(P/tP,M0) as a complex of finite free C-modules and
minimalize it. Its degree-i free rank is e_i. If a_i is the k-rank of
its ith differential, minimality and n²=0 give a_i≤e_i: the map kills
n times its source. For i≥1 its cohomology has dimension

    h=(r+1)e_i−a_i−a_(i−1) ≥ r e_i−e_(i−1).

Thus e_i≤(e_(i−1)+h)/r. Iteration gives (10); integrality gives the
eventual bound. This completes the proof.

For the JS coefficient algebra above, t=v and r=3, so an additional
commutative action on a B-free module can only be self-orthogonal when
its G-fiber has bounded self-Ext dimensions, eventually at most floor(h/2).
The nonintegrability proved above leaves this coefficient coupling
outside the earlier order-three-lift obstruction. Neither fact constructs
the required action. They specify a credible next test: use a fiber with
bounded positive self-Ext and seek a coupled action through this obstructed
first-order coefficient ring. No final dimension restriction is imposed.
